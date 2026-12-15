---
name: bolttransfer
description: Cut a Bolt.new app off Bolt onto hosting you own — Railway via Dockerfile + Caddy, with PostHog analytics — and remove all Bolt lock-in so the repo builds and deploys without ever opening Bolt again. The proven lift-and-shift pattern (keep the Vite/React/Supabase SPA intact; move only hosting + analytics + ownership), NOT a Next.js/Prisma rewrite. Use whenever asked to transfer/migrate/cut over a Bolt project off Bolt, get an app off bolt.new onto Railway, "get my Bolt site onto my own domain", or when the user types /bolttransfer. For Lovable apps use /lovabletransfer; for a full Next.js/Prisma rebuild use /architecture; for the deploy/build discipline use /builder; before sharing the live link use /security.
---

This is a **platform overlay** over the shared vibe-code transfer base. Read BOTH, in order, and follow them — re-read each time; do not rely on memory:

1. **The shared base** — `vibecodetransfer/vibecodetransfer.md` (the sibling skill folder next to this one) — the full step-by-step (Railway + Docker + Caddy, PostHog, DNS, Supabase, security, definition of done).
2. **The Bolt overlay** — `bolttransfer.md`, in this same folder — the Bolt-specific pieces (serving shape, `.bolt/` + OG + README + package-name strip, the Supabase "Claim", the Netlify DNS fingerprint) that slot into the base at the points marked **→ overlay**.

(This file is just the Claude adapter so the skill auto-triggers. The portable guides are `vibecodetransfer.md` (base) and `bolttransfer.md` (overlay) and work with any AI. Licensed CC BY 4.0. Companion to /vibecodetransfer, /lovabletransfer, /architecture, /builder, /security.)
