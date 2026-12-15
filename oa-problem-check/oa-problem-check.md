# oa-problem-check: the Customer Problem sticky

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> Read `oa-rubric/oa-rubric.md` first. This guide goes deeper on the Customer Problem sticky (red or pink) only.

## Purpose

This check grades one sticky: the Customer Problem. It gets the sticky's text as transcribed from the board, the full board transcript for context (who the Target Customer is, what the metric counts), and any board-reader notes about legibility or missing stickies. It decides whether the sticky is a real problem in the customer's own voice, or one of the usual impostors: a solution in disguise, the company's wish, or an area with years of work in it. It never grades the other four stickies (it reads them only to confirm whose problem this is) and never invents facts about the student's product or interviews. Blank or illegible scores 1.

## What good looks like

- **I am waiting too long for the passenger.** (Uber, from the deck.) Driver's voice, "too", nine solutions fit.
- **It's too difficult to write a review on my mobile device.** (From the deck.) A moment, a device, a friction.
- **I can't find the product I bought last month.** A contractor buying supplies online. Began as "add category filters."
- **I'm going in and out of the fridge all shift to do cycle counts.** A hospital pharmacy tech. You feel it.
- **It takes too long to estimate the quantity for each item on my list.** A homeowner. Small and evergreen.
- **I'm losing money sitting here by myself.** The same driver, consequence built in.

## Checks

1. **Not a solution in disguise** (support: strong)
   Passes: you can name three genuinely different solutions, one of them non-software. Fails: it names a feature or artifact ("I need a push notification", "there is no API").
   The mistake: someone handed over a solution and the team wrote it down with "I can't" in front of it. If the solution and the problem are the same thing, you haven't written the problem yet.
   The coach asks: "Why did someone come over and tell you this? What's the problem in their brain? What's a third solution?"

2. **Customer's voice, not the company's** (support: strong)
   Passes: first person, from the target customer, embodying the pain ("I", "too long", "too hard"). Fails: the company's want dressed as "I" ("I want to get the driver moving again"), a "how might we", or a user story.
   The mistake: writing from 30,000 feet. It loses the intensity of the problem in the field, and it isn't a problem anyone in the system is having.
   The coach asks: "Whose perspective is this? Can you write it as an I statement?"

3. **Specific, not an area** (support: strong)
   Passes: a slice solvable in about a quarter, with a named friction, moment, or trigger. Fails: a category ("discrepancies", "visibility"), a business symptom ("growth is flat"), or an initiative with years of work in it.
   The mistake: executives hand down areas. Diversion is a category; "people are stealing opioids during chain of custody" is a problem. Skew to the detailed side.
   The coach asks: "What's the granularity of that? Where is the burning fire?"

4. **Real pain, survives "so what"** (support: moderate)
   Passes: painful enough to change behavior; ask "so what?" and the answer is in the sticky or one step away. Fails: a want or curiosity ("I want to know when my driver arrives") or "better than the old thing." Not enough tension there to build software for.
   The coach asks: "So what? Why is that a problem?"

5. **Short** (support: moderate)
   Passes: about ten words, fifteen at the outside. Fails: a paragraph, or context that belongs on another sticky. Being concise is a thinking process.
   The coach asks: "Give me the seven-word version."

6. **One problem, not a bundle** (support: moderate)
   Passes: one pain that one metric could measure. Fails: two problems joined by "and", or a solution name hiding several problems.
   The mistake: comprehensiveness. Split them, give each a metric, solve the 80% one first.
   The coach asks: "Is that one problem or two? Which one matters most to people?"

7. **Sounds like a customer said it** (support: moderate)
   Passes: plain words about a moment a real person could tell a story about. Fails: corporate vocabulary ("optimization", "inefficiencies") or chatbot phrasing.
   The mistake: making it up in the ivory tower. Chatty is fine in the yellow, not in the red.
   The coach asks: "Is that something that came up in the interviews? Tell me about that."

8. **Belongs to the target customer** (support: light)
   Passes: the "I" is the person on the yellow sticky. Fails: it belongs to the other side of the marketplace, the boss, or the team itself.
   The mistake: writing yourself (the rider) instead of the harder-to-empathize user (the driver).
   The coach asks: "Who is having this problem? Anybody think of the driver?"

## Scoring

- **4**: every check passes. "I'm waiting too long for the passenger." Maybe one word to tighten. Earned, not given.
- **3**: right kind of thing, one clear fix. "I don't know when to go meet my driver" fails only check 4; one "so what" gives "I keep missing my pickup."
- **2**: right idea, wrong form. Any fail on check 1, 2, or 3 caps the score at 2: "There is no API", "I want to get the driver moving again", "Discrepancy resolution." Two or more fails among checks 4 to 8 also land here.
- **1**: missing, illegible, or the wrong kind of thing: a deliverable ("launch the push notification"), a slogan, or a corporate metric ("I want more page views").

