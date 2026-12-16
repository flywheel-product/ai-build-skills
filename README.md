# AI Build Skills

Portable, tool-agnostic **playbooks for today's AI builders.** Each skill is a plain-markdown guide that encodes a hard-won practice — verify your own work, ship cleanly, catch the bugs a human shouldn't have to, red-team the deliverable before the room does. They're written to be read by any AI (or any human), and they trigger natively in Claude Code / Claude.ai via a thin adapter.

These are deliberately **generic** — no company's brand, voice, or stack baked in. Use them, fork them, adapt them.

## What a skill looks like

Each skill is a folder:

```
screenshotqa/
├── screenshotqa.md   ← the guide (the real content — readable by any AI or human)
├── SKILL.md          ← thin Claude adapter so the skill auto-triggers (points to the .md)
├── shot.mjs          ← any scripts the skill uses, right in the folder …
└── …                 ← … however many it takes (mobileqa ships six files)
```

The guide keeps its own name (`screenshotqa.md`), so it's the canonical artifact. `SKILL.md` is just a ~3-line shim for Claude — strip it away and the skill still works anywhere. The full authoring convention — adapter template, footers, sibling references instead of absolute paths, where a skill lives, an audit checklist — is itself a skill: [skillwriter](skillwriter/skillwriter.md).

## How to use these

- **Claude Code / Claude.ai** — copy (or symlink) a skill folder into `~/.claude/skills/`. The `SKILL.md` adapter makes Claude auto-trigger it and read the guide.
- **Any other AI / agent (Cursor, etc.)** — point it at the skill's `.md` file, or add it as a project rule / context. It's self-contained markdown.
- **A human** — just read it.

> Throughout the guides, **"the prompter"** means the person directing the build (you, or your user).

## Skills

