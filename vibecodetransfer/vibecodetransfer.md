# vibecodetransfer — get a vibe-coded app off its origin platform onto hosting you own (shared base)

How to cut a **vibe-coded app** (Bolt.new, Lovable, or similar AI app builders) off its origin platform onto hosting you own, and remove all platform lock-in, so the repo builds and deploys forever without opening that platform again. The static-SPA shape was hardened on a production Vite + React + Supabase booking app; the SSR shape on a Lovable Cloud internal tool (see the `lovabletransfer` overlay).

> Throughout, **"the prompter"** = the person directing the build, usually the app's owner.

> **This is a lift-and-shift, not a rewrite.** Keep the app's framework and backend exactly as they are. You move only three things: **hosting** (origin platform → Railway), **analytics** (add PostHog), and **ownership** (strip the platform's artifacts and proprietary dependencies). The working backend — Supabase Auth, Postgres, RLS, Storage, edge/server functions — stays put. Do **not** rewrite to Next.js/Prisma here; that's a separate, much larger effort under `/architecture`, explicitly deferred ("once an app is stable, maintain in Claude Code only; no migration").

**This is the shared base. It is invoked through a platform overlay** — `/bolttransfer` or `/lovabletransfer` — which adds the platform-specific lock-in (artifacts to delete, proprietary deps to replace, the database-ownership claim, the DNS fingerprints). Read this base in full, then follow the overlay's platform-specific sections at the points marked **→ overlay**. If you're reading this directly, pick the overlay that matches the origin platform first.

## When to use which skill

- **`/bolttransfer` / `/lovabletransfer`:** get an existing vibe-coded app off its origin platform onto Railway, intact. The overlay names the platform's lock-in and serving shape; this base does the rest.
- **`/vibecodetransfer` (this base):** the platform-agnostic playbook. Read via an overlay, or directly when adding a new origin platform.
- **`/architecture`:** scaffolding a *new* app, or a deliberate Next.js + Railway Postgres + Prisma rewrite. The PostHog conventions overlap; the stack does not.
- **`/builder`:** the build/verify/ship discipline that wraps every step here (compile clean, serve 200, commit→push→live, release notes).
- **`/security`:** run before sharing the live link. Vibe-coded apps frequently ship with open RLS, exposed signups, and anon-readable tables.

## Why this stack (the decisions, settled)

- **Hosting: Railway, one service per app.** Not Vercel (Hobby tier bars commercial use). Railway hosts static SPAs *and* long-running SSR/server runtimes — one platform, one bill, one env-var store. This is what lets a single recipe cover both serving shapes below.
- **Serve via Docker.** A `Dockerfile` is the portable contract: it builds identically on Railway, locally, and anywhere else, and it pins the runtime. Two shapes (§2): static SPA → Caddy serves `dist/`; SSR/server → a Node runtime runs the built server. The survey (§1) tells you which.
- **Backend: Supabase stays.** If several of your apps share one Supabase project, keep sharing it; don't fork it per app, and don't rebuild it during a transfer (leaving Supabase is the separate `supabase-exit` skill).
- **DNS: one subdomain per app; Cloudflare (or another flattening provider) for apex domains.** A subdomain-per-app (`<name>.yourdomain.example`) is a CNAME to Railway at whatever DNS host you use. Apex/root domains need CNAME flattening (Cloudflare) — many registrars' DNS can't do it. If your marketing site's host (Squarespace, Wix, etc.) owns the apex and can't reverse-proxy, path-based hosting isn't an option, so subdomains are the standing pattern.
- **Analytics: PostHog**, client-side, key gated so it no-ops when unset.
- **Polyrepo:** one GitHub repo per app. The origin platforms each want to own a whole repo; don't fight it.

## The transfer, start to finish

Work top-to-bottom. Everything through §5 is code you write and verify locally; §6–§8 need the owner's dashboards (Railway, DNS host/Cloudflare, Supabase) — prepare the code, then hand the prompter the exact steps (`/builder` §5).

### 1. Survey the app first

Before changing anything, learn what you're moving — guessing here costs a round-trip later.

