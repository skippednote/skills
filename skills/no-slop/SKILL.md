---
name: no-slop
description: Turn raw thinking (notes, braindumps, transcripts, links, specs) into writing, slide decks, animated explainers, video scripts and engineering design docs that read as deliberate human work, not AI slop. Use this whenever the user asks to write, draft, outline or polish anything meant for other people to read or watch - a talk, presentation, slide deck, animation, explainer video, blog post, announcement, design doc, RFC, proposal, how-to, email - and especially when they hand over a pile of material and say "turn this into X". Also use it when they ask to de-slop, tighten, or make text sound less like AI wrote it.
---

# No slop

Slop has two causes: **the AI chose the ideas**, and **the AI chose the words**. Everything below exists to prevent one or the other. Your job is to do what AI is unusually good at (going wide, joining ideas, digging up the facts behind a story, producing many versions, building visuals, deleting words) while leaving the human in charge of direction and voice.

A useful mental model: a reader who knows the author will read every word. Write for that reader. If they would wince at a sentence, it is slop, however polished it looks.

## The workflow

Work through these phases in order. Small jobs (a two-paragraph email) can compress phases 1-5 into a minute of thought, but do not skip phase 0 or phase 7.

### 0. Pin audience and medium

Answer, from the request or by asking:

- **If it goes to several audiences, who is the least technical reader?** When a piece goes to, say, engineering, support and finance, write every sentence for that reader. Translate each term they would not use ("rolled back to the previous version", not "rolled back"; "re-created the invoices", not "backfilled"), or cut it. A translation says what the thing is; it never adds what the thing is for, how often it runs or what it prevents unless the input says so ("a preview environment for each pull request", not "…so you can check a change before it merges"). An explanatory clause is still a claim. Say each fact once; do not tell the same cause in prose and again in a table.
- **Who reads it, and do they know the author?** A broad audience that has never met the author judges the author by the prose; an internal team that knows them judges the content. The broader the audience, the more of the final wording must be the human's own. For a public blog post or launch announcement you still help fully, but you hand back clearly marked lines that need their voice (see `references/prose.md`).
- **What should the reader be able to do or believe afterwards?** One sentence. This becomes the test for every section.
- **What form does each idea need?** People are visual, and diagrams, click-through animations and charts are now cheap to make, so choose the form from the shape of each idea, not from the kind of document that was asked for. Nobody has to ask for a visual; a document request is a request for the clearest document. Go through the outline and give every idea the form its shape calls for:

  | The idea's shape | Its form |
  |---|---|
  | Behaviour over time, cause and effect, before/after, what happens under load or failure | A **stepped visual** (click to advance), planned as a beat table first (`references/motion.md`) |
  | A sequence of steps or a request's path through a system | A **stepper** over the diagram, one step per click |
  | Four or more numbers to compare, or a value over time | A **chart** |
  | How parts fit together | A **static diagram** |
  | An argument, a decision, a reason | Prose |

  Moderation still applies: each visual must show something the prose cannot, and a piece rarely needs more than three. Visuals do not count against the word budget; they usually replace words. In a format that cannot carry them (Markdown for a repo, plain text for Slack), describe the visual you would make in your handover instead.
- **One medium, one standard.** Anything people read on a screen (a document, report, proposal, design doc, explainer, deck) is a designed HTML page built from this skill's template (`assets/doc-template.html` for documents, `references/slides.md` for decks), so every piece gets the same typography, whitespace, drawn diagrams and hierarchy. A rich-text editor gives every paragraph, table and code span the same weight, which makes dense content look denser; the layout is part of the anti-slop work, not decoration. Use another format only when the destination requires it: Markdown for a doc that must live in a repo or wiki, plain text for Slack, email or a form. The principles (budget, two layers, claim headings, clean copy) do not change with the format.
- **What is the budget?** Decide how long the reader will spend, and turn that into a word budget before you write anything. Slides and scripts get their budget from the medium; prose has none unless you set one, and without one every true, verified, relevant fact finds its way in and the piece becomes a wall. Defaults (the body, the part every reader reads):

  | Piece | Reader's time | Body budget |
  |---|---|---|
  | Slack message | 15 seconds | 60 words |
  | Email, status update, incident summary | 1 minute | 250 words |
  | Blog post, announcement, essay | 3-4 minutes | 800 words |
  | Design doc, RFC, architecture doc, proposal | 5 minutes | 1,000 words, plus an appendix of up to 1,000 that most readers skip |
  | Form field (abstract, bio) | n/a | the form's limit, minus 10% |

  State the budget in your working notes. Go over it only when the reader would ask for more, and say so in your handover.

If you can ask, ask only what you cannot infer, in one batch. If you cannot ask (batch job, sub-agent), proceed on your best reading and state the assumptions in one or two lines in your reply, not in the deliverable.

### 1. Go wide before deep: build the concept bank