| Skill | What it does |
|---|---|
| [builder](builder/builder.md) | The build-practice playbook: be self-sufficient (verify/diagnose/fix before asking), build & ship discipline (compile clean, don't build over a live dev server, test on localhost, "ship it" commits and pushes, a launch check that sets up GitHub and Railway when they are missing, version + release notes), and which companion skills to pull in when. |
| [screenshotqa](screenshotqa/screenshotqa.md) | Render a UI and actually look at it — the screenshot-and-review loop, with a portable headless-Chrome helper, data-seeding, responsive + dark-mode checks, and a visual-QA checklist. |
| [mobileqa](mobileqa/mobileqa.md) | The automated mobile compatibility suite — real phone emulation, every route and overlay, checks for modals taller than the screen, unreachable controls, iOS input zoom, tap targets, safe areas. Opt-in: runs only when the prompter asks. |
| [ux-and-usability](ux-and-usability/ux-and-usability.md) | Universal UX and usability standards so a UI works well — interaction patterns, forms/tables, navigation, feedback states, accessibility, light/dark mechanics, responsiveness. Brand-agnostic and look-agnostic: how things look comes from your brand identity and style guide. |
| [security](security/security.md) | Audit a web app against a practical security checklist — auth/RLS, exposed secrets, signups, storage, IDOR, webhooks, headers, XSS — with live-verification steps and a triage table. |
| [ready-made-themes](ready-made-themes/ready-made-themes.md) | Pick and fully commit to ONE distinct visual aesthetic from a curated library (Glassmorphism, Swiss, Neobrutalism, Cyberpunk, … plus brand-derived looks). For a deliberate, distinctive vibe when a UI isn't bound to a specific brand. |
| [red-team-your-deliverable](red-team-your-deliverable/red-team-your-deliverable.md) | Red-team an executive deliverable (readout, board deck, proposal) with a fixed 8-persona crew — four hostile executive chairs, a synthesizer, an evidence auditor that traces claims to source transcripts, a narrative/altitude strategist, and a completeness cop. Visible debate → prioritized fix list. |
| [skillwriter](skillwriter/skillwriter.md) | How to write a skill to disk: the two-file convention (thin `SKILL.md` adapter + named guide), adapter template and footers, trigger-rich descriptions, sibling references, base+overlay and family patterns, versioning + README + symlink, and an audit checklist. |

### Launching AI-built apps

| Skill | What it does |
|---|---|
| [architecture](architecture/architecture.md) | A recommended web-app stack and deploy setup (Next.js + Railway + Postgres + PostHog) with conventions for AI calls, volume persistence, analytics, and email. For scaffolding a new app or choosing a stack. |
| [vibecodetransfer](vibecodetransfer/vibecodetransfer.md) | The platform-agnostic base for moving an app off a vibe-coding platform onto hosting you own: inventory the lock-in, lift-and-shift the build, repoint analytics, cut over, and verify. |
| [bolttransfer](bolttransfer/bolttransfer.md) | Overlay for Bolt.new apps: keep the Vite/React/Supabase SPA, move it to Railway via Dockerfile + Caddy, add PostHog, and remove every Bolt dependency. |
| [lovabletransfer](lovabletransfer/lovabletransfer.md) | Overlay for Lovable apps: both the classic Vite SPA and the newer Lovable Cloud + TanStack Start SSR shapes, with Lovable's auth, AI gateway, and build config repointed to services you own. |
| [supabase-exit](supabase-exit/supabase-exit.md) | Move an app off Supabase (Postgres, Auth, Storage, RLS, RPC) onto Railway Postgres + Prisma, with a survey script, risk register, data and storage migration with parity checks, a cutover runbook, and rollback. |

### Product specs

| Skill | What it does |
|---|---|
| [vertical-slicer](vertical-slicer/vertical-slicer.md) | Turn a rough "dream product" into four Vertical Slice options, then write a mock-data-first MVP spec for the one you pick: prototyper instructions, ICP, 0-to-1 goal and key results, the flow to test, the 11-star framework, business model, and risks. |
| [spec-maker](spec-maker/spec-maker.md) | Turn an app idea into a full 13-section product spec: goals, features, UX flows (Aha moment, FTUE), backend and data flows, data collection, business model, KPIs, risks, and a technical section. |

### Content and writing

| Skill | What it does |
|---|---|
| [content-builder](content-builder/content-builder.md) | Build teaching and workshop content in Google Slides, Google Docs, Miro, and Lucidspark — exercise slides, printable worksheets, answer keys, 2x2 maps, handouts, and matching whiteboard frames — rendered and checked after every change. |
| [editors](editors/editors.md) | Run an editorial board on a draft: a fixed panel of editor personas (targeting, logic, so-what, differentiation, structure, evidence, voice, packaging) reviewing in stages, with a managing editor who turns it into a prioritized fix list. |

### Making AI output your own

Each of these is also a plain prompt: give the guide file to Claude, ChatGPT or Gemini (upload it or paste it into a new chat) and it interviews you.

| Skill | What it does |
|---|---|
| [create-voice](create-voice/create-voice.md) | Build your own `voice.md` from 5 to 10 of your writing samples and an interview, so any AI writes like you: verbatim samples, rules backed by quotes and frequencies, an AI-tells ban list, and a blind test against your own dictated version. |
| [create-brand-and-style](create-brand-and-style/create-brand-and-style.md) | Build your own `brand.md`, both halves of a brand: identity (colors, Google Fonts) and style (corners, borders, depth, spacing, type, components, layout, motion), from your style references (screenshots, Dribbble, Pinterest, links). Includes a grey test, Google Slides setup, CSS and Tailwind/shadcn blocks, and a restyle test on a prototype, so your work stops looking like default AI. |

### Opportunity Assessment coaching

The Opportunity Assessment (OA) framework is by Jim Morris. Every checker reads [oa-rubric](oa-rubric/oa-rubric.md) first.

| Skill | What it does |
|---|---|
| [oa-rubric](oa-rubric/oa-rubric.md) | The shared definitions behind the framework: the five-sticky board (Business Objective, Target Customer, KPI, Key Result, Customer Problem), what each sticky must contain, the coherence rules between them, and the 1–4 scoring scale. |
| [oa-board-reader](oa-board-reader/oa-board-reader.md) | Transcribe a screenshot of an OA board into labeled, structured sticky text, flagging anything missing, extra, or illegible, before any checker runs. |
| [oa-problem-check](oa-problem-check/oa-problem-check.md) | Grade the Customer Problem: first-person voice, specific real pain, not a solution in disguise (the "three different solutions" test), Goldilocks scope, and the "so what" ladder. |
| [oa-customer-check](oa-customer-check/oa-customer-check.md) | Grade the Target Customer: one specific role who has the problem, the user rather than the buyer, narrow enough to count, recruitable as written. |
| [oa-objective-check](oa-objective-check/oa-objective-check.md) | Grade the Business Objective: answers "so what" for the key result, words only, seven words or fewer, sized for one team in one quarter, free of solutions. |
| [oa-kpi-check](oa-kpi-check/oa-kpi-check.md) | Grade the KPI: a countable fact with no trend or target, an outcome not an output, the other side of the problem's coin, no vanity or process numbers. |
| [oa-key-result-check](oa-key-result-check/oa-key-result-check.md) | Grade the Key Result: trend + KPI + from X to Y + time frame, real numbers, deliverables are not key results, plausible ambition and baseline. |
| [oa-kpi-key-result-check](oa-kpi-key-result-check/oa-kpi-key-result-check.md) | Grade the KPI and Key Result together as one pair, with each finding assigned to the sticky that owns it and matching rewrites. |
| [oa-coherence-check](oa-coherence-check/oa-coherence-check.md) | Grade the links between stickies: does the problem belong to the customer, does the metric measure the problem, does the objective answer "so what", is a solution hiding anywhere. |
| [oa-advice](oa-advice/oa-advice.md) | Turn the checker results into one short coaching note a team can act on: headline verdict, what's working, the top fixes in order, and the single next step. |

## License

[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE) — free to use, adapt, and redistribute (including commercially) with attribution. © 2026 Jim Morris / Flywheel Product Group.
