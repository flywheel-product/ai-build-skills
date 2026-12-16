# content-builder — build slides, worksheets, answer keys and Miro or Lucid frames that land right the first time

This guide is how an AI builds teaching and workshop material: exercise slides in a Google Slides deck, printable worksheets, answer keys, reference slides, Google Doc handouts, and matching Miro or Lucidspark frames for teams to work in. It holds procedure only. What to teach (the concepts and their wording) comes from the prompter, their notes or the deck itself; how a specific class or company works (deck ids, master geometry, conventions) belongs in that project's own notes file (for example a `CLAUDE.md` or `README` in the project folder). For colors and type, apply your brand guide if you have one; for wording, write in the prompter's own voice (if they have a voice guide, read it first). For general UI and accessibility rules, see the sibling `ux-and-usability` skill.

Throughout, **"the prompter"** = whoever is directing the build.

## Contents

1. What the prompter asks for, and what to deliver
2. Setup: the tools that work
3. The workflow for any deck change
4. The exercise set
5. Design rules that hold up
6. Wording rules
7. Google Slides through `gws`: the library and its gotchas
8. Miro frames through the browser; Lucidspark
9. How to report back
10. Calibration

## 1. What the prompter asks for, and what to deliver

Requests arrive as a Slides link plus a slide number: "give slide 61 five companies", "make a worksheet for slide 84", "same for slide 53", "put this on the Miro board". Slide numbers are the prompter's current view of the deck, so resolve them against the live slide list immediately (`slides_lib.py ids`), because your own earlier insertions shift everything after them.

Deliver by editing the live document directly, then reporting. The prompter usually does not want a plan or a preview to approve; they want the slide changed, a rendered check that it fits, and a short account of what changed and what to verify. Version history in Slides and Miro is the undo. The exception is anything that invents content at scale (a new game scenario, a whole new module): propose in chat first.

When a request says "do for slide X what you did for slide Y", reproduce the full set (§4), not only the visible part.

## 2. Setup: the tools that work

- **Google Slides:** the `gws` CLI (Google Workspace CLI: `gws slides presentations get | batchUpdate`, `gws slides presentations pages get | getThumbnail`), authenticated as the deck owner. A read-only Drive connector is fine for a first look at text, but it cannot edit. `slides_lib.py` in this folder wraps `gws`; §7 describes it. Any other route to the Slides API (a service account, the Python client) works the same way; adapt the `gws()` helper.
- **Google Docs:** `gws docs documents get | batchUpdate`. Handy helpers to write: insert a block, headings, bullets (insert in reverse order so indexes stay valid), struck and bold markup.
- **Drive copies:** `gws drive files copy --params '{"fileId":…}' --json '{"name":…}'` to start a new deck or doc from the last one.
- **Rendering:** `getThumbnail` gives a LARGE PNG of any slide. Always render after a change and look at the image. A batchUpdate that succeeds proves nothing about overflow, wrapping, or overlap. Thumbnails do not draw emoji; check those in the live editor.
- **Miro:** a Miro connector or API can create boards and search or read them (§8), but building frames reliably runs in the browser. Open the board in Chrome (signed in with edit rights) and drive the page's own `window.miro.board` SDK through a browser JavaScript tool. `miro_runner.js` in this folder is the runner; you write a small frame spec per exercise (the shape is at the bottom of the runner). Without a browser, hand the prompter the frame specs and say so.
- **Logos and images:** `createImage` needs a public URL. An existing image's `contentUrl` stays fetchable for about thirty minutes, so copy a logo between slides with `createImage` plus the source's `size` and `transform`. A local file goes in through the clipboard (§7). Record where a brand's logo is hosted in the project's notes file.
- **Another brand's slide** (a co-instructor's or a client's): swap the logo only, keep the layout work. A light logo on a white slide usually needs a dark chip behind it.
- **Generated images:** an image model works for accent art; pass a reference image to match a style. Keep API keys in the project's `.env`; never print them.

## 3. The workflow for any deck change

