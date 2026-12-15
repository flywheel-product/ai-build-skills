---
name: vibecodetransfer
description: Shared base playbook for cutting a vibe-coded app (Bolt.new, Lovable, etc.) off its origin platform onto hosting you own — Railway via Docker (Caddy for static SPAs, a Node runtime for SSR/server apps), PostHog analytics, Supabase kept intact, and all platform lock-in stripped. This is the platform-agnostic core; normally reached through a platform overlay — /bolttransfer or /lovabletransfer — which adds the platform-specific artifacts, proprietary deps, database-ownership claim, and DNS fingerprints. Use directly when adding support for a NEW origin platform, or when the user types /vibecodetransfer. For a full Next.js/Prisma rebuild use /architecture; for build/ship discipline use /builder; before sharing the live link use /security.
---

The full instructions for this skill are in `vibecodetransfer.md`, in this same folder. Read it in full and follow it — re-read it each time; do not rely on memory.

This is the **shared base** for the vibe-code transfer skills. Normally you arrive here from a platform overlay (`/bolttransfer`, `/lovabletransfer`) that has you read this base and then apply its platform-specific sections at the points marked **→ overlay**. If invoked directly for a known platform, load that overlay too.

(This file is just the Claude adapter so the skill auto-triggers. The portable guide is `vibecodetransfer.md` and works with any AI. Licensed CC BY 4.0. Companion to /architecture, /builder, /security.)
