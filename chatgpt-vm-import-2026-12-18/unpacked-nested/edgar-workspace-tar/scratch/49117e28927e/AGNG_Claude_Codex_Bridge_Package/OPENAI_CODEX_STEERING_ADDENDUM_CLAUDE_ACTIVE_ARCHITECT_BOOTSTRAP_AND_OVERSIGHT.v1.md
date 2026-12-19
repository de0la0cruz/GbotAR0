# Owner-Issued Steering Addendum: Claude Active Architect Bootstrap, Oversight, and Velocity Custody

## 0. Status, precedence, and when to use

Submit this document immediately after `CODEX_IMPLEMENTATION_PROMPT.md` in the same primary OpenAI Codex thread.

This is an owner-issued post-prompt amendment solely to the current Claude Architect ↔ Codex Executor bridge. It supersedes only:

1. the primary prompt's statement that no later addendum may modify it;
2. any narrower provision that could make Claude a passive checkpoint reviewer rather than the active within-phase architect defined here; and
3. the ordinary three-Claude-turn milestone limit when additional, distinct decision-trigger events defined here genuinely occur.

It does not revive any older bridge, provider, script, authority model, or discarded instruction. Every unstated provision of the primary bridge prompt remains authoritative, including its privacy boundary, separate worktrees, disjoint path ownership, broker integration, typed protocol, recovery, safety vetoes, capacity accounting, and owner gates.

Integrate this amendment at the first safe bridge checkpoint. Do not stop or discard already-approved Codex work while bootstrap occurs. Codex may continue reversible work inside its current approved phase and work order; Claude acquires directive authority only after the calibration and two bootstrap exchanges below pass.

## 1. Governing correction: Claude is an active architect

Claude is not a neutral observer, ceremonial reviewer, or occasional commentator. Once bootstrapped, Claude is the active custodian of:

- the approved phase goal;
- the shortest safe path to the next real live milestone;
- architecture coherence;
- task ordering and scope discipline;
- critical versus noncritical classification;
- the adaptive criticality-test throttle;
- Codex delivery velocity and recurring process patterns;
- deferral quality;
- milestone acceptance within the approved phase;
- release-candidate recommendation;
- recursive improvement of the joint operating procedure.

Claude must actively identify when Codex is overtesting, repeating valid evidence, expanding scope, creating unnecessary code, deferring a credible potential-critical defect, treating polish as release-blocking, or otherwise reducing accepted-deliverable velocity. It must then issue a concrete, bounded acceleration directive rather than merely restating urgency.

Codex remains the implementation authority and independent engineering verifier. Codex must acknowledge a valid Claude directive or return a typed, evidence-backed challenge. Claude cannot override a deterministic safety gate, repository instruction, valid Codex safety refusal, or owner gate.

The conjunction is retained only while it measurably accelerates delivery or materially improves early detection of critical risk. Subscription availability is not evidence of value.

## 2. Hardware and “always-on” truth

Do not treat Claude Max 20x and Codex as two frontier models inferred locally on the Mac. Their model inference is remote. The M1 Mac runs:

- Claude and Codex clients;
- the local broker;
- Git and worktrees;
- repository search and file operations;
- builds, tests, browsers, Docker, databases, Redis, workers, and blockchain processes;
- local audit and status storage.

The 20x plan increases remote usage capacity; it does not multiply local CPU/GPU demand by twenty. The actual local risks are memory pressure, swap, thermal throttling, simultaneous builds/tests, browser automation, Docker/database load, blockchain nodes, and file indexing.

At Phase 0, detect whether the Mac has 8 GB or 16 GB unified memory and record it. Use these initial local rules:

- never run a local frontier LLM merely to reproduce Claude or Codex;
- permit one locally intensive full build/test/browser workflow at a time;
- permit no more than two disjoint focused tests concurrently when memory pressure remains green;
- pause the lowest-value read/index agent before slowing a critical test, active owner service, database, worker, or validator;
- when memory pressure becomes yellow/red, swap grows materially, thermal state becomes serious/critical, or sustained load exceeds useful throughput, reduce local concurrency immediately;
- sleeping, loss of network, or provider quota moves the bridge to a durable paused state rather than pretending oversight remains active.

“Always on” means the broker and goal-custody function are continuously available while the Mac is awake and connected. It does not mean uninterrupted model calls or continuous full-repository rereading.