1. **Read.** `python3 slides_lib.py summarize <deckId> <n>` prints every element on the slide with geometry, fonts, sizes and colors; `render` gives the picture. Read the speaker notes too; they often hold the examples the prompter wants used.
2. **Plan the geometry on paper** before writing requests. Google's default 16:9 is 720x405 pt; older decks are often 960x540. Content ends where the master's footer band starts (record the numbers in the project notes). The library's standard content-slide title block is `Builder.title`: title at (29,16) 662x40, accent bar at (36,60) 48x4, subtitle from y=70. Adjust it to your master.
3. **Build one batch per slide.** Batches are atomic, so a validation error costs nothing but time. Prefix element ids with a slug so a rerun can delete and rebuild.
4. **Render and look, three ways.** You can only judge a slide by seeing it. Numbers and bounding boxes are not seeing it.
   - *Outlined render.* Build once with every text box outlined (add a `--debug` flag to your build script that passes `outline='#FF00FF'` to `Builder.box`), render, and look for text that spills past its box. A plain thumbnail hides this because text boxes have no outline, and the spill shows the moment anyone clicks the box in the editor. Rebuild without the flag afterwards.
   - *Clean render.* Check: nothing past the footer, no wrapped chips or one-word orphans, headings aligned across cards, contrast (light accent text under 18 pt often fails WCAG AA, so use the dark color), and text sitting inside the *visible* shape it belongs to. A chevron, star or arrow is not its bounding box: a CHEVRON's notch and tip are each half its height deep, so text that fits the box can still hang off the shape. Judge by the picture.
   - *Editor view.* Open the slide in Chrome (navigate to its URL, wait, zoom on the slide region) and look again. The thumbnail renderer sets type narrower than the editor: a chevron label that fit on one line in the render can wrap in the editor and spill out of the chevron. Slideshow mode is a third check when something is borderline. Keep a few points of slack on every box. Close the tab when done.
5. **Fix and re-render** until all three are clean. Two passes is normal; three is fine.
6. **Builds.** Every multi-element slide gets a Fade In, On click per element the prompter will talk about (§7). Worksheets and answer-key tables are exempt.
7. **Report** (§9).

Never claim a slide is done on a render you have not looked at, and never on the thumbnail alone when text sits in or against a shape: look at it in the editor too.

## 4. The exercise set

An in-class exercise is three slides plus, when asked, a Miro or Lucid frame. `exercise_set.py` builds the three slides from a JSON spec (its docstring shows the shape); the pieces are:

**Exercise slide.** Dark background, light title at (43,27), the logo top right, numbered questions with accent circles (38 pt) at x=43 and a light question plus a pale helper line at x=97, and at the top right an accent-colored prompt "Everyone at the table picks a DIFFERENT company below:" followed by five to ten companies in white, regular weight. Each table member takes a different company, so the answers differ around the table.

**Worksheet.** Title always starts with "Worksheet:" so the prompter can search the deck for that word: "Worksheet: Price test interview log", never "Price test: interview log". A new slide on the master's BLANK layout, white background, with white rectangles covering the master's top rule and footer band so it prints without color. Title at 19 pt, a Name line, "Circle your company:" chips in grey outline, then either two or three outlined boxes side by side (few questions) or numbered rows separated by hairlines (many questions). Leave the answer areas open: writing lines inside the boxes read as too busy. A checkbox row is fine where the answer is a choice.

**Answer key.** Title, one-line subtitle ("One read of each company. Your table may have found more."), and a palette-styled table: dark header, tinted first column, alternating pale rows, white borders. One column per question. Small type is acceptable here (7 to 7.5 pt for five questions on one slide). Speaker notes carry the caveat that the answers are a general read, not verified facts.

**Reference slide** (optional): the concept the participants need while they work, on one slide, without examples that give away answers.

**Ordering:** exercise, worksheet, answer key, in that order right after the concept slides, unless the project notes say worksheets go elsewhere. Say in the report that the key sits directly after the exercise, in case the prompter wants to debrief first.

**Company lists:** knowable to the audience, varied across models or positions, not already used as examples elsewhere in the deck, and including at least one B2B company where the buyer is not the user. The prompter may edit the lists afterwards, so read the current text before appending.

`exercise_set.py` assumes a 720x405 master; for a 960x540 deck scale every x, y, w, h and font size by 4/3 before building.

## 5. Design rules that hold up

