# GbotAR0 reliability and token-efficiency blueprint

Status: APPLIED_LOCALLY; release 1.20.18-evidence-lean (2026-09-13).
Owner approved blueprint + implementation in the current Capp0 task.
Scope: this Desktop/GbotAR0 package only. No AGNG2 source/runtime edits,
remote mirror deployment, route rebinding, live dispatch, model launch,
attestation, permits, validator control, or GREEN/LIVE claims.

## Outcome

A thin evidence-and-dispatch tower that reduces repeated reasoning without
pretending that transport, prepared prompts, or unverified signals are work.
Keep durable receipts, worktree binding, scoped authorization and existing
duplicate-send protections. Preserve unrelated dirty files and active state.

```text
Current task / run / exact evidence
  -> deterministic observation and stable semantic delta
  -> one compact next-action card (or silence)
  -> existing authorized tower adapter OR direct tool
  -> verified receipt joined to that task
  -> cross-role usage and elapsed-time accounting
```

## Approved implementation slices and acceptance

| Slice | Change | Required proof |
|---|---|---|
| A: routing | Verify recorded root UUIDs against a fresh terminal inventory; reject drift/offline/ambiguous identity. Cached lookup is explicitly unverified, never READY_TO_INJECT. No automatic root rebinding. | Stale route, probe outage, conflicting identity, and fresh exact match regressions. |
| B: inspection | Parse help before dispatch; chase defaults to observation; only explicit --act outside look may act. Reject unknown verbs. | Mock dispatch: help/unknown/look never trigger effects; explicit act retains existing gates. |
| C: watchers | Deterministic polling is the default. Provider-watch prepares a prompt, honestly reports PREPARED_NOT_STARTED, never rotates or claims OPENED without a launch. No implicit provider or pane creation. | Dry mode writes nothing; prepare mode creates instructions only; no subprocess or rotation. |
| D: evidence and silence | Validate chase pin before activation and at observation; validate DONE receipt path, full digest and task binding. Persist a stable event cursor; unchanged signals do not re-notify or re-journal. Atomic state writes and a single-writer lock prevent concurrent corruption. | Missing/drifted pin, wrong/missing receipt, stale ping, duplicate polls, changed blocker, resume and concurrency checks. |
| E: semantic deltas | Separate semantic evidence digest from observation timestamp and transport/render metadata. Preserve measured_at and legacy references; hash all semantic fields including inbox facts. | Same facts/different clock => same digest; changed evidence => changed digest. |
| F: operating surface | Short current manual and entry point; retain prior long manual as historical reference; align README, index, package and app version; document deterministic-first and direct-tool escape with receipt return. | Advertised commands resolve safely; current docs/version consistency; historical text preserved. |
| G: efficiency evidence | Append-only, idempotent run usage records across relay, watcher, executor and direct-tool paths; scoped reports of measured tokens, time, retries and verified critical-path completions. Unknown usage stays unknown; no made-up savings. | Dedup/conflict, multiple roles, missing usage, receipt mismatch, no-completion denominator and comparison coverage regressions. |

## Runtime rules

- A cached endpoint is a hint, not live identity. Failed verification blocks
  dispatch; explicit identity/custody correction remains with the proper office.
- A prepared watcher prompt is not a running watcher. Poll exact evidence with
  deterministic code; escalate to a model only for interpretation or decisions.
- A DONE notification must carry a full SHA-256 and a receipt bound to the chase
  or its exact message/run id. This closes the watch, not a product gate.
- Repeated unchanged observations emit no notification. Observation time is
  not a semantic change. Keep evidence files separate from compact cards.
- Direct tools are allowed under the same scope/authority when simpler or the
  tower route is unavailable. Return their exact receipt to the tower; do not
  make the tower mandatory middleware or invent automatic approvals.
- Measure total tokens across all participating agents, retries and watchers.
  Report coverage and tokens per independently evidenced CP completion. Shorter
  Face chat alone is not a savings claim. No real-world savings claim until a
  matched workload comparison exists.

## Verification and release

Run new isolated regression tests plus relevant existing routing, delivery,
measure, throughput and update tests. Mock external effects and isolate state
under temporary directories; never send a test message to a live lane.
Compile changed Python, syntax-check changed shell, verify current docs and
write a create-once local build receipt with full changed-file hashes, commands,
results, and any remaining limits. This request installs package code locally,
not onto box/Air mirrors and not into an already-running process.

Rollback is a targeted restoration from the pre-change backup recorded in the
build receipt, after checking for newer edits. Never reset the whole checkout
or delete active state. No git push or commit is part of this build.

## Implementation map

- A: lib/router/panes.py, registry.py, send.py; throughput/predicate.py.
- B: lib/throughput/{cli,chase}.py; lib/lean/cli.py; help no longer probes all lanes.
- C/D: lib/lean/{chase,provider_rotate}.py; lib/tower/storage.py;
  scripts/lean/pane-watch-once.sh. Existing watchers were not restarted.
- E: lib/measure/semantic.py + engine.py; semantic vs full-observation digest.
- F: 108-line OWNER.MANUAL.md, preserved 1,298-line historical manual,
  aligned current version/docs/help, tower-or-direct SOP.
- G: lib/tower/{efficiency,cli}.py + EFFICIENCY_ACCOUNTING.v1.md;
  immutable run/actor summaries, receipt/audit joins and matched-run comparison.

Reproducible proof: `PYTHONDONTWRITEBYTECODE=1 python3 scripts/check-tower-hardening.py`.
This scoped runner blocks process/network effects and writes outside disposable
fixtures. It is not the full legacy integration suite or a live lane trial.
CLI help/version and package-hash checks are separate release proofs.
Real provider usage import, matched-run savings measurement, remote mirror shipping
and live-service reload remain operational follow-ups, not claimed effects here.
