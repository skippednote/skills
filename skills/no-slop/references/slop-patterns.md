# Slop patterns

Each pattern below is a signal that the words were picked by a model rather than a person. `scripts/slop_lint.py` detects the mechanical ones. Fix each by rewriting around a concrete fact, or by deleting the sentence. Swapping in a synonym keeps the slop.

| Pattern | Example | Fix |
|---|---|---|
| Fragment triplet ("three words, comma, three words") | "Faster builds, fewer bugs, happier teams." | State the one result you can prove: "Builds dropped from 14 to 6 minutes." |
| Contrast frame | "It's not a tool, it's a philosophy." / "not just X, but Y" / "X isn't about Y. It's about Z." | Say the positive claim directly. |
| Reveal question | "The result? A 40% drop." / "Why does this matter?" | "This cut errors 40%." |
| Signposting | "Here's the thing", "Let's dive in", "Here's why", "It's worth noting", "Let's break it down" | Delete; start with the content. |
| Frame openers and closers | "In today's fast-paced world", "In the ever-evolving landscape", "In conclusion", "At the end of the day", "Ultimately," | Delete. |
| Inflated vocabulary | leverage, unlock, supercharge, seamless(ly), robust, delve, tapestry, landscape, realm, journey, navigate, empower, elevate, streamline, cutting-edge, game-changer, harness, holistic, synergy, paradigm, transformative, pivotal, crucial, vital, testament, foster, bustling, revolutionize, effortless(ly) | Use the plain verb: use, let, make, faster, works. Or delete. |
| Intensifiers and hedges | truly, incredibly, deeply, extremely, really, very, arguably, essentially, basically | Delete, or replace with a number. |
| Stacked metaphors | "the engine room of your stack, the north star for your team" | One literal sentence. |
| Em-dash habit | More than one em dash per ~150 words | Use a full stop, comma or parentheses. |
| Bold-lead bullets everywhere | "**Speed:** builds are faster" repeated for every point | Prose, a table, or a plain list. |
| Emoji as structure | headings or bullets that start with emoji | Remove. |
| Invented specifics | Stats, quotes, customer names, benchmarks not in the input | Remove, or mark `[verify]`. |
| Thing over outcome | "We built an AI-powered routing engine" | "Pages now go to the team that owns the service." |
| Scientific-paper sprawl | Every claim qualified, every section has context-setting paragraph | Cut to the claim and its evidence. |
| Symmetric lists of three | Every list has exactly three items, every paragraph three sentences | Use the number of items you actually have. |
