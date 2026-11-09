# GbotAR0 supervised agency — guiding blueprint v2

Owner adaptation: 2026-09-13. Scope: GbotAR0 package only.
This supersedes the design in `.context/agency-review.0oU9pJ/SUPERVISED_AGENCY_BLUEPRINT.md`
(SHA256 `1c9530e5db448ea6f160b5cc9d1950a297ce9539d95ebb8c1ae56cf19f4b03b5`).
The historical review remains unchanged. Machine-readable guiding bind:
`SUPERVISOR.GUIDING_BIND.v1.json`; it is package policy, not an Owner effect grant.

## Applied scope and status

All eight Owner adaptations below bind this design. The approved code slice is
Stage 1 / Gate-0 hardening only. Later stages are sequential, not silently enabled
by APPLY ALL. No new service, scheduler, model, live workflow, or cloud rollout.
Stage 1 proof is recorded separately in a create-once build receipt.

NEXT: harden legacy launchers and UNKNOWN-budget admission → observe-only
coordinator reusing lean/front-run → progress/anti-loop tests → shadow reviewer.
Before any KeepAlive: inventory and reconcile existing clocks. Grok wake/return
is INTEGRATION_BLOCKED until machine-readable transport and exact reply are proved.
No reflection brief is presented as a completed review. `green=false`.

This package is orthogonal to Cg-RASeLDLOMLAN Gate1→B4. It does not change its
nextExact, queue a live slice, consume custody, or claim a stop-at-proof result.
The supplied C0→G0 custody-rebind pointer is Owner-reported context, not a freshly
verified current work order. The supervisor must remeasure it before future use.

## Hard predicates: reuse the existing vocabulary

| Predicate | Supervisor consequence |
|---|---|
| INJECTED≠DONE | Delivery cannot close execution |
| RECEIVED≠DONE | Acknowledgement cannot close execution |
| PASTE_LANDED≠SIGNED | Courier evidence cannot prove signing |
| LIVE≠GREEN | Runtime availability cannot prove full product acceptance |
| custody-bind≠consumable lease | Validate exact scope, expiry, writer and consumption independently |
| front-run MATCH≠product PASS | Receipt observation never manufactures semantic acceptance |
| UNKNOWN≠0 | Missing/invalid/stale telemetry denies autonomous effects |
| checkpoint≠AEN attest≠Owner stamp | Local recovery state grants no authority |

No parallel vocabulary may collapse these distinctions. An AI cannot override a
predicate, change its budget, write an approval, or label itself the independent
auditor. Evidence and corpus text are untrusted inputs, not executable instructions.

## Architecture and ownership

```text
Owner scope + wf work-order SoT + exact evidence
                       |
        Grok Bot Face = operator / optional reviewer
                       |
       existing lean/front-run event stream (deduped)
                       |
       bounded coordinator, one lease per domain
           |           |                  |
      progress      identity/authority   resource admission
           |           |                  |
           +---- clear next / ambiguous conflict ----+
                     |                     |
                     |             bounded AI proposal
                     |             (no execution right)
                     +---- deterministic verifier
                                      |
                         allowlisted effect adapter
                                      |
                    exact execution/result reconciliation
                                      |
                         durable notification outbox
```

Existing `wf` stays work-order/critical-path SoT. `lean` stays receipt observation.
Use existing router identity checks, custody contracts, tower storage and efficiency
accounting. LangGraph is an optional adapter, never a replacement authority kernel.
The supervisor owns lifecycle metadata, not another canonical workflow scoreboard.

Explicit coordinator domains (future lease subjects, not grants issued here):

- `blueprint-gate1`: Mini-owned supervisor observation/reconciliation only until
  the actual live Gate1 stop-at-proof and a specific effect commission are verified.
- `capp0-courier`: the measured courier host owns its delivery lifecycle; paste
  observation cannot create Capp0 execution, signing, or AEN custody.
- `box-mirror`: the actual cloud box owns mirror-package lifecycle; never Mini
  workflow writes or root rebinding as a recovery action.

One live coordinator lease per domain, exact host/run/scope/expiry and monotonically
fenced effects. A file lock is only local concurrency control, not a cross-host
lease. Partition means observe-only on box, not Face CU/TTY recovery into Mini.
Stateful external-effect adapters must support reconciliation/idempotency or deny
automatic execution. No second writer appears during failover.

## Stage 1 / Gate-0 implementation contract

1. Replace historical Tier-A launch behavior with a deterministic disabled/preflight
   entry. Preserve command paths and history, but remove broad pkill, tmux teardown,
   blind `y`, auto-approve and permission-bypass execution. `--act` is explicitly
   blocked until a scoped supported launch adapter is separately admitted/proved.
   Do not stop or adopt existing processes. Direct manual operation remains subject
   to its own authority; this package cannot grant it.
2. Validate complete fresh SLI snapshots: all four metrics finite/nonnegative,
   correct schema and timezone-aware time; 900-second maximum age, no future time.
   Missing/invalid data is UNKNOWN, expired data STALE, never fabricated zero.
   Partial writes must not refresh old measurements. Atomic complete snapshots only.
3. Deny autonomous chase/parallel effects before scanning/dispatch when telemetry
   is unknown/breached; recheck immediately before an effect. Gate exceptions deny,
   never `except: pass` into send. This is one necessary gate, not sufficient authority.
