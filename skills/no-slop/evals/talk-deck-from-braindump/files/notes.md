on-call talk - eng all hands, 15 min, ~60 people, mostly engineers + a few PMs/EMs

random stuff, not in order:

- pages per week: 41 avg in jan -> 9 avg in july. (pagerduty export, i have the csv)
- 2:13am page in feb: disk full on `batch-07`. nobody knew who owned batch-07. took 40 min to find out it was decommissioned in nov but still in the monitor list. this is THE story probably
- we deleted 212 of 350 alert rules (61%). nobody noticed anything break. one person asked where the "cpu > 80%" alert went lol
- every alert now has an `owner:` label and a runbook link or CI fails (lint rule added in march)
- runbooks as code?? we put them in the repo next to the service. 3 of them have tests now (they run the diagnostic commands against staging)
- smoke detector chirp at 3am because battery low -> everyone has been woken by a thing that's technically right but not urgent. alert fatigue = battery chirp. maybe?
- someone said on-call is like air traffic control. idk, ATC is way more serious, feels off
- tweet from @mipsytipsy (charity majors): "if you page someone, it had better be actionable and urgent" - something like that, need to find exact one
- MTTA went from 11 min to 4 min (same pagerduty export)
- we tried "alert review friday" for 3 weeks, nobody came. what worked was the CI rule
- maybe the point: you can't fix on-call with heroics, you fix it with defaults
- or the point is ownership? every page must have a name on it
- priya ran the deletion project, need to credit her
- question for audience: who got paged this week? (show of hands)
