cfp for platformcon - 30 min slot. abstract max 250 words + a title.

what i want to talk about: we replaced our internal "golden path" templates (cookiecutter, 40+ templates) with 3 templates + a lint that runs on every repo.
- templates rot. 40 templates, 31 of them hadn't been updated in a year when we audited (march). new repos copied the rot.
- lint runs in CI on every repo weekly and opens a PR with fixes (renovate-style). covers: dockerfile base image, ci workflow version, codeowners, otel config.
- result after 6 months: 212 repos, % passing all lint checks went 18% -> 74%.
- the hard part was not the tooling, it was deciding what was a "rule" vs a "suggestion". we ended up with 9 rules, everything else is a suggestion comment.
- one team (payments) opted out entirely, and that's fine, they have their own.
- audience: platform engineers, mostly people who've built a golden path and watched it rot.
- i want people to leave with: the template is the wrong unit, the check is the right unit.
