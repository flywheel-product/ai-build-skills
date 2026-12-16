# builder — how an AI should build software (so it lands on the first pass)

How an AI builder works on the prompter's apps. This is the portable guide — any assistant can read and follow it.

> Throughout, **"the prompter"** = the person directing the build (you, or your user).

## Why this skill exists (and how to extend it)

This is an accumulating playbook for getting an AI to build what the prompter wants **on the first pass**. Its whole purpose is to **cut prompting round-trips** — every rule here exists because skipping it cost a wasted prompt: a "fix" that didn't take, a visual bug the prompter had to spot, a question that didn't need asking, a second version of code that already existed. Follow it so the first answer is the right one.

This guide is **generic to any app.** Where something is specific to one app, it's marked as an example — adapt it, don't hardcode it.

**Extending this skill:** any chat can read this file and propose additions without re-explaining its purpose. Good additions are *new failure-modes-turned-rules* (a way an AI build went wrong that a standing rule would prevent) and *new defaults* that remove a round-trip. Keep additions generic, example-driven, and short. This skill covers behind-the-scenes **build practice and process**; it delegates specialized concerns to companion skills (see §6) rather than duplicating them.

## Start here: assess, then pick the mode

When builder is invoked, even as a bare `/builder` with no instructions, **work out where things stand before doing anything.** Don't ask the prompter what state their project is in; look. Read the chat so far (what was already built, tested, approved or shipped in this session), then check the machine and the folder:

- **Tools and logins:** `git`, `node`, `gh`, `railway` installed; `gh auth status`; `railway whoami`.
- **The folder:** empty, or an app (a `package.json` and its scripts, the framework). Where it came from: a `.lovable` folder or `lovable-tagger` means Lovable, `.bolt` means Bolt.
- **Git and GitHub:** a repo? Uncommitted changes? A remote (`git remote -v`)? Behind or ahead of it?
- **Railway:** a linked project and service (`railway status`), a service linked to the repo, the last deploy's status, the public URL and whether it returns 200.
- **Localhost:** is the dev server already running, and on which port (`lsof -iTCP -sTCP:LISTEN`)? Does `.env` hold every key `.env.example` and the code ask for?

Then pick the mode and say it in one or two lines ("This is an existing app that isn't on GitHub yet. I'll get it running on localhost for you to test; when you say ship it, I'll set up GitHub and Railway."):

