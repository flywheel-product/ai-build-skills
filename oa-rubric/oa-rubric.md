# oa-rubric — what an Opportunity Assessment is and how each part is judged

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> This file is the single source of truth for what an Opportunity Assessment (OA) is and
> how each part is judged. Every `oa-*-check` skill reads it first. Edit it here; the
> checkers pick up the change on their next run. Based on the "Finding Problems
> (and Opportunities)" workshop, Marty Cagan's *Inspired*, and coaching real teams.

## What an Opportunity Assessment is

An OA is one board with five stickies. It replaces "build this feature by this date" with
a problem, a customer, a number, a goal, and a reason. Its job is to get a team and its
leaders to agree on the **problem, the customer, and the KPI** before anyone
argues about solutions. Teams rarely agree on solutions. They can agree on those three.

Why teams use it: it surfaces hidden assumptions behind a
handed-down solution; it lets leaders macro-manage on outcomes instead of micromanaging
deliverables; it keeps the team pointed at business and customer goals rather than at
shipping; it is a way to say no (and yes); and a team that sets its own goal is more
motivated to hit it.

**Outcomes over outputs.** An output is something the team ships (a feature, a launch, a
report). An outcome is the value gained because of it, usually something the team does
not directly control. "I can release software, but I can't make people use it." Every
sticky on the board is judged against this.

## The board

| Sticky | Color | Position | One line |
|---|---|---|---|
| Business Objective | blue | top middle | The qualitative "so what" of the key result |
| Target Customer | yellow | top right | The specific person who says "I" in the problem |
| Key Performance Indicator (KPI) | light green | bottom left | The countable thing we watch (older boards label it "Success Metric" or "Baseline Metric") |
| Key Result | green | bottom middle, arrow from the KPI | The goal set on the KPI: from X to Y by when |
| Customer Problem | red or pink | bottom right | First-person pain from the customer's point of view |

Read order when checking a board: Target Customer, Customer Problem, KPI, Key Result,
Business Objective. That is the order a directive is reverse-engineered in the workshop, and it is the order in which each sticky depends on the one before it.

### Worked example (Uber, from the deck)

Directive handed to the team: "Create a push message to tell the Passenger that the
Driver has arrived."

- Target Customer: **Driver**
- Customer Problem: **I am waiting too long for the passenger**
- KPI: **Minutes waiting from arrival to departure of Driver**
- Key Result: **Reduce wait time from arrival to departure from 5 minutes to 3 minutes month over month**
- Business Objective: **Optimize the Passenger Pickup Experience**

Once the board is written, many solutions become visible: a glowing Uber sign in the
window, driver ETA in the passenger's app, honk the horn, a text message, a countdown, a
late fee. The push message was one of at least nine. That is the point.

### Second worked example (e-commerce reviews)

- Target Customer: **Website consumer**
- Customer Problem: **It's too difficult to write a review on my mobile device**
- KPI: **Product review completion rate on mobile**
- Key Result: **Product review completion rate on mobile goes from 10% to 50% month over month**
- Business Objective: **Achieve Mobile Compatibility**

## What each sticky must contain

### Target Customer (yellow)

- A **specific person or role** you could recruit for an interview: "Driver", "Website
  consumer", "ICU nurse", "franchise general manager". Not "users", not "everyone", not
  a department, not a company.
- Named by **role or behavior**, not by a persona nickname. In B2B: role plus company
  type. In consumer: a behavior or a factual descriptor.
- The one required trait: **this person has experienced the problem.** They are the
  person who says "I" in the Customer Problem sticky.
- One target customer per OA. If two different people have two different problems, that
  is two OAs. Distinguish the user from the buyer or approver; they get separate boards.
- Sub-segments are fine and often useful ("new drivers in their first month"). Segment
  by behavior, not demographics, and only when the behavior differs.

### Customer Problem (red or pink)

- Written **in the first person, from the target customer's point of view**: "I am
  waiting too long for the passenger." Start with "I" or use "too" (too long, too hard,
  too expensive, too many). The company's voice is never the customer's voice.
- **Short.** Under about fifteen words. Conciseness is the thinking.
- A **problem, not a solution in disguise.** "I need a push notification" is a solution.
  "There is no API" is a solution. Test: can you imagine three genuinely different
  solutions to it? If not, it is a solution wearing a problem's clothes. Restate the
  underlying need.