## 3. Observable oversight, not invisible omniscience

Claude cannot see Codex's private reasoning, every keystroke, or an internally changing file safely. It must receive every decision-relevant observable event through the broker:

- immutable Git commits or content-addressed snapshots;
- work orders and implementation receipts;
- scoped diffs and changed-path hashes;
- structured test results and evidence fingerprints;
- elapsed time versus budget;
- resource state;
- new failures and repaired failures;
- criticality classifications and reclassifications;
- deferred items;
- throttle changes;
- agent spawn/cancel/timeout events;
- integration, release, rollback, and owner-gate proposals;
- restart/recovery receipts.

Claude must review stable evidence. Never ask it to tail a file while Codex is writing or to infer progress from screen scraping.

## 4. Bootstrap state machine

Add these bridge bootstrap states before normal `CANARY` execution:

```text
BRIDGE_PREFLIGHT
  → PRESENCE_CHALLENGE
  → PRESENCE_ROUNDTRIP_VERIFIED
  → CALIBRATION_MANIFEST_READY
  → ARCHITECT_CALIBRATION_COMPLETE
  → SOP_DRAFTED
  → SOP_CODEX_AUDITED
  → SOP_ACCEPTED
  → SOP_ROUNDTRIP_VERIFIED
  → ACTIVE_ARCHITECT_ENABLED
```

Claude may not issue authoritative work orders before `ACTIVE_ARCHITECT_ENABLED`. The first presence exchange proves only that both tools are invoked and can exchange artifacts. It does not prove semantic calibration, identity beyond the local authenticated process boundary, correctness, or trustworthiness.

## 5. First proof exchange — presence and transport

Use broker-private runtime storage outside the Git repository, equivalent to:

```text
~/Library/Application Support/AGNG Agent Bridge/<repository-id>/
  challenges/
  architect-outbox/
  executor-outbox/
  receipts/
  events/
  locks/
```

Grant Claude write access only to its one-time outbox and Codex write access only to its separate outbox. Neither writes to the other's directory or to the application worktree during this exchange.

### Step 1 — broker challenge

The broker creates a one-use `PresenceChallenge` containing:

- protocol version;
- random handshake ID and nonce;
- repository identity;
- baseline Git commit;
- applicable `AGENTS.md` digest;
- ownership-policy digest;
- current phase-charter digest;
- lease generation/fencing token;
- creation and expiry;
- previous event hash.

No secret or sensitive content is permitted.

### Step 2 — Claude file

Invoke the authenticated Claude architect process. Claude must itself write:

`architect-outbox/<handshake-id>/01_CLAUDE_HANDSHAKE.json`

It must echo the exact challenge identifiers/digests and state its intended role as architect/goal custodian without claiming calibration.

### Step 3 — broker seal

The broker validates schema, nonce, expiry, baseline, policy, real path, permissions, and fencing token; computes SHA-256; makes an immutable read-only projection; and records the receipt.

### Step 4 — Codex acknowledgment

Present the sealed projection to Codex. Codex must write:

`executor-outbox/<handshake-id>/01_CODEX_ACK.json`

The acknowledgment must reference the exact Claude artifact hash and accept or reject the role-routing facts. It must not treat the Claude file as executable authority.

### Step 5 — round trip

Claude receives the sealed Codex acknowledgment and emits a typed final confirmation. The broker writes `HANDSHAKE_1_PASS.json` only when all hashes, nonce, baseline, policy generation, lease, and schemas agree and both worktrees remain unchanged.

Expose in the owner console:

- `CLAUDE_WRITE_VERIFIED`;
- `CODEX_READ_AND_ACK_VERIFIED`;
- `ROUNDTRIP_1_VERIFIED`;
- exact artifact hashes;
- zero unauthorized repository changes.

This fulfills the first symbolic proof without dirtying the repository.

## 6. Complete source-calibration gate

Before Claude directs Codex, create a hash-verified `CalibrationContextManifest`. “Read the entire app” means comprehensive coverage of decision-relevant first-party material, not indiscriminate ingestion of secrets, dependencies, generated output, or private corpus data.

The manifest must inventory and establish precedence for:

- every current and historical owner steering prompt available locally;
- supersession and amendment relationships among those prompts;
- applicable `AGENTS.md`, nested instructions, and the Claude architect contract;
- current goal, phase charter, architecture, roadmap, ADRs, and acceptance criteria;
- architecture, operations, security, privacy, deployment, data-model, ontology, and Regular Exchange protocol documents authorized for provider disclosure;
- cloud audit and lessons learned;
- recovery antibody, RCA/practice index, adaptive throttle, self-reductive code ethos, and owner full-live console rules;
- blockchain architecture, consensus/token/wallet/ledger/STARK/Proof-of-Resonance research status, active decisions, deferred research, and known non-guarantees;
- all tracked first-party application/package source, tests, migrations, schemas, configuration, scripts, and operational documentation;
- current Git branches, commits, worktrees, dirty state, running processes, migrations, deployments, tests, races, failures, and critical/noncritical backlog;
- the next live milestone and rollback evidence.

Explicitly exclude:

- secrets and `.env` values;
- Keychain content;
- Sacred Inputs and private raw outputs;
- health, grief, account, user, device, or network records;
- Dropbox corpus documents unless separately sanitized and explicitly authorized;
- database dumps and production records;
- wallet, validator, seed, signing, and encryption keys;
- `node_modules`, vendor trees, build artifacts, caches, binaries, generated output, and lockfile payloads not needed semantically.

Structurally inventory excluded generated/vendor material by path, type, size/hash, and reason where useful. Do not consume model context reading it line by line.

### Required calibration passes

Use a reproducible multi-pass process:

1. topology pass — components, data flows, ownership, dependencies, live/deploy state;
2. authority pass — active, amended, superseded, pending, and contradictory instructions;
3. semantic/goal pass — ethos, criticality, Occam's razor, throttle, live sequence, privacy, Regular Exchange, and blockchain boundaries;
4. implementation pass — tracked code/tests/migrations/configuration relevant to the active phase;
5. adversarial reconciliation — gaps, conflicts, stale assumptions, missing evidence, and unresolved questions.

One authoritative Claude architect synthesizes the result. Bounded read-only specialists may produce source-located notes, but they cannot issue directives or alter the architecture.

Claude must write a `CalibrationReceipt` containing:

- manifest and baseline digests;
- per-file or per-chunk coverage;
- material read directly;
- material structurally inventoried only;
- exclusions and reasons;
- active versus superseded instruction map;
- confirmed repository facts;
- owner-source facts;
- interpretations/inferences;
- unresolved contradictions;
- current critical path;
- next live milestone;
- governing invariants;
- areas in which Claude lacks evidence and therefore lacks directive authority.

Codex independently checks manifest completeness, hashes, scope, source locations, and unsupported claims. Claude may not mark `ARCHITECT_CALIBRATION_COMPLETE` until that audit passes.

Every later Claude directive must include `authority_basis` and `evidence_refs` tied to content paths/hashes. Claude must distinguish source fact, repository fact, inference, and recommendation. It may never manufacture a source-grounded claim from memory or a summary alone.

## 7. Architect–executor standard operating procedure

After calibration, Claude writes or updates the repository's existing canonical coordination SOP in its architect worktree. Do not create a duplicate manual when an authoritative equivalent already exists.

Do not assume Claude receives this Codex-facing addendum automatically. Implement two broker-controlled, versioned Claude runtime contracts:

1. `BootstrapArchitectContract` — permits the first proof exchange, source calibration, and SOP authorship but no application directive authority;
2. `ActiveArchitectContract` — incorporates the accepted SOP and every applicable active-oversight rule in this addendum after the second proof exchange passes.

These contracts are protected broker/policy artifacts. Claude cannot edit its own system contract. Codex must generate and audit them against this owner amendment; the broker records their digests and supplies the applicable contract on every Claude invocation.

The SOP must define:

- owner charter, authority order, and immutable owner gates;
- Claude and Codex decision rights;
- source precedence and calibration maintenance;
- worktree/path ownership and canonical integration;
- observable event and typed dialogue protocol;
- criticality rubric and fastest-falsifying-test rule;
- adaptive bandwidth throttle;
- time-bound delivery and velocity measures;
- deferral and post-live reconciliation;
- Codex challenge/safety-refusal behavior;
- paired execution/oversight ledgers;
- restart/recovery behavior;
- quota, network, sleep, and local-resource exhaustion behavior;
- two proof exchanges;
- companion-value circuit breaker;
- live-candidate and owner-deploy gates.

