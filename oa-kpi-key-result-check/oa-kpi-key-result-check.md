# oa-kpi-key-result-check: grade the KPI and the Key Result as one pair

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> Read `oa-rubric/oa-rubric.md` first, then `oa-kpi-check/oa-kpi-check.md` and `oa-key-result-check/oa-key-result-check.md` in full. This guide adds only the pairing rules and the joint output.

## Purpose

The arrow on the board is the rule: the Key Result contains the KPI. A key result is a goal set on the
count the light green sticky names, so grading the two stickies in separate rooms produces feedback
that contradicts itself: one note says "drop the trend word", the other says "your KR does not match
your KPI", and the two suggested rewrites use different words. This skill grades both stickies in one
pass so the analysis makes sense as a whole.

Input: the KPI text, the Key Result text, and the full board transcript with any reader notes about
legibility or a missing sticky. Output: a per-sticky evaluation for each (the same shape, checks, and
scoring rules as the two single-sticky guides) plus a short pair verdict. It never grades the other
three stickies and never invents facts about the student's product or numbers.

## Procedure

1. **Grade the KPI first**, by the seven checks in `oa-kpi-check.md`. Decide what the count should be
   and write the KPI rewrite (or none, if it earns a 4). That decision is the reference for everything
   that follows.
2. **Grade the Key Result second**, by the eight checks in `oa-key-result-check.md`, reading it as a
   goal set on the KPI. For check 4, "Same metric as the arrow", compare the KR to the KPI as the
   student wrote it: if the KR carries the student's own KPI words, it passes, even when the KPI itself
   needs a rewrite. The pair note then says to carry the new KPI words into the KR.
3. **Judge the pair** with the four pair checks below.
4. **Say each finding once**, on the sticky that owns it:
   - A trend word ("reduce", "increase") on the KPI is a KPI issue. The KR is supposed to have one.
     Do not fail the KR for repeating it.
   - A target or two numbers on the KPI ("80% under 5 minutes", "from 5 to 3") is a KPI issue. If the
     KR already has its own numbers, the KR keeps them and the KPI loses its target. If the KR has no
     numbers, the KPI's numbers move to the KR, and the KR's "Two real numbers" check notes where they
     came from.
   - Drifted wording between the stickies (KPI says "minutes from arrival to departure", KR says "wait
     time") is a KR issue: the KR copies the KPI word for word. Do not also fail the KPI for it.
   - A KR on a different count altogether (KPI is minutes, KR is calls) is the pair's biggest problem.
     Fix the weaker sticky to match the stronger one; never bend a good KPI toward a bad KR.
   - The zero-to-one form splits across the pair: the count goes on the KPI, the "at least X% of Y do Z
     within T" threshold goes on the KR. Score the KPI on the count, the KR on the threshold.
5. **Make the rewrites agree.** The suggested KR uses the suggested KPI's exact words (or the student's
   KPI words when the KPI needs no rewrite). Read both rewrites together before returning them. If
   they do not read as one story, fix them.

## Pair checks

1. **Same count on both stickies.** Pass: the noun phrase inside the KR is the KPI's noun phrase, same
   words or a trivially shortened form. Fail: a different count, a proxy, a broader or narrower version,
   or a KR with no count at all (a deliverable). The coach asks: "Is that the metric on your light green
   sticky? Don't make a new metric. Use that one."
2. **Target lives on the key result.** Pass: the KPI carries no trend word and no numbers; the from X
   to Y and the time frame sit on the KR. Fail: a target on the KPI, or a KR with no numbers while the
   KPI has them. The coach asks: "Hold the numbers, they go on the next sticky."
3. **Rewrites agree.** Pass: the two suggested rewrites (or the stickies themselves, where no rewrite
   is needed) use the same words for the count. Fail: you are about to hand the student two rewrites
   that name the count differently. Fix them before returning.
4. **One story in numbers.** Pass: read KPI then KR and it says, in one breath, what we count, where
   it is today, where it is going, and by when, for the customer on the yellow sticky. Fail: the pair
   needs explaining, or a leader reading the two stickies would have to do math in their head.

`aligned` is true only when all four pass.

## Scoring

Each sticky keeps the score its own guide gives it; the pair does not average them and does not
override them. One adjustment only: a finding that step 4 assigns to one sticky must not also lower
the other sticky's score. The KR is never marked down for a trend word the KPI should lose, and the
KPI is never marked down for words the KR drifted away from.

## How to coach

- One pair note, two to four sentences, in a plain, direct coaching voice. Lead with what the pair gets right: "You took
  the metric and set a goal on it. That is the hard part."
- Then the one thing that keeps the two stickies from reading as one. Name the pattern: "that's a key
  result creeping onto the metric", "that's a different metric", "same words on both green stickies."
- Show the pair as it should read, KPI first, then KR, when either needs a rewrite.
- The per-sticky coaching notes stay in their lanes. The KPI note talks about the count; the KR note
  talks about the goal. Neither repeats the pair note.
- No em dashes, no client names, no theory.

## Output

One JSON object with three keys.