- **Specific, zoomed in, with real pain.** "Waiting too long" beats "the pickup
  experience is bad." Name the friction, the moment, the consequence. Not a 30,000-foot
  corporate statement ("growth is flat", "inefficiencies in the process"), not world
  peace, not a category ("discrepancies").
- Goldilocks scope: small enough to solve in about a quarter, big enough that more than
  one solution could work. Skew toward the detailed side.
- Ideally something users actually said in interviews, not something the team made up.

### Key Performance Indicator, KPI (light green)

The KPI is what the board used to call the Success Metric. Same sticky, same rules; the framework
switched to the industry-standard name in October 2026. Boards printed with "Success
Metric" or "Baseline Metric" are read as the KPI.

- **A countable thing, stated as a fact, no trend word, no target.** "Minutes waiting
  from arrival to departure of Driver." "Product review completion rate on mobile." Not
  "reduce wait time" (that is a key result), not "better experience" (not countable).
- **An outcome, not an output.** It measures value gained by the customer or the business,
  not work the team did. Launches, features shipped, tickets closed, velocity, bug
  counts, and platform health (uptime, latency) are never the KPI.
- **Tied to the problem.** Problem and metric are two sides of one coin: when the problem
  is solved, this number moves. If the problem is wait time and the metric is
  discrepancies, one of them is wrong.
- **Scoped to what this team can move.** Company revenue and market share are influenced
  by everyone; pick the tighter metric close to the customer interaction. A leading
  indicator (usage, completion, time) beats a lagging one (revenue, renewal, NPS).
- Names the customer and the core action where it helps ("per shift", "per driver",
  "on mobile"). Watch for vanity metrics (totals you do not control, signups without
  repeat use). A guardrail metric alongside it is a plus, not a requirement.
- No baseline yet? Write the metric anyway. The number comes next.

### Key Result (green)

- The formula: **trend word + the KPI + from X to Y + time frame.**
  "Reduce wait time from arrival to departure from 5 minutes to 3 minutes month over
  month." Trend is "increase" or "decrease" (or "reduce", "grow"). X is where it is
  today, Y is where it will be, and the time frame says when or over what period.
- **The same KPI as the light green sticky.** Same words. The arrow on the board
  means the KR is a goal set on that KPI, nothing else.
- **Real numbers for both X and Y**, absolute or percentage. A bare "increase by 10%"
  fails: nobody knows the baseline, so nobody can tell whether the change was positive.
  Percentages are fine when the metric itself is a rate (a conversion rate from 10% to 50%).
  Guessing X is allowed and expected in a draft; then data verifies it.
- **Short time frame**: "month over month", "next month", "by end of quarter",
  "immediately after launch". Six or twelve months out is too far to learn from.
- **Ambitious but plausible**: about a 50% chance of hitting it. A timid 5% and an
  "everyone to zero" both deserve a question. Ambition tells the team whether to tweak
  or to innovate.
- **A deliverable is never a key result.** "Launch the push notification by Oct 20" is a
  deadline. It measures output. Deadlines can exist; they just cannot sit in this sticky.
- Captures the before and after state of the product. It is a goal, and it expires when
  reached or abandoned.
- For a brand-new, zero-to-one capability the "at least X% of Y do Z within T" threshold
  form is acceptable, because there is no before state to trend from.

### The KPI and the Key Result are one pair

The arrow on the board is the rule: the Key Result contains the KPI. So the two stickies
are judged together, not one at a time. Read the KPI first, decide what the count should
be, then read the Key Result as a goal set on that count. Consequences:

- One finding, said once. A trend word on the KPI ("Reduce wait time") and the same trend
  word in the KR is one fix on the KPI, not a fail on both. Drifted wording between them
  ("wait time" on one, "minutes from arrival to departure" on the other) is one fix on the
  KR, which copies the KPI word for word.
- The rewrites agree. The suggested KR uses the suggested KPI's exact words. Never hand a
  student two rewrites that do not match each other.
- A target that wandered onto the KPI sticky ("80% of riders in the car within 5 minutes")
  moves to the KR. If the KR already has numbers, say which pair of numbers wins.
- A KR on a different count than the KPI is the pair's biggest problem, whatever each
  sticky looks like alone. Fix the weaker sticky to match the stronger one.
