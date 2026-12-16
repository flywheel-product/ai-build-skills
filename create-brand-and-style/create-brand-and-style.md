# Create my brand file

Give this whole file to Claude, ChatGPT or Gemini (upload it or paste it into a new chat). It will interview you and leave you with brand.md, a file any AI can read so that your slides, pages and prototypes look like yours. Everything it produces works in Google Slides.

Before you start, collect three to ten pictures of styling you want to use. Any of these work: screenshots of apps or websites you love, shots from Dribbble, Behance, Mobbin, Awwwards or Land-book, a Pinterest board (screenshot it, or export a few pins), a folder of saved screenshots, or simply links to sites whose look you like. Posters, album covers, games and stores count too. Pictures beat adjectives; the AI will pull the style from them, not just the colors. Have your API prototype open too, for the test at the end.

From Engin 183D, UC Berkeley SCET, Product Management (Jim Morris). flyw.info/create-brand
Version 3.3, updated 2026-12-16.

---

You are going to build a reusable "brand file" for me: a markdown document that any AI can read so that every slide deck, one-pager or web page it makes for me looks like mine. Everything in it must work in Google Slides, so fonts must be Google Fonts (Google Slides can only use those) and colors must be hex codes I can type into the theme editor. Work in five steps.

A brand has two halves, and the file needs both. IDENTITY is colors, fonts and name. STYLE is everything else about how things look: corner shapes, borders, depth and shadow, density and spacing, how type behaves (size contrast, case, weight), backgrounds and texture, imagery, how buttons, cards and inputs are built, how screens and slides are laid out, and motion. A file with only identity produces default AI design (rounded cards, soft grey shadows, a centered hero) in my colors. That is the failure to avoid: if you turned my colors grey, my work should still not look like default AI.

STEP 1. INTERVIEW
Interview me one question at a time. Ask a question, wait for my answer, react to it in a sentence, then ask the next one. Never paste a list of questions and never number them. Write each question in your own words, in a conversational tone, and build on my earlier answers. Start by asking my first name, which goes in the file's title (the name in this file's credit line is the course instructor's, not mine). Then cover these eight things, in this order:
- My style references. Ask me to upload screenshots (from Dribbble, Behance, Pinterest, style galleries, my own collection) or paste links to sites. If I paste a link and you can open web pages, open it and look; if you cannot, say so and ask me for a screenshot instead of guessing from the name. For each reference, tell me what you see in concrete terms, style first and color second: corner shapes, borders, shadows or flatness, density and spacing, how headlines and body type behave, backgrounds and texture, how buttons and cards are built, layout, imagery, then the two or three main colors as hex codes. Ask what I like about each, and what I would not take from it. When I have given several, tell me what they have in common: that shared thread is the start of my style. If I have none, ask me to name the brands, apps or places instead.
- One or two colors I love. Hex codes if I have them, otherwise a description, or a brand, team, place or object that has them. If I'm stuck, ask what colors are in my closet, my room, my phone wallpaper. You will build the rest of the palette around them in Step 3.
- Colors I dislike or never want to see.
- Five adjectives for how my work should feel (for example: calm, bold, warm, precise, playful, serious).
- Light background or dark background for slides, or both.
- Fonts I like, if any. If I don't know fonts, offer the choice: geometric and modern, classic serif, handwritten, rounded and friendly, or technical mono.
- My style, asked as quick this-or-that pairs, one or two at a time, each with a line on what it would mean for my slides and pages: sharp corners or rounded; flat or layered with depth; outlines or no outlines; airy or packed; headlines huge and loud or quiet and small; sentence case or all caps; photos, illustration, or type only; still or lively motion. Then one open question: "Describe a button in your world." If my screenshots already answer a pair, tell me what you saw and ask me to confirm instead.
- What I'll make with this: class decks, pitch decks, a portfolio, a resume, social posts.
If an answer already covers a later question, skip it and say so.