- **Brand, always.** Apply your brand guide if you have one, and set its colors and fonts as the constants at the top of `slides_lib.py` (NAVY, TEAL, LTEAL, ICE, AMBER, CORAL, PALE, GREY, HEAD_FONT, BODY_FONT). The shipped values are placeholders named by role: a dark primary, a mid accent, light tints, and a warm highlight. Keep the warm highlight as punctuation: the title bar, a highlight, the "our product" chip. Dark text on a warm highlight, not white.
- **Text leads; shapes serve.** A slide of seventeen identical pills reads as "the bubbles are too big and too uniform, the data is lost". What works: labels as plain text (heading font, regular weight), slim arrows between paired terms, hairlines between rows, and a different shape (tinted cards with an accent edge) for content of a different kind.
- **Regular weight is the default; bold is not.** Slide titles are the only bold text, as `Builder.title` sets them. Everything else goes in at weight 400: headings, card and step heads, labels, chips, company lists, table headers and body text, the heading font for heads and the body font for body. Hierarchy comes from font, size and color, not weight. Use bold elsewhere only for a word the prompter asks to emphasize. When copying an older slide whose lead-in words were bold ("**Story.** Does your presentation..."), set the lead-in as its own line in the heading font and the rest in the body font instead. In `slides_lib.py`, `R(text, size, True)` means *heading* (heading font, regular); bold needs `bold=True` explicitly. Check imported themes too: a theme with bold on its body placeholders makes every new box bold.
- **Vary the shape by meaning.** Trade-offs get arrows; positions get cards; a type gets a checkbox; nested ideas get nested boxes.
- **Cards are rectangles, not round rectangles, once they are big.** Slides scales the corner radius with the shape. `Builder.box` switches to a rectangle above 130 pt on the short side.
- **Print material is light.** White background, thin outlines, no fills, footer covered. The only color is the accent arrows or chips that mirror the concept slide, when the prompter asks for "the same colors and arrows". Separator slides between print sections are dark with the instruction in white and the accent color.
- **Examples are local and familiar when possible.** Replace "Company X" with places and brands the audience knows; keep a list of the ones already used in the project notes.
- **Every multi-element slide gets builds.** A whole slide appearing at once undercuts the talk track: each element the presenter will talk about gets a Fade In, On click, in speaking order. The Slides API cannot create animations; §7 has the routine.
- **Build order on paired columns is row by row.** When two columns sit side by side and each row pairs a left item with a right item (big bang vs continuous planning, before vs after), the builds go left, right, then down to the next row, left, right, because the pair is one beat of the talk track. Headers first (left then right), then the rows, then any closing line. Columns that are only a list continued (a glossary, a checklist of sources) build column by column in reading order.
- **Keep reveal builds.** White rectangles sitting over table columns or chips stacked above labels are animation covers. Restyle around them and do not move them.
- **Hidden text stays hidden.** A white title on a white slide is usually deliberate (it keeps the slide findable in the outline).
- **Bounding boxes may overlap to get the look.** Images and text boxes carry padding and transparent space, so keeping boxes apart leaves gaps that read as disconnected. When a label must sit tight against an icon (a "You are here" pointer, say), move the text box into the image's box and into neighbouring boxes if that is where the words need to be. Place by what the render shows, not by box edges; a shape's visible outline (a chevron's notch and tip, a star's points, the transparent space around an icon) is not its box. Overlapping *visible* content (text on text, text clipped by a shape, a label touching the icon) is still a defect. Keeping boxes apart is never a reason to leave a label floating.
- **Chips wrap when narrow.** Width = characters × 4.8 + 18 pt at 8.5 pt, minimum 52 (tune the factor to your body font).
- **Big numbers for signs** (table numbers, room signs): 260 pt heading font centred on a white page with a small label above.
- **No crowns.** Don't depict a CEO or leader with a crown, in icons or generated images; it undercuts most leadership content.

## 6. Wording rules

Write in the prompter's voice (read their voice guide if they have one). In practice on slides:

- Stay inside the prompter's language; tighten, don't rewrite. Slashes become "or", ampersands in running text become "and", en dashes in lists become colons, and abbreviations like "prefs" become "preferences".
- Titles change only when the frame of the exercise changes.
- Check the sentences around a structural change ("Neither is wrong" becomes "None of these is wrong" when two cards become three).
- Helper lines under questions are the AI's additions; say so in the report so the prompter can strip them.
- Example content (which company does what, where a store sits on a 2x2) is general knowledge, not research. Flag it every time, on the slide's speaker notes and in the report, and name the items you are least sure of.
- A sentence the prompter calls out as not making sense gets rewritten to say the mechanism, not restated.

## 7. Google Slides through `gws`: the library and its gotchas

`slides_lib.py` (run from anywhere; it needs `gws` on the PATH and Pillow for contact sheets):

