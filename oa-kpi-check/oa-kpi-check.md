# oa-kpi-check: is the Key Performance Indicator (KPI) sticky a countable fact?

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> Read `oa-rubric/oa-rubric.md` first. This guide goes deeper on the Key Performance Indicator (KPI) sticky only: the light green one, which older boards label "Success Metric" or "Baseline Metric". When the KPI and the Key Result are graded together, this guide runs inside `oa-kpi-key-result-check`; the checks below are unchanged there, the joint skill adds the pairing rules.

## Purpose

This check grades one sticky: the light green KPI. It receives the sticky's text as transcribed by the board reader, the full board transcript for context, and any reader notes about legibility or a missing sticky. It answers one question: is this a countable fact that tells us the problem is getting solved? It reads neighboring stickies only to test fit: does the metric measure the red sticky's problem, and is it the count the key result sets a goal on. It never grades those stickies (that is oa-problem-check, oa-key-result-check, oa-coherence-check) and never invents facts about the student's product or data. No number yet is normal.

## What good looks like

- **Minutes waiting from arrival to departure of Driver.** One unit, one moment, one customer.
- **Product review completion rate on mobile.** A rate with the where built in.
- **Messages to pharmacy about missing meds, per shift.** A hospital pharmacy team. The subset that is the problem, normalized per shift.
- **Minutes from deciding to study to sitting down in a seat.** A capstone team with no data yet. They will ask ten students.
- **Add-to-cart rate from the product listing page, on mobile.** A retail site team. The interim metric the experience moves, not revenue.
- **Investigators who review at least one clip per week, per client.** A security video team. Who, what action, how often.
- **Days from RFP received to proposal sent.** A hotel sales team. Two system dates and a subtraction. Not scientific, and good enough.

## Checks

1. **Outcome, not output** (support: strong)
   - Passes: counts what users do or the value they get after launch: usage, minutes, completions, calls, money.
   - Fails: counts what the team ships or does: a launch, a feature live, "100% video capture", "notifying status of order".
   - The mistake: naming what the team controls. I can release software, but I can't make people use it. A capability phrased as a metric is a solution in disguise.
   - The coach asks: What's this for? If we launched it, what would we see happen in the system?

2. **No trend word, no target** (support: strong)
   - Passes: a bare noun phrase. "Wait time." "Complaints mentioning missed rides."
   - Fails: "reduce", "improve", "fewer", "10% less", "80% under 5 minutes", "from 5 to 3".
   - The mistake: creeping into key result territory. The metric is the thing we count; the key result is the goal we set on it. Never penalize this sticky for having no target. Do penalize a target sitting on it.
   - The coach asks: No increase or decrease? Just something you count. This is just the facts.

3. **Two sides of the problem coin** (support: strong)
   - Passes: solve the red sticky's problem and this number moves; the person in the metric is the person on the yellow sticky.
   - Fails: the problem is wait time and the metric is star rating.
   - The mistake: true but indirect. The first move is to rewrite the problem in metric form. If you can't write a sensible metric for the problem, the problem is too big.
   - The coach asks: If I solve this thing, what does the system output to me numerically?

4. **Specific enough to attribute** (support: strong)
   - Passes: a tight metric this one team can move in a quarter, close to the customer interaction. A leading indicator.
   - Fails: company revenue, churn, NPS, "satisfaction", or an umbrella word ("diversion", "discrepancies", "efficiency").
   - The mistake: the number executives care about instead of the one the team can move. Lots of teams work on driver satisfaction; how do I hold this team accountable? Stop saying discrepancy; if stock-outs is the thing, say stock-outs.
   - The coach asks: Can this team move that in three months? Which subset do we actually mean?

5. **Countable from a real source** (support: strong)
   - Passes: a system, a log, a survey, a stopwatch, or ten interviews could produce the number. A proxy is fine if named as one.
   - Fails: confusion, delight, confidence, "better experience", "less work". True, and not measurable.
   - The mistake: writing the benefit instead of the count. Better experience is not measurable, but the number of times I got to school on time is. Not measuring is the only unacceptable answer.
   - The coach asks: How do we measure that? Can I pull it from a database, or instrument the system?

6. **Not vanity, health, or process** (support: strong)
   - Passes: a metric that changes decisions and reflects value gained.
   - Fails: uptime, latency, velocity, bug counts, page views, impressions, sign-ups, total users, interviews completed.
   - The mistake: quantity without quality. Health metrics always have goals and are never the KPI; you don't win or lose on downtime. Repeat usage, people voting with their feet, is the number to trust most.
   - The coach asks: Did that traffic convert? Did anybody come back?

7. **Names the who and the unit** (support: moderate)
   - Passes: the customer or core action is in the phrase, plus a unit or denominator: minutes, per shift, per client, on mobile, a rate.
   - Fails: "time", "usage", "complaints", "tracking", "engagement".
   - The mistake: an unqualified noun that cannot compare across sites or weeks. Per shift is the best frequency question you can ask a nurse.
   - The coach asks: Per what? Which action, how often, by whom?

## Scoring

- **4**: every check passes. "Minutes waiting from arrival to departure of Driver." Great, keep going, maybe trade one word.
- **3**: right count, one clear fix. A trend word ("Reduced wait time"), a missing qualifier ("Complaints"), or satisfaction that needs coding down to the problem. Two candidates on one sticky is also a 3: pick a lane.
- **2**: right idea, wrong form. A key result wrote itself onto the sticky ("80% of riders in the car within 5 minutes"). An umbrella word. A feeling. Company revenue. Page views. Any fail on checks 3, 4, 5, or 6 caps at 2, and so does a target on the sticky.
- **1**: missing, illegible, or an output: a launch, a feature, a deliverable, a solution phrased as a metric. A fail on check 1 caps at 1.
- A trend word alone caps at 3. A fail on check 7 alone does not cap; it is the word to tighten.

