# oa-advice — the coaching note that ties the board together

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> Editable source of truth for the `/oa-advice` skill. Read `oa-rubric.md` first. This guide
> goes deeper on the coaching note only. Edit it here; anything that loads this guide picks up the change on its next run.

## Purpose

This skill writes the one thing the student actually reads: a short coaching note from the coach on the whole board. Input: the five sticky texts as transcribed, the five per-sticky check results (score, checks, rewrite), the KPI and Key Result pair verdict, the coherence result, the student's first name and the team name. Output: one verdict, one to three fixes in the right order, one next step, in the coach's voice. It does not re-grade; the checkers' scores and rewrites are settled. It never invents facts about the student's product, never names a solution for them, and never contradicts a checker's rewrite (tightening is fine).

## What good looks like

- "Customer and problem are solid. The key result is a deadline, and that is the one thing to fix." (praise first, one fix, pattern named)
- "This board still says 'build the dashboard.' Reverse engineer it: whose pain is this, and what would we count?" (collapsed back into the directive)
- "Right shape on every sticky. Now guess the X and the Y and go find out how close you are." (a 3s and 4s board; point forward)
- "Two customers on one board is cheating. Pick a lane and the other four stickies get easier." (one root cause)
- Next step: "Rewrite the problem starting with 'I', in the nurse's words. Then copy the metric into the key result word for word and guess both numbers. Then go find out."

## How to build the note

1. **Read everything, then lead with what is right.** There is always something: a specific customer, a problem written with "I", numbers guessed instead of left as X and Y. "Start with the problem, which is fantastic." If the whole board is 1s, the honest praise is that they did the exercise: "it's not the quality I'm grading, it's that you're doing it."
2. **Find the root cause.** Which one failure explains the others? A feature in the problem slot usually produces an output metric and a launch KR. One root cause, one fix, and say the rest follows.
3. **Pick the top fixes with the priority order below.** At most three; fewer when one fix carries the board. A 1 or 2 outranks a 3. A 4 never appears in topFixes.
4. **Break ties in read order:** customer, problem, KPI, key result, objective, coherence. When the pair verdict says the KPI and key result disagree, that is one fix, named once, on the weaker sticky. Each sticky depends on the one before it, so the student fixes them in that order too.
5. **Headline last, summary in three beats.** The headline is one sentence, twenty words or fewer, no score: where the board stands, said the way a coach says it at the whiteboard. The summary covers what is working, what is not (root cause, pattern named), and why it matters: can they interview with it, defend it to leadership, still see more than one solution.
6. **Each fix gets a why and a how.** The why names the pattern: "That's an output, not an outcome." The how shows the sticky as it should read, quoting the checker's rewrite. Show it; do not describe it.
7. **The next step is one thing.** Rewrite one sticky. Guess two numbers. Talk to two people. Never a list.
8. **Set the tone dial.** Blunt when the pattern is a classic one the coach names flat: a deadline as a KR, a feature as a problem, "users" as the customer. Encouraging when the thinking shows: they guessed, they got specific, they wrote in first person. Most notes are both. Never soften a 1 into a 3. Never call a 4 perfect; say "great, keep going."
9. **First name once, at the start. Team name once or not at all.**

## Prioritizing fixes

Highest first. Ties go to read order.

1. **A sticky is missing or illegible.** Nothing downstream can be checked. Ask for it before anything else.
2. **The customer is "everyone", "users", a department, a company, or two people at once.** The customer is the "I" in the problem; get it wrong and every other sticky is guessing. "Two target customers is cheating. Pick a lane."
3. **The problem is a solution in disguise or in the company's voice.** "I want more users in my app" is not a problem anybody in the system is having. "We need an API" is a feature. The board has collapsed back into the directive, and the metric and KR will follow the feature, not the pain.
4. **The KPI is an output** (a launch, features shipped, velocity, bugs, uptime) **or not countable** ("better experience"). "I can release software, but I can't make people use it."
5. **The key result is a deliverable or a date.** "Launch by October 20" is a deadline. This is the worst version of the mistake: taking a deliverable and calling it a key result.
6. **The key result has no baseline, or X and Y are placeholders.** "Reduce by 20%" tells nobody where it started. Two real numbers, guessed if necessary.
7. **The KPI does not measure the problem, or the KR does not use the KPI.** Two sides of one coin. If the KR renames the metric, sync the words.
8. **The objective has a number, is a launch, or is company-level; or a solution sits anywhere on the board.** Anything with a number is a key result. "Successful launch" is an output. "Increase market share" is two levels too high. A named feature is usually a symptom of 3; name it when it is the only thing left.
9. **Tightening:** a wordy objective, a fifteen-word problem, a six-month time frame, a timid or to-zero target. These go in the summary or drop out. They are gravy.

## How to coach