Do not take the first good idea and build the whole piece around it. That is the single most common way AI writing goes generic: give a model one idea and it faithfully follows that one idea. Seed the context with breadth instead, so you can see joins the author has not seen.

Write `CONCEPTS.md` (or a section of your working notes) containing:

- **Raw items**: every idea, story, number, quote, screenshot description and half-thought from the input, one line each, with where it came from. Keep the disjoint ones; the odd item is often the best story.
- **Threads**: 3 or more candidate through-lines, each joining several raw items. Joining ideas is AI's strength, so propose joins the author probably did not write down.

**Breadth is for choosing, not for including.** The concept bank is wide so that you can pick the few items that carry the piece. The deliverable is narrow. When the sources are large (several repos, long transcripts, a pile of docs), you will verify far more true facts than the budget holds; that is the point, not a problem. Most of them stay in the concept bank. More sources should make the piece better chosen, never longer.

### 2. Back every story with something real

Humans want a story, the story must make sense, and the reader must learn something. A story is only worth telling if it has an anchor: a number, a named event, a date, a real artifact (a tweet, a trace, a code snippet, a screenshot).

- Use the numbers and facts in the input. If a thread needs a fact the input does not contain, find it with a tool you have and cite the source, or leave it out of the deliverable and list it under **Verify** in your handover (phase 8). **Never invent a statistic, quote, customer, date or benchmark.** Fabricated specifics are the worst kind of slop because they look like evidence.
- **Story details are facts too.** The urge to make an example vivid produces the subtlest inventions: the weekday something merged, "a day later", "the smaller change", "ten seconds of work", what someone said at a meeting. A reader cannot tell which details came from the author and which from you. Tell the story with the details the input gives; it is almost always vivid enough. Speaker notes are no exception: stage directions ("pause", "ask for hands") are fine, invented events are not.
- **Secondary sources are claims, not facts.** Docs, notes, tickets and READMEs describing a system go stale. Before repeating a count, a list or a behaviour they state ("the eight calls", "the cap is 4"), check it against the primary source (the code, the data, the config) when you can reach it. Where they disagree, the primary source wins everywhere in the piece, and the disagreement goes in your handover once.
- **Name the snapshot.** When a piece describes a running system (a code review, an audit, an architecture of what exists), say what was examined, at the top where the reader sees it: the branch or release, the commit, the date. Prefer the shipped version (the release tag or main) over a working branch, and say so if you could not reach it. Every finding is a claim about that snapshot.
- **Severity needs exposure.** "This is a risk" persuades nobody; who is exposed, to what, how much and for how long does. Back a severity claim with the exposure facts (how many users or requests, for how long, who can see it, whether it is still valid), from the system's own data where you can read it. If you cannot get them, put them in the To agree table instead of using stronger words.
- **Derived numbers show their working** in the deliverable ("41 pages a week, about 6 a day"), or they stay out. Arithmetic you did silently reads as a new fact.
- Made-up data in a visual (a sample chart, an example trace, a sample config) is fine if it is labelled "illustrative" **in the deliverable itself**, where the audience sees it. A note in your chat reply does not reach the people reading the post or watching the talk.
- **Anticipate the first objection.** Ask what the audience will check or ask first: how does it actually work, is this name already taken, what did others try, does the number survive scrutiny. If you have search or other tools, check it; otherwise put it in your handover. An HN reader will look for an existing project with the same name before reading the second paragraph.

### 3. Taste check each thread

For each thread ask: does this hold up in good faith? The tell is an analogy whose other half you would have to invent. ("This is the Raptor 3 of software" forces "so what is the Mars of software?" If nobody can answer that honestly, drop the analogy.) A model will always produce *an* answer; that answer is the slop. Drop threads that fail, and say in one line why.

### 4. Outline so that the headlines tell the story

The title is the promise. Write the outline as headlines only, each one a **claim**, not a topic ("A startup raised $35M in 2002 to sell unit tests in a box", not "History of testing").

When the piece ranks things (a fix order, a priority list, a recommendation), the body follows that ranking: readers feel severity from the order they meet things in, so a section order that disagrees with your own table undoes it.

Test: read only the headlines, in order. Do they answer the title, cohesively, with nothing missing? If not, fix the outline before writing a single body sentence. Without this step long pieces drift and stop answering their own title.

### 5. Many plots, then choose

AI makes it cheap to try versions you could never afford before. Use that. Produce 2-5 **variant outlines**: same thesis, different plot (a history story, a single running metaphor, a receipt being itemised, a before/after, a live demo). Give each a lowercase one-sentence logline, like "a rocket story: the loop is an engine, and the pipes come out one by one."

Present them side by side and recommend one with a reason. Do not quietly anchor on the first. If you cannot ask the human, pick one, say why in a line, and keep the others in your working notes so they can switch.

For small pieces (an email, a short doc section), two or three alternative openings stand in for full variants.

### 6. Produce for the medium

Read the reference for what you are making before you make it:

| Making | Read |
|---|---|
| Slide decks, talk scripts | `references/slides.md` |
| Animations, animated diagrams, explainer videos, video scripts | `references/motion.md` |
| Design docs, RFCs, architecture docs, proposals, how-to guides, technical docs | `references/design-docs.md` |
| Blog posts, announcements, essays, incident write-ups, reports, emails, Slack messages | `references/prose.md` |

These guides decide **what** goes in. **How it looks** is decided in one place for every piece read on screen: `references/page-layout.md` with `assets/doc-template.html` (decks use `references/slides.md`). Each content guide hands off to it; read it before you build the page.

For big builds you may split the work across sub-agents (for example theme/stylesheet, narrative and beats, custom graphics). Give them one shared `CONCEPTS.md` and one shared stylesheet, so they do not each invent their own colours and story, and put the deletion rule from phase 7 in every brief.

### 7. Delete, then lint

**Less is more, literally.** The chance of an AI-ism appearing scales with the number of words, so the most effective anti-slop edit is deletion. Remove every word, bullet, slide element, decoration and template flourish that does not directly add value. Then remove the next layer.

Deletion has a target: the budget from phase 0. For each section, sentence and table ask "would the reader notice if this were gone?" If not, it goes, however true and well-sourced it is. Correct-but-unneeded detail is the commonest slop in technical writing, because it never trips a phrase check.

Then run the linter on every text deliverable (it accepts `.md`, `.txt`, `.html`), passing the body budget:

```bash
python3 <skill-dir>/scripts/slop_lint.py --budget <words> <file> [<file> ...]
```

It flags the patterns in `references/slop-patterns.md`, density problems (body over budget, code spans scattered through prose, bracket markers, long sentences and paragraphs) and, for HTML decks, words per slide. For a document with an appendix, the body is everything before the first heading named Appendix, Reference or Sources. Fix each flag by rewriting the sentence around a concrete fact or by deleting it. Swapping a flagged word for a synonym keeps the slop and only hides it from the linter. A clean lint is necessary, not sufficient: reread as the reader who knows the author.

### 8. Hand back what the human owns

**The deliverable is clean copy; the handover carries the caveats.** Honesty about gaps must not turn the draft into a checklist. In the deliverable itself:

- No editor-note blocks, assumption comments, "BLOCKER" notes, `[add: ...]` stubs, production notes (word counts, timing estimates) or questions to colleagues. Those go in your reply. Labels the audience needs ("illustrative" on a sample chart) are part of the copy and stay.
- No section made of questions to the author. If a section cannot be written without facts you do not have, write the parts you can and leave one short marker, or cut the section and say so in the handover. (A design doc's "Open questions" section is different: it is addressed to the reviewers and belongs in the doc. Keep it to the questions the reviewers must decide.)
- Inline markers are rare and short: `[verify: launch date]`, not a sentence. A long document carries none in its body: open values go in a "To agree" table, unchecked facts in your handover. Where you can, write around a gap instead (drop the unsupported clause) so the sentence stands on its own.
- Test: could the author send it after filling in a handful of short blanks, without deleting anything? If not, move the scaffolding out.

End your reply (not the deliverable itself) with a short list:

- **Your calls** - choices that belong to the human and that you made provisionally: title, chosen plot, the key phrases that carry the piece.
- **Verify** - every `[verify]` marker and any fact you pulled from outside the input.
- **Your voice** - for broad-audience pieces, the specific lines they should rewrite in their own words.

Keep it to those three lists; do not recap the work.

## Sentence-level rules

These apply in every medium. `references/slop-patterns.md` has the full catalogue with rewrites.

- **Lead with the outcome for the reader**, not the thing that was built. ("Your deploys stop paging you at 2am" beats "We built an alert-routing engine.")
- **Concrete beats abstract.** A number, a name, a code snippet or a real screenshot carries more than any adjective.
- **Plain register.** Google developer documentation style is a good default: second person, present tense, active voice, short common words, one idea per sentence. Models know this style well; say "Google developer docs style" in sub-agent briefs.
- **No stacked metaphors.** At most one image per piece, and keep it if it explains something.
- **No formula rhythms.** No "Faster builds, fewer bugs, happier teams." No "It's not X, it's Y." No question-then-answer reveals ("The result? ..."). No "Here's the thing."
- **Cut the frame.** No "In today's fast-paced world", no "Let's dive in", no "In conclusion". Start with the first thing that matters and stop when you are done.
- **Cite in one place.** File paths, commit hashes, ticket ids and links go in one Sources section at the end, not in running sentences. Inline code formatting is for what the reader will type or search for (a route, a header, a command), and even then sparingly: a paragraph sprinkled with code spans reads as machine output before a word of it is read.
- **Decide in the body.** State the proposal as the proposal. Values still to be agreed go in one "To agree" table (value, proposed, who decides), not as `[proposed: …]` brackets scattered through sentences.
