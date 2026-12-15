---
name: lovabletransfer
description: Cut a Lovable app off Lovable onto hosting you own — Railway via Docker (Caddy for the classic Vite SPA shape, a Node runtime for the newer Lovable Cloud + TanStack Start SSR shape), with PostHog analytics — and remove all Lovable lock-in so the repo builds and deploys without ever opening Lovable again. A lift-and-shift that keeps the React/Supabase app intact and repoints Lovable's proprietary services (Lovable Cloud auth, AI gateway, build config) to ones you own, NOT a Next.js/Prisma rewrite. Use whenever asked to transfer/migrate/cut over a Lovable project off Lovable, get an app off lovable.dev/lovable.app onto Railway, or when the user types /lovabletransfer. For Bolt apps use /bolttransfer; for a full Next.js/Prisma rebuild use /architecture; for the deploy/build discipline use /builder; before sharing the live link use /security.
---

This is a **platform overlay** over the shared vibe-code transfer base. Read BOTH, in order, and follow them — re-read each time; do not rely on memory:

1. **The shared base** — `vibecodetransfer/vibecodetransfer.md` (the sibling skill folder next to this one) — the full step-by-step (Railway + Docker + Caddy/Node, PostHog, DNS, Supabase, security, definition of done).
2. **The Lovable overlay** — `lovabletransfer.md`, in this same folder — the Lovable-specific pieces (which of the two Lovable shapes you have, the proprietary `@lovable.dev/*` services to repoint, the artifacts to strip, the Supabase-ownership handoff, the DNS fingerprint) that slot into the base at the points marked **→ overlay**.

Lovable ships two very different templates — a classic Vite+React SPA and a newer Lovable Cloud + TanStack Start SSR app. The overlay's first job is to classify which; that choice drives the serving shape and most of the work.

(This file is just the Claude adapter so the skill auto-triggers. The portable guides are `vibecodetransfer.md` (base) and `lovabletransfer.md` (overlay) and work with any AI. Licensed CC BY 4.0. Companion to /vibecodetransfer, /bolttransfer, /architecture, /builder, /security.)
