# Cross-participant efficiency evidence

Version: 1.20.18-evidence-lean. Local import/report interface, not provider billing
capture, authorization, audit creation or workflow execution.

## Contract

Freeze one workload digest: question, source revision selection, acceptance probes,
resource budget and CP item definitions. Declare every participating actor before
comparison, including Face/relay, model watchers, executors, direct tools and auditor.
Use a new run ID for a changed roster or contract. Event IDs are create-once: identical
imports reuse; changed bytes conflict. No update/delete endpoint exists.

One aggregate usage summary per actor covers all that actor's calls/retries in the
run. Import it after the participant finishes. Keep partial observations outside
this final-summary ledger; do not import both call rows and their aggregate.
Unknown token values are null. Explicit zero requires measured zero evidence.
`coversEntireRun` is the producer's coverage assertion, not automatically discovered
telemetry. Missing actors or unknown/incomplete summaries prevent complete totals.

## Supported commands

```bash
gbotar0 efficiency record --file /absolute/run.json --act
gbotar0 efficiency record --file /absolute/actor-usage.json --act
gbotar0 efficiency record --file /absolute/completion.json --act
gbotar0 efficiency report RUN
gbotar0 efficiency compare BASELINE CANDIDATE
```

Default ledger: `state/efficiency/events.sqlite3`. Optional `--db /absolute/path`
goes BEFORE the verb. Report/compare/help do not create state. `record` requires
explicit --act and refuses GBOTAR0_LOOK. Imports read evidence but never copy source
bodies, prompts, secrets or private keys into the ledger.

## Event shapes (replace placeholders with measured values)

```json
{"kind":"run","eventId":"run-RUN","runId":"RUN","workloadSha256":"<64 lowercase hex>","criticalPathItems":["cp-1"],"participants":[{"actor":"relay","role":"relay","entrypoint":"tower"},{"actor":"worker","role":"executor","entrypoint":"direct"},{"actor":"auditor","role":"auditor","entrypoint":"direct"}]}
```

Roles: relay, watcher, executor, auditor, direct. Entrypoint: tower or direct.

```json
{"kind":"usage","eventId":"RUN-worker","runId":"RUN","actor":"worker","inputTokens":null,"outputTokens":null,"cachedInputTokens":null,"startedAt":"2026-09-13T10:00:00Z","endedAt":"2026-09-13T10:02:00Z","retries":0,"coversEntireRun":true,"usageProof":{"path":"/absolute/usage-export.json","sha256":"<64 lowercase hex>"}}
```

The JSON usageProof must contain the SAME runId, actor, token counts, start/end,
retries and coversEntireRun. Preserve original provider export provenance in that
proof; no estimates presented as actual usage. Summaries may aggregate multiple
providers, but input counts must include cached input consistently.

```json
{"kind":"completion","eventId":"RUN-cp-1","runId":"RUN","actor":"worker","criticalPathItemId":"cp-1","receipt":{"path":"/absolute/result.json","sha256":"<64 lowercase hex>"},"audit":{"path":"/absolute/audit.json","sha256":"<64 lowercase hex>"}}
```

Result receipt: runId, actor, criticalPathItemId, candidateSha256, and terminal
status DONE/PASS/TERMINAL_PASS/success. Audit: same runId/candidateSha256,
receiptSha256 equal to the result's exact hash, terminal successful status, and
auditor equal to a declared auditor distinct from the producing actor.
Audit may be absent, but then that completion is NOT counted in the independently
audited denominator. This adapter validates supplied evidence and independence
fields; it does not authenticate a new auditor office or replace canonical admission.
Reuse the existing designated audit; do not commission a redundant one for metrics.

## Interpretation

- Rehash proofs on every report; drift removes their contribution and is visible.
- `knownTotalTokens` is partial input+output. Cached input is a subset, not extra.
- `totalTokens` and `elapsedSeconds` are null until all declared usage is complete.
- Elapsed = latest finish minus earliest start, not summed parallel duration.
- `tokensPerAuditedCompletion` requires complete usage and a nonzero denominator.
- Compare requires distinct runs, same workload hash/CP items, complete usage and
  an independent audit for every declared item. Returns observed reductions only.
- Equal workload hashes assert a matched experimental contract; the operator must
  ensure comparable questions, evidence quality, budgets and outcomes.
- No counts from this release's synthetic fixtures establish actual token savings.

One task receipt closes one scoped task, never Sector13 GREEN/LIVE or custody gates.
