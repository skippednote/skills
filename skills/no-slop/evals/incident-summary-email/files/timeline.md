INC-2291 timeline (from #inc-2291, times UTC, tue nov 18)

09:42 deploy of billing-svc v4.12.0 starts (rolling, 6 pods)
09:47 first alert: invoice_generation_errors > 5% (pagerduty -> mei)
09:51 mei acks. errors are "currency_code null" on invoices for customers created via the new self-serve signup (launched nov 10)
10:03 rolled back to v4.11.3. errors stop for new invoices
10:20 found cause: v4.12.0 reads currency from account.billing_profile, self-serve accounts don't have billing_profile set, older accounts do
10:35 query: 1,184 invoices generated 09:44-10:03 with null currency. all for self-serve accounts. none were emailed yet (email batch runs at 12:00)
11:10 backfill script regenerates the 1,184 invoices with currency from account.country default
11:40 verified sample of 50 by hand. email batch paused till 12:30 as precaution
12:30 batch sent normally
customer impact: no customer received a wrong invoice. ~19 min of failed invoice generation for self-serve accounts.
follow-ups: (1) self-serve signup sets billing_profile (owner: arjun, due dec 2), (2) contract test for currency on invoice (owner: mei, due nov 28), (3) billing-svc deploys get a canary step (owner: platform, no date yet)