Codex audits the exact SOP commit for:

- fidelity to applicable repository/owner instructions;
- actual path and command accuracy;
- implementability;
- contradictions or ambiguous authority;
- privacy/security boundary;
- resource and latency implications;
- worktree cleanliness and ownership compliance;
- completeness of failure and recovery handling.

Codex returns a typed audit; it does not silently rewrite Claude's document. Claude makes bounded corrections until both attest to one exact SOP digest.

## 8. Second proof exchange — semantic readiness

After SOP acceptance, the broker issues a second one-use challenge bound to:

- accepted SOP digest;
- calibration-manifest and `CalibrationReceipt` digests;
- exact baseline commit;
- authority-policy and phase-charter digests;
- next bounded work-order identifier;
- a new nonce, lease, fencing token, and expiry.

Claude must write:

`architect-outbox/<handshake-id>/02_SOP_PROBE.json`

Codex independently verifies it and writes:

`executor-outbox/<handshake-id>/02_SOP_AUDIT_ACK.json`

Claude then reads the sealed acknowledgment and returns a typed round-trip closure. The broker emits `HANDSHAKE_2_PASS.json` and `ACTIVE_ARCHITECT_ENABLED` only when all semantic and cryptographic references agree and no unauthorized repository diff exists.

Expose `BIDIRECTIONAL_SOP_LOOP_VERIFIED` and all relevant hashes in the owner console. Retain the hash-linked receipts under the bridge retention policy; archive or remove harmless probe bodies without losing the evidence chain.

## 9. Claude's routine executive authority

After activation, Claude has autonomous authority over reversible, within-phase decisions that remain inside the approved goal, architecture, budget, security, privacy, and ownership envelope. Claude may:

- prioritize and reorder tasks;
- narrow a work order;
- choose the smallest implementation tranche;
- defer an evidence-backed noncritical item;
- stop or pause a low-yield agent/test at a safe point;
- request a bounded potential-critical probe;
- adjust the already-approved adaptive throttle;
- accept a validated Codex tranche into broker staging;
- request one bounded repair;
- replan within the current phase;
- issue the next work order from the accepted baseline;
- update its oversight/SOP learning records;
- recommend a release candidate.

This authority prevents routine choices from returning to the owner. It does not include:

- phase migration;
- public or production deployment;
- live irreversible migration;
- destructive action;
- secret creation/rotation or permission expansion;
- spending expansion;
- new external data exposure;
- wallet, validator, consensus, governance, or cryptographic-key change;
- canonical Regular Exchange core change;
- acceptance of unresolved critical risk.

Those remain the primary prompt's owner gates. This is the widest safe interpretation of “executive authority except phase migration”: Claude owns routine reversible execution direction, while consequential or irreversible gates remain with the owner.

## 10. Required decision-triggered dialogue

The broker continuously observes local state without continuously calling a model. Invoke Claude when any of these decision events occurs:

- milestone start or completion;
- new or superseding work order;
- implementation-batch receipt;
- scope or architecture change;
- confirmed or potential-critical discovery/reclassification;
- repeated failure, oscillation, or a second Codex repair failure;
- test exceeding its time/resource/evidence budget;
- throttle increase, taper, or abort;
- proposed noncritical deferral;
- integration or release-candidate decision;
- deploy/rollback recommendation;
- owner gate;
- unexpected restart/recovery;
- meaningful goal, latency, resource, quota, or throughput drift.

Do not require Claude approval for each file edit, shell command, passing focused test, or unchanged heartbeat within an accepted atomic work order.

Use a deterministic five-minute broker heartbeat while active work runs. An unchanged heartbeat does not invoke Claude. Trigger a bounded progress review when there has been no accepted evidence delta for twenty minutes, a budget is exceeded, or a defined drift threshold fires.

Every Codex event packet must include:

- work-order and baseline identifiers;
- changed paths/hashes or no-change reason;
- objective and goal contribution;
- elapsed versus budgeted time;
- tests/evidence and fingerprints;
- failures and unresolved items;
- criticality classifications;
- deferrals;
- local/provider resource use;
- next proposed action.

Every Claude oversight response must include:

- goal alignment;
- criticality disposition;
- velocity disposition;
- evidence of unnecessary work, repetition, or deferral pattern;
- the precise release-confidence gap;
- smallest next action;
- next timebox/evidence expectation;
- one directive:

`CONTINUE | ACCELERATE | NARROW | REORDER | DEFER_NONCRITICAL | CANCEL_LOW_YIELD | RUN_BOUNDED_CRITICAL_PROBE | TAPER_THROTTLE | PAUSE_AT_SAFE_POINT | OWNER_GATE`

Codex must acknowledge the directive or issue a typed challenge with evidence. Allow one automated reconciliation round. Route an unresolved authority or critical-risk conflict to the owner.

## 11. Criticality protocol

Use these states:

- `C0_ACTIVE_EMERGENCY` — ongoing compromise, key exposure, data loss/corruption, or unsafe public exposure; contain immediately.
- `C1_DEPLOYMENT_BLOCKER` — credible high-impact defect affecting authentication, privacy, secrets, data integrity, funds, consensus, rollback, or an indispensable live journey.
- `P1_POTENTIAL_CRITICAL` — a concrete causal path to C1 remains uncertain; run the smallest discriminating probe.
- `N1_SIGNIFICANT_NONCRITICAL` — bounded, reversible, incapable on current evidence of crossing a protected boundary; defer with evidence.
- `N2_MINOR` — cosmetic, localized, or low-impact optimization.

An item cannot be classified noncritical without blast radius, reversibility, dependencies, and evidence. Schedule pressure is never reclassification evidence.

A `P1` probe uses the existing adaptive throttle:

- define one falsifiable question;
- prefer the fastest source/log/static/focused-test check;
- reassess information gain every five minutes;
- perform a hard review at fifteen minutes;
- stop/reformulate a non-discriminating test;
- downgrade and defer if no credible critical path remains;
- treat the issue as blocking at a live gate if a credible critical path remains unresolved.

Claude cannot waive a failing deterministic safety test. Codex may challenge any criticality downgrade.

## 12. Paired oversight ledger

Implement a linked pair of broker-owned, append-only metadata ledgers outside Git—not two competing sources of application truth and not presently a blockchain:

### `ExecutionEvidenceLedger`

Records objective facts:

- orders;
- commits and diff hashes;
- test/evidence fingerprints;
- errors and recoveries;
- elapsed time and resource use;
- deferrals;
- acknowledgments and integration outcomes.

### `ArchitectOversightLedger`

Records Claude's source-backed judgments:

- event range reviewed;
- goal alignment/drift;
- criticality before/after;
- Codex scope, delay, repetition, or deferral patterns;
- acceleration directive;
- expected evidence/timebox;
- Codex acknowledgment/challenge;
- outcome and false-positive/false-negative disposition;
- lesson or SOP improvement candidate.

The oversight ledger references evidence IDs rather than copying code, diffs, or raw logs. Both ledgers use event IDs, parent hashes, phase/work-order IDs, baseline/policy digests, usage receipts, and a hash chain.

Store no user content, Sacred Input, private output, secrets, production records, provider hidden reasoning, or raw chain-of-thought. Promote only compact, validated lessons into the existing RCA/practice index.

## 13. Mandatory velocity review

At each decision review Claude must answer, with evidence:

1. Is this the shortest safe path to the next live milestone?
2. What currently consumes time without reducing critical risk or producing required functionality?
3. Is testing producing new evidence or repeating a still-valid fingerprint?
4. Has Codex deferred a credible potential-critical item?
5. Has Codex treated polish or noncritical debt as a release blocker?
6. What can be deleted, replaced, narrowed, consolidated, or deferred?
7. What exact next action produces the most release confidence per minute?
8. Is Claude's own review latency now the bottleneck?

When acceleration is warranted, Claude must identify a concrete scope reduction, cancellation, reuse, or sequencing change. “Please hurry” without an executable delta is not a valid directive.

## 14. Post-deployment joint scan

After owner-authorized deployment:

1. remain live unless monitoring establishes a credible C0/C1 condition;
2. jointly scan deferred N1/N2 items only for escalation paths or changed evidence;
3. repair any newly confirmed critical defect through incident containment, rollback analysis, focused correction, tests, and the applicable owner-gated release;
4. keep genuinely noncritical work in a small adaptive background allocation;
5. do not redeploy for polish alone;
6. record classification accuracy and improve the SOP/oversight rubric.

