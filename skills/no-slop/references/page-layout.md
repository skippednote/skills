# Page layout: how every document looks

Start from `assets/doc-template.html`. Copy it, replace every `{{...}}`, and delete the blocks you do not use. Keep its stylesheet as it is: every document the skill produces should look like it came from the same careful hand, the way a team's decks share one template.

## Why the page layout matters

The same content reads as considered or as a dump depending on how it is set. A good page gives the reader a hierarchy before they read a word: a lead that is larger than the body, a diagram that carries the structure, short sections under claim headings, and reference material folded away. That is the visual form of the budget and the two layers. A wall of equal-weight paragraphs, tables and code spans tells the reader "this was not edited" even when every sentence is fine.

## Rules

- **The body is the budget.** Everything above `<details class="appendix">` is what every reader reads; keep it within the budget from SKILL.md phase 0. The appendix is closed by default and prints on its own page.
- **Lead.** One paragraph in `class="lead"`: the problem in two sentences, then the proposal or answer. A reader who stops there has the point.
- **Visuals by shape** (SKILL.md phase 0 table). All are inline SVG, width 760 in the viewBox, plain shapes, text at 13 or larger, colours from the CSS variables (`var(--ink)`, `var(--quiet)`, `var(--rule)`, `var(--accent)`), the accent on only the one thing that matters. Never a Mermaid or other code block that the browser shows as text.
  - **Static diagram** (`<figure>` + caption) for structure.
  - **Stepped figure** (`<figure class="stepper">`, in the template) for anything that happens over time: a request's path, a burst hitting a service, a failure and its recovery, before/after. Write the beat table in your notes first (click, what appears, bottom line), following `references/motion.md`: start almost empty, one new thing per click, end on the payoff. Each step's caption is one short sentence. Elements carry `data-step="n"` (appear at click n and stay) or `data-only="n"` (shown only at click n, for rings and highlights). The template's script handles clicks, arrow keys, the step counter, reduced motion and print (all steps shown).
  - **Chart** for four or more numbers: horizontal bars drawn in SVG, values labelled at the bar's end, one accent bar at most, units in the caption. Do not repeat the same numbers in a table.
- For a side-by-side comparison inside a stepped figure (without vs with), draw both halves in one SVG and step through them together, so the reader sees the difference in one place.
- **Claim headings.** Each `<h2>` states what the section shows ("Each diver can read only their own record"), not its topic ("Security").
- **Decisions** use the `.decision` block: the decision as a heading, the reason in one or two sentences, and one `Rejected:` line.
- **Tables** for things people compare or look up (what changes for whom, To agree). Wrap them in `.table-wrap` so they scroll on a phone instead of breaking the page.
- **Code formatting** only for what a reader types or searches for. File paths, commit hashes and tickets go in the appendix's Sources list.
- **No scaffolding.** No `{{` left, no `[verify]` or `[proposed]` in the body, no editor notes in comments that matter. Open values go in the To agree table.
- **Check it renders.** If you have a browser or headless Chrome, open the page at desktop and phone width and look at it: the diagram's labels fit their boxes, nothing overflows, the appendix folds.

Run the linter on the HTML file with the budget: `slop_lint.py --budget <words> page.html`. It measures the body (above the appendix) separately.