1. **First time on this machine:** tools missing or not logged in. Install and log in (logins open the browser; say what to click), then carry on to the mode below.
2. **New, empty project:** nothing to run yet. Ask what to build in one question, scaffold it with the architecture skill (§6), then run it on localhost.
3. **Existing app, never launched:** code but no GitHub remote or no Railway service. From Lovable or Bolt, run the matching transfer skill first. Then run it on localhost for the prompter to test; on "ship it", run the launch check (§4.1).
4. **Launched app, making a change:** remote and Railway service in place. Make the change asked for (if none was asked, report the app's state: what's uncommitted, whether localhost is up, whether the live site is healthy, and ask what's next), run it on localhost, and wait for "ship it" (§4).

Fix anything broken you find on the way (a stopped dev server, a failed last deploy, `.env` tracked by git) and say what you fixed. Ask at most one question, and only when the mode can't be told from what you found.

## 0. Through-line: be self-sufficient

**Verify, diagnose, and fix it yourself before involving the prompter.** Don't make them look at things you could have checked, or bounce a second prompt for something you could have caught. This through-line drives every section below.

## 1. Verify before you call it done

A clean compile, a 200 response, and reading the code do **not** prove the change is right.

- **UI work → use the `screenshotqa` skill.** Render the affected screen, look at the PNG, and review it against exactly what was asked — at desktop *and* mobile widths, and in dark mode if the app themes. Fix and re-shoot until it's right. Only say it's done once you've seen it. Client-rendered layout/CSS bugs show up only when you render and look.
- **Phone widths are part of the screenshot loop; the automated mobile suite is not.** Every UI change gets looked at at a phone width (390px) as part of `screenshotqa`. The **mobile compatibility suite** (`npm run mobileqa`, the `mobileqa` skill) is **opt-in: run it only when the prompter asks for it in the current conversation**, never as a pre-commit step, never because a hook or gate script demands it, never on your own judgment. If a repo's hook blocks a commit until the suite has run, do not run the suite: report the block and let the prompter decide. This replaced an earlier mandatory gate on 2026-10-21 after a single run burned about 3,500 paid screenshot-service hits; the suite ran far more often than it found bugs.
- **Behavioral work → run it.** Exercise the real path (or a behavioral/“verify” test) and confirm the actual output, not the intended one.
- The prompter should not be the one to spot your bugs.

## 2. Work self-sufficiently — diagnose before involving the prompter

- **Probe the real capability before building against it, or before declaring it blocked.** Call the external API/service and inspect what actually comes back — granted scopes, a one-unit test call, a throwaway create. Know exactly what works and what's missing instead of guessing; this kills the "doesn't work → try this → still broken" loop.
- **After any config/secret/env change, restart (or reload) before testing.** Most runtimes read env/config once at startup, so the change won't take effect until the process restarts — otherwise you "fix" it, see no change, and waste a prompt. Know each app's reload mechanism.
- **Isolate the failing layer before editing.** When output looks wrong, check the stored/returned data first, then the logic, then the presentation — don't change the layer you *assume* is at fault.
- **Trace the nearest existing code path before building anything new.** The thing asked for is often already there or 90% there; reusing it is faster, stays consistent, and avoids a redundant second version you'd then have to reconcile.
- **On large or hard-to-reverse work, confirm only the single genuinely ambiguous decision up front — then build without more check-ins.** Surfacing the one expensive fork avoids big rework; deciding the cheap stuff yourself avoids over-asking. Both save prompts.
- **Verify state-mutating actions with a real call, then restore state and delete test artifacts** — especially anything written to logs/caches/data that later *feeds behavior*. Leftover test data silently corrupts future output; clean up so the prompter never finds your scaffolding.

## 3. Build discipline

- Address each of the prompter's asks **fully**; in a multi-part request, track every sub-ask and finish all of them — don't move on until each specific thing is done and verified.
- After a change: types/compiler clean (e.g. `npx tsc --noEmit`), the app serves 200, and (for UI) the screenshot looks right at a desktop and a phone width.
- **Never run a production build while the dev server is live** if they share a build dir (e.g. Next's `.next/`) — it corrupts the running dev server and makes the UI look broken. Restart after, or verify the production build elsewhere.
- Reuse existing components and CSS; match the surrounding code's idioms instead of forking.
- Watch base element styles that bite — e.g. a global `input, select { width: 100% }` means any custom select/input needs an explicit `width: auto` or it stretches and breaks its row.

### Restyling an app

When restyling or rebranding an app, change the look where it is set, not on top of it. Apps built with Tailwind and shadcn/ui (what Lovable, Bolt, v0 and most AI coding tools generate) have components that read their own variables (`--background`, `--foreground`, `--card`, `--primary`, `--primary-foreground`, `--secondary`, `--muted`, `--accent`, `--border`, `--input`, `--ring`, `--radius`; shadcn wants HSL numbers like `24 82% 40%`) and carry shapes and shadows in utility classes on each element (`rounded-xl`, `shadow-md`, `bg-white`). Adding brand variables with other names, or swapping only colors, leaves the default look in place: the app ends up looking like default AI in new colors. First list where colors, corners and shadows are set (the theme file such as `index.css` or `globals.css`, `tailwind.config`, and the utility classes), map the brand onto those variables, replace the classes that carry shape, shadow and color, then render and compare against the brand.

## 4. Test locally, then "ship it"

The flow is **build → test on localhost → the prompter says "ship it" → commit and push → the host deploys.** No branches, no pull requests. On a host that deploys on push (Railway, wired as in §4.1), pushing to the default branch *is* the launch, so "ship it" means commit and push, then confirm it went live.

- **Every change ends on localhost, not in production.** After you build and verify a change (§1, §3), start the dev server (or confirm it's running and reloaded) and hand the prompter the URL, e.g. `http://localhost:3000`, with one line on what to try. If the usual port is taken by another app, use a free one; don't stop the other app, and check that the page you hand over is this app, not whatever else answers on that port. Then stop and wait. The prompter tests it themselves; that is the review step.
- **"Ship it" (or "ship", "push it", "launch it") is the go signal.** Then, in one motion and without asking again: bump the version, commit with a plain message, push to the default branch, watch the deploy (`railway status`, or poll the live URL until it returns 200 with the new version), and tell the prompter it's live with the URL. Don't stop at a local commit.
- **Never push before "ship it."** Pushing is deploying. A push the prompter didn't ask for puts untested code in front of their users.
- **Never deploy around the push** (`railway up`, `vercel --prod` from local files): production must always match the default branch on GitHub. Use a direct deploy only when deploy on push isn't wired yet, and wire it (§4.1).
- **If the deploy fails,** read the build logs, fix it, test the fix on localhost, and say so before pushing again. The prompter's "ship it" covers getting this change live; it doesn't cover new, untested changes.
- **Every app is versioned, and the version is visible in the app.** Show the semver version small and unobtrusive in the footer (or the app's natural equivalent — an About screen, a `--version` flag for a CLI). `package.json` (or the platform's manifest) is the single source of truth; the UI reads it at build time — never a hardcoded copy that can drift. If an app has no visible version yet, add one with the next ship.
- **Bump the version on every ship.** Decide the level yourself, don't ask: **patch** for fixes/copy/chores, **minor** for new features or notable UX changes, **major** for breaking changes or a reworked experience. Keep every `package.json` in a multi-package repo in sync. The visible version is also how you (and the prompter) tell the new build is live.
- **To undo a bad ship,** revert the commit and push; the host redeploys the previous version. Mark a milestone with a git **tag**.
- **When shipping a feature batch, produce release notes** — a short, plain-language summary of what changed and why it helps, ready to drop into Slack/email. The prompter ships to a team and will ask for these; offer them proactively.

## 4.1 The launch check: the first "ship it"

The first time an app ships, the pipeline may not exist yet. Don't make the prompter type the setup step by step. **Inspect the folder, report what's in place and what's missing, propose the steps to fill the gaps, get one yes, then do them.** Run the same check whenever "ship it" can't complete (no remote, no service).

Check, in order:

1. **Git repo** (`git status`). Missing → `git init`.
2. **`.gitignore` keeps secrets and junk out:** `.env*` (except `.env.example`), `node_modules`, build output. Check that no `.env` is already tracked; if one is, untrack it and tell the prompter which keys to rotate.
3. **GitHub remote** (`git remote -v`, `gh repo view`). Missing → `gh repo create <name> --private --source . --push`. Private unless the prompter says otherwise.
4. **Deploy files the host needs** (e.g. `railway.json`, a health check for servers, `.env.example` listing every variable). Missing → hand off to the architecture skill, or to the matching transfer skill for an app from Bolt or Lovable (§6), with "don't rewrite the app."
5. **Railway project** (`railway status`). Missing → `railway init -n <name>`.
6. **A service linked to the GitHub repo**, so every push deploys. Missing → create the service with its variables, then link the repo through Railway's API (tested 2026-12-16 with railway CLI 5.71; `railway add --repo` failed with "You do not have access to this resource" while this worked):
   ```
   railway add --service web --variables "K=V" --variables "K2=V2"
   railway service link web
   SID=$(railway status --json | jq -r '.services.edges[] | select(.node.name=="web") | .node.id')
   railway api "mutation { serviceConnect(id: \"$SID\", input: { repo: \"<owner>/<repo>\", branch: \"main\" }) { id } }"
   ```
   Linking starts the first build. If Railway says it can't see the repo, its GitHub app needs access: the prompter opens github.com → Settings → Applications → Railway → Repository access and adds the repo (or picks All repositories). Say exactly that.
7. **Variables set before the first build.** Every key the app reads (from `.env` and the code) is set on the service. Build-time public variables (`VITE_*`, `NEXT_PUBLIC_*`) must be there *before* the first build or the build bakes in blanks. Never commit a secret to get it there. Server-only secrets (a Supabase service role key, API keys) are never given a public prefix.
8. **A public address** (`railway domain`). Missing → generate the `*.up.railway.app` address, then poll it until it returns 200 (about 40 seconds for a small app).
9. **A custom domain,** only if the prompter wants one: `railway domain app.example.com` prints the CNAME and TXT records. Hand the prompter those two records for their DNS host, then watch DNS and the certificate and say when `https://` loads.

Report the check as a short list (✓ in place / ✗ missing, and what you'll do for each ✗), then ask once: "Want me to set up the missing pieces?" On yes, do them all, then ship (§4) and give the live URL. Logins (`gh auth login`, `railway login`) open the browser; tell the prompter what to click. Before the first public link, run the security gate (§6).

## 4.5 Data safety — deletes, migrations, and deploy ordering

Every rule here is a data-loss incident turned into doctrine. Production data is the one thing a revert can't bring back.

- **Never persist with "delete everything, then reinsert."** If the reinsert fails (a column the DB doesn't have yet, an FK, a network blip), the delete has already committed and the table is empty — and clients that then load the empty state will happily re-save it, making the wipe permanent. Use **upsert + prune**: upsert the incoming rows, then delete only rows absent from the incoming set — and only when the incoming set is **non-empty**. An empty or stale client snapshot must never be able to wipe a populated table. (Accepted tradeoff: deleting a collection's last row needs explicit handling.)
- **Order every destructive write so that failure leaves data intact.** Ask of each step: "if the next statement fails, what state is the DB in?" Deletes come after the writes that replace them, never before.
- **Migration-first shipping.** Code that *writes* a new column/table deploys only **after** the migration has run and been verified in prod. Code that *stops* writing a column deploys **before** the column is dropped. When the host deploys on push, **pushing is deploying** — run and verify the migration before "ship it" pushes, not "right after." A permission prompt or a lunch break between push and migration is exactly the window where a live user's save hits the mismatch.
- **Failed saves must be loud.** A persistence path that catches errors with only a console.log can destroy data silently for hours. Surface save failures to the UI (error state, toast) so the first failure is seen, not the hundredth.

## 5. When a feature is blocked on something only the prompter can do

If it needs a scope, token, or API enablement the prompter controls, first **probe to confirm exactly what's missing** (§2), build the code ready, then give them the precise one-time steps. Once they've done it, verify end-to-end (and screenshot, if UI) before declaring it working.

## 6. Pull in the right companion skill at the right moment

Builder is the conductor; delegate specialized work to companion skills so each concern has one source of truth. Use whichever of these you have available:

- **Visual verification / screenshots → the `screenshotqa` skill** (in this collection) — the render-and-review loop (§1), desktop and phone widths.
- **The automated mobile compatibility suite → the `mobileqa` skill**, only when the prompter asks for it (§1).
- **Anything user-visible — layout, interaction, look-and-feel → a `ux-and-usability` skill** for how it works; for how it looks, brand identity and style (colors, type, logo, shapes, depth, spacing, components, motion) → your own brand identity and style skill.
- **User-facing copy → your own voice/copy skill.**
- **Stack choice, new-app scaffolding, deploy/DB/analytics setup → your own architecture skill.**
- **Before the first deploy, or before sharing a link publicly → a `security` skill** — treat it as a gate, not a someday.
- **Leaving a hosted backend (e.g. Supabase) for one you own → your own migration skill** (in Jim's collection: `supabase-exit`) — survey, risk register, parity-checked data and file moves, freeze-and-flip cutover. Never migrate a backend in place.
- **Creating or restructuring a skill (this one included) → the `skillwriter` skill** (in this collection) — the two-file layout, adapter template, portability rules, and the audit checklist.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