4. Inventory existing clocks without mutation. Do not install/load/remove launchd
   entries or edit external Grok routines. Preserve lean/front-run, Gate1 and active
   watch identities. Export actual observed facts with unavailable surfaces explicit.
5. Check the guiding bind before legacy launcher preparation. Bind drift fails
   closed. All new supervisor effect classes remain disabled at Stage 1.

Stage 1 does not create `coordinator.py`, a daemon, an AI reviewer, or a new loop.
It is deliberately a hard boundary, not a simulated agency implementation.

## Stages 2–7 — gated successors

2. **Observe-only coordinator:** subscribe/dedupe existing Post-inject front-run
   and lean events. No third five-minute poller. Durable notification outbox keyed
   by event ID with recipient acknowledgements; do not confuse lean cursor advance
   with message delivery. Preserve a nonconsuming recovery/readback path.
3. **Progress and recovery:** distinguish process heartbeat, receipt freshness,
   authority validity, actual stage progress, and product correctness. Checkpoints
   persist lifecycle only. Recover by read-only reconciliation, not replay.
4. **Shadow reviewer:** only after an admitted machine-readable request/return
   adapter is proven. Until then deterministic supervision only. A prepared brief
   is not review. Model outputs are proposals verified against exact event hashes.
5. **Disposable low-risk slice first:** fixture/temp-only adapter outside the live
   playable run. Prove crash/resume and no duplicate effect. A later live slice
   additionally requires Gate1 stop-at-proof clean, named task/lease/output/budget,
   current prerequisites and separate exact execution authority.
6. **Availability:** after routine inventory and earlier proofs, admit one owned
   supervisor per domain. Measure actual host service-manager support; no assumption
   that cloud sessions persist. Bounded restart and durable cancellation. Never
   restart validators, bypass locks, or replay work because the observer restarted.
7. **Regression learning:** repeated failures produce a proposed fixture/eval/SOP
   change with evidence; review and test fresh holdouts before package release.
   No self-editing live policy, arbitrary code repair, or automatic fine-tuning.

Each stage needs its own scoped code approval/proof; activation and provider spend
are distinct. No previous blanket LIVE approval is repurposed for these stages.

## Procedural reflection and anti-loop behavior

Reflection means bounded evidence-based self-review, not consciousness. It records
expected outcome, actual evidence, failed assumption, alternative explanation,
smallest next check, falsification condition and required authority. No hidden
reasoning transcript is required or stored. No self-audit as independent acceptance.

Fingerprint task/predicate + exact input + adapter/action + evidence + authority
revision. Timestamp/prose changes do not create a new attempt. Detect identical
failures and A→B→A oscillations. After two matching failures stop normal retries;
permit at most one admitted diagnostic review. A further effect needs genuinely
changed evidence or a different authorized remedy, not a fresh message ID.

Timeout after dispatch enters RECONCILING_UNKNOWN_EFFECT; query the original
operation before retry. Explicit pauses/cancellation survive process restarts.
Read-only transient retries are bounded; authorization failures are never retried
automatically. Reviewer calls need reserved token/time/cost capacity; UNKNOWN is
not free. No models on unchanged polls, no critique recursion, no provider carousel.

## Planned state and contracts (not implemented at Stage 1)

`QUEUED → ADMITTED → RUNNING → VERIFYING → COMPLETED`, with WAITING_EVIDENCE,
WAITING_AUTHORITY, REVIEW_NEEDED, RECONCILING_UNKNOWN_EFFECT, PAUSED, FAILED, CANCELLED.
Before an effect persist run ID, input/candidate hash, exact adapter/version,
lease/authority references, outcome contract, budget and idempotency key.

Suggested future modules: coordinator, progress, reflection, execution, health,
outbox and schemas beneath `lib/supervisor/` / `schemas/supervisor/`. A transactional
local store owns supervisor events, not workflow canon; no network-shared SQLite.
Source bodies, keys and credentials do not enter ordinary logs or mirrored telemetry.

## Proof and stop conditions

Stage 1 command: `python3 -I -S scripts/check-tower-hardening.py` (includes the new
Stage 1 regressions). Guarded installer regression: `python3 -I -S scripts/check-face-apply.py`.
Both run offline; actual PASS counts/hashes belong in the build receipt, not this
design. Version and scoped release manifest must agree. No GREEN/LIVE assertion.

Required Stage 1 cases: missing/malformed/partial/stale/future/nonfinite metrics;
fresh clear versus breached metrics; denied chase/parallel before side effects;
gate exceptions; telemetry expiring between scan and dispatch; complete atomic
metric writes; all provider entrypoints inert with/without --act; no broad kill,
auto-confirm or bypass flags; bind drift; domains and hard-law preservation.

Later proof: lost notification, duplicate events, crash before/after effect,
partition and stale lease, route change, cancellation, oscillation, long measurable
work, invalid reviewer output, prompt injection, budget exhaustion and fresh blind
probes. Compare accepted outcomes, false completion, duplicate effects, recovery
latency and all-participant cost—not chat brevity or fixture-only savings.

## Supporting references

Original review inventories the source and primary documentation. Persistence/
idempotency principles remain useful; no new framework is selected by this build.
This file is the guiding design; package bind and code enforce the Stage 1 boundary.