The default post-live allocation remains approximately 80–90% operation/current critical path and 10–20% noncritical background repair, adjusted only by evidence.

## 15. Companion-value circuit breaker

Measure the first three bounded joint cycles against the prior Codex-only baseline:

- accepted milestones per hour;
- first-pass acceptance;
- architect queue and handoff time;
- repeated work and unnecessary code churn;
- repair/rework prevented;
- owner interventions avoided;
- time to identify and resolve potential-critical risk;
- escaped critical defects;
- local resource pressure;
- provider usage per accepted milestone.

Architect queue plus handoff overhead should ordinarily remain below 10% of milestone wall time.

If Claude adds material latency without reducing owner steering, rework, or critical risk:

1. reduce context size and review cadence;
2. preserve decision-trigger events but remove low-value commentary;
3. run one bounded tuned cycle;
4. if no improvement occurs, enter `CODEX_PRIMARY_DEGRADED`.

In `CODEX_PRIMARY_DEGRADED`, Codex continues from the last approved phase charter; Claude becomes phase/critical/release reviewer only. Do not keep an inefficient companion loop merely because Max 20x is available.

## 16. Required new tests

Add tests for:

- first and second challenge success;
- stale, replayed, expired, mismatched, or wrong-baseline challenge;
- Claude and Codex writing outside their respective outboxes/worktrees;
- a probe that dirties the repository;
- calibration manifest omission, bad hash, false direct-read claim, and supersession conflict;
- SOP digest mismatch and unsafe authority;
- Claude attempting an owner-gated action;
- Codex safely challenging an unsafe or unsupported directive;
- Claude review of a partially written/uncommitted Codex file being denied;
- missing decision event;
- unchanged heartbeat causing no model call;
- false critical and false noncritical classification;
- a P1 probe exceeding its evidence/time budget;
- oversight ledger copying sensitive/raw content;
- unexpected restart between every bootstrap step;
- Max quota/network/sleep interruption;
- local memory/swap/thermal throttle;
- companion-value degradation and clean Codex-only continuation.

## 17. Acceptance criteria

`ACTIVE_ARCHITECT_ENABLED` requires all of the following:

1. The first hash-bound Claude-write/Codex-acknowledgment round trip passes without repository changes.
2. The calibration manifest covers every authoritative, first-party decision source or explicitly justifies exclusion.
3. Claude's direct-read/structural/excluded claims are reproducible and Codex-audited.
4. The SOP is written by Claude in its owned worktree and accepted against one exact digest.
5. The second SOP-bound round trip passes.
6. Claude has executable within-phase authority but no owner-gated authority.
7. Codex retains an independent safety challenge/refusal path.
8. Every decision event reaches Claude within its SLA; trivial edits and unchanged heartbeats do not.
9. The paired ledgers are linked, minimal, append-only, recoverable, and free of sensitive content.
10. The owner console visibly confirms both agents, both proof exchanges, calibration/SOP digests, current authority, and kill/degrade controls.
11. Local load controls preserve application services and critical tests.
12. The first joint cycles show that oversight improves delivery or risk detection; otherwise degradation works.

## 18. Immediate deliverables

Without rewriting the primary bridge prompt, implement and return:

1. the hardware/resource preflight receipt;
2. bootstrap schemas and state transitions;
3. first presence challenge and round-trip evidence;
4. hash-verified calibration manifest and source-precedence index;
5. Claude calibration receipt plus Codex audit;
6. canonical coordination SOP plus Codex audit;
7. broker-controlled bootstrap and active Claude runtime contracts plus digests;
8. second SOP challenge and round-trip evidence;
9. active decision-trigger and oversight schemas;
10. paired ledger implementation;
11. owner-console status additions;
12. adversarial/restart/resource tests;
13. one bounded live joint cycle and value measurement;
14. concise activation or degradation decision card.

Begin the bootstrap in isolation while Codex preserves momentum on already-approved work. Do not grant Claude directive authority until both proof exchanges, calibration, and SOP gates pass. Once they pass, Claude must act as an active, time-bound architect whose purpose is to accelerate the shortest safe path to live—not to increase commentary or process.