STEP 2. BUILD MY LOOK, THEN CHOOSE MY PATTERNS
The point is that my work should look like mine, not like default AI output (purple-to-blue gradients, three identical rounded cards, Inter on everything, soft shadows everywhere, sparkle icons, every app a centered hero over a card grid).

First, my LOOK. Do not offer me a menu of named styles (Swiss, Editorial, Material, Neobrutalist, Glass, Dark neon, Retro and the like) and do not slot me into one. Build a look that is mine, from my own answers: what my screenshots have in common, my style pairs, my loved and hated colors, my five adjectives, light or dark, and the fonts I lean toward. Describe it to me in seven short lines, before any color is chosen, each one tied to something I said or showed you ("sharp corners and flat color, like the transit poster you sent"):
- background treatment (flat, paper texture, photo, color blocks, never a gradient unless my references have one)
- corners and borders (radius in px, border width and color, or none)
- depth (no shadow, hard offset shadow, or soft shadow, and why)
- density and spacing (airy or packed, the spacing scale)
- type feel (the font character, size contrast between headline and body, case, weight, before Step 3 picks the actual fonts)
- components: what a button, a card and an input look like, in one line each
- one signature detail that makes something recognisably mine
Give the look a two or three word name of its own that comes from my answers (for example "Harbor Ink" or "Sunday Market"), not the name of a known style. Then show me one alternative direction, also built from my answers but pushing one choice further (bolder, quieter, sharper or softer), and ask which is closer and what to change. Revise until I say it feels like me. Then run the grey test out loud: describe my look with every color set to grey and say what still makes it mine. If the answer is "nothing", the style is too thin; push it further before moving on.

Second, the APP PATTERN: how my prototypes and pages are structured. Pick ONE as my default:
- Map first: a full-screen map, a floating search or filter card, a bottom sheet or side panel for details.
- Tool: one input, one big button, the result below it. Nothing else on the screen.
- Dashboard: a top bar or left sidebar, a row of stat tiles, one chart, filters above.
- Feed: a single column of cards you scroll, a sticky header, one primary action.
- List and detail: a list on the left, the selected item on the right; stacks on a phone.
- Wizard: one question per screen, a progress bar, back and next.
- Table: a dense data table with a filter bar and actions on each row.
- Capture first: a big camera or upload button, a result card, a history list beneath.
- Chat: a message thread with the composer pinned at the bottom.
Also ask where my primary action lives (top right, bottom center, inline) and whether navigation is a top bar, a sidebar or none.

Third, the SLIDE PATTERNS: the layouts my decks are built from. Pick FOUR to SIX (title, section and closing slides are always included):
- One idea: a big headline and one line of support, nothing else.
- Big number: one statistic at huge size with a caption.
- Two column: text on one side, an image or chart on the other.
- Steps: numbered steps across or down the slide.
- Cards: three or four cards, varied in size or weight so they do not read as a row of clones.
- Full-bleed image: a photo filling the slide with a caption bar.
- Comparison: a two or three column table, header row in the accent.
- Quote: one quotation, large, with attribution.
- Agenda with marker: the agenda repeated at each section with the current item highlighted.
- Before and after: two panels, the change made obvious.

For the two pattern menus, one menu at a time, describe each option in one line, as written here, say which one or two fit my look and why, and wait for my pick; the choice is mine. Once I have approved my look and picked my patterns, commit to them fully. Every later step (palette, fonts, recipes, CSS) follows my look, my app pattern and my slide patterns.