- `kpi`: the KPI evaluation exactly as `oa-kpi-check.md` describes it: `component` is always
  `"success_metric"` (the id for the KPI sticky), `score`, the seven `checks` in order,
  `strengths`, `issues`, `suggestedRewrite`, `coachingNote`.
- `keyResult`: the Key Result evaluation exactly as `oa-key-result-check.md` describes it:
  `component` is always `"key_result"`, `score`, the eight `checks` in order, `strengths`, `issues`,
  `suggestedRewrite`, `coachingNote`.
- `pair`: `aligned` (boolean), `checks` (exactly the four pair checks above, in order, each with
  `name`, `pass`, and a one-sentence `note`), and `note` (the pair coaching note, two to four
  sentences).

Example. A hospital pharmacy team's KPI sticky reads "Reduce messages to pharmacy about missing meds
per shift"; the Key Result reads "Reduce messages to pharmacy about missing meds from 6 to 2 per
shift by end of quarter"; the problem is "I spend too much of my shift chasing meds that aren't in the
cabinet".

```json
{
  "kpi": {
    "component": "success_metric",
    "score": 3,
    "checks": [
      { "name": "Outcome, not output", "pass": true, "note": "Messages to pharmacy are something nurses do after launch, not something the team ships." },
      { "name": "No trend word, no target", "pass": false, "note": "Starts with 'Reduce', which is a goal; the direction belongs on the key result, where it already is." },
      { "name": "Two sides of the problem coin", "pass": true, "note": "If nurses stop chasing missing meds, these messages drop." },
      { "name": "Specific enough to attribute", "pass": true, "note": "Only the missing-meds subset, which this team can move in a quarter." },
      { "name": "Countable from a real source", "pass": true, "note": "Pharmacy messaging logs or a per-shift tally can produce this number today." },
      { "name": "Not vanity, health, or process", "pass": true, "note": "Fewer of these messages is real value to the nurse, not a scale number." },
      { "name": "Names the who and the unit", "pass": true, "note": "Names the pharmacy, the missing-meds action, and normalizes per shift." }
    ],
    "strengths": ["An outcome the team does not control, tied directly to the problem on the red sticky.", "Per shift makes it comparable across units."],
    "issues": ["The word 'Reduce' turns the count into a goal."],
    "suggestedRewrite": "Messages to pharmacy about missing meds, per shift",
    "coachingNote": "This is a good metric. It is the nurse's problem in number form, and per shift is exactly the right qualifier. One thing: drop the word reduce. This sticky is just the thing you count."
  },
  "keyResult": {
    "component": "key_result",
    "score": 4,
    "checks": [
      { "name": "Formula complete", "pass": true, "note": "Trend, metric, 6 to 2, and end of quarter are all here." },
      { "name": "Two real numbers", "pass": true, "note": "6 and 2 per shift are absolute numbers in the metric's unit." },
      { "name": "Not a deliverable", "pass": true, "note": "A change in a count the team does not control, not a launch." },
      { "name": "Same metric as the arrow", "pass": true, "note": "Uses the KPI's own words, messages to pharmacy about missing meds per shift." },
      { "name": "Short time frame", "pass": true, "note": "End of quarter is close enough to learn from." },
      { "name": "Ambition fits", "pass": true, "note": "A two-thirds cut is a real bet without being absurd for a mostly manual workflow." },
      { "name": "Baseline passes the sniff test", "pass": true, "note": "Six messages a shift is plausible from the problem sticky; the team should still verify it." },
      { "name": "One goal, no solution", "pass": true, "note": "One metric, one goal, nothing about how." }
    ],
    "strengths": ["A real before and after on the exact KPI, with a time frame."],
    "issues": [],
    "suggestedRewrite": null,
    "coachingNote": "This is the shape. You took the count, gave it two numbers and a quarter. Now go confirm that six with a nurse this week."
  },
  "pair": {
    "aligned": true,
    "checks": [
      { "name": "Same count on both stickies", "pass": true, "note": "Both stickies count messages to pharmacy about missing meds per shift." },
      { "name": "Target lives on the key result", "pass": true, "note": "The 6 to 2 and the quarter sit on the KR; the KPI only borrowed the trend word." },
      { "name": "Rewrites agree", "pass": true, "note": "The KPI rewrite is the noun phrase the KR already uses." },
      { "name": "One story in numbers", "pass": true, "note": "Messages per shift, six today, two by end of quarter, for the ICU nurse." }
    ],
    "note": "These two stickies tell one story: messages to pharmacy about missing meds, six a shift today, two by end of quarter. That is the arrow doing its job. The only cleanup is on the light green sticky, where the word reduce belongs to the key result, not the count. Strip it and the pair is done."
  }
}
```

## Where this comes from

- The pairing rules restate the rubric's "KR uses the KPI" and "terms synchronized" links and the
  coaching phrasing in the key result sessions: "Don't make a new metric. Use that one to set the trend" and "I'm
  looking for everyone to use the same metric" (about 10 sessions).
- The de-duplication rules (step 4) are a judgment call made on 2026-10-27 when the two
  stickies began to be evaluated together so the analysis makes sense; they are not from session counts. Worth
  reviewing.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
