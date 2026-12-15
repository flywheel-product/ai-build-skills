# oa-coherence-check — read the board as one document

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> Editable source of truth for the `/oa-coherence-check` skill. Read `oa-rubric.md` first. This guide
> goes deeper on coherence only: the links between the five stickies. Edit it here; anything that
> loads this guide picks up the change on its next run.

## Purpose

This check runs last. The five stickies have each been graded on their own. Now read the board the way a coach does at the end of a session: left to right, out loud, as one story. Does every sticky point at the same thing? Input: the five sticky texts, the five per-sticky results (score and issues), the KPI and Key Result pair verdict from oa-kpi-key-result-check, and the board reader's notes on anything missing, illegible, or unclassified. Take the per-sticky and pair findings as given; link 7 should agree with the pair verdict unless the board plainly says otherwise. Do not re-grade a sticky, invent facts about the student's product, or propose solutions. Your job is the links, not the nodes.

## What good looks like

A coherent board reads as one sentence in under 90 seconds with no solution in it. The litmus test: "Can I tell the story from customer, problem, metric, objective?"

- Uber: optimize the passenger pickup experience, measured by minutes waiting from arrival to departure, 5 to 3 month over month, for the driver who is waiting too long for the passenger. One metric, one person, one pain, one so-what.
- E-commerce reviews: mobile compatibility, measured by review completion rate on mobile, 10% to 50%, for the website consumer who finds it too hard to write a review on a phone. "Mobile" sits on four stickies. That is synchronization.
- A hospital pharmacy team: improve nurse efficiency, measured by pharmacy phone calls per shift, 5 to 1 by end of quarter, for the ICU nurse who says "I don't know where my patient's meds are." Solve the problem and the calls stop.
- A capstone team: make campus space easy to find, measured by minutes to find an open seat, 20 to 5 within a month of launch, for the student who says "I can't find a place to study." One team, one quarter, a dozen ways in.

## Checks

Judge the links in this order, roughly how often coaching catches each. For the two board-wide links use `from: customer_problem`, `to: business_objective`, and name the offending sticky in the note.

1. **Multiple solutions remain** (customer_problem to key_result). (support: strong)
   Passes: three genuinely different ways to move this KR come to mind, at least one not software. Fails: only one thing fits, or the options differ only in fonts, colors, or the name of an API.
   The mistake: the board was written around the solution the team walked in with. "A good problem statement and a good key result should spawn multiple solution attempts." That is the proof the pair is right.
   Ask: "What are three different ways to solve this? Are these different enough?"

2. **Problem and metric, one coin** (customer_problem to success_metric). (support: strong)
   Passes: solve the pain on the red sticky and the KPI on the light green sticky moves, for that customer. Fails: the metric measures something adjacent. Problem is stock-outs, metric is discrepancies.
   The mistake: picking the metric the team already has data for. "That metric does not represent the pain I'm hearing." If the metric does not fit, refine the problem, not the number.
   Ask: "So what is your focus? Does that measure this problem for this person?"

3. **Objective answers so what** (key_result to business_objective). (support: strong)
   Passes: hit the KR and the objective is obviously closer. One "so what" up, one team, one quarter, same customer. Fails: a company goal several so-whats up, the KR minus its number, a restatement of the customer, or a benefit to a different person.
   The mistake: an objective about the passenger on a board about the driver's wait time. "Since it's minutes waiting, efficiency and optimizing are better than revenue." Best buddies with the metric.
   Ask: "So what if I achieve this metric? Who feels that?"

4. **No solution on the board** (board-wide). (support: strong)
   Passes: no feature, tactic, tool, or platform anywhere. Fails: a solution in the problem ("I need a push notification"), the metric ("adoption of the new dashboard"), the KR ("launch by October"), or the objective ("successful launch").
   The mistake: the board collapsed back into the directive it was meant to reverse-engineer. "If your solution is in the metric, not a good solution." "It's not a key result, it's just a tactic." On a fail, set `solutionSmuggled: true` and name the sticky.
   Ask: "Can you tell me this story without mentioning what you're going to build?"

5. **Outcomes chain holds** (board-wide). (support: strong)
   Passes: reading up the board goes output, usage, customer benefit, business result, objective, each layer answering "so what?" for the one below. Fails: a launch or milestone stands in for a result, or a feature jumps straight to a company number.
   The mistake: measuring the team by shipping the tactic. "The goal is not to deliver the thing." A leader above you should not have to do that math in their head.
   Ask: "They click into it. So what? Does that make them come back? What does that do for us?"

