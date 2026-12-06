tern 1.0 launch - notes for the blog post (goes on our eng blog + HN)

what it is: open source CLI for postgres schema migrations. MIT license. github.com/example/tern (placeholder)
the one thing it does differently: applies migrations in git merge order, not filename/timestamp order. so if branch A writes migration 0042 on monday and branch B writes 0043 on tuesday but B merges first, tern applies 0043 then 0042, matching what actually happened in main. other tools either fail ("out of order migration") or need a manual renumber.
why we built it: we had 6 incidents in 2025 where a deploy failed on an out-of-order migration. one took the checkout page down for 25 min (march 14).
we've used it internally for 8 months, ~1,900 migrations applied across 31 services, zero order-related failures since.
also: `tern plan` shows the SQL it will run + estimated lock time (from pg_locks heuristics, not exact). `tern check` runs in CI and fails if a migration takes an ACCESS EXCLUSIVE lock on a table > 1M rows.
install: brew install tern / go install
v1.0 = stable CLI flags and migration file format, we won't break them before 2.0
limitations: postgres only. no down migrations (on purpose, we roll forward). doesn't manage data migrations.
who: built by the platform team, mostly dana and luis
tone: we're engineers talking to engineers. not a marketing post.