```
python3 slides_lib.py summarize <deckId> [slideNumber]
python3 slides_lib.py render <deckId> [outDir] [slideNumber]
python3 slides_lib.py ids <deckId>
```

Import it for edits: `Builder(slideId, prefix)` collects requests; `box`, `line`, `bg`, `place`, `delete`, `title`, `card`, `table`, `set_text` build them; `batch(pid, b.reqs)` sends. `Sheet` is a worksheet builder (`header`, `answer_box`, `question_rows`) whose white page covers the footer. `clone_title_slide` copies a slide that already has a good title/bar/subtitle and strips the rest; `new_slide` makes one from a layout; `set_notes` writes speaker notes; `clear_slide` empties a slide but keeps the title placeholder and any kinds you name; `thumbnail(pid, slideId, path)` renders one slide. `exercise_set.py` shows all of it together; `exercise_set.blank_layout_for(deck, slideId)` finds the BLANK layout of the master a slide uses.

Gotchas that cost time:

- **Every API-created shape has a base size of 3,000,000 EMU.** An ABSOLUTE transform with scale 1 shrinks it to 236 pt. `Builder.place` computes the scale from the element's raw size; do the same for anything else. To rotate a shape (a stamp at an angle), create it at (0,0) and apply the rotation with `applyMode: RELATIVE` (`scaleX=cos a, shearX=sin a, shearY=-sin a, scaleY=cos a` plus a translation); ABSOLUTE with that matrix replaces the base scale and makes it huge.
- **`createSlide` needs a layout from the same master as its neighbors,** or the slide inherits nothing. Delete any placeholders it creates before building.
- **Many brand fonts are wider than Arial and Calibri.** A restyled table that fit at 18 pt can overflow the slide; 13 pt fits. Always re-render after a font change.
- **The thumbnail renderer sets type narrower than the editor does.** What fits in `getThumbnail` can wrap in the browser. Give every line a few points of slack and look at the slide in the editor before calling it done (§3 step 4).
- **CHEVRON and HOME_PLATE geometry.** The notch and the tip are each half the shape's height, and the API cannot change that adjustment. A taller chevron has a deeper notch, so put the long lines (the title) in the middle band, start the text box about notch + 6 pt in from the left, and let the short top and bottom lines be left-aligned; widen the chevrons (e.g. 188 pt wide at a 163 pt pitch, 70 high) so the tips still reach into the notches.
- **Text placeholders may hold stray empty paragraphs** (a title with two trailing newlines centers wrong). Delete the range before restyling.
- **`spaceAbove` on list items is collapsed unless `spacingMode` is `NEVER_COLLAPSE`,** and `createParagraphBullets` resets spacing, so apply paragraph style after bullets. `set_text` does both.
- **`replaceAllText` with `pageObjectIds`** is the safe way to change wording without touching styling or builds. Do it before duplicating chips, or every copy changes too. Swapping text in place keeps a slide's animations; deleting and recreating the object loses them.
- **Editing inside a group** (`elementGroup` children) works with `updatePageElementTransform`, `updateShapeProperties` and text requests on the child ids, and keeps the group's build. You cannot add a child to an existing group; reuse a child (turn a box into a bar, give the text box the fill) when a build must survive.
- **Column widths below 32 pt are rejected** when set explicitly (the API will scale existing columns smaller on its own).
- **Lines with zero width or height are fine**; shapes need at least 8 pt each way.
- **`deleteText` on an empty cell or box errors.** Check for a text run first.
- **Table row heights are minimums.** Long text grows the row silently; the only check is the render.
- **Speaker notes:** the notes shape id is `slideProperties.notesPage.notesProperties.speakerNotesObjectId`; insert at the end of existing text to append.
- **Slide-number references in text** (a materials page that says "slides 3 to 10") go stale with every move or insert. Compute them from the live order and `replaceAllText` the old phrases.
- **Emoji in text:** put an emoji in its own text box and style it with range ALL; it is two UTF-16 units and fixed ranges split it.
- **Builds (animations) are not in the API.** Design each build step as ONE object: a single shape, or several shapes joined with `groupObjects` (card = fill + edge + text; a table row = its cells). Then open the deck in Chrome with a browser-automation tool, click Transition in the toolbar to open the Motion panel (if the panel is already open the click closes it; check with a screenshot), and per step: click the object on the canvas (the canvas shifts down about 22 px after the first animation exists, so pick points valid for both), click the "Add animation" button by its element reference (stable across steps), hover the mouse away from the panel, focus the new entry's type select from page script (`[...document.querySelectorAll('.punch-sidebar-tile-type-select')].filter(s => s.innerText.trim()==='Appear' && s.getBoundingClientRect().width>0)[0].focus()`), then real keys: Return, ArrowDown ArrowDown, Return. New animations default to Appear, On click; the two Downs land on Fade in only when the mouse is not hovering the menu. All of one slide fits in one batch of browser actions; verify by reading the select texts back and by reading the entry tabs, whose labels are the objects' text in build order. Synthetic mouse events do not open the menu; typeahead does not work. Wait for "Saved to Drive" before closing the tab. Pressing those keys with the panel closed moves slides in the filmstrip: confirm the focus call found the select first. More that cost time:
  - Wait about a second between clicking the object and clicking "Add animation", or the click lands before the panel has registered the selection and nothing is added (the Return and arrows then go to the selected shape).
  - Selecting an object collapses every entry, so the "Add animation" button sits at a fixed x and at y = (first-entry y) + 52 x (number of existing entries) for a given window width. Measure it once per session and a whole slide can run as one batch of click object, wait 1, click button, hover away, focus, keys.
  - The Motion panel sometimes opens with the Slide Transition section expanded, which pushes the button down about 110 px; collapse it and screenshot before the first object, because keys sent while no entry is focused go into the selected shape's text and break its lines (fix by rebuilding the slide).
  - A group made only of thin lines (a drawn curve) cannot be clicked reliably; put an empty 24 pt text box on the group's steepest segment at build time as an invisible handle and click that.
  - Tab-cycling to pick objects lands on the same object every time and stacks animations on it; do not use it.
  - The "Enhance this slide" popup under the canvas moves the slide about 21 px, and a click on it starts an AI redesign; dismiss it with its own X first and never click near it.