6. **Problem belongs to the customer** (target_customer to customer_problem). (support: moderate)
   Passes: the "I" on the red sticky is exactly the person on the yellow sticky, and that person has felt this pain. Fails: the company's voice, a different role's pain, or one problem spread over several customers.
   The mistake: naming the buyer, then writing the user's pain. Or four users under one metric, so nothing lines up. One customer per board; everything else is written in relation to that customer.
   Ask: "Who has this problem? Is this for the driver or the passenger?"

7. **KR uses the metric** (success_metric to key_result). (support: moderate)
   Passes: the KR names the KPI from the light green sticky in the same words, plus trend, X, Y and time frame. Fails: a second metric, a proxy, or a broader version. Metric is calls per shift, KR is minutes.
   The mistake: each team member quietly using their own metric or baseline. "Don't make a new metric. Use that one to set the trend." "I'm looking for everyone to use the same metric."
   Ask: "Is that the metric on your light green sticky? Where did that number start?"

8. **Terms synchronized** (target_customer to success_metric). (support: light)
   Passes: the customer named in the metric is the yellow sticky's customer, and the same nouns run across stickies. Fails: synonyms drift ("clients" here, "customers" there), or the metric names a population the customer sticky does not.
   The mistake: five stickies written at five moments by five people. Cheap to fix, and it makes the board readable by someone who was not in the room. "What's the right terminology, so we can synchronize these?"
   Ask: "Are these the same thing? Pick one word and use it everywhere."

## When a sticky is missing or failed

- A sticky the board reader marked missing, illegible, or unclassifiable fails every link it joins. Missing customer: 6, 8. Problem: 1, 2, 6. Metric: 2, 7, 8. KR: 1, 3, 7. Objective: 3. Links 4 and 5 are judged on what is there.
- A hole caps the score at 2, even if the other four line up perfectly. You cannot read a story with a page missing.
- A sticky that scored 1 for being the wrong kind of thing (a deliverable as the KR, "users" as the customer) is not missing. Judge its links honestly; most will fail.
- The minimal first draft is customer problem plus key result. If those two point at the same thing, say so: the skeleton is right. Do not fill the hole yourself; say in one line what would go there.

## Scoring

Coherence is not an average of the sticky scores. Five 3s that describe one system can earn a 4. Five clean stickies about slightly different things earn a 2.

- **4**: all eight links pass. One sentence, 90 seconds, no solution, three different solutions come to mind unprompted. Example: the Uber board.
- **3**: one link fails and the fix is a word swap or a synchronization, not a rethink. Example: metric is "minutes per shift locating meds," KR is "reduce pharmacy calls from 5 to 1 per shift." Same system, two rulers.
- **2**: two or more links fail, or any one of these: a smuggled solution (`solutionSmuggled: true` caps at 2), link 2 fails, a sticky is missing. Example: problem is the driver's wait time, objective is passenger retention, KR is "launch ETA feature by Q3."
- **1**: the board is about two or more different things, or is the directive restated in five colors. Example: customer "users," problem "we need an API," metric "API launched," KR "ship by June," objective "digital transformation."

## How to coach

- Read it back as a story first: "Tell me this starting with the objective and the number, or the person and their problem." If it reads clean, say so. "Great, keep going."
- Lead with the link that holds best. A board where problem and metric are one coin has done the hard part.
- Then one link, not five. Name the pattern: "that's a different metric," "that's for the passenger, not the driver," "that's a tactic, not a key result," "pick a lane."
- Show the fix as a rewrite of the weaker sticky. Do not bend the stronger sticky to match the weaker one.
- Prove link 1 by listing three solutions in a phrase each, one of them non-technology (an email, a spreadsheet, a sign in the window). Then say: none of these belong on the board.
- Guessing is fine. "Guess the X and the Y, then go find out."
- Do not delete a sticky to make the board tidy. "Put it back. It's a good starting point. It just needs some modifiers."
- End with the payoff: a board that hangs together is the way to say no and the way to say yes. "Does it really solve for this metric? Does it really work for this user?"

## Common mistakes, most frequent first