Zero-to-one boards: students write "at least 20% of grad students will use it monthly." Split it. The metric is "share of grad students who find a seat with the app each month"; the "at least 20%" belongs on the key result. Score the count, not the threshold.

"Baseline Metric" and "Success Metric" boards: same sticky, older label. Metric plus today's number ("wait time, about 5 minutes today") is fine. A bare number with no count named fails check 5.

## How to coach

- Lead with what is right. If it is an outcome, say so first: that's an outcome, that's the hard part.
- One fix, then the rewrite. Show the sticky as it should read, not a paragraph about it.
- Name the pattern: that's a key result, not a metric. Just give me the thing you can count. No adjectives, no verbs.
- For a trend word, strip it and hand it back: instead of reduction, we'll just say wait time. Keep it really clean.
- For a target: you're creeping into key result territory. Hold the numbers, they go on the next sticky.
- For a broad metric: probably valid, but not very practical for your team. Pick the most specific thing you can attribute to this problem.
- For a feeling: how do we measure confusion? We may or may not be able to. What would we see in the system instead?
- For no data: write it anyway, it's framing. Then stopwatch it, ask ten people how many times per shift, or mine the logs. Guess, then go find out.
- Stay in your lane. When the fix is on another sticky, say so in one line and stop.

## Common mistakes, most frequent first

- **Output as metric.** "Chatbot released", "connector live". Spot it: the team could finish it alone. Fix: ask what it's for, count that.
- **Trend word.** "Reduced wait time", "fewer complaints". Spot it: a verb or comparative. Fix: strip to the noun.
- **Target on the metric.** "80% under 5 minutes", "from 5 to 3". Spot it: two numbers, or a percentage with a direction. Fix: move the numbers to the key result.
- **Umbrella word.** "Diversion", "efficiency", "engagement". Spot it: you could count it five ways. Fix: name the subset and the point in the process.
- **Too far from the team.** Revenue, churn, NPS. Spot it: many teams and marketing move it. Fix: the interim metric the experience moves.
- **Feeling instead of count.** "Confusion", "better experience". Spot it: no unit. Fix: the observable behavior behind it.
- **Vanity number.** Page views, sign-ups, impressions. Spot it: goes up with marketing. Fix: repeat usage, activated users, conversion.

## Output

One JSON object. `component` is always `"success_metric"` (the id for the KPI sticky, kept from its older label). `score` is an integer 1 to 4. `checks` has exactly seven entries using the check names above, in order, each with a boolean `pass` and a one-sentence `note`. `strengths` and `issues` are arrays of one-sentence strings. `suggestedRewrite` is the sticky as it should read, or `null` when it already earns a 4. `coachingNote` is two to four sentences in a plain, direct coaching voice, no em dashes, no client names.

Example. A hospital pharmacy team's sticky reads "Reduce messages to pharmacy about missing meds per shift"; the problem is "I spend too much of my shift chasing meds that aren't in the cabinet"; the key result is "Reduce messages to pharmacy about missing meds from 6 to 2 per shift by end of quarter":

```json
{
  "component": "success_metric",
  "score": 3,
  "checks": [
    { "name": "Outcome, not output", "pass": true, "note": "Messages to pharmacy are something nurses do after launch, not something the team ships." },
    { "name": "No trend word, no target", "pass": false, "note": "Starts with 'Reduce', which is a goal; the direction belongs on the key result." },
    { "name": "Two sides of the problem coin", "pass": true, "note": "If nurses stop chasing missing meds, these messages drop." },
    { "name": "Specific enough to attribute", "pass": true, "note": "Only the missing-meds subset, which this team can move in a quarter." },
    { "name": "Countable from a real source", "pass": true, "note": "Pharmacy messaging logs or a per-shift tally can produce this number today." },
    { "name": "Not vanity, health, or process", "pass": true, "note": "Fewer of these messages is real value to the nurse, not a scale number." },
    { "name": "Names the who and the unit", "pass": true, "note": "Names the pharmacy, the missing-meds action, and normalizes per shift." }
  ],
  "strengths": [
    "An outcome the team does not control, tied directly to the problem on the red sticky.",
    "The per-shift denominator makes it comparable across units and hospitals."
  ],
  "issues": [
    "The word 'Reduce' turns the metric into a goal; this sticky is just the count."
  ],
  "suggestedRewrite": "Messages to pharmacy about missing meds, per shift",
  "coachingNote": "This is a good metric. It is the nurse's problem in number form, and per shift is exactly the right qualifier. One thing: drop the word reduce. This sticky is just the thing you count. The direction and the 6 to 2 already live on your key result, where they belong."
}
```

## Where this comes from

- Outcome, not output: the most repeated rule, around 50 sessions across all 13 batches. Never let it slide.
- No trend word, no target: around 24 sessions. "This is just the facts", "no adjectives, no verbs", and "creeping into key result territory" are the coaching phrasing, nearly verbatim.
- Two sides of the coin: around 20 sessions. Specific enough to attribute: around 20, mostly pharmacy and ride-share examples.
- Countable from a real source: around 35 sessions, though much of that is about the baseline, which the key result check owns.
- Not vanity, health, or process: around 20 sessions. Names the who and the unit: around 13, mostly hospital pharmacy teams, hence the moderate tag.
- Filled from the rubric, worth reviewing: the zero-to-one split (XYZ appears in about 15 sessions, as a key result form) and the "Baseline Metric" label handling.
- Renamed from oa-metric-check on 2026-10-27 to use the industry-standard label, Key Performance Indicator (KPI), in place of Success Metric. The checks did not change.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
