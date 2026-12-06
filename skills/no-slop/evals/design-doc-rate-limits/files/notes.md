rate limiting - rough notes from the thursday sync (me, jonas, wei)

problem: one tenant (acme, tenant id t_8812) did a backfill on oct 3 and sent ~4k req/s to /v2/events for 20 min. p99 for everyone else went from 180ms to 2.4s. we have no per-tenant limits, only a global nginx limit at 20k req/s.

decided:
- per-tenant token bucket, enforced in the api gateway (not in each service)
- state in the existing redis cluster (redis-gw), one key per tenant+route-class
- default: 200 req/s sustained, burst 400. enterprise plans can get custom values via the tenant config table (column rate_limit_override, json)
- route classes: "read", "write", "bulk". bulk = /v2/events/batch and /v2/import. bulk gets its own bucket so a backfill doesn't eat the write budget
- over limit -> 429 with Retry-After header (seconds, integer) and X-RateLimit-Remaining / X-RateLimit-Reset on every response
- if redis is down: fail open, log + metric `gw_ratelimit_redis_errors_total`. jonas wanted fail closed, we agreed fail open because a redis blip shouldn't take down the api
- rollout: shadow mode first (compute + log decisions, don't enforce) for 2 weeks, then enforce

rejected:
- fixed window counters - bursty at window edges, wei showed a case where a tenant could do 2x limit across a boundary
- limiting in each service - 14 services, would drift
- nginx limit_req per tenant - needs tenant id from the jwt, nginx can't see it without lua, and we're moving off nginx next year anyway

open:
- do internal service accounts get limits? (probably exempt, but jonas worried about runaway cron jobs)
- what number do we alert on? % of tenants hitting 429?
- docs for customers - who writes them