- The board describes one solution. Spot it: only one thing fits, or a technology is named. Fix: strip the noun, restate the pain, list three alternatives.
- Metric measures something near the problem. Spot it: solving the pain would not move the number. Fix: rewrite the problem in metric form, or pick the metric closest to the customer moment.
- Objective too high or for the wrong person. Spot it: a company goal, or a beneficiary not on the yellow sticky. Fix: one "so what" up from the KR, same customer, words only.
- KR on a different metric. Spot it: the KR's noun is not on the KPI sticky. Fix: same words, then trend, X, Y, time.
- Two customers on one board. Spot it: the "I" changes between stickies. Fix: pick one, park the other for a second OA.
- A deliverable standing in for an outcome. Spot it: a date, "launch," "ship." Fix: ask what happens after it ships and measure that.
- Each sticky in its own vocabulary. Spot it: synonyms for the same thing. Fix: one term, used everywhere.

## Output

Return JSON only. `score` is an integer 1 to 4. `links` has exactly eight entries, in the order above, with the exact check names. `from` and `to` are component ids: business_objective, target_customer, success_metric (the KPI sticky's id), key_result, customer_problem. `solutionSmuggled` is true when link 4 fails; `solutionNote` then says where and what to do, otherwise null. `coachingNote` is 2 to 4 sentences in the coach's voice and, when a link fails, shows the sticky as it should read.

Example, for the hospital pharmacy board above with a KR that switched rulers:

```json
{
  "score": 3,
  "links": [
    { "name": "Multiple solutions remain", "from": "customer_problem", "to": "key_result", "pass": true, "note": "A status board, a text on dispense, a runner schedule, or a spreadsheet export would all cut the hunt." },
    { "name": "Problem and metric, one coin", "from": "customer_problem", "to": "success_metric", "pass": true, "note": "If the nurse knows where the meds are, minutes locating them drops." },
    { "name": "Objective answers so what", "from": "key_result", "to": "business_objective", "pass": true, "note": "Fewer minutes hunting is nurse efficiency, one so-what up, same person." },
    { "name": "No solution on the board", "from": "customer_problem", "to": "business_objective", "pass": true, "note": "No feature, tool, or platform on any sticky." },
    { "name": "Outcomes chain holds", "from": "customer_problem", "to": "business_objective", "pass": true, "note": "Nurse finds meds faster, spends less time per shift, unit runs better." },
    { "name": "Problem belongs to the customer", "from": "target_customer", "to": "customer_problem", "pass": true, "note": "The I in the problem is the ICU nurse on the yellow sticky." },
    { "name": "KR uses the metric", "from": "success_metric", "to": "key_result", "pass": false, "note": "Metric is minutes per shift locating meds; the KR counts pharmacy phone calls. Two rulers." },
    { "name": "Terms synchronized", "from": "target_customer", "to": "success_metric", "pass": true, "note": "Nurse, shift, and meds are the same words on every sticky." }
  ],
  "solutionSmuggled": false,
  "solutionNote": null,
  "verdict": "This board is about one thing: an ICU nurse who cannot find her patient's meds. The only break is a key result set on a metric that is not the one on the light green sticky.",
  "coachingNote": "Start with the problem and the metric, which are fantastic. Solve I don't know where my meds are and the minutes hunting go down. Then the key result switches rulers to phone calls. Don't make a new metric, use that one to set the trend: Reduce minutes per shift locating meds from 30 to 10 by end of quarter, and guess the 30 if you have to."
}
```

## Where this comes from

- Multiple solutions must remain possible: the most repeated idea, about 50 sessions across all 13 batches, from a hotel group, hospital pharmacy software teams, a public safety company, capstone teams, and consumer apps. "Different enough" and "one non-technology solution" are the framework's own tests.
- Problem and metric as one coin: about 20 sessions. The stock-outs versus discrepancies catch came from a hospital pharmacy team.
- The "so what" chain and the objective one step above the KR: about 30 sessions combined, including "best buddies" and the driver versus passenger correction.
- Smuggled solutions: about 15 sessions, caught in the KR ("just a tactic"), the metric, and the objective ("successful launch"). Customer anchors everything and KR uses the same metric: about 10 sessions each.
- Thin: terms synchronized (2 sessions), guardrail metric (1, folded into coaching). The missing-sticky rules and score caps are not in the evidence; they follow from the rubric's scale and the brief.
- Left out on purpose: the business-side plus customer-side double metric (about 13 sessions). The five-sticky board carries one metric, so this belongs to oa-advice.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
