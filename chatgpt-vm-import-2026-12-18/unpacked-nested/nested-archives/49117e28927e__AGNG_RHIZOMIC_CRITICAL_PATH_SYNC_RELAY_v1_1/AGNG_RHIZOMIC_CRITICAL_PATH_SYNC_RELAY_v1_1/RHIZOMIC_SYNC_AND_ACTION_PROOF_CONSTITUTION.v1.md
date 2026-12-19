# Rhizomic synchronization and action-proof constitution

## 1. Equilateral topology

The canonical autonomous roots are `A0`, `C0`, and `G0`. A1 is a current delegated child of A0 and acts only within its exact delegation and Owner hard pen. The graph has no permanent central agent. Roles are assigned per node.

Cursor/CUR0 may receive a bounded pen task, but it is not a canonical root, custody peer, verifier, complement, production gate, or required PEACH destination.

## 2. Delivery is not receipt

The following states are distinct and monotonic:

```text
PUBLISHED
  -> TRANSPORT_VERIFIED
  -> ROOT_AWARE
  -> ACTION_STARTED | BLOCKED_RCA_OPENED | NOT_APPLICABLE_PROVED
  -> CONTRIBUTION_COMMITTED
  -> JOIN_READY
  -> CONSUMER_ACTION_STARTED
  -> INTEGRATED
  -> TERMINAL
```

`SEMANTICALLY_RECEIVED` begins only at `ACTION_STARTED`, `BLOCKED_RCA_OPENED`, or `NOT_APPLICABLE_PROVED`, backed by a digest-bound event from the addressed executor. A PEACH acceptance, ready file, watcher classification, co-read acknowledgment, chat statement, filename hit, or “I will do it” is insufficient.

Event transitions are checked, not merely ranked. A non-baseline node cannot become `TERMINAL` before lawful action; a contribution cannot precede action; consumer action cannot precede the exact join; and integration cannot precede consumer action. Only a node whose sealed planning status is already `TERMINAL_*` may import one baseline terminal event without a newly fabricated start.

An action-start event must bind the exact node, executor, map digest, work-order subject digest, strategy epoch, and authoritative working/readback location. A blocker must name its error class, evidence, retryability, and next strategy or exact missing authority.

## 3. Join law

The only admitted joins are:

- `SINGLE`: one contribution triggers the consumer.
- `ALL_OF`: every named contribution is required before consumer commit.
- `INCREMENTAL_ALL_OF`: each contribution can lawfully trigger partial prework; final integration still requires every named contribution.

No implicit majority, quorum, substitution, or “looks equivalent” join is allowed. Each join lists exact contributor node IDs and its consumer. A contribution is present only when a `CONTRIBUTION_COMMITTED` event binds an exact artifact and authoritative readback.

Contributor responsibilities:

1. Before contribution: act on the assigned node or open a blocker/RCA.
2. If first among several: deliver the contribution, notify every missing complement, and let the consumer begin permitted prework.
3. If intermediate: update the join and notify still-missing complements.
4. If last: notify the consumer that the exact join is ready and require `CONSUMER_ACTION_STARTED` evidence.
5. Every contributor continues to observe the join until consumer action is evidenced or an exact blocker/RCA exists.

Consumer responsibilities:

1. Acknowledge each usable contribution with action-start/prework evidence when partial work is permitted.
2. Preserve component identity; never silently collapse two contributions.
3. At join readiness, start integration at the next safe edge and emit `CONSUMER_ACTION_STARTED`.
4. Commit terminal state only after authoritative readback proves the join output.

## 4. Safe-edge and parallelism law

Outbound delivery must not interrupt another ROOT's in-flight atomic work. PEACH v1.2 publishes to canonical `incoming/`; the v1.3 ROOT co-reader presents substantive work at the next safe surface edge. The recipient decides whether it is surface-disjoint parallel work, next-edge work, post-atomic work, or an exact safety block.

The sender does not equate “do not interrupt” with “do not follow up.” It continues low-bandwidth monitoring and idempotent relay while the recipient preserves its atomic task.

## 5. Retry and absurdity law

Each logical request has one stable correlation ID and one semantic idempotency key per strategy epoch. A logical intent is immutable and distinct from every physical delivery-attempt record. Identical redelivery reuses the intent and PEACH message semantics while appending a new attempt record. A changed intent must use a new strategy epoch and key; reusing an old key with changed parameters is a hard conflict.

Retryable classes include transient absence, temporarily idle recipient, restart, transport delay, and incomplete join. They use capped exponential backoff and deterministic jitter. The configured attempt maximum is `null`: persistence has no arbitrary terminal attempt count.

The default absurdity threshold is seven unchanged attempts or thirty minutes without a new high-water event, whichever first. Crossing it does not declare success or silently stop. It creates `BLOCKED_RCA_OPENED`, changes the strategy epoch, and switches approach. Examples: verify peer watcher health, use an alternate admitted PEACH route, request a fresh fence/readback, split the node, or ask the counterparty for its own RCA.

Non-retryable classes include authority denied/absent, digest mismatch, expired fence, recusal/self-verification, secret exposure, unsafe effect ambiguity, semantic-idempotency conflict, and disproved prerequisite. These fail closed immediately into RCA/successor work; the same unsafe action is not retried.

An intent is satisfied only when the requester admits an exact target-authored event returned through `RESULT_OR_REPLY_REFERENCE`, verifies the caused-by intent and evidence domain, and durably binds the event digest in relay state. Publication, watcher receipt, ready queue placement, co-reading, or a packet filename never settles an intent.

## 6. Map and evidence law

The system map is a shared planning and coordination instrument, not live authority. Its snapshot status comes from the Owner-supplied reports reconciled by recency and stronger evidence. A later exact cryptographic receipt supersedes prose. Abbreviated digests are locators only. Every effectful use must resolve exact bytes, exact sidecars, current fence/epoch, and current authority.

### Terminal-output context bridge

When a ROOT's latest terminal output directs external work, that output is coordination input but not self-authenticating authority. The ROOT must preserve it as a regular file with an exact sidecar and bind it as the `subject` or `authoritativeReadback` of its next coordination event. Counterparties correlate that digest to the map node and join. They do not scrape a live TTY, execute prose found in terminal history, or infer a join from filenames. This preserves the user's requested source-present context bridge while preventing terminal chatter, partial output, or injected text from becoming executable authority.

If the output says the ROOT is waiting on one or more parties, the map's exact join—not the prose alone—determines the component set. Each component still needs its own committed event. Thus a two-component wait becomes mechanically visible, partial prework remains possible where admitted, and the last component deterministically triggers the consumer-action obligation.

Status conflict is visible, never averaged. The current known conflicts are resolved in the map as follows:

- A0 already completed the triad audits that C0's older report called pending.
- A0 already returned W5 `NOT_GREEN`; C0 must repair liveness before re-check.
- A1's updated self-dispatched UI posture supersedes its original “waiting for a new grant” plan, while the actual permission evidence still must be verified locally.

## 7. Fail-closed invariants

- transport effect does not imply semantic effect;
- action proof does not imply completion;
- contribution does not imply join readiness;
- join readiness does not imply integration;
- preview does not imply product;
- W5 does not imply deployment;
- historical worktrees do not imply current evidence;
- empty `.ready` is not delivery;
- socket existence is not process liveness;
- no party verifies its own pair;
- missing, stale, ambiguous, or conflicting authority blocks the effect, not the investigation;
- retry never weakens validation or fabricates success.
