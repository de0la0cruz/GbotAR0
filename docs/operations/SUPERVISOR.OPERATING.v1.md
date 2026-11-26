# Supervisor — 1.20.21-supervised-agency

Kernel: `wf` work orders; `lean` evidence; supervisor local lifecycle metadata.
No second AGNG2 writer. Box copy includes code, not Mini authority/state/binds.
Stage PASS is scoped proof, not package GREEN, product PASS or sector LIVE.
Owner t2137u accepted Stage 4 via Face-on-Mini destination read. This does not
prove unattended Grok wake. Automatic model calls remain disabled.

## Supported controls

```sh
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor status
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor observer tick       # preview
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor observer tick --act
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor observer pause --act
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor observer resume --act
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor observer cancel --act
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor run --plan /exact/plan.json --expect FULL_SHA
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor run --plan /exact/plan.json --expect FULL_SHA --act
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor learn --task TASK --expect TASK_SNAPSHOT_SHA
GBOTAR0_HOME="$PWD" bash bin/gbotar0 supervisor learn --task TASK --expect TASK_SNAPSHOT_SHA --act
```

`status` and previews read only. Observer tick uses the existing front-run
subscription without consuming lean cursors; normal `lean front-run` keeps its
existing cursor contract. Paused/cancelled/backoff/blocked subscription prevents
front-run cursor advancement. One shared SQLite domain lease ledger fences all
Mini supervisor processes. A box cannot acquire a Mini domain lease.

The installed hook is reactive to existing invocations. No new launchd job or
poller is installed. Local lean-poll launchd was not loaded at inventory time;
an always-on daemon or automatic Face schedule is not proved by this rollout.
Do not load the old poller as an implicit follow-up.

Read failures wait 30 seconds for the next existing invocation; two consecutive
transient failures block. Invalid evidence blocks immediately. Cancellation is
terminal for that observer; changed authority/evidence and a separately reviewed
successor are required to reopen a blocked/cancelled observer. Never edit SQLite
or cycle PAUSE/RESUME to clear failures. Pause survives process restart.

## Disposable execution only

Plans live in `state/supervisor/disposable/<taskId>/plan.json`, with exact input
SHA, the current Owner sequence pin, deadline <=600 seconds, and a known budget.
Input is a bounded local metadata fixture, never the live playable corpus.
Output is a word/byte-count metadata result with no source body or model call.
One-shot publication cannot overwrite another result. After interrupted publish,
wait for the lease then reconcile the original operation ID; don't mint a new
task/message ID. Never extend expired claims or infer a fresh effect grant.

Learning reads repeated failure fingerprints on REVIEW_NEEDED tasks. It writes
deduplicated `state/supervisor/proposals/LEARNING.<sha>.json` only. Proposal
acceptance requires human review, frozen regressions and fresh disjoint cases
through normal release. No executable patch, live policy rewrite or training.
Call/token usage is zero for deterministic adapters only; global UNKNOWN is
never rewritten as zero. No measured token savings are claimed.

## Proof / stop

`python3 -I -S scripts/check-supervisor.py --stage 7`
`python3 -I -S scripts/check-tower-hardening.py`
`python3 -I -S scripts/check-face-apply.py`

Fresh local holdouts are not an independent blind audit. Host/digest/authority
mismatch stops. Routine observation never signs, starts validators, broadcasts,
fans lanes, closes custody, stamps GREEN or consumes a product lease.
Release files are in `docs/operations/releases/SUPERVISOR.1.20.21.files.json`.
Use its code-only shard for a separately admitted mirror update. Do not copy
state, keys, Mini binds, virtualenv or the entire live tree into the cloud box.
