# architecture — a recommended web-app stack, with the conventions that keep it boring

A default web-app stack and the conventions that make it work in production. Use it unless the project clearly calls for something else; confirm deviations with the prompter before building.

> Throughout, **"the prompter"** = the person directing the build.

## Stack
- **Next.js (App Router) + React + TypeScript + Tailwind.** Server Route Handlers for backend logic and third-party/AI calls (keep secrets server-side). Use a current, patched Next.js major: older majors fail `npm audit` (see `supabase-exit` calibration).
- **Deploy: Railway** (Railpack/Nixpacks or Dockerfile + `railway.json`). Railway hosts static SPAs and long-running servers on one platform, one bill, one env-var store. (Vercel works too, but its Hobby tier bars commercial use.)
- **Database: Railway Postgres** (managed plugin) via **Prisma**. (An existing app whose backend is Supabase gets here through the sibling `supabase-exit` skill — survey, risk register, data + storage migration with parity checks, freeze-and-flip cutover.) Next.js ships no DB — always attach Postgres for durable data. Build runs `prisma generate`; create/update tables on deploy with a `start:prod` that runs `prisma db push` (or `prisma migrate deploy` once you need triggers or data migrations) before `next start`.
- **Persistent files: Railway Volume** mounted at `/data` (Railway's filesystem is wiped each deploy). Path via `DATA_DIR` env; locally falls back to `./<dir>`. Volumes have no built-in backup — schedule one off-box.
- **Analytics: PostHog** (`posthog-js` client + server capture). Mirror key events into a Postgres `Event` table as a durable backup. **Use one PostHog project and key across all your public sites** rather than one per site: the free event allowance is pooled at the organization level, and you can tell sites apart by the auto-captured `$host` property (filter or break down by host), or `posthog.register({ site: "<name>" })` at init for a cleaner super property. Set the key on each service as `NEXT_PUBLIC_POSTHOG_KEY` (Next) or `VITE_POSTHOG_KEY` (Vite). If you run a **reverse proxy** for PostHog on your own subdomain (recommended: ad blockers drop direct PostHog traffic), put its URL in `NEXT_PUBLIC_POSTHOG_HOST` / `VITE_POSTHOG_HOST` (never hard-code it), pass it to `posthog.init` as `api_host`, and set `ui_host: 'https://us.posthog.com'` (or your region) so toolbar and session links open the real UI. Internal tools may skip analytics or use their own project.
- **Email: Resend** by default (HTTPS API), sending from the project's own domain (verify it via DNS). Wrap it in a `lib/email.ts` adapter. **When sending *as* a Google Workspace mailbox** (e.g. `agent@yourdomain.example`): **Railway blocks outbound SMTP** — SMTP/app-password sending hangs (`ETIMEDOUT command: CONN`) and, if awaited, hangs the whole request. Send via the **Gmail API over HTTPS** instead, using a service account with domain-wide delegation that impersonates the mailbox (add the `gmail.send` scope). Build the MIME with nodemailer's `MailComposer` but send with `gmail.users.messages.send`. **Always fire-and-forget** outbound email (don't `await` it before responding) so a slow or failed send never blocks the user.
- **AI: one provider by default** (e.g. Anthropic via its official SDK; check the provider's current docs for model IDs and parameters rather than trusting memory). Add other providers behind a provider-router adapter only when multi-model is needed. Validate model output with `zod`. Keep a deterministic **mock provider** that runs when no API key is set, so the full flow works locally with zero credentials — but in production prefer an explicit mock flag (`AI_MOCK=1`) so a missing key errors instead of silently mocking.

## Conventions
- Apply the sibling `ux-and-usability` skill to all UI, your brand identity and style guide if you have one, and write copy in your own voice. Pull brand colors from one hosted tokens file (CSS variables) rather than copying hex values into each app, so a brand change reaches every app at once.
- Secrets in `.env` (gitignored); never expose keys to the client. **Service-account / JSON keys: support both a file path locally AND the raw JSON in an env var** (e.g. `GOOGLE_SERVICE_ACCOUNT_JSON`) for production — Railway has no committed key file. Never commit the key (add it to `.gitignore` and `.railwayignore`).
- **Graceful degradation by default:** every optional integration (DB, analytics, email, Google Docs, etc.) **no-ops when its env var is absent** so the app runs locally with no secrets. Gate each on a `config.hasX` flag.
- **Rate-limit expensive endpoints** (paid AI calls, outbound email, Drive writes) with a per-IP limiter (`lib/ratelimit.ts`), and **fail closed** on admin/costly endpoints (require `ADMIN_PASSCODE` set *and* matched, never open when unset).
- Gate admin pages behind an `ADMIN_PASSCODE` (or real auth).
- **Security headers** on every route via `next.config.mjs` `headers()`: HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`. Add CSP last — it needs tuning against fonts and analytics; when you do, put your PostHog host (or proxy) in both `connect-src` and `script-src`.
- Keep config host-agnostic so DNS can point any subdomain at it (one subdomain per app is the simplest pattern).
- **Pin a local dev port per project** (don't rely on the Next 3000 / Vite 5173 defaults — they collide when you run several apps). Track assignments in one `PORTS.md` in your projects folder and increment from a fixed block (e.g. 4300+).
- **Before launch, run the sibling `security` skill** to audit auth, exposed secrets, IDOR and headers. This stack has no RLS — every Route Handler / Server Action must verify the session and authorize the specific object.

## Ops
- **Health check:** expose `GET /api/health` returning `{ status: "ok", service, time }` (`runtime = "nodejs"`, `dynamic = "force-dynamic"`). Point uptime monitors at it, and use it to verify a deploy (the path 404s on the old build, 200s once the new one is live). Have it probe a real table, not just `select 1`, so it fails when migrations didn't run.
- **Google Docs / Drive as a mailbox identity:** app passwords do NOT work for the Drive/Docs API — use a **service account with domain-wide delegation** impersonating the mailbox. Create the service account, key and API enablement via `gcloud`; authorize its client id for the scopes (`drive.file`, `documents`) in the **Workspace admin console** (the one step `gcloud` can't do). File Docs into a known folder and share back to the requester as editor.

## CI/CD
- **GitHub + Railway "deploy on push", with a CI gate.** Connect the Railway service to the GitHub repo (Settings → Source); pushes to `main` auto-deploy. Enable **"Wait for CI"** so Railway only deploys after GitHub checks pass — a broken build never reaches production.
- **GitHub Actions on every PR + push to main:** `npm ci` → `typecheck` → `next build` → an offline security grep (`scripts/security-grep.sh`: secrets + public-prefix-secret scan; the `security` skill's `--grep` mode). This catches build/type errors before Railway sees them.
- A transient Railway build failure on a known-good commit happens — **retry once** before debugging. `railway logs` only streams the *active* deployment; read a *failed* build's logs in the dashboard.

## Railway / Nixpacks gotchas (hard-won)
- **Prefer the RAILPACK builder** (`railway.json` → `"build": { "builder": "RAILPACK" }`). Nixpacks' BuildKit cache can go stale in a way `NIXPACKS_NO_CACHE=1` does NOT fix: builds fail with `Module not found` for files that verifiably exist in the repo (CI green on the same commit), because cached context/layers predate the files. Empty-commit retries don't help; switching builders does. Diagnostic tell: some files in a directory resolve while siblings don't — no commit in history ever had that mix, so it's the builder's cache, not the code.
- **Never commit `*.tsbuildinfo`** (TypeScript incremental cache). Nixpacks' BuildKit cache mount collides with it: `mounting ... /app/tsconfig.tsbuildinfo: not a directory` → build fails. Add `*.tsbuildinfo` to `.gitignore`.
- **Commit `package-lock.json` and keep it in sync** — Railway builds run `npm ci` (strict). `railway up` uploads local files (respects `.railwayignore`); GitHub-source builds use the committed tree, so an out-of-sync lockfile passes locally but fails in CI/Railway.
- Add a **`.railwayignore`** mirroring `.gitignore` plus secrets, so `railway up` never uploads `.env` or key files.

## Calibration (extend as you learn)
- This stack has carried a dozen small production apps (booking tools, internal ops apps, galleries, AI assistants). The gotchas above each cost at least one failed deploy. Add new ones here with the symptom first, so the next reader can match it.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
