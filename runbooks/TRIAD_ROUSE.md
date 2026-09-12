# Runbook — rouse triad GREEN

1. `gbotar0 triad` or `gbotar0 triad-fire --dry-run`
2. `gbotar0 attest` — triad-fire A0/C0/G0 (coded ATTEST TTYs). Morning does this first.
3. Hourly while active: `gbotar0 attest-hour` (launchd 3600s). Inactive → skip.
4. Re-status until Mini GREEN or RCA. Relay does not attest. Do not claim GREEN from stale memory.