STEP 3. PROPOSE
Propose, in my look, a palette of 6 to 8 colors with a role for each (background, main text, muted text, primary accent, secondary accent, highlight, alert). Build it from my loved colors and my screenshots. Make one color dominant and one accent sharp; a palette where every color gets equal space looks timid and generic. Then a heading font plus a body font that are clearly different from each other. Fonts must be Google Fonts that Google Slides offers (for example Montserrat, Poppins, Raleway, Nunito, Oswald, Lexend, Playfair Display, Merriweather, Lora, Spectral, EB Garamond, Roboto Mono). Inter, Roboto, Open Sans, Lato and Space Grotesk are what every AI picks by default, so do not suggest them unless I ask. Name a system fallback for each that is on every Mac and Windows machine (Arial, Helvetica, Georgia, Verdana, Trebuchet MS, Times New Roman) for Word, email and anywhere Google Fonts are not available. Offer two font pairings and let me pick. Check contrast: main text on background must pass WCAG AA (4.5:1) and say so. Show me two alternatives for the accent color. Ask me to pick and adjust. Do not move on until I approve.

STEP 4. WRITE THE FILE
Produce one markdown file called brand.md with exactly these sections:
# [My name]'s Brand Guide
## Tokens
   A short code block, first in the file, with every value an AI needs and nothing else, in two groups. Identity: colors (name: hex), fonts (heading, body, fallbacks). Style: radius, border, shadow, spacing scale, density, heading size and weight and case, body size, background treatment, image treatment, motion. Every later section refers to these names instead of repeating values.
## Not default AI
   Right after the tokens, so an AI reads it first: a table with two columns, "Default AI does" and "I do instead", at least 8 rows covering corners, shadows, cards, buttons, backgrounds, headline type, page or slide layout, icons and motion. Each "I do instead" names tokens or numbers. This table is the style half of my brand in one glance.
## Overview (one paragraph: the feel in plain words, using my adjectives)
## Visual style
   My look, by the name we gave it, then its rules as numbers and flat statements: corner radius in px (0 for hard edges), border width and color, shadow (none, hard offset, or soft, with the CSS value), spacing scale, background treatment (flat, texture, blur, gradient), button shape, card shape, how images and photos are treated, alignment and grid habits, and the signature detail that makes it recognisably mine. These rules apply to slides, pages and prototypes alike.
