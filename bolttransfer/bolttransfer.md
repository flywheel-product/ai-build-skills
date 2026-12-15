# bolttransfer — get a Bolt.new app off Bolt onto hosting you own

Platform overlay for cutting a **Bolt.new** app off Bolt onto hosting you own. The pattern was hardened on a real production transfer (a Vite + React + Supabase booking app) and several smaller gallery sites since.

> **Read the shared base first, then this.** The full step-by-step lives in `vibecodetransfer/vibecodetransfer.md` (the sibling skill folder next to this one) (Railway + Docker + Caddy/Node, PostHog, DNS, Supabase, security, definition of done). This overlay supplies only the **Bolt-specific** pieces at the points the base marks **→ overlay**. Re-read both each time; don't rely on memory.

## Bolt at a glance

- **Serving shape: static SPA → base §2 Shape A (Caddy serves `dist/`).** The default Bolt app is **Vite + React + TypeScript + Supabase**, built with `vite build` to `dist/`. Keep it exactly that — this is a lift-and-shift, not a rewrite. (A Next.js/Prisma rebuild is the separate `/architecture` effort, explicitly deferred.)
- **Package manager:** npm.
- **Build-time vars:** `VITE_*` (typically `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`). All baked in at build → every one needs an `ARG`+`ENV` in the Dockerfile.

## Bolt lock-in to strip (base §4)

- **Delete `.bolt/`** (`config.json`, `mcp.json`, `prompt`) — Bolt's template/MCP config.
- **`index.html`:** Bolt injects `<meta property="og:image" content="https://bolt.new/static/og_default.png">` and the matching `twitter:image`. Replace both with the app's own OG image (use an existing asset in `public/`) or remove them. Confirm `<title>`/description are the app's, not Bolt's.
- **`README.md`:** Bolt leaves an `[![Open in Bolt](...)](https://bolt.new/~/sb1-...)` badge. Replace the README with a real one (name, stack, local dev, deploy target, env vars).
- **`package.json`:** rename from `vite-react-typescript-starter` to the real app name; set a real `version` (start `0.1.0`).
- **Proprietary services:** the default Bolt app has none of the deep functional lock-in newer platforms ship (no auth broker, no AI gateway baked in) — its lock-in is artifacts + the Supabase-org ownership below. If a given Bolt app *did* wire a hosted service, repoint it per base §4.
- **Grep sweep:** `grep -rin "bolt\|stackblitz" .` (excluding `node_modules`) to catch any stragglers.

Keep Bolt's `.gitignore`, `eslint.config.js`, `tsconfig*.json`, `tailwind.config.js`, `postcss.config.js`, `vite.config.ts` — standard Vite, not Bolt lock-in.

## Database ownership — claim it (base §1 & §8)

**This is the real Bolt lock-in.** Bolt can *provision* the Supabase DB in a **Bolt-owned org**, so it won't appear in the user's own Supabase account (`supabase.com`) at all. Moving hosting to Railway does nothing about this — data, storage, and auth users stay hostage to Bolt.

The fix is built into Bolt: **Bolt → Database → Advanced → "Claim"** transfers the *existing* project into the user's own Supabase account. Because it transfers (not copies), it preserves schema + data + storage + auth users **and keeps the same project URL + anon key** — so the Railway app needs zero changes and stays live. Always confirm ownership; if the project isn't in the user's account, claiming it is part of the cutover, not optional. (If "Claim" isn't available — a non-Bolt-provisioned project the user genuinely can't access — fall back to dump+restore into a new project they own, rebuilding schema from `supabase/migrations/`.)

Then sever Bolt's access and rotate the DB password + service-role key (not the anon key) per base §8.

## DNS fingerprint (base §7)

A Bolt app's live custom domain is typically **Netlify**:
- apex `A` → `75.2.60.5` (Netlify's anycast IP)
- `www` `CNAME` → `site-dns.bolt.host`

Record these before changing anything — they're your **rollback** target. Netlify apex TTL is often ~60s already (check before lowering).

## Bolt-specific failure modes (extend as you learn)

- **Skipping the Claim** → you move hosting but the database stays in Bolt's org; the owner still depends on Bolt. Ownership is part of done, not optional.
- **Claim not possible / not done, but you need the data** (e.g. moving straight to `/supabase-exit`): a Bolt-owned project is invisible to the owner's Supabase Management API token (403). The default Bolt gallery template gives `anon` public SELECT on its tables, so the rows can be read through PostgREST with the anon key from the live bundle — that is enough to export, fingerprint and migrate without ever claiming. Seen on a prototype-gallery app, 2026-10-06. Writes still need the Claim (or the app's own admin login).
- **The combined move (`/bolttransfer` + `/supabase-exit` together)**: skip the Caddy/Dockerfile stage entirely — strip the Bolt artifacts (above), then follow `supabase-exit`'s Next.js rebuild; the DNS fingerprint and rollback are the same. Done end to end on a small prototype-gallery app in about 90 minutes.
- *(All the generic failure modes — missing `ARG`s, vars set after first build, leaving `base`/`basename`, trusting the bundle hash — are in the base's list.)*

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