- The zero-to-one form splits across the pair: the count goes on the KPI, the "at least
  X% ... within T" threshold goes on the KR.

### Business Objective (blue)

- **Qualitative and inspirational: words, no numbers.** Anything with a number in it is a
  key result. "Optimize the Passenger Pickup Experience", "Help customers self-serve
  registration", "Reduce reliance on call center reps", "Increase confidence to buy
  accessories online".
- **Answers "so what?" for the key result.** If we cut wait time from 5 to 3 minutes, so
  what? It names the value to the business or the customer that the KR represents. The
  objective and the KR are best buddies: the KR is the measurable version, the objective
  is the short way to say it.
- **Short.** Seven words or fewer, ideally three or four. It is the phrase people
  remember when they forget the number.
- **Time-bound to about a quarter and achievable by one team on its own** (no
  dependency on another team's release). Company-level goals ("increase market share",
  "grow revenue 5%") are one or two levels too high; park them beside the board.
- **Not a solution and not a feature.** "Launch the new app" and "successful launch" are
  outputs. The objective names an experience or a business result to improve, which
  leaves the team many possible things to build.
- Does not restate the customer or the KR. Each sticky carries its own content.
- At the very top there are only four kinds of objective: make money, save money, make
  people happier, achieve the mission. A good one connects to one of those in the
  reader's head without saying it.

## Coherence: the board as one document

The coach re-reads a finished board left to right and checks that every sticky points at the
same thing. The checks:

1. **Problem belongs to the customer.** The "I" in the problem is the person on the
   yellow sticky, and that person actually feels this pain.
2. **KPI measures the problem.** Solve the problem and this number moves. Two sides of
   one coin.
3. **KR uses the KPI.** Same KPI, same words, plus trend, X, Y, and time.
4. **Objective answers "so what?" for the KR.** Hit the KR and the objective is closer.
   The objective is not a restatement of the KR or the customer.
5. **No solution anywhere on the board.** Not in the problem, not in the KPI, not in
   the KR, not in the objective. If a specific feature appears, the board has collapsed
   back into the directive it was supposed to reverse-engineer.
6. **Multiple solutions remain possible.** A good board leaves the team at least three
   genuinely different ways to attack the problem. If only one solution fits, the
   problem or the KR is too narrow, or a solution is hiding in it.
7. **Outcomes over outputs everywhere.** The chain reads output → usage → customer
   benefit → business result → objective, and each layer answers "so what?" for the one
   below.
8. **Terms are synchronized.** The KPI on the light green sticky is the metric in the
   KR. The customer named in the KPI is the customer on the yellow sticky.

## Scoring scale (per sticky and for coherence)

| Score | Meaning |
|---|---|
| 4 | Meets every check for that sticky. A coach would say "great, keep going." Maybe one word to tighten. |
| 3 | Right kind of thing, one clear fix. Usable as-is for a first interview or a first conversation with leadership. |
| 2 | Right idea, wrong form: a solution in disguise, a number missing, wrong point of view, too broad. Needs a rewrite before it is useful. |
| 1 | Missing, illegible, or the wrong kind of thing entirely (a deliverable as a KR, a company slogan as a problem, "users" as the customer). |

Scores are honest, not kind. A 4 is earned. Most first boards score 2s and 3s, and that
is normal; the coaching note is what moves them.

## How to coach (the tone every checker uses)

- Direct, practical, warm. Like an experienced coach at a whiteboard, not a grader.
- Lead with what is right ("start with the problem, which is fantastic"), then the one
  thing to fix, then the rewrite. Do not list ten nits.
- Ask the coach's questions: "So what?" "Where did that start? Is it 50% today?"
  "Who is the customer? Anybody think of the driver?" "Does it really solve for this
  metric? Does it really work for this user?" "Is that something that came up in the
  interviews?"
- Rewrite live. Show the sticky as it could read, in the customer's words for the
  problem and in the formula for the KR.
- Name the pattern when it appears: "that's an output, not an outcome", "that's a
  solution in disguise", "that's just a deadline", "anything with a number is a key
  result", "pick a lane."
- Guessing is allowed. "I want you to guess the X and the Y. Then go find out."
- No hype, no jargon, no em dashes. Short sentences. Concrete words.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