- **Clicking a grouped text box selects the child, not the group,** even on a glyph-free part of the box (the toolbar then shows font controls; a selected group shows only "Format options | Animate"). Click a filled shape, a dot or a line in the group instead; when a group is only text and thin lines, give it a small filled dot (4 to 6 pt, same color as the lines) as the click handle. After a RELATIVE transform on a group, its children read back in group space: ungroup before reading or placing children by page coordinates, then regroup. To delete an animation, click its row to expand it and then its trash icon; collapsed entries' hidden trash buttons do nothing.
- **A "With previous" trigger** (two objects on one click): expand the later entry, focus its trigger select from page script (same selector, filter on `'On click'`), then Return, ArrowDown ArrowDown, Return; read the select back and expect `Fade in|With previous`. If the toolbar Transition click does not open the Motion panel (a text box was selected and the toolbar showed font controls), deselect by clicking the grey canvas and open it from View, Motion instead.
- **Digits in small circles sit off-centre** even with CENTER + MIDDLE alignment. Every API-created shape carries Google's default 0.1 in text padding on all four sides; in a 22 pt circle that leaves 7.6 pt for an 11 pt digit and the digit lands about 2.5 pt right of centre (the 38 pt exercise circles are big enough not to show it). Enlarging the circle only halves the error and shrinking the digit does nothing. The API has no padding field (`indentStart`/`indentEnd` do nothing here), so the fix is in the editor: select the circle, Format options → Text fitting → Padding, set Top, Bottom, Left and Right to 0. Mechanics that work: open the slide by URL, click the circle twice (the first click selects its group, the second the circle), click "Format options" in the toolbar, expand Text fitting, then per field triple-click, type `0`, Enter, and wait 2 s before the next field or the value does not commit; deselect by clicking the grey canvas above the slide (never the slide itself: a Page Down with a text box selected types "Page_Down" into it). Shift-click selects whole groups, so a multi-selection would zero the text boxes' padding too; do one circle at a time. For circles that are not inside grouped builds, copy-pasting one fixed circle over the others is quicker. When building new small numbered circles, put the digit in its own text box 40 pt wide centred over an empty ellipse instead of inside it, so the default padding stays symmetric and nothing needs the editor. Check with `python3 circle_check.py <deckId> [slides]` (in this folder), which measures the digit's offset from each circle's centre on the thumbnails; under 1 px is centred.
- **Putting a local image on a slide without making it public (macOS):** open the slide in Chrome first, then copy the file to the clipboard (`osascript -e 'set the clipboard to (read (POSIX file "/path/to/image.png") as «class PNGf»)'`), click an empty part of the canvas, wait a second, press Cmd+V, then set its exact position and size through the API with `Builder.place`. Setting the clipboard before the page loads fails.

