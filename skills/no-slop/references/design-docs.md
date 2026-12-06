# Engineering docs, design proposals and RFCs

A design doc exists to let other people make or check a decision, and to leave a written record of *why*. It is read by busy people deciding whether to agree. Write so that a reviewer can agree or object after five minutes, and can find the details if they want them.

The failure to avoid is not bad sentences: it is the doc that is correct, sourced, well structured and three thousand words long. Technical writing turns to slop through accumulation. Every true detail you verified seems worth including, the template has a slot for each, and the result is a wall that nobody reads to the end. A model writing a design doc will do this by default; the budget below is what stops it.

## Two layers, each with a budget

**The body** (about 1,000 words, a five-minute read) is what every reviewer reads. It holds only what they must understand to agree or object:

1. **Lead** - the problem in two sentences, then the proposal in one short paragraph. A reviewer who stops here knows what is being proposed and why.
2. **Scope** - goals and non-goals, two or three bullets each. Non-goals stop the review from re-opening questions that are out of scope.
3. **What changes for each reader** - what the client or app sees (routes, responses, errors), what changes for customers or users, what changes for the team that runs it. A short table or a short example, not every field. This comes before the internals: readers judge a design by what it does to them first.
4. **How it works** - one diagram and a few sentences. The picture carries the architecture; prose explains only what the picture cannot.
5. **Decisions** - the few choices a reviewer might challenge. Each in two or three sentences: the decision, why, and the alternative rejected with its reason. A decision already made elsewhere goes in a small table (date, decision, by) with no argument. Risks and trade-offs follow, briefly.
6. **To agree** - one table of open questions and open values: the question, who decides, what it blocks. This replaces every `[proposed]` or `[verify]` that would otherwise be scattered through the text.

**The appendix** (up to another 1,000 words) is reference material for the people who will build or operate it: exact settings and timings, full route or field tables, cache lifetimes, retry values, the current system's internals in detail, and a Sources list (file paths, commits, tickets, links). Most reviewers skip it, and they should be able to.

If the body runs over budget, move detail to the appendix. If the appendix runs over, cut it: detail that no reader needs to agree or to build is not worth recording.

## Choosing what goes in

Large inputs (several repos, long threads, many existing docs) produce many verified facts. That is the purpose of the research, not a quota to fill. For each candidate paragraph ask: would a reviewer deciding whether to agree notice if this were missing? Internal mechanics of the current system belong in the body only when the proposal changes or depends on them; otherwise one sentence, or the appendix.

## Who you are writing for

Write so that an entry-level engineer who has not seen the code can follow the body. That means defining a term the first time, preferring plain words to jargon, and showing one example rather than describing all of them. It does not mean explaining everything: depth goes in the appendix.

Write the concepts the **user** of the thing needs before the concepts the **implementer** needs. If non-engineers review it (PMs, support, security), the "what changes" section speaks to them in their words.

## Style

Use Google developer documentation style: second person, present tense, active voice, short sentences, common words. Keep inline code to what a reader would type or search for (a route, a header); file paths and commit hashes go in Sources. A paragraph with more than two or three code spans reads as machine output.

Numbers in the body come from the input, or are shown as the proposal in the To agree table. Never invent a limit, latency or count.

Adapt the headings to the house template if the repo has one. If the team has docs it considers good references, read one or two first and match their length as well as their structure.

## Delivering it

This guide decides what goes in. Deliver it as a page: follow `references/page-layout.md` and start from `assets/doc-template.html`, which decide the layout and every visual (diagrams, steppers, charts). The exception is a doc that must live in a repo or wiki as Markdown (SKILL.md phase 0); then keep the same two layers and describe the visuals you would draw in your handover.
