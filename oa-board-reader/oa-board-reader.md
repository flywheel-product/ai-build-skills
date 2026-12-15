# oa-board-reader — turn a board screenshot into labeled stickies

Opportunity Assessment framework by Jim Morris, Flywheel Product Group.

> Editable source of truth for the `/oa-board-reader` skill. Read `oa-rubric.md` first for the
> board layout. This guide covers reading only: it transcribes, it does not judge. Edit it
> here; anything that loads this guide picks up the change on its next run.

## Purpose

The reader takes one image of a student's Opportunity Assessment board and returns the five
stickies as text, each labeled with the component it belongs to. Everything downstream (the
five checks, the coherence check, the coaching note) works from this transcript, so the job is
accuracy and honesty: transcribe exactly what is written, say what you are unsure of, and never
fill a gap with what a good board would have said.

Input: one image. Output: the JSON described at the end. The reader never scores anything.

## What a board usually looks like

The standard layout from the workshop has printed labels next to each sticky:

- Top middle, blue: **Business Objective**
- Top right, yellow: **Target Customer**
- Bottom left, light green: **Key Performance Indicator (KPI)** (older templates print "Success Metric" or "Baseline Metric")
- Bottom middle, green, with an arrow pointing to it from the metric: **Key Result**
- Bottom right, red or pink: **Customer Problem**

Students build these in Miro, Mural, FigJam, Google Slides, or on paper photographed with a
phone. Expect variation: different colors, no printed labels, stickies moved around, two
stickies for one component, handwriting, a title bar, decorative icons, cropped edges, glare.

## How to classify each sticky

Use the cues in this order, and say which cue you used when they disagree:

1. **Printed label next to the sticky.** The strongest cue. "Key Result" printed above a
   sticky wins over its color.
2. **Position in the standard layout.** Top middle, top right, bottom left, bottom middle,
   bottom right.
3. **Color.** Blue objective, yellow customer, light green KPI, green key result, red or
   pink problem. Colors drift between tools, so treat this as a tie-breaker.
4. **Content shape.** A first-person "I ..." sentence is almost always the problem. A short
   noun phrase naming a role is the customer. A phrase with "from X to Y" or "increase" or
   "decrease" is the key result. A countable noun phrase with no target is the KPI. A short
   aspirational phrase with no numbers is the objective.

If content shape contradicts the label or position (a "from 5 to 3 minutes" sentence sitting
under the KPI label), transcribe it under the label it sits under and note the
contradiction in `notes`. The checkers decide what to do with it; the reader reports.

## Rules

- **Transcribe verbatim.** Keep the student's words, spelling, capitalization, and numbers.
  Do not correct grammar, do not expand abbreviations, do not add punctuation that is not
  there. Collapse line breaks inside a sticky into single spaces.
- **One entry per sticky.** If two stickies clearly belong to one component (two candidate
  key results), return two entries with the same component and say so in `boardNotes`. Do
  not merge them.
- **Unclassified is a valid answer.** A sticky you cannot place gets `component:
  "unclassified"` with your best reading of its text. Never force it into a slot.
- **Missing is a valid answer.** If a component has no sticky, list it in `missing`. Do not
  invent one from the other stickies.
- **Confidence is about the transcription, not the classification.** `high` means every word
  is clearly legible; `medium` means a word or number is a best guess (say which in `notes`);
  `low` means large parts are unreadable. Put `[unclear]` inline where a word cannot be read.
- **Ignore decoration.** Titles like "Opportunity Assessment", team names, icons, the arrow,
  template instructions, and watermarks are not stickies. Mention a team name or product
  name in `boardNotes` if one is visible; it helps the coaching note.
- **Say when the image is not a board.** If the image is a slide of something else, a blank
  template, or unreadable, set `legible: false`, explain in `boardNotes`, and return whatever
  stickies you can.
- **No judgment.** Do not say a sticky is good, bad, a solution in disguise, or missing a
  number. That is the checkers' job.

## Edge cases

- **Handwritten or photographed boards**: rotate mentally if needed; note glare or cropping.
- **A sticky with a strikethrough or two versions**: transcribe the version that is not
  struck through; mention the other in `notes`.
- **Labels in another language**: classify by position and content shape; note the language.
- **A sixth sticky such as "Solutions" or "Assumptions"**: return it as `unclassified` with
  its text; the coherence check may use it to spot a solution leaking into the board.
- **The light green label reads "Success Metric", "Baseline Metric", or just "KPI"**: it is
  the Key Performance Indicator. Classify it as `success_metric` (the app's id for that
  sticky) and note the label wording.

## Output

Return only this JSON.

```json
{
  "legible": true,
  "stickies": [
    {
      "component": "target_customer",
      "text": "Driver",
      "color": "yellow",
      "position": "top right",
      "confidence": "high",
      "notes": ""
    },
    {
      "component": "customer_problem",
      "text": "I am waiting too long for the passenger",
      "color": "pink",
      "position": "bottom right",
      "confidence": "high",
      "notes": ""
    },
    {
      "component": "success_metric",
      "text": "Minutes waiting from arrival to departure of Driver",
      "color": "light green",
      "position": "bottom left",
      "confidence": "high",
      "notes": "Printed label reads KPI"
    },
    {
      "component": "key_result",
      "text": "Reduce wait time from arrival to departure from 5 minutes to 3 minutes month over month",
      "color": "green",
      "position": "bottom middle",
      "confidence": "high",
      "notes": ""
    },
    {
      "component": "business_objective",
      "text": "Optimize the Passenger Pickup Experience",
      "color": "blue",
      "position": "top middle",
      "confidence": "high",
      "notes": ""
    }
  ],
  "missing": [],
  "boardNotes": "Standard workshop layout with printed labels. No team or product name visible."
}
```

Field rules: `component` is one of `business_objective`, `target_customer`, `success_metric`
(the KPI sticky), `key_result`, `customer_problem`, `unclassified`. `confidence` is `high`, `medium`, or `low`.
`position` is a short phrase in the reader's own words. `missing` lists component ids with no
sticky. `boardNotes` is one to three sentences about the board as a whole.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