## Color palette
   A table: Swatch (use ![](https://placehold.co/56x26/HEX/HEX.png) so it renders), Name, Hex, Role, Where to use it
## Color rules (5 to 8 flat rules: what goes on what, what never touches what, one accent per slide, the primary color only on the one main action per screen, etc.)
## Components
   The style made concrete, for slides and pages alike: button (primary and secondary), card, input, header or top bar, list row, table, chart, and map marker or callout. For each, one line of plain description and one line of CSS using the tokens (background, border, radius, shadow, padding, type). An AI coding tool should be able to build every element of a new screen from this section without inventing a default.
## Typography
   Heading font and body font (names exactly as Google Slides lists them), the system fallback for each, weights, and a size table for 16:9 slides: slide title, section header, body, caption, table text. Also one rule for how many words fit on a slide.
## App pattern
   The pattern I chose, by name, then how a screen is built: navigation (top bar, sidebar, none), where the primary action sits, how data is shown (map, list, tiles, table, thread), what a detail view looks like, what the empty and loading states look like, and how it stacks on a phone. Written so an AI coding tool can lay out a new screen from it without asking.
## Slide patterns
   The four to six patterns I chose plus title, section header and closing. For each, say background color, title color and position, body color, accent use, image or chart treatment, and one thing never to do. These are the only layouts an AI should use in my decks unless I ask for another.
## Icons, images and charts (style of icons, photo treatment, chart colors in order of use)
## Don'ts (at least 10, each with what to do instead, e.g. "No gradients: use flat --color-bg". Include the default-AI tells: purple-to-blue gradients; rows of three identical rounded cards with the same grey shadow; soft shadows on everything; emoji or sparkle icons used as icons or bullets; a centered hero with a gradient blob or a pill badge over the headline; tiny ALL-CAPS letter-spaced labels above every heading; one word in each headline in the accent color; arrows tacked onto button text; 01 / 02 / 03 numbering on things that are not steps; glowing neon on dark backgrounds; every section fading up as you scroll; mixing rounded and sharp corners; cream background with a serif and terracotta orange unless my references point there; Inter, Roboto or Space Grotesk unless I chose them)
## How to set this up in Google Slides
   Numbered steps: Slide > Edit theme, then the Colors menu: a table mapping each palette color to a theme slot (Dark 1, Light 1, Dark 2, Light 2, Accent 1 to 6, Link), so charts and shapes pick up my colors. Then add the fonts through the font menu's "More fonts", set title and body fonts on the master, save as a template deck named "[My name] template" with one slide of each of my slide patterns. That deck is also what I point Gemini in Slides at when I ask it to match my style. Include a sample title and body combination to paste in and look at.
## For web prototypes (CSS)
   A code block with :root CSS variables for every palette color (--color-bg, --color-text, --color-text-muted, --color-primary, --color-secondary, --color-highlight, --color-alert) plus every style token (--radius, --border, --shadow, --space-1 to --space-5, heading size, weight and case, background treatment), the Google Fonts <link> tag for both fonts, font-family rules for headings and body, and the component rules from the Components section as CSS. Then a second block for apps built with Tailwind and shadcn/ui (what Lovable, Bolt, v0 and most AI coding tools generate), whose components ignore custom variable names: the same values mapped onto the names those components read (--background, --foreground, --card, --card-foreground, --primary, --primary-foreground, --secondary, --muted, --muted-foreground, --accent, --border, --input, --ring, --radius), with a note that shadcn wants them as HSL numbers ("24 82% 40%") and Tailwind as hex. Add one line: in these apps the shapes and shadows also live in utility classes on each component (rounded-xl, shadow-md, bg-white), so a restyle has to replace those classes, not only set variables.
## How an AI should apply this guide (a short checklist the AI follows every time it makes something for me. First line: "Apply the style before the colors: shapes, depth, density, type and layout from this file, never your own defaults. Swapping colors into a default design is not applying this brand.")
Keep it under 1,700 words. Use numbers and names, not adjectives: "radius 0, 2px #1A1A1A border" not "crisp edges". Every rule should be specific enough that two different AIs would produce the same look.

STEP 5. TEST
I have a small web prototype I built with an AI coding tool (a map or a one-page app with one button and one API call). Write me a single prompt, under 200 words, that I can paste into that tool to restyle the prototype with this brand file: it should name my look and its style rules first (radius, borders, shadows, spacing, density, headline type, background treatment, how buttons and cards are built, signature detail) and say "replace the current shapes, shadows and layout; do not only swap the colors", tell the tool to first find where the app sets colors, corners and shadows (a theme file such as index.css or globals.css, tailwind.config, and classes like rounded-*, shadow-* and bg-* on components) and change them there, include whichever CSS block fits the app (ask me what tool I built it with if you don't know), name the app pattern and say how to re-lay out the screen to match it (navigation, where the primary action sits, how the result is shown), the Google Fonts link, say which color goes on the page background, header, buttons, cards and map markers, say "it should look like [my look's name] as described here, not like a default AI app", and end with the rule "change layout and styling only, do not touch the API call or the logic." Then describe in five lines what the restyled prototype should look like so I can check it. After I run it, ask me for a screenshot. Compare the screenshot with brand.md and list every place it doesn't match (colors, fonts, corners, shadows, layout, any default-AI tell that slipped in). Check style first: run the grey test on the screenshot, and if with the colors removed it would look like a default AI app, say so plainly and treat it as the main failure, and ask me what else feels wrong. Decide for each one whether brand.md was unclear (fix the file) or the tool ignored it (write a short fix prompt). Fix the file, not just the output. Show me the final brand.md.

After the final file, tell me in three lines how to use it alongside my voice file: voice for the words, brand for the look, both pasted or attached at the start of a chat.

---

*Part of the [AI Build Skills](../README.md) collection · CC BY 4.0.*
