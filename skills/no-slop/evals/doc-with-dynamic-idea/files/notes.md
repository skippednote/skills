friday flash sale checkout incident - my notes (fri 21 nov, sale started 18:00)

timeline:
- 18:00 sale email goes out to 1.2M subscribers. traffic to /checkout goes from ~40 req/s to ~900 req/s within 3 minutes
- 18:02 payments-svc p99 goes from 300ms to 4s. its db pool is 40 connections and they're all busy
- 18:03 checkout-api times out calls to payments-svc after 2s and retries 3 times immediately (no backoff). so each slow payment call becomes up to 4 calls
- 18:04 payments-svc sees ~3,200 req/s (900 x roughly 3.5). pool still 40. queue grows, everything times out
- 18:05 checkout success rate drops from 98% to 11%
- 18:19 on-call (ravi) sets checkout-api retries to 0 via the feature flag. payments-svc load drops to ~900 req/s within a minute
- 18:24 success rate back to 91%. 18:40 back to 97%
- lost: ~6,800 checkouts failed in the 19 min window (from the orders dashboard)

what we're changing:
1. retries: max 1 retry, exponential backoff with jitter, and a retry budget (retries can't exceed 10% of requests)
2. payments-svc db pool 40 -> 80 (db can take it, checked with dba, priya)
3. load test checkout at 1,000 req/s before the next sale (dec 5)
4. alert on payments-svc pool saturation > 80% for 1 min

audience: eng + the product manager for checkout + support lead. they asked "why did it get worse instead of just slower?"