- **Determine the serving shape — this decides everything downstream.**
  - `cat package.json` — read the framework and the `build` script. Note the package manager (presence of `bun.lock` → Bun, `pnpm-lock.yaml` → pnpm, else npm) and the build output dir.
  - **Static SPA** (e.g. Vite + React with `vite build` → `dist/`, no server framework): use serving **Shape A** (Caddy) in §2. This is the classic Bolt / older-Lovable shape.
  - **SSR / server** (a server framework — TanStack Start, Next, Remix, Astro SSR, Nuxt — usually building through **nitro** to a `.output/` server, often with a Cloudflare/Workers default target): use serving **Shape B** (Node runtime) in §2. The origin platform likely defaults the build to *its* host; you'll repoint it to a Railway-runnable target.
- `grep -rn "import.meta.env\|process.env" src` — list every env var the app reads. Split them: client/build-time (`VITE_*`, baked into the bundle) vs server-time (read at runtime). The Dockerfile and `.env.example` must declare all of them; build args only matter for build-time vars.
- **Find the proprietary platform dependencies — this is the real lock-in. → overlay.** Beyond branding, vibe-code platforms inject *functional* dependencies on their own hosted services: a build-config wrapper, an auth broker, an AI/LLM gateway, error telemetry. These keep working only while you're on the platform. The overlay enumerates the exact packages, files, and endpoints for this platform; each must be removed or repointed to something you own, or the feature silently dies off-platform.
- Check for Supabase **edge/server functions** (`supabase/functions/*`) — they deploy to Supabase, not Railway; leave them, just don't ship them in the Docker image. Note Supabase features in use: Auth, Storage, RLS migrations (`supabase/migrations/*`) — all keep working unchanged; they live in the Supabase project, not the host.
- **Check who OWNS the Supabase project — → overlay.** The platform may have provisioned the database in *its* org, so it won't appear in the user's own Supabase account at all. Moving hosting does nothing about this — data, storage, and auth users stay hostage. Each platform has its own way out (claim/transfer, or dump+restore). Always confirm ownership; the overlay has the platform's specific path.
- Note any existing `CLAUDE.md` (architecture/security notes) — preserve its constraints.

### 2. Add the Railway deploy files

`railway.json` and `.dockerignore` are shared; pick **one** Dockerfile shape from the survey.

**`railway.json`** (build from the Dockerfile, not Nixpacks):

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "DOCKERFILE",
    "dockerfilePath": "Dockerfile"
  }
}
```

**`.dockerignore`** (keep the build context lean and secrets out of the image):

```
node_modules
dist
.output
.nitro
.git
.env
.env.*
*.local
.DS_Store
npm-debug.log*
tests
supabase
```

---

**Shape A — static SPA (Caddy serves `dist/`).** Multi-stage: Node builds the SPA → Caddy serves the static output. Declare an `ARG` + `ENV` for *every* build-time var (Vite bakes them in at build time; Railway passes service variables as build args).

```dockerfile
# --- Build stage: compile the SPA to static assets ---
FROM node:22-alpine AS build
WORKDIR /app

# Build-time vars are baked into the bundle here. Railway passes service
# variables in as build args. Declare an ARG+ENV for EVERY one.
ARG VITE_SUPABASE_URL
ARG VITE_SUPABASE_ANON_KEY
ARG VITE_POSTHOG_KEY
ARG VITE_POSTHOG_HOST
ENV VITE_SUPABASE_URL=$VITE_SUPABASE_URL \
    VITE_SUPABASE_ANON_KEY=$VITE_SUPABASE_ANON_KEY \
    VITE_POSTHOG_KEY=$VITE_POSTHOG_KEY \
    VITE_POSTHOG_HOST=$VITE_POSTHOG_HOST

COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# --- Serve stage: Caddy serves the static build ---
FROM caddy:2-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=build /app/dist /srv
```

**`Caddyfile`** (binds Railway's `$PORT`; immutable caching for hashed assets; SPA fallback so client-side routes survive refresh/deep-link):

```
# Serves the built SPA on Railway.
# Railway injects $PORT; fall back to 80 for local `docker run`.
:{$PORT:80} {
	root * /srv
	encode gzip zstd

	# Hashed assets are immutable — cache them hard.
	@assets path /assets/*
	header @assets Cache-Control "public, max-age=31536000, immutable"

	# SPA fallback: any unknown path serves index.html so client-side
	# routing (deep links on refresh) works.
	try_files {path} /index.html
	file_server
}
```

**Do NOT set Vite `base` or Router `basename`.** The app lives at the root of its own subdomain; those are only needed for path-based hosting, which is retired.

---

**Shape B — SSR / server (Node runs the built server).** Multi-stage: build the server bundle, then run it on a Node runtime. The origin platform usually defaults the build to *its* own host (e.g. nitro → Cloudflare Workers). Repoint it to a self-hostable Node target — for nitro-based stacks (TanStack Start, Nuxt, Astro/Nitro) that's the `node-server` preset, selected with `NITRO_PRESET=node-server` (a.k.a. `SERVER_PRESET`) at build time. It builds to `.output/server/index.mjs`, an HTTP server that honors `$PORT`. **Verify this lever** during the transfer — if the platform's proprietary build config pins the preset, you replace that config (→ overlay). Use the app's real package manager (Bun shown; swap `oven/bun` + `bun install --frozen-lockfile` + `bun run build` for `node` + `npm ci` + `npm run build` if it's npm).

```dockerfile
# --- Build stage: produce the server bundle ---
FROM oven/bun:1 AS build
WORKDIR /app

# Build a self-hostable Node server instead of the platform's default target.
ENV NITRO_PRESET=node-server

# Build-time (client) vars are baked into the browser bundle here.
ARG VITE_SUPABASE_URL
ARG VITE_SUPABASE_PROJECT_ID
ARG VITE_SUPABASE_PUBLISHABLE_KEY
ARG VITE_POSTHOG_KEY
ARG VITE_POSTHOG_HOST
ENV VITE_SUPABASE_URL=$VITE_SUPABASE_URL \
    VITE_SUPABASE_PROJECT_ID=$VITE_SUPABASE_PROJECT_ID \
    VITE_SUPABASE_PUBLISHABLE_KEY=$VITE_SUPABASE_PUBLISHABLE_KEY \
    VITE_POSTHOG_KEY=$VITE_POSTHOG_KEY \
    VITE_POSTHOG_HOST=$VITE_POSTHOG_HOST

COPY package.json bun.lock ./
RUN bun install --frozen-lockfile
COPY . .
RUN bun run build

# --- Run stage: a slim Node runtime runs the built server ---
FROM node:22-alpine
WORKDIR /app
COPY --from=build /app/.output ./.output
# Railway injects $PORT; nitro's node-server honors it. Fall back for local runs.
ENV PORT=3000
EXPOSE 3000
CMD ["node", ".output/server/index.mjs"]
```

**Server-time vs build-time vars (Shape B).** Build-time client vars (`VITE_*`) are baked in via build args, as above. Server-time secrets (service-role key, AI provider keys) are read at **runtime** — set them as Railway **service variables**; they do *not* need ARGs and must *not* be baked into the browser bundle. No `Caddyfile` — the Node server serves everything, including static assets.

### 3. Add PostHog analytics

The one piece of `/architecture` that applies to a lift-and-shift. Key-gated so it no-ops with no env var (graceful degradation).

**`src/lib/posthog.ts`:**

```ts
import posthog from 'posthog-js';

const POSTHOG_KEY = import.meta.env.VITE_POSTHOG_KEY;
const POSTHOG_HOST = import.meta.env.VITE_POSTHOG_HOST || 'https://us.i.posthog.com';

let initialized = false;

export function initPostHog() {
  if (!POSTHOG_KEY || initialized) return;
  posthog.init(POSTHOG_KEY, {
    api_host: POSTHOG_HOST,          // your reverse proxy, if you run one; else PostHog's ingest host
    ui_host: 'https://us.posthog.com', // so toolbar/session links open the real PostHog UI
    capture_pageview: true,
    capture_pageleave: true,
    persistence: 'localStorage+cookie',
  });
  initialized = true;
}

export function trackEvent(name: string, properties?: Record<string, unknown>) {
  if (!initialized) return;
  posthog.capture(name, properties);
}

export function identifyUser(id: string, properties?: Record<string, unknown>) {
  if (!initialized) return;
  posthog.identify(id, properties);
}

export { posthog };
```

If you run a PostHog reverse proxy on your own subdomain (recommended — ad blockers drop direct PostHog traffic), set `VITE_POSTHOG_HOST` to it on the service; otherwise the code falls back to PostHog's US ingest host. Reuse one PostHog project key across all your sites (see `architecture`). If the app has a Content Security Policy, add the PostHog host to both `connect-src` and `script-src`.

Call `initPostHog()` once **on the client**: in `src/main.tsx` before `createRoot(...)` for an SPA, or for an SSR app in a browser-only effect in the root route (guard with `typeof window !== 'undefined'` so it never runs during SSR). Add `posthog-js` to `dependencies`. Then sprinkle `trackEvent(...)` on the few actions worth measuring (login, key creates), and `identifyUser(...)` once identity is known — don't over-instrument on the first pass. PostHog can also replace the platform's own error/event telemetry once you strip it (→ overlay).

### 4. Strip platform lock-in

The cutover. After this the repo has no dependency on the origin platform. The platform-specific list — exact files, directories, dependencies, injected `<script>`/meta tags, proprietary services to repoint, and the package-name rename — is in the **→ overlay**. Then, generically:

- Run the overlay's `grep` sweep for the platform's name across the repo (excluding `node_modules` / lockfiles) to catch stragglers.
- Set a real `version` in `package.json` (start `0.1.0`) and the real app name.
- Keep standard tooling the platform happened to include but didn't author — `.gitignore`, `eslint.config.js`, `tsconfig*.json`, `tailwind.config.*`, `postcss.config.js`, `components.json` (shadcn) — those are not lock-in.
- **Repoint, don't just delete, the functional proprietary services.** An auth broker, an AI/LLM gateway, or hosted telemetry that you delete without replacing takes a working feature with it. The overlay says which exist and what each becomes (direct Supabase Auth, a direct Claude/provider call per `/architecture`, PostHog). Verify each repointed feature actually works (§5), not just that it compiles.

### 5. Env, ports, docs, verify

- **`.env.example`** — document every var the survey found, grouped: client/build-time (baked into the bundle) vs server-time (runtime secrets). Note that backend-only secrets (service-role/secret key, third-party API keys) live in **Railway service variables** and/or **Supabase function settings**, never in the client bundle. Ensure `.gitignore` ignores `.env` / `.env.*` but **not** `.env.example`.
- **Pin a dev port.** Don't rely on a framework default (collides). Set the dev server port to the next free port in your block (e.g. 4300+; keep one `PORTS.md` in your projects folder) and add a row to it. For a Vite SPA that's `server: { port: 43xx }` in `vite.config`; for an SSR dev server use that framework's port flag/config.
- **Record the concrete deploy facts** — subdomain, Supabase project ref, Railway target, serving shape, and the deploy-verify fingerprint — in the repo's **`CLAUDE.md`** (or `README`), not a new doc. Do **not** copy a cross-app architecture document into each repo: cross-app strategy belongs in `/architecture`, not copy-pasted per-repo where it drifts. Per-repo, keep only this app's own as-built facts. If something *generic* is missing from `/architecture`, add it there once.
- **Verify locally before declaring done** (`/builder` §1, §3):
  - Install + typecheck clean (`npm ci && npm run typecheck`, or `bun install && bun run` the equivalent).
  - Build produces the expected output (`dist/` for Shape A, `.output/` for Shape B).
  - `docker build -t app . && docker run -p 8080:80 --env PORT=80 app` (Shape A) or `-p 8080:3000 --env PORT=3000` (Shape B), then hit `http://localhost:8080` to confirm it serves and routes/refresh work. For Shape B, pass the runtime secrets with `--env` so server functions actually run.
  - For UI, render and look (`/screenshotqa`).
- **Commit and push** (`/builder` §4). Branch first if on `main` and the change warrants it.

### 6. Create the Railway service (needs the owner's dashboard)

1. Railway → **New Service → Deploy from GitHub repo** → pick the app's repo. Railway reads `railway.json` and builds from the Dockerfile.
2. **Set the service variables BEFORE the first build.** Build-time (`VITE_*`) vars are build args — a build without them bakes in blanks. Reuse the shared Supabase URL/key; add the PostHog key and, if you use a proxy, `VITE_POSTHOG_HOST`. For Shape B, also set every server-time secret (service-role/secret key, AI provider keys) — these are read at runtime but should be present before the first deploy so server functions work immediately.
3. Enable **"Wait for CI"** if a GitHub Actions gate is set up, so a broken build never deploys.
4. Confirm the first deploy is green in the dashboard. `railway logs` streams only the *active* deploy; read a *failed* build's logs in the dashboard.

**Driving Railway from the CLI (verified end-to-end, no dashboard).** With `railway login` already done, the whole first deploy can run from the terminal — useful when the user is dashboard-fatigued: `railway init -n <name>` (creates the project; auto-selects the sole workspace non-interactively), then **`railway add --service <name> --variables "K=V" --variables …`** to create the service **with every var set up front** — this is how you satisfy "vars before the first build" for build-time `VITE_*` (the chicken-and-egg the dashboard solves in its UI), then `railway up` to build the Dockerfile and deploy, then `railway domain` for a public `*.up.railway.app` URL. Notes: `railway up` deploys the *local working tree* (respects `.dockerignore`, so `.env` stays out) and is a **one-off**, not GitHub auto-deploy — connect the repo afterward for push-to-deploy, and consider merging the transfer branch to `main` first. Setting/changing a variable triggers a redeploy (runtime vars need only a restart; `VITE_*` changes need a rebuild). The CLI's `railway logs --build`/`-d` streaming is flaky — **poll the public URL for `200`** as the reliable "it's live" signal (and `railway logs -d` hangs/streams forever, so don't `await` it).

### 7. Domain + DNS (needs the owner's dashboards)

**First, identify what you're doing — new domain or cutover of a live one.** `dig +short <domain> A`, `dig +short www.<domain>`, `dig +short <domain> NS`, and `curl -sI https://<domain>` tell you the current host, the DNS provider, and the TTL. The origin platform's live custom domain has a recognizable fingerprint (apex IP, `www` CNAME target) — the **→ overlay** lists this platform's, which is also your rollback target. Record the *current* records before changing anything.

**Subdomain (e.g. `<name>.yourdomain.example`) — simple:**
1. Railway → service → **Settings → Networking → add custom domain**. Railway returns a CNAME target.
2. At your **DNS host** → add `CNAME <name> → <railway-target>` **and** the `_railway-verify.<name>` TXT record from the same Railway dialog (query it via GraphQL `domains(...) { customDomains { status { dnsRecords { hostlabel requiredValue } certificateStatus } } }` if you added the domain from the CLI, which prints only the CNAME). Without the TXT, the cert sits in `CERTIFICATE_STATUS_TYPE_VALIDATING_OWNERSHIP` indefinitely and the host serves the `*.up.railway.app` wildcard + a `404` fallback. (The apex/`www` stay wherever your main site lives — untouched.)

**Apex / root domain (e.g. `example.com`) — the gotcha:** Railway gives a `*.up.railway.app` **CNAME** and **no static IP**, but DNS standards forbid a CNAME at the apex. You need **CNAME flattening** (Cloudflare, DNSimple, Namecheap, bunny.net) or a dynamic ALIAS. **Many registrar DNS hosts support neither.** Move the domain's nameservers to **Cloudflare** (free) — it flattens the apex and is the recommended path. (Fallback if you won't move DNS: serve on `www` via `CNAME www → <target>` and 301 the bare apex to `www`.)

**⚠️ When DNS is on Cloudflare, use Railway's Cloudflare integration — do NOT hand-build DNS-only records.** Hard-won: if you manually add **DNS-only (grey-cloud)** `CNAME`s to the Railway target, **Railway's Let's Encrypt cert never issues** (it keeps serving the `*.up.railway.app` wildcard indefinitely — `subjectAltName does not match`). The reliable path: in Railway, add the custom domain, and when it detects Cloudflare it offers **"Authorize DNS records from Railway"** — click it. Railway then creates the records *itself*: a **proxied (orange-cloud)** `CNAME` to the target **plus a `_railway-verify.<host>` TXT** record. Cloudflare's Universal SSL serves the public cert (issued in minutes), Railway verifies ownership via the TXT, and routing activates. **Run the authorize flow for BOTH the apex and `www` separately** (each gets its own proxied CNAME + verify TXT). Let Railway own these records from then on.
- **Proxied ⇒ Cloudflare SSL/TLS mode must be at least "Full"** (proxied + "Flexible" = redirect loop with Railway's HTTP→HTTPS 301). Railway issues an origin cert after TXT verification, so "Full (strict)" generally works too — leave the user's mode as-is unless you see a loop/5xx, then have *them* set it (don't weaken TLS yourself).
- **Expect a transient `404` with header `x-railway-fallback: true`** right after authorizing — that's "DNS + cert ready, but Railway hasn't finished verifying the TXT / activating routing." It clears automatically within a few minutes and flips to `200`. Poll for the `200`; the origin `*.up.railway.app` URL stays `200` throughout, confirming the service itself is fine.

**Cutover sequence for a LIVE site (zero-downtime):**
1. Deploy to Railway and **fully verify on the temporary `*.up.railway.app` URL first** — never flip DNS to an unverified deploy.
2. **Lower the TTL** on the records you'll change a few hours ahead if it isn't already low (origin-platform apex TTL is often ~60s — check; if so, skip).
3. Flip the records to Railway. Watch with `dig`. Railway auto-issues TLS once DNS resolves.
4. **Rollback** = restore the saved origin records (→ overlay for the platform's fingerprint); with a low TTL you recover in ~a minute.

**TLS stall:** if the cert stalls (still serving Railway's `*.up.railway.app` wildcard, `subjectAltName does not match`): **behind Cloudflare, the cause is almost always DNS-only records — switch to Railway's Cloudflare integration** (proxied + verify TXT, above). Off Cloudflare, the usual cause is that the **custom domain was added to Railway *before* DNS pointed at it** (first ACME validation failed, now in long backoff) — fix by **deleting the domain in the Railway dashboard and re-adding it** (the CLI can add but *not* remove; re-adding hands back a **new** `*.up.railway.app` target, so update the DNS record to match).

**Verify the new build is live** — for Shape A, the immutable `Cache-Control` header on `/assets/*` is a reliable fingerprint that the new Caddy build is serving (the bundle hash is **not** — identical for same source+env). For Shape B, add a cheap version/health signal (a `/healthz` route or a build-stamp header) since there's no Caddy header to read.

### 8. Supabase wiring + security gate

- **Own the database (see §1, → overlay for the platform's path).** If the Supabase project was platform-provisioned, transfer/claim it into the user's own Supabase account (ideally preserving URL + keys so the app needs no change; otherwise dump+restore into a new project, rebuilding schema from `supabase/migrations/`). Then **sever the platform's access**: disconnect its Supabase integration, revoke any platform OAuth/integration in the Supabase dashboard, and *(clean-break hygiene)* rotate the **DB password** and the **service-role / secret key** — but **not** the public anon/publishable key (it's public and baked into the build; rotating it forces a rebuild for no security gain).
- **Cloning into a NEW project (when there's no in-place claim — e.g. Lovable Cloud) — operational gotchas:**
  - **Free-tier project cap:** Supabase allows only **2 active projects per *account*** (not per org). A third clone target is rejected (`reached their maximum limits for the number of active free projects`) until an org goes **Pro** (~$25/mo, also stops the 7-day idle auto-pause on the existing apps) or you consolidate into a shared project. Check the user's project count *before* starting.
  - **`supabase db push` over IPv4:** the CLI defaults to the direct `db.<ref>.supabase.co:5432` host, which on newer projects is **IPv6-only** → `no route to host` on IPv4 networks. Use the **pooler**: `supabase db push --db-url "postgresql://postgres.<ref>:<pw>@aws-<N>-<region>.pooler.supabase.com:5432/postgres"` (try `aws-1` then `aws-0`; username is `postgres.<ref>`; session-mode port 5432). Schema applies from `supabase/migrations/`.
  - **New keys:** `supabase projects api-keys --project-ref <ref>` returns both the new `sb_publishable_`/`sb_secret_` keys **and** legacy anon/`service_role` JWTs — the legacy **`service_role` JWT** is the simplest to drive a PostgREST data load + the Auth Admin API. The platform-specific *data export* method (and what to skip — auth users, secret-token tables) → overlay.
- **Whitelist the new domain** in Supabase → Authentication → URL Configuration (Site URL + Redirect URLs). Auth/OAuth redirects break without this. *(On a same-domain cutover, the domain is unchanged, so no edit is needed.)* If you replaced a platform auth broker with direct Supabase Auth (→ overlay), this is also where you confirm the OAuth providers (Google/Apple/etc.) are configured with *your own* credentials.
- If the app uses **Cloudflare Turnstile** or any other captcha, bind its site key to the new domain.
- **Run `/security` before sharing the link.** Vibe-coded apps routinely ship insecure: open/anon RLS policies, public signups left on, storage buckets enumerable, service keys in the client bundle. Treat it as a launch gate, not a someday.

## Definition of done

- Repo builds and the Docker image serves the app locally — verified, not assumed (Shape A: Caddy serves the SPA; Shape B: the Node server responds and server functions run).
- No origin-platform artifacts remain (the overlay's `grep` is clean outside `node_modules`); platform dir gone; README/OG/package name are the app's own.
- Every proprietary service repointed and verified working off-platform (auth, AI gateway, telemetry) — not just compiling.
- PostHog initialized and gated; `.env.example` complete; dev port pinned and logged in `PORTS.md`.
- Live on Railway at its subdomain over HTTPS; Supabase auth domain whitelisted; `/security` run.
- The owner can maintain it entirely in their own repo with their own AI coding tool — the origin platform is never needed again.

## Failure modes turned rules (extend this list as you learn)

- **Missing a build-time (`VITE_*`) `ARG` in the Dockerfile** → that var is blank in the production bundle and the feature silently fails in prod but works locally. Cross-check the survey's env list against the Dockerfile `ARG`s.
- **Setting Railway vars after the first build** → the build baked in blanks; redeploy after setting them. Set them first.
- **Confusing build-time and server-time vars (Shape B)** → a runtime secret declared only as a build `ARG` is missing at runtime (server function throws); a client var set only as a runtime service variable is blank in the browser bundle. Build args for `VITE_*`; service variables for server secrets.
- **Leaving the platform's default build target (Shape B)** → the build emits a Cloudflare/Workers (or other host-specific) bundle that won't run under Node on Railway. Set `NITRO_PRESET=node-server` (or replace the proprietary build config) and confirm `.output/server/index.mjs` exists.
- **Leaving Vite `base`/Router `basename`** from a path-based assumption → blank page on a root-subdomain deploy. Don't set them.
- **Shipping `supabase/` and `tests/` in the image** → slower builds, larger context. `.dockerignore` them.
- **Deleting a proprietary service instead of repointing it** → the feature (login, AI generation, telemetry) is gone in prod. Replace, then verify it works.
- **Trusting the bundle hash to confirm a deploy** → identical for the same source+env, so it never proves the new build is live. Use Caddy's immutable cache header (Shape A) or a build-stamp/health signal (Shape B).
- **Declaring done on a clean compile** → client-rendered routing/CSS bugs only show when you render and look. Run the Docker image and/or `/screenshotqa`.
- **Migrated integration "connected" flag without its tokens** → cloning the DB copies an `app_settings.<x>_connected = true` boolean, but you (correctly) skipped the secret token table — so the app shows "connected" (Refresh/Disconnect, no Connect button) yet can't call the integration. Reset the flag (the app's Disconnect action, or set it false directly) so the Connect/OAuth flow reappears, then reconnect. Applies to any third-party integration (QuickBooks, Stripe, …).
- **`supabase db push` → `no route to host`** → newer Supabase projects' direct DB host is IPv6-only; switch to the pooler `--db-url` (see §8 clone gotchas).
- **`await`-ing a streaming/long-poll CLI command** (`railway logs -d`, build-log tails) → they never exit and hang the step. Poll a concrete signal instead (HTTP `200` on the URL, a status field), and run genuinely long waits as background commands.
- **Custom domain cert stuck in `VALIDATING_OWNERSHIP` with DNS `PROPAGATED`** → the `_railway-verify.<host>` TXT record is missing. `railway domain <host>` prints only the CNAME; the TXT is in the dashboard dialog / GraphQL `dnsRecords`. Hand the user both records at once. Not the delete-and-re-add ACME stall — check `certificateStatus` via GraphQL before re-adding.
- **Railway custom domain stuck on 502 with `x-railway-fallback: true` despite valid cert + verified TXT** → the add-domain dialog pinned `targetPort` (pre-fills 8000), but a Caddy/`$PORT` service listens on the auto-injected port — the edge knocks on a dead port forever; it never self-heals. Diagnose via the GraphQL API (`domains(...) { customDomains { targetPort } serviceDomains { targetPort } }` — the working service domain shows `null`); fix with `customDomainUpdate(environmentId, id, targetPort: null)` (token from `~/.railway/config.json`), live within a minute. When walking the user through the dialog, tell them to leave the port on auto-detect/blank.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