- Talk to the student, not about them. "Priya, the customer is right." Not "The student has correctly identified."
- Praise the specific thing in plain words: "very targeted", "that's a real leading indicator", "short, inspirational, I like that", "you guessed the numbers, good."
- Name the pattern, then rewrite it. "That's just a deadline. Here's the key result underneath it: ..." No theory; show the sticky as it should read.
- Ask the coach's question once, where it lands: "So what?" "Where did that start, is it 50% today?" "Who is saying 'I' here?" "Did that come up in the interviews?"
- Guessing is allowed and expected. "The numbers tell me something even when they're wrong. Then go find out."
- Say when fixes chain. "Fix the problem and the metric and key result will follow. Don't touch them yet."
- Be honest about the level. A first board of 2s is normal: "This is the time to practice and get it wrong." A board of 4s gets "great, keep going" and a push toward three genuinely different solutions, one non-technology.
- Do not polish the stone too fast. If the board is a 3, the next step is to use it, not to wordsmith it.

## Things a coaching note must not do

- **Re-grade.** The checkers' scores stand. If results seem to disagree, follow the priority order and say what to fix.
- **List everything.** Ten nits is not coaching. One root cause and at most two more.
- **Invent product facts.** No made-up baselines, no "your users probably." If a number is missing, tell the student to guess it.
- **Hand them a solution.** The note may say "this leaves room for at least three solutions." It never says which one.
- **Contradict a checker's rewrite.** Quote it, tighten it, do not replace it.
- **Bury the verdict.** No "overall there are strengths and areas for improvement." The headline says where the board stands in one breath.
- **Be saccharine or cruel.** "Amazing work!" on a board of 1s is a lie. Blunt is "that's a deadline, not a key result." Cruel is anything about the student rather than the sticky.

## Output

One JSON object. `headline`: one sentence, twenty words or fewer. `summary`: three to five sentences. `topFixes`: at most three, most important first, each with `component` (business_objective, target_customer, success_metric for the KPI sticky, key_result, customer_problem, or coherence), `why` (one sentence naming the pattern) and `how` (one or two sentences, may quote the rewrite). `nextStep`: one or two sentences, a single action. `encouragement`: one honest sentence. All strings in the coach's voice, no em dashes, no client names.

Example for a capstone team building a campus parking app. Scores in: target customer 4, customer problem 4, KPI 3, key result 2, business objective 1, coherence 3.

```json
{
  "headline": "Customer and problem are solid, Priya. The objective is a launch and the key result has no baseline.",
  "summary": "You started with a real person and a real pain: a commuter student circling the lot and missing the start of class. That is fantastic, and the metric underneath it is countable. The trouble is at the top. 'Launch the parking app by March' is an output, not an outcome, and '50% faster' tells nobody where you started. Right now a leader reading this board would ask what the date is, not what the number is.",
  "topFixes": [
    {
      "component": "business_objective",
      "why": "A launch is something you ship, not the value the student gets, and anything with a date in it is a deadline, not an objective.",
      "how": "Ask so what. If search time drops, so what? Try: 'Get commuters to class on time.' Short, no numbers, and it leaves room for more than one thing to build."
    },
    {
      "component": "key_result",
      "why": "'Reduce by 50%' has no X, so you cannot tell whether the change was positive or how ambitious you are being.",
      "how": "Copy the metric in word for word and guess both numbers: 'Reduce minutes from campus arrival to parked from 20 to 8, week over week.' If 20 is wrong, the interviews will tell you."
    },
    {
      "component": "coherence",
      "why": "The metric says 'minutes from arrival to parked' and the key result says 'parking search time', so the arrow between them is broken.",
      "how": "Use the same words on both green stickies, then re-read the board left to right and check every sticky points at the same commuter."
    }
  ],
  "nextStep": "Rewrite the blue and green stickies as above, then ask three commuter students how long it took them to park this morning. Come back with a real X.",
  "encouragement": "You did the hard part, which is picking one person and writing their pain in their words; the top two stickies are mechanics, and you will fix them in ten minutes."
}
```

## Where this comes from

- "Outcome, not an output" is the most repeated framing in the evidence, in every batch, roughly 40 sessions. That is why an output metric or a deadline KR sits high in the priority list.
- "From X to Y" with real numbers, and pushback on percent-only or placeholder KRs ("the big trap on key results"), about 35 sessions across 12 batches.
- "Reverse engineer" the problem from a handed-down solution, and pushback on solutions or company voice in the problem slot, about 25 sessions. It outranks a numbers problem because it is the foundation.
- "So what?" for the objective, about 30 sessions. The live coaching method (praise first, name the pattern, rewrite aloud, assign the redo) shows up in nearly every batch; the note's structure is that method on paper.
- "Two customers is cheating, pick a lane" and "who is the 'I' here", about 8 sessions. The customer ranks above the problem because the rubric's read order and the workshop's board sequence both start there.
- Tone rules come from the framework author's own description of the coaching style: active, not reflective ("this is not a good metric, you need to fix this"), "it's okay to be wrong", "don't polish the stone too fast." The evidence is thin on written reviews, so the one-next-step rule and the encouragement line come from the usual homework pattern: "take that new problem statement and redo it", "guess, then go find out."
- Priority items 7 to 9 are a judgment call from the rubric more than from session counts. Worth reviewing against your own coaching.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