## 8. Miro frames through the browser; Lucidspark

Load your browser tools, navigate to the board, wait until `typeof miro !== 'undefined'`, run `miro_runner.js` in the page (defines `window.CH` with the runner and an empty `CH.F`), then run your frame spec (adds `CH.F.<name>`; the shape and a short example are at the bottom of the runner). Write frames for the team's own product, not for the sample companies used in the slide exercise: the frame is where teams apply the concept to their real work. Specs are 2600x1500 board units unless they set `w`/`h`.

Run it in this order, one call at a time:

1. `CH.frames()` to see what exists, then `CH.emptyRow(y)` for the row you plan to use. Prompters rearrange frames after a build, so put a new frame at the end of the current row (record the layout in the project notes), not at the spec's default position.
2. `CH.frame(name, x, y)` creates the empty frame and zooms to it.
3. `CH.create(name, 25)` repeatedly until `i == total`. Creation is fast (about 0.2 s per item) when there is no `setTimeout` in the loop.
4. Set the viewport so the WHOLE frame is on screen (`miro.board.viewport.set({viewport:{x,y,width,height}})` wider than the frame), reset `CH.S[name].j = 0; CH.busy = false` if a call timed out, then `CH.attach(name, 12)` repeatedly until `j == total`. Attaching costs one to five seconds per item and fails with "Cannot set item … as a child" while any part of the frame is off screen.
5. `CH.group(name)` if the spec uses `o.g` (shapes that must drag as one, like a colored line on a card).
6. Screenshot and look, then `CH.zoomAll()` for the overview. Reload the board and read the frame's children back to confirm it saved.

Hard-won rules:

- **Browser JavaScript calls usually have a time limit** (about 45 s in common tools). A call that times out on your side keeps running in the page; the `CH.busy` flag stops you from starting a second one on top of it. Keep counts small (25 creates, 12 attaches, 8 if the board is slow).
- **Chrome throttles a background tab.** `setTimeout` waits of 100 ms become a second or more, which is why the runner has no sleeps.
- **Miro drops the connection after roughly a hundred operations in quick succession** ("Reconnecting…"). Items created while disconnected are lost. When it happens: stop, wait a minute, reload the board, re-run the runner and spec, `CH.scan(name, frameId)` to find loose items, and continue attaching. Everything created before the drop survives the reload.
- **`item.sync()` costs about 3 s each**, so get sizes right in the spec rather than fixing them afterwards. Text at 18 to 22 looks tiny in a 2600-wide frame; 22 to 30 reads.
- **Shapes need height ≥ 8.** A 3-unit divider line kills a whole build.
- **`round_rectangle` grows a huge radius at card size;** use `rectangle`.
- **`left_right_arrow` grows huge heads at 1000 wide;** draw a bar plus two rotated triangles.
- **Rectangle stickies are about 0.65 as tall as wide,** so a 640-wide sticky is 420 tall. Use 300 to 420 wide and place two side by side.
- **Big cards: shape first, then text items on top,** so the heading sits at the top of the card instead of centering with the card's own text.
- **No "Team and product name" sticky.** Keep an instruction line that says to copy the frame per team instead. Miro text items are positioned by their centre, so a multi-line question needs its y set to where its middle should be, or it grows upward over the label above it.
- **A "put stickies here" area is a dashed accent-colored drop zone**, not pre-made stickies. **Placeholder labels participants must replace are dashed too.**
- **Sticky banks and dashed areas, not pre-allocated stickies.** Put a card titled "Sticky bank" holding one Miro **sticky stack** (the dispenser pad that hands out a fresh note on every drag) per question, one color each (e.g. a yellow "Possible differentiators" stack and an orange "Only you have" stack), and give each question a dashed drop area (white fill, 3 pt dashed accent border, a short "Drag yellow notes here" label). Do not seed blank stickies inside the answer areas. The Web SDK runner cannot create sticky stacks, so build the frame with the runner (its bank holds blank stickies as a placeholder), then swap them for stacks with a Miro connector that can write SVG-style canvas updates, if you have one: mark the placeholder stickies deleted and add `<rect data-type="sticky-stack" data-title="…" data-color="light_yellow" data-shape="rectangle" data-content="" …/>`. A stack renders at a fixed size of about one note (249 x 175 board units for a rectangle stack, whatever box you author), centered in that box, and cannot be resized after creation. Put each question's bank right beside its drop area, which makes such a frame wider (about 3200). Z-order follows creation order and the SDK reports stacks as "unsupported" items: a card created after a stack hides it, so create cards first, or call `miro.board.bringToFront` on the stack. Without a connector that can make stacks, leave the blank-sticky bank and tell the prompter.
- **A reference slide next to a frame:** `miro.board.createImage({url})` with a fresh `getThumbnail` contentUrl works.
- **Teams sit in rows**, so a frame that needs more room goes wider, not taller.
- **Copying frames between boards.** Synthetic Cmd+C / Cmd+V from a browser tool do nothing on a Mac, `document.execCommand('copy')` returns false, and Miro's CSP blocks `fetch` to a localhost server, so: select the frames with `miro.board.select({id:[...]})`, dispatch `new ClipboardEvent('copy', {clipboardData: new DataTransfer()})` on `document.activeElement` and read the DataTransfer's `text/plain` and `text/html` back (Miro fills them), stash them in `localStorage`, open the target board, rebuild a DataTransfer and dispatch a `paste` ClipboardEvent the same way. That copies frames exactly. If the source frames carry another team's answers (a class board, say), rebuild from your specs for a new client board instead, and pass the runner and specs as the JavaScript tool's own text (one call), since pasting and fetching code into the page both fail.
- **Attach in a second pass, slowly.** A fast attach loop can report success but leave half of the later frames' items loose; resetting `CH.S[name].j = 0` and attaching again with the frame on screen and a 1.5 s pause after setting the viewport fixes it. Reload and count `childrenIds` per frame before calling it done.

