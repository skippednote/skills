---
tags: [no-slop]
max_turns: 40
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

can you make an animated explainer (single html page, click to step through) that shows why our API p99 spikes right after every deploy? what happens: we deploy by replacing all 12 pods at once. each pod has an in-memory LRU cache of tenant configs (~2,000 entries, 5 min TTL). warm, a request takes ~40ms and the config lookup is a cache hit. after a deploy every cache is empty so every request does a postgres lookup (~90ms) and the postgres connection pool (max 50) saturates, requests queue, and p99 goes from 120ms to ~1.8s for about 4 minutes until the caches fill. we're thinking of fixing it with a rolling deploy plus warming the cache from a snapshot on boot. audience is the backend team + our EM. keep it short.
