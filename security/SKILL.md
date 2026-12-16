---
name: security
description: Audit a vibe-coded web app's security against a practical checklist — RLS/auth, exposed secrets, signups, storage, IDOR, webhooks, headers, XSS. Tuned for React/Vite + Supabase on Netlify/Vercel/Cloudflare, with adaptations for Firebase and custom Node/Next APIs. Use whenever asked to do a security review/audit, check for vulnerabilities, find exposed secrets/keys, verify RLS or auth, harden an app before launch, or when the user types /security. Supports `/security --fix` (apply safe fixes, test on localhost, ship with builder's "ship it") and `/security --grep` (offline CI-friendly scan only).
---

The full instructions for this skill are in `security.md`, in this same folder. Read it in full and follow it — re-read it each time; do not rely on memory.

(This file is just the Claude adapter so the skill auto-triggers. The portable guide is `security.md` and works with any AI. Licensed CC BY 4.0.)
