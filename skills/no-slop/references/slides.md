# Slides and talks

## What a good deck is

The talk carries the words; the slide carries one beat. A slide that can be read without the speaker competes with the speaker. When a slide has almost no words, there is almost nowhere for an AI-ism to hide.

## Rules

- **One beat per slide.** The headline is a claim in plain words. If you need "and" in the headline, it is two slides.
- **Word budget.** Aim for 12 or fewer words on a content slide, excluding diagram labels and code. Title, section and payoff slides can have three. Everything else goes in speaker notes.
- **Every element earns its place.** No decorative icons, no stock imagery, no logo on every slide, no agenda slide, no "Key takeaways" slide of five bullets, no progress bars, no template chrome. A footer, if any, is one small line. This applies to the slide template itself: if the template adds something that does not help a specific slide, remove it from the template.
- **No bullet lists as content.** If you have a list, it is a diagram, a table, or several slides.
- **Evidence over assertion.** A screenshot of the real tweet, the real trace, the real diff or the real number on a chart persuades; a sentence claiming the same thing does not. When the word budget leaves a slide as a bare sentence, ask whether an artifact could carry it instead (the failing test output, the alert itself, the before/after). Label any made-up example data "illustrative" on the slide.
- **Vary the visual weight.** A deck where every slide has the same density is flat. The peak of the story (the 2am page, the number that changed) gets the starkest slide in the deck: one huge number, one dark slide, one line. Quiet slides around it make it land.
- **One recurring image.** Pick one visual metaphor (a wheel, a conveyor belt, a receipt) and return to it: at the title, in the middle when the argument turns, and at the close. The callback gives the talk its shape. Do not introduce a second metaphor.
- **Build, don't dump.** Complex diagrams appear piece by piece across clicks. Write the beat table first (see `motion.md`).
- **The title test.** Read only the slide headlines in order. They must tell the whole story and answer the talk title. Put the headline list at the top of your outline file so you can check this.

## Variants

When asked for a deck, plan 2-5 variant plots (same thesis, different story) before building. Each variant gets a title slide and a one-sentence lowercase logline. For a deck you build in HTML, an `index.html` gallery that shows each variant's title slide with its logline and an "open" link is a good way to let the human choose. Build the recommended variant fully; the others can stay at outline level unless asked.

## Building in HTML

Plain HTML, CSS and a little JavaScript is enough, and it iterates faster than any slide tool. Expect to refactor the animation code once or twice until transitions are smooth.

- One `deck.html` (plus optional `deck.css`, `deck.js`). Arrow keys and space to move, `N` toggles speaker notes, the URL hash tracks the slide.
- Each slide is a `<section class="slide">` with its notes in `<aside class="notes">`. Build steps use `data-step="n"` on elements, revealed in order before advancing to the next slide.
- One shared tokens block (`:root { --ink; --paper; --accent; ... }`) with at most one accent colour plus one warning colour. Sub-agents use the tokens and never hard-code colours.
- Diagrams are inline SVG so they can animate step by step. A hand-drawn look (an Excalidraw-like hand font such as "Excalifont"/"Virgil", or "Kalam"/"Caveat" from Google Fonts, thin uneven strokes) reads as made by a person and stays readable on a projector. Keep text large (32px minimum on a 1920x1080 slide).
- Speaker notes are written the way the speaker talks, in short sentences. They are where the words live, so they must be enough to give the talk at its booked length: about 130 words per spoken minute, minus time for demos, questions and audience interaction. Fewer words on the slide means more in the notes, not fewer overall. Where a story belongs in the speaker's own voice, still write a plain version they can rephrase; an empty gap leaves them nothing to rehearse from.

## Before you hand it over

- Run `slop_lint.py deck.html`; it reports words per slide and flags.
- If you have a browser tool, open the deck and click through every step once. Check nothing overlaps and the build order makes sense.
- For anything published, strip speaker notes, hidden slides and internal material from the public bundle.