**Lucidspark.** No SDK in the page and usually no API token. What works: generate a draw.io file (`<mxfile>` with the `<diagram>` body deflate-compressed and base64, exactly as diagrams.net exports; an uncompressed body imports as a single empty box). `lucid_drawio.py` in this folder does it: run `SCALE=2.4 python3 lucid_drawio.py` and it writes `exercise_frame.drawio`; replace its EXAMPLE CONTENT section (an assumptions-mapping frame) with your own. Import it through the board's ≡ menu → Import documents (creates a separate Lucidchart doc), open that doc, Cmd+A, Cmd+C, then Cmd+V on the Lucidspark board with the mouse over empty canvas, then right-click → Add Frame around selection. Scale the geometry and font sizes in the draw.io file (2.4x matches a board whose frames are about 6200 units wide); resizing the pasted group in Lucid scales shapes but not text. Images: a draw.io image cell with a data URI imports as a broken placeholder; use the left toolbar Import → Images, which exposes a real `<input type=file>` for a file-upload tool, then move and shift-drag the image. The canvas does not repaint while another tab is in front, so keep the board tab active. Zoom with the zoom buttons; Cmd+scroll does nothing. Copying from Miro and pasting onto Lucid also works for simple shapes; fix fonts and sizes afterwards.

## 9. How to report back

Short, specific, and honest, in the prompter's voice. The shape that works:

- A link to the changed slide or frame (`…/edit#slide=id.<objectId>` opens a slide directly).
- What changed, before and after, including wording edits.
- **Current slide numbers** for everything you touched, since insertions shift them.
- A "things to check" list: the examples you invented, wording that is yours, anything you could not see (cells under reveal covers, emoji), font sizes that dropped, any slide close to the footer, and builds you added or could not re-check.
- Which content is general knowledge rather than fact, naming the items you are least sure of.

Do not ask before acting on a clear request; act, render, report. Ask only when the request is ambiguous about scope (which deck, sample companies or the team's product) and even then say what you assumed and carry on with the rest. Report outcomes faithfully: if something was not rendered after the last change, say so.

## 10. Calibration (extend as you learn)

- Verified across many decks and boards: the render-three-ways loop (§3), the build routine in the Motion panel (§7), the Miro runner's create-then-attach passes (§8), and the draw.io import into Lucidspark.
- The Google Slides editor's DOM (class names such as `punch-sidebar-tile-type-select`, button positions) changes without notice; if a selector stops matching, find the new one with a screenshot and update §7.
- Record new gotchas here with the date, so the next run starts smarter.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