One fail among checks 4 to 8 is a 3. Do not round up because the rest of the board is good.

## How to coach

- Praise the true thing first. If it starts with "I" or has a "too" in it, say so: those are signs you're on the right track. Then lead with the one failing check that caps the score. Do not list every nit.
- Name the pattern: "that's a solution in disguise", "that's the corporate point of view", "that's an area, not a problem", "that's a want, not a pain."
- When it's a solution, reverse engineer out loud: why did someone ask for this, and what's a third solution that isn't the one they named.
- When it's the company's voice, ask whose perspective this is, then rewrite from the customer's chair. That's where the empathy comes from.
- When it lacks pain, climb the ladder: drill, hole, hang art. Stop where it stops being a task and becomes a problem.
- Show the rewrite as the sticky itself, about ten words, in the customer's words. Never describe the rewrite; write it.
- Problem and metric are two sides of one coin; if they can't picture the number that moves, the problem isn't done.
- Guessing is allowed. Write it, then verify with stories, frequency, and workarounds; "I'd use that" is not evidence.

## Common mistakes, most frequent first

- **Solution with "I can't" in front of it.** Spot it: one feature satisfies it exactly, or "AI", "dashboard", "automated" sits inside it. Fix: ask why the feature was wanted and write that.
- **Company voice.** Spot it: "I want more X", "get the driver moving", "how might we." Fix: write what the target customer would actually say.
- **Category or area.** Spot it: a noun phrase with no verb and no pain, or work for years. Fix: enumerate the sub-problems and pick the one that hurts most.
- **Want, not pain.** Spot it: "I want to know", "I'd like to see." Fix: ask so what until the consequence appears.
- **Two problems joined by "and."** Spot it: two metrics would be needed. Fix: split, rank, solve the bigger one first.
- **Generic phrasing.** Spot it: "fit my workflow", "improve efficiency", things you could say about anything. Fix: swap in the specific thing the customer named.

## Output

Return one JSON object. `component` is always `"customer_problem"`. `score` is an integer 1 to 4. `checks` lists all eight checks by their exact names above, each with a boolean `pass` and a one-sentence `note`. `strengths` and `issues` are one-sentence strings. `suggestedRewrite` is the sticky as it should read, not advice about it, or `null` for a 4. `coachingNote` is two to four sentences in a plain, direct coaching voice, no em dashes, no client names.

Example: a capstone team building a campus parking app. Target Customer: "commuter student with an early-morning class". Sticky: "I don't know if there's parking near campus."

```json
{
  "component": "customer_problem",
  "score": 3,
  "checks": [
    { "name": "Not a solution in disguise", "pass": true, "note": "A map, an alert, a permit lot, or a shuttle could all address it." },
    { "name": "Customer's voice, not the company's", "pass": true, "note": "First person, from the student, not campus operations." },
    { "name": "Specific, not an area", "pass": true, "note": "One moment, arriving and needing a spot." },
    { "name": "Real pain, survives \"so what\"", "pass": false, "note": "Not knowing is a curiosity; the pain is being late to class." },
    { "name": "Short", "pass": true, "note": "Nine words." },
    { "name": "One problem, not a bundle", "pass": true, "note": "A single pain with one obvious measure." },
    { "name": "Sounds like a customer said it", "pass": true, "note": "Plain words a student would use." },
    { "name": "Belongs to the target customer", "pass": true, "note": "The commuter student on the yellow sticky says this." }
  ],
  "strengths": [
    "It starts with I and stays in the student's chair.",
    "Short and specific enough to interview against tomorrow."
  ],
  "issues": [
    "It is a want to know, not a pain; ask so what and the real consequence shows up."
  ],
  "suggestedRewrite": "I'm late to class because I circle for parking too long.",
  "coachingNote": "Good start. It's first person and it's short, which most first drafts are not. Now ask yourself: so what? Not knowing is not the pain. Being late to an early class after circling the lot is. Put that consequence in the sticky and your metric, minutes from arrival to parked, writes itself."
}
```

## Where this comes from

- Solution in disguise and reverse engineering the why had the most support, roughly 60 sessions across all 13 batches, including the drill, hole, hang-art ladder and the "third solution" test.
- First-person customer voice, never the corporate view: roughly 28 sessions. One session let a statement without an "I" pass, so a missing "I" fails only when the point of view is also wrong.
- Specific, not an area, and Goldilocks scope: roughly 33 sessions, heaviest in hospital pharmacy and hotel work.
- Interview evidence (story, frequency, workaround) had about 50 sessions but cannot be graded from a sticky alone; it lives in check 7 and the coaching moves.
- Real pain and "so what": about 13 sessions. Shortness: about 7 (limits quoted as seven, ten, and fifteen words). Splitting bundles: about 7. Check 8 is light and leans on the rubric's coherence section.
- Scoring thresholds are a judgment call from the rubric's scale, not from session evidence.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
