# Animations, animated diagrams and explainer videos

Animation is worth building when the idea is a sequence, a cause and effect, or a build-up. Done badly it is the visual version of slop: movement for its own sake. Think of reverb in music production: a little adds depth, too much makes everything muddy.

## Write the beat table first

Before any code or storyboard frames, write this table and show it:

| Click | What happens on screen | Bottom line |
|---|---|---|
| Start | The minimal starting state (empty bars, a blank chart, one box) | (none) |
| 1 | Exactly one new thing appears or changes | The one thing the viewer can now know, 8 words or fewer |
| ... | ... | ... |
| Last | Highlights clear; the full picture stays | The payoff word or phrase |

Rules for the table:

- **Each beat adds exactly one new thing the viewer can know.** If a beat's bottom line needs "and", split it.
- **The bottom lines form a run.** Read top to bottom, they should build ("you can know every call / you can know every I/O / you can know how long Stripe made you wait / ...") and land on the payoff, which can then be named ("hyperobservability").
- **Start minimal.** The first frame should be almost empty, so that everything after it is visibly new.
- **Direct attention, then release it.** Ring or highlight the thing that matters in this beat; remove rings at the end so the viewer is left with the whole picture.

## Motion rules

- One variable changes per beat. Layout stays stable; objects never jump to make room.
- Consistent, quick timing: 200-400ms, ease-out. No bounces, spins, or typewriter effects unless they mean something.
- Motion carries meaning: growth means more, movement along a path means flow, fading means removal. If you cannot say what a motion means, cut it.
- Colour carries meaning, and only one: for example amber marks I/O and red marks a failure. Do not decorate with colour.
- Respect `prefers-reduced-motion`: jump to each beat's end state.

## Explainer videos and video scripts

Add a narration column to the beat table: `| Scene | On screen | Narration | Seconds |`.

- Narration says what the picture cannot. If the picture shows "41 alerts", the narrator does not say "41 alerts"; they say why it matters.
- 130-150 spoken words per minute. A 90-second video is about 200 words of narration in total. Count them: the budget applies to the narration only, never to the on-screen directions, so run the linter on the script without `--budget` and count the narration column yourself (a few lines of Python that pull that column out).
- One idea per scene. Write narration in sentences a person would say out loud: short, contractions allowed, no list-reading.
- Define each term the first time the audience meets it, or do not use it.
- The last scene states the outcome for the viewer, not a slogan.

## Building it

- For web delivery, a single HTML file with inline SVG and a step state machine (`data-step` attributes, arrow keys or click to advance, CSS transitions) is enough and easy to iterate.
- Draw diagrams with real labels from the domain (real service names, real field names), not "Service A".
- If you have a browser or screenshot tool, capture each beat and look at it. Check that each beat adds exactly one thing.
