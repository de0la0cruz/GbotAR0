# Supervised-agency rollout — Owner t2129u execution addendum

This is the current execution blueprint, read together with
`SUPERVISED_AGENCY.BLUEPRINT.v2.md` SHA256
`e54ad25a4fef4ddd8a5bcd549e45c67157ba0d3c432639d384f30c2f743f8b1b`.
That adapted design remains unchanged. Owner t2129u now admits sequential
implementation and proof of stages 1–7 on the GbotAR0 desktop main head.
This supersedes its Stage-1-only admission, not its safety/evidence predicates.
No AGNG2 write/fan, provider carousel, permission bypass, or self-GREEN stamp.

## Sequential acceptance

1. Reverify Stage 1 package hardening and exact predecessor receipt; no replay of
   process effects. Named test: `scripts/check-tower-hardening.py`.
2. Observe-only coordinator: exact host/domain leases, a transactional deduplicated
   event/outbox store, recipient-specific acknowledgements, and a read-only lean
   snapshot subscription through the existing front-run entry. No third timer.
   Test lost notifications, duplicate events, partition, stale lease and cursor safety.
3. Progress/recovery: durable tasks with authority/scope/budget references, evidence
   progress separate from heartbeat, cancellation/pause, identical-error and A-B-A
   detection, and unknown-effect reconciliation retaining the original operation ID.
   No new message identity may evade an unresolved task/predicate.
4. Shadow reviewer: bounded request+response with exact input hash, independent
   reviewer identity and provenance, strict proposal-only output, reserved call/token
   limits, prompt-injection rejection and response schema checks. A real machine-
   readable wake/return demonstration is required; a fixture or prepared brief is
   not a real review. Grok remains optional and is not a heartbeat. If its admitted
   adapter cannot be demonstrated, record the exact blocker and stop before Stage 5.
5. One disposable low-risk adapter: deterministic create-once output in an explicitly
   disposable GbotAR0 task directory. Execute a real local slice, interrupt/resume
   another, prove no duplicate effect, and run negative authority/budget/evidence
   tests. No execution against the live playable run or AGNG2.
6. Availability: inventory actual clocks/routines and actual host support before
   enabling any persistence. Reuse lean/front-run as the clock. Prove bounded
   recovery, single-domain ownership and durable cancellation; service start is not
   product completion. No third poller, validator controls or unknown-effect replay.
7. Learning/release: repeated failures produce bounded proposed evaluation/patch
   artifacts only; run fresh held-out cases, prove no automatic policy rewrite or
   training, complete isolated installer/full regression checks, and build an exact
   package proof bundle. Owner, not Capp0, stamps package GREEN after the bundle.

For each stage run `scripts/check-supervisor.py --stage N` when present and
`python3 -I -S scripts/check-tower-hardening.py`; create-once receipts carry stage,
source hashes, testsRun, missList, predecessor digest, nextStage and green=false.
Stage N+1 requires Stage N receipt validation. State head is
`state/supervisor/ROLLOUT_HEAD.json`; stages/receipts retain immutable history.
One bounded corrective attempt after a failed acceptance; a second failure
requires an Owner decision, not repeated retries or relabeling the failing test.

## Binding guardrails

INJECTED≠DONE; RECEIVED≠DONE; PASTE_LANDED≠SIGNED; LIVE≠GREEN;
custody-bind≠consumable lease; front-run MATCH≠product PASS; UNKNOWN≠0.
`wf` owns work orders. Domain leases own only supervisor bookkeeping on their
measured host; box partition cannot produce Mini effects. Domains are
blueprint-gate1, capp0-courier and box-mirror. State/checkpoints confer no AEN
custody or Owner authority. Reflective outputs are proposals, not consciousness,
permissions, commands, an audit stamp, or executable code. Pause persists across
restart. No self-modifying live rules and no auto fine-tuning.

No cloud shard installation is implied by this desktop rollout. Any delivery to
GbotAR0 · Agentastic Relay must distinguish submission, acknowledgement, actual
machine-readable review and completed local effects.
