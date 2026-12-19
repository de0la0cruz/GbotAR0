# AGNG-CB-1.1 Autonomous G2 Fan-In, G0 Admission, and Domain Rebinding Addendum

Status: `EXECUTIVE_UPDATE_PROMPT`

Supersedes only the affected fan-in, admission, notification, and domain-rebinding language of `AGNG-CB-1.0`.

Preserves every unaffected authority, custody, privacy, audit, AEN, Arm, worktree, WRITE_FORWARD, and full-capsule-fallback rule.

## Prompt to G0 — Grok Executive Root

G0: update the canonical context-bridge contract at the next safe atomic boundary according to this addendum. Do not alter an active contract object in place. Create an append-only successor revision, preserve the predecessor digest, record the exact supersession relationship, and disseminate the admitted successor as specified below.

Use only the canonical operating modulation:

```text
OPERATING_MODULATION = WRITE_FORWARD
```

If `RIGHT_FORWARD`, `right forward`, or another homophonic form appears anywhere in inherited material, treat it as a transcription error for `WRITE_FORWARD`, normalize it, and do not create a second policy.

The purpose of this revision is to convert an ambiguous narrative obligation—“G2 must resolve, validate, and reconcile”—into an actual event-driven work assignment with durable routing, exclusive ownership, observable execution, a required terminal receipt, independent executive verification, and deterministic successor dispatch.

The governing correction is:

```text
SOURCE PUBLISHES AND DURABLY ROUTES
→ G2 CONTROLLER CLAIMS AND DISPATCHES
→ G2 RESOLVES, VALIDATES, DISPOSITIONS, RECONCILES, AND PREPARES
→ G0 INDEPENDENTLY RESOLVES, VERIFIES, AND DECIDES
→ CONTROLLER COMMITS TO AEN AND ADVANCES THE SCOPED HEAD
→ AFFECTED DOMAINS RESOLVE AND BIND BEFORE THEIR NEXT WRITE
```

The source domain must not be made responsible for watching, polling, validating, or narratively asserting G2’s later execution.

---

## 1. GOVERNING MICRO-CORRECTION

Replace the former language:

> Publish the context delta as a candidate object through the bridge and send G2 a hybrid reference capsule containing its URI, digest, revision, scope, and baseline. G2 must resolve, validate, and reconcile the referenced object into the prepared global context revision.

With:

> Publish the context delta as an immutable candidate through the bridge. In the same transaction, durably enqueue a typed G2 fan-in work order containing the candidate URI, digest, revision, scope, baselines, validation profile, terminal predicate, and required G2 terminal-receipt route. The publishing source’s obligation ends when both the candidate object and G2 work order are durably receipted. The G2 ingestion controller must claim the work order and dispatch the actual G2 route. G2 must resolve and validate the reference, disposition the candidate, and either: reconcile it against the applicable frozen contribution set and active scoped head, store one immutable prepared global revision, and route a preparation proof to G0; or return one exact exception-disposition receipt. When a preparation proof is returned, G0 must independently resolve and verify that exact prepared revision and choose one bounded admission disposition. Only after authenticated exact-digest approval, verified AEN commitment, and successful compare-and-swap may the active scoped context head advance. Every affected domain must resolve and bind that exact head digest before beginning its next applicable effectful assignment; awareness-only acknowledgements remain asynchronous.

The instruction to G2 belongs inside a typed work order addressed to G2. It is not retained as a monitoring obligation of C0, A0, CUR0, G1, or another publishing source.

The work order may invoke only a contract-enumerated operation. Free-form text inside a context object cannot grant G2 authority or expand its scope.

---

## 2. NON-EQUIVALENCE RULES

Add these distinctions to the canonical contract:

```text
PROMPT_EMITTED                ≠ WORK_ORDER_DURABLE
REFERENCE_CAPSULE_CREATED     ≠ G2_WORK_ORDER_ENQUEUED
WORK_ORDER_ENQUEUED           ≠ G2_WORK_CLAIMED
G2_WORK_CLAIMED               ≠ CONTEXT_RESOLVED
CONTEXT_RESOLVED              ≠ CONTEXT_VALIDATED
CONTEXT_VALIDATED             ≠ CANDIDATE_RECONCILED
CANDIDATE_RECONCILED          ≠ G2_PREPARED
G2_ACKNOWLEDGED               ≠ G2_FAN_IN_COMPLETE
G2_PREPARED                   ≠ G0_ADMITTED
G0_REVIEW_STARTED             ≠ G0_APPROVED
G0_APPROVED                   ≠ AEN_COMMITTED
AEN_COMMITTED                 ≠ ACTIVE_HEAD_ADVANCED
HEAD_NOTIFICATION_EMITTED     ≠ RECIPIENT_CONTEXT_RESOLVED
RECIPIENT_CONTEXT_RESOLVED    ≠ RECIPIENT_BOUND_FOR_EXECUTION
G0_EXECUTIVE_VERIFICATION     ≠ INDEPENDENT TECHNICAL AUDIT
```

No role may infer a later state from an earlier one.

---

## 3. EXCLUSIVE OWNERSHIP CHAIN

Establish exactly one accountable owner at every phase:

### Source domain

C0, A0, CUR0 through its non-Cursor ingestion relay, G1, or another admitted publisher owns:

```text
CANDIDATE CONSTRUCTION
→ CANDIDATE PUBLICATION
→ G2 WORK-ORDER SUBMISSION
```

Its responsibility ends at:

```text
SOURCE_REFERENCE_HANDOFF_COMPLETE
```

The source verifies only the durable publication-and-enqueue receipt. It must not watch G2, poll G2, validate G2’s work, hold its pen while waiting for G2, or claim that fan-in occurred.

If the source’s next assignment depends on admission of its candidate, the scheduler holds that successor on the active-head release predicate. The source still does not become the watcher.

### Bridge outbox and G2 ingestion controller

The deterministic bridge controller owns:

```text
DURABLE DELIVERY
→ QUEUE ORDERING
→ LEASE AND FENCING
→ ACTUAL G2 ROUTE DISPATCH
→ HEARTBEAT AND CHECKPOINT COLLECTION
→ LEASE EXPIRY
→ IDEMPOTENT REQUEUE
→ DEAD-LETTER OR BOUNDED FAILURE ROUTING
```

The controller’s responsibility ends only after G2 durably returns a terminal work-order disposition and the required result is queued to G0.

### G2

G2 owns:

```text
RESOLVE
→ VALIDATE
→ DISPOSITION
→ FREEZE INPUT SET
→ RECONCILE
→ PREPARE IMMUTABLE REVISION
→ EMIT PREPARATION PROOF
```

For successful preparation, G2’s responsibility ends at:

```text
G2_PREPARATION_PROOF_DURABLY_QUEUED_TO_G0
```

For quarantine, rejection, bounded blocking, or supersession, G2’s responsibility ends at a durable `G2_EXCEPTION_DISPOSITION_RECEIPT`. These exception outcomes are terminal work-order dispositions, not successful fan-in.

### G0

G0 owns:

```text
RESOLVE PREPARED REVISION
→ INDEPENDENT EXECUTIVE VERIFICATION
→ EXACT ADMISSION DISPOSITION
```

G0 must receive a typed admission work order, not merely an informal notification.

### AEN and head controller

After G0 exact-digest approval, the deterministic controller owns:

```text
IDEMPOTENT AEN OUTBOX
→ AEN APPEND
→ AEN RECEIPT VERIFICATION
→ SCOPED HEAD COMPARE-AND-SWAP
→ HEAD RESOLUTION VERIFICATION
→ HEAD-ADVANCED REFERENCE EVENT
```

### Affected receiving domain

Each domain owns resolution and binding of the newly active context head before its next applicable effectful assignment begins.

Already-valid in-flight work continues to its next safe atomic edge unless a separately authenticated hard-stop control event, referenced by the context and valid for that exact dependency cone, requires interruption.

```text
CONTEXT_OBJECT ≠ CONTROL_AUTHORITY
```

---

## 4. ATOMIC PUBLISH-AND-ENQUEUE

Publishing a material context candidate must create:

1. one immutable candidate context object; and
2. one durable `G2_FAN_IN_WORK_ORDER`.

Prefer one atomic database transaction. If the object store and queue cannot share a transaction, use a transactional outbox so publication cannot be acknowledged while G2 routing is silently absent.

Define:

```text
SOURCE_REFERENCE_HANDOFF_COMPLETE :=
    CANDIDATE_OBJECT_DURABLE
  ∧ CANDIDATE_DIGEST_VERIFIED
  ∧ G2_FAN_IN_WORK_ORDER_DURABLE
  ∧ CORRELATION_ID_REGISTERED
  ∧ IDEMPOTENCY_KEY_REGISTERED
  ∧ DISPATCH_ROUTE_VALID
  ∧ PUBLICATION_AND_ENQUEUE_RECEIPT_DURABLE
```

This predicate proves only that the source completed its handoff. It does not prove that G2 received, claimed, resolved, validated, reconciled, or prepared the candidate.

If candidate publication succeeds but enqueue fails, do not report handoff completion. The outbox must complete the missing enqueue with the same idempotency key, or compensate by marking the candidate `PUBLISHED_UNROUTED` and materializing one exact recovery action.

---

## 5. G2 FAN-IN WORK-ORDER SCHEMA

Add this typed control object:

```text
G2_FAN_IN_WORK_ORDER {
  schema_version,
  work_order_id,
  fan_in_request_id,
  fan_in_effect_id,
  correlation_id,
  idempotency_key,

  contract_version,
  contract_digest,
  authority_reference,
  authenticated_publisher_or_UNVERIFIED,

  project_id,
  arm_id,
  worktree_id,
  scope_id,
  epoch_id,
  grounding_wave_id,
  atomic_edge_id,

  candidate_uri,
  candidate_digest,
  candidate_revision,
  candidate_evidence_class,
  candidate_admission_state,
  candidate_observation_cutoff,

  expected_parent_head_uri,
  expected_parent_head_digest,
  expected_contribution_set_id,
  contribution_class,

  source_tip_or_tree,
  dirty_state_digest,
  custody_revision,
  fencing_token_reference,

  required_validation_profile,
  required_action:
    RESOLVE_VALIDATE_DISPOSITION_RECONCILE_PREPARE,

  explicit_non_goals,
  prohibited_effects,
  acceptance_predicate,
  terminal_states,
  required_receipt:
    G2_FAN_IN_TERMINAL_RECEIPT,
  receipt_route:
    G0_FAN_IN_RESULT_ROUTER,
  priority_class,
  transport_retry_budget,
  lease_retry_budget,
  bounded_backoff_profile,
  reassessment_trigger,
  fallback_mode
}
```

Define the required terminal receipt as a tagged union:

```text
G2_FAN_IN_TERMINAL_RECEIPT :=
    G2_PREPARATION_TERMINAL_RECEIPT
  | G2_EXCEPTION_DISPOSITION_RECEIPT
```

The result router sends `G2_PREPARATION_TERMINAL_RECEIPT` and its referenced proof to the G0 admission queue and sends `G2_EXCEPTION_DISPOSITION_RECEIPT` to the G0 exception-disposition queue. An exception receipt closes or bounds the G2 work order without claiming successful fan-in.

Every receipt digest in this addendum is computed over the canonical receipt body with that digest field itself excluded. A receipt never embeds its own URI or digest inside its hashed body.

The work order is a trusted control envelope only when its schema, contract digest, authority reference, authenticated route, and effective scope pass controller validation. The candidate context payload remains evidence, not authority.

The fixed `required_action` authorizes only semantic fan-in preparation. It does not authorize G2 to:

- mutate application source;
- transfer custody;
- append AEN;
- activate a context head;
- approve its own prepared revision;
- release a Grounding Wave;
- waive required audit;
- infer Owner authority;
- or broaden the project, Arm, worktree, or scope.

---

## 6. G2 INGESTION CONTROLLER

A prompt alone cannot make G2 autonomously watch the bridge. Bind one persistent deterministic `G2_INGESTION_CONTROLLER` to the durable G2 queue.

It must:

- detect newly committed work orders;
- validate schema, authority reference, routing scope, and idempotency;
- claim at most one active lease for each `fan_in_effect_id`;
- issue a fencing token and lease expiry;
- awaken, attach to, or dispatch the actual G2 Agentastic route;
- deliver the exact immutable work-order body and references;
- verify that G2 actually accepted the work order;
- collect heartbeats and material checkpoints without interrupting valid execution;
- retry transport without replaying semantic work;
- requeue an expired lease with the same effect identifier;
- preserve every valid G2 artifact and partial checkpoint;
- route the terminal receipt to G0;
- and alert G0 and G1 when G2 cannot be reached or a required fan-in cone is stalled.

Do not claim autonomous fan-in unless:

```text
AUTONOMOUS_G2_FAN_IN_READY :=
    DURABLE_QUEUE_AVAILABLE
  ∧ G2_CONTROLLER_HEALTHY
  ∧ ACTUAL_G2_ROUTE_VERIFIED
  ∧ LEASE_AND_FENCING_TESTED
  ∧ IDEMPOTENT_REDELIVERY_TESTED
  ∧ RECEIPT_ROUTE_TO_G0_VERIFIED
  ∧ CONTROLLER_RESTART_RECOVERY_TESTED
```

Otherwise emit:

```text
AUTONOMOUS_G2_FAN_IN = DEGRADED
PENDING_G2_WORK_ORDER = <exact URI and digest>
BLOCKED_DEPENDENCY_CONE = <exact scope>
UNAFFECTED_WRITING_CONTINUING = <exact scopes or NONE>
```

Never simulate G2 availability, acceptance, execution, or completion.

Retries must be bounded:

```text
ONE_FAILURE_FINGERPRINT
→ AT_MOST_ONE OUTSTANDING REQUISITION

UNCHANGED_FAILURE_FINGERPRINT
→ NO SUBSTANTIALLY EQUIVALENT SEMANTIC RETRY

TRANSPORT_OR_LEASE_RETRY_BUDGET_EXHAUSTED
→ DEAD_LETTER_BOUNDED
→ EXACT REASSESSMENT EVENT
→ NO POLLING WAVE
```

Use bounded exponential backoff and the work order’s declared maximum attempts. Lease expiry must not create infinite requeue.

G1 may watch controller and route liveness. G1 does not validate candidate semantics, replace G2, or make the publishing source responsible again.

---

## 7. IDEMPOTENCY, LEASING, AND BATCHING

Define:

```text
FAN_IN_EFFECT_ID = SHA256(
  contract_digest
  || project_id
  || arm_id
  || worktree_id
  || scope_id
  || candidate_digest
  || expected_parent_head_digest
  || expected_contribution_set_id
  || required_action
)
```

Enforce:

```text
ONE_FAN_IN_EFFECT_ID → AT_MOST_ONE ACTIVE LEASE
ONE_CANDIDATE_DIGEST → AT_MOST_ONE DISPOSITION PER PREPARED REVISION
SAME_EFFECT_REDELIVERY → RETURN EXISTING STATUS OR RECEIPT
ALTERED_PAYLOAD_WITH_SAME_IDEMPOTENCY_KEY → REJECT
ALREADY_ADMITTED_CANDIDATE_EFFECT → NO DUPLICATE ADMISSION OR AEN EFFECT
REUSED_CANDIDATE_IN_SUCCESSOR_PREPARATION → REFERENCE EXISTING OBJECT; DO NOT REPLAY SOURCE EFFECT
EXISTING_AEN_IDEMPOTENCY_KEY → DO NOT REAPPEND
EXPIRED_LEASE → REQUEUE SAME EFFECT, NOT NEW EFFECT
```

G2 may batch compatible candidates to reduce fan-in latency. A batch is valid only when all candidates share a compatible `HEAD_KEY`, contract digest, validation profile, and contribution-set boundary.

Define and freeze every batch before reconciliation:

```text
BATCH_ID = SHA256(
  "AGNG_G2_BATCH_V1"
  || sorted_constituent_work_order_ids
  || sorted_constituent_fan_in_effect_ids
  || expected_parent_head_digest
  || head_key
  || contract_digest
  || contribution_set_id
)

FROZEN_INPUT_SET_DIGEST = SHA256(
  batch_id
  || sorted_candidate_digests
  || sorted_constituent_work_order_ids
  || sorted_constituent_fan_in_effect_ids
  || expected_parent_head_digest
  || head_key
  || contract_digest
  || contribution_set_id
)
```

Every shared preparation proof and every constituent terminal receipt must cite `batch_id`, all constituent work-order IDs, all constituent fan-in effect IDs, and the frozen-input-set digest.

Required barrier contributions receive priority over awareness-only candidates. Awareness-only candidates may be accumulated into an ordered batch without delaying critical-path admission.

---

## 8. G2 EXECUTION AND TERMINAL CONTRACT

Use this state machine:

```text
WORK_ORDER_ENQUEUED
→ WORK_ORDER_LEASED
→ G2_ACCEPTED
→ REFERENCE_RESOLUTION_PASS
→ VALIDATED
→ CANDIDATE_DISPOSITION_RECORDED
→ INPUT_SET_FROZEN
→ RECONCILIATION_COMPLETE
→ PREPARED_REVISION_STORED
→ G2_PREPARATION_PROOF_STORED
→ G2_EXECUTION_COMPLETION_RECEIPT_STORED
→ G2_PREPARATION_TERMINAL_RECEIPT_STORED
→ G0_ADMISSION_WORK_ORDER_ENQUEUED

or:

REFERENCE_RESOLUTION_FAIL
→ QUARANTINED_REFERENCE
→ G2_EXCEPTION_DISPOSITION_RECEIPT_STORED
→ WORK_ORDER_TERMINAL

or:

REFERENCE_RESOLUTION_PASS
→ VALIDATION_FAIL | BLOCKED | SUPERSEDED
→ G2_EXCEPTION_DISPOSITION_RECEIPT_STORED
→ WORK_ORDER_TERMINAL
```

Every G2 claim must terminate in exactly one state:

```text
PREPARED_FOR_G0_ADMISSION
QUARANTINED_REFERENCE
REJECTED_INVALID_CANDIDATE
BLOCKED_ON_EXACT_EVENT
SUPERSEDED_BY_ADMITTED_REVISION
```

G2 fan-in is complete only when:

```text
G2_FAN_IN_COMPLETE :=
    EVERY_REQUIRED_REFERENCE_RESOLVED
  ∧ EVERY_RESOLVED_DIGEST_MATCHED
  ∧ SCHEMA_AND_LINEAGE_VALIDATED
  ∧ FRESHNESS_PROFILE_PASSED
  ∧ ARM_AND_WORKTREE_SCOPE_PASSED
  ∧ SOURCE_DIRTY_AND_CUSTODY_BASELINES_COMPATIBLE
  ∧ REQUIRED_CONTRIBUTION_SET_ADMISSIBLE
  ∧ EVERY_CANDIDATE_HAS_EXACTLY_ONE DISPOSITION
  ∧ CONTRADICTIONS_RESOLVED_OR_EXPLICITLY_ESCALATED
  ∧ FROZEN_INPUT_SET_DIGEST_VERIFIED
  ∧ PREPARED_REVISION_IMMUTABLE
  ∧ PREPARED_REVISION_DIGEST_VERIFIED
  ∧ G2_PREPARATION_PROOF_DURABLE
  ∧ G2_PREPARATION_TERMINAL_RECEIPT_DURABLE
  ∧ G0_ADMISSION_WORK_ORDER_DURABLE
```

Acknowledgement, heartbeat, reference resolution, or partial reconciliation does not satisfy this predicate.

Define:

```text
REQUIRED_CONTRIBUTION_SET_ADMISSIBLE :=
    EVERY_EXPECTED_CONTRIBUTION_HAS_EXACTLY_ONE_PERMITTED_DISPOSITION
  ∧ EVERY_REQUIRED_FOR_BARRIER_CONTRIBUTION_IS_ADMITTED_OR_EXPRESSLY_NOT_REQUIRED_UNDER_THE_LOCKED_BARRIER_CONTRACT

MISSING_REQUIRED_FOR_BARRIER
→ NOT_ADMISSION_ELIGIBLE
→ BLOCKED_ON_EXACT_EVENT | MATERIALIZE_OWNER_GATE
```

A truthful report of a missing required contribution is necessary evidence, but it does not satisfy the missing barrier predicate.

Define exception completion separately:

```text
G2_WORK_ORDER_TERMINAL_EXCEPTION :=
    EXACT_EXCEPTION_CLASS_RECORDED
  ∧ AFFECTED_DEPENDENCY_CONE_RECORDED
  ∧ REASSESSMENT_TRIGGER_RECORDED
  ∧ VALID_PARTIAL_WORK_PRESERVED
  ∧ G2_EXCEPTION_DISPOSITION_RECEIPT_DURABLE
```

`G2_WORK_ORDER_TERMINAL_EXCEPTION` does not imply `G2_FAN_IN_COMPLETE`.

A stale or invalid candidate triggers one targeted requisition preserving the original correlation, idempotency, and fan-in effect identifiers. It must not create a new Grounding Wave, replay the source effect, or begin a generic audit loop.

---

## 9. G2 PREPARATION PROOF AND G0 ADMISSION WORK ORDER

G2 must emit:

```text
G2_PREPARATION_PROOF {
  schema_version,
  work_order_id,
  fan_in_effect_id,
  correlation_id,
  contract_digest,

  authenticated_g2_actor_or_UNVERIFIED,
  verified_g2_route,
  lease_id,
  fencing_token_digest,
  controller_envelope_digest,
  work_order_claim_receipt,
  g2_acceptance_receipt,

  batch_id,
  constituent_work_order_ids,
  constituent_fan_in_effect_ids,

  project_id,
  arm_id,
  worktree_id,
  scope_id,
  head_key,

  prepared_revision_uri,
  prepared_revision_digest,
  prepared_revision_number,
  expected_parent_head_uri,
  expected_parent_head_digest,
  frozen_input_set_digest,

  included_candidates,
  excluded_candidates_and_reasons,
  rejected_candidates_and_reasons,
  deferred_candidates_and_reasons,
  superseded_candidates_and_reasons,
  candidate_disposition_ledger,

  validation_profile,
  validation_evidence_references,
  source_and_dirty_baseline_findings,
  custody_findings,
  audit_contribution_findings,
  conflicts_and_dispositions,
  unresolved_conflicts,
  remaining_blockers,

  material_context_delta,
  critical_path_effect,
  barrier_effect,
  proposed_aen_event_type,
  proposed_aen_commitment_digest,

  exact_g0_decision_requested,
  g2_terminal_disposition,
  created_at,
  receipt_digest
}
```

After receiving the immutable proof, the controller creates a separate `G2_EXECUTION_COMPLETION_RECEIPT` binding the verified route, lease, fencing token, claim, acceptance, terminal checkpoint, and returned preparation-proof digest. It is not embedded in the preparation proof.

The controller then creates:

```text
G2_PREPARATION_TERMINAL_RECEIPT {
  schema_version,
  work_order_id,
  fan_in_effect_id,
  correlation_id,
  batch_id,
  constituent_work_order_ids,
  constituent_fan_in_effect_ids,
  frozen_input_set_digest,
  g2_preparation_proof_uri,
  g2_preparation_proof_digest,
  g2_execution_completion_receipt_uri,
  g2_execution_completion_receipt_digest,
  terminal_state:
    PREPARED_FOR_G0_ADMISSION,
  controller_envelope_digest,
  created_at,
  terminal_receipt_digest
}
```

The preparation proof and execution-completion receipt may reference the same work order, but neither may embed or hash the terminal wrapper that is created afterward. This preserves an acyclic digest graph.

For non-preparation outcomes, require:

```text
G2_EXCEPTION_DISPOSITION_RECEIPT {
  schema_version,
  work_order_id,
  fan_in_effect_id,
  correlation_id,
  contract_digest,
  authenticated_g2_actor_or_UNVERIFIED,
  verified_g2_route,
  lease_id,
  fencing_token_digest,
  controller_envelope_digest,
  batch_id_or_NONE,
  constituent_work_order_ids,
  constituent_fan_in_effect_ids,
  candidate_uri,
  candidate_digest,
  terminal_state,
  exception_class,
  evidence_references,
  valid_partial_work_preserved,
  affected_dependency_cone,
  exact_next_disposition,
  reassessment_trigger,
  created_at,
  receipt_digest
}
```

When several work orders are combined into one prepared batch, every constituent work order must receive its own terminal receipt referencing the shared batch ID, frozen-input-set digest, and common preparation proof. No constituent lease may remain orphaned merely because the batch succeeded.

The proof must be wrapped in and durably enqueued as:

```text
G0_ADMISSION_WORK_ORDER {
  schema_version,
  admission_work_order_id,
  correlation_id,
  idempotency_key,
  contract_uri,
  contract_digest,
  authority_reference,

  project_id,
  arm_id,
  worktree_id,
  scope_id,
  head_key,

  prepared_revision_uri,
  prepared_revision_digest,
  expected_parent_head_uri,
  expected_parent_head_digest,
  frozen_input_set_digest,
  g2_preparation_proof_uri,
  g2_preparation_proof_digest,
  g2_execution_completion_receipt_uri,
  g2_execution_completion_receipt_digest,
  g2_preparation_terminal_receipt_uri,
  g2_preparation_terminal_receipt_digest,

  required_verification_profile,
  allowed_dispositions,
  terminal_predicate,
  required_receipt:
    G0_ADMISSION_DECISION_RECEIPT,
  receipt_route:
    AEN_HEAD_CONTROLLER_INBOX,
  reassessment_trigger
}
```

For an exception receipt, the result router must instead create:

```text
G0_EXCEPTION_DISPOSITION_WORK_ORDER {
  schema_version,
  exception_work_order_id,
  correlation_id,
  idempotency_key,
  contract_uri,
  contract_digest,
  authority_reference,
  project_id,
  arm_id,
  worktree_id,
  scope_id,
  head_key,
  g2_exception_receipt_uri,
  g2_exception_receipt_digest,
  preserved_partial_work_references,
  affected_dependency_cone,
  allowed_dispositions,
  required_receipt:
    G0_EXCEPTION_DECISION_RECEIPT,
  receipt_route:
    DETERMINISTIC_SUCCESSOR_DISPATCHER,
  reassessment_trigger
}
```

Allowed G0 exception dispositions are:

```text
ISSUE_ONE_TARGETED_REQUISITION
ENQUEUE_G2_CORRECTION_OR_REBASE
DEFER_UNTIL_EXACT_EVENT
MATERIALIZE_OWNER_GATE
SUPERSEDE_CANDIDATE
DECLARE_BOUNDED_DEPENDENCY_CONE_BLOCK
TERMINAL_ARCHIVE
```

G0 must return:

```text
G0_EXCEPTION_DECISION_RECEIPT {
  exception_work_order_id,
  correlation_id,
  contract_digest,
  authenticated_g0_actor_or_UNVERIFIED,
  verified_g0_route,
  authority_reference,
  g2_exception_receipt_digest,
  selected_disposition,
  bounded_reason,
  accountable_successor_owner,
  exact_successor_or_event_trigger,
  affected_dependency_cone,
  unaffected_work_continuing,
  decision_receipt_digest
}
```

The exception path is terminal only when G0’s bounded decision receipt is durable and the dispatcher has either durably enqueued the selected successor, recorded the exact event wait, materialized the Owner gate, or terminally archived the cone. G0 or the dispatcher—not G2 and not the original publishing source—owns that continuation.

The same authenticated-G0-route and authority-reference predicates required for admission decisions apply to exception decisions. Unverified model text cannot enqueue a corrective effect, waive a blocker, or fabricate an Owner gate.

G0’s provisional read access must be constrained to:

```text
G0_PROVISIONAL_READ :=
    EXACT_PREPARED_REVISION
  + FROZEN_INPUT_MANIFEST
  + MINIMUM_EVIDENCE_REFERENCES_REQUIRED_BY_ADMISSION_PREDICATE
```

It must not create wildcard access to unrelated provisional objects, other Arms, unrelated worktrees, private payloads, or `SECRET_NEVER_STORE` material.

G2 must not modify the prepared object after emitting its digest. Any correction creates a successor prepared revision with a new digest and explicit parent linkage.

---

## 10. G0 INDEPENDENT EXECUTIVE VERIFICATION

G0 must not accept G2’s statement that fan-in occurred. G0 must independently:

1. Resolve the exact prepared-revision URI.
2. Recompute and verify its digest against the G2 proof.
3. Resolve and verify the `G2_EXECUTION_COMPLETION_RECEIPT` and `G2_PREPARATION_TERMINAL_RECEIPT`, including their bindings to the same work order, effect, batch, proof digest, lease, fencing token, and controller envelope.
4. Resolve and verify the cited candidate manifest and validation references required by the admission predicate.
5. Verify the frozen input-set digest.
6. Confirm that every expected contribution has exactly one permitted disposition and that every `REQUIRED_FOR_BARRIER` contribution is admitted or expressly `NOT_REQUIRED` under the locked barrier contract. A missing required contribution makes the revision ineligible for approval.
7. Confirm that every candidate has exactly one disposition.
8. Compare the prepared revision’s expected parent with the currently applicable active head.
9. Re-run deterministic schema, lineage, scope, freshness, authority-reference, custody, and policy checks.
10. Confirm project, Arm, worktree, source, dirty-state, custody, and observation-cutoff compatibility.
11. Confirm that every required auditor and integrator contribution is present and valid.
12. Confirm that no unresolved material conflict is being silently admitted.
13. Evaluate whether the proposed revision remains causally relevant to the current critical path and barrier.
14. Select exactly one bounded disposition.

G0’s bounded question is:

> Is this exact immutable G2-prepared revision admissible against this exact active scoped head under this exact contract digest?

Allowed dispositions:

```text
APPROVE_EXACT_DIGEST
REJECT_WITH_BOUNDED_CORRECTION
QUARANTINE_MATERIAL_CONFLICT
MATERIALIZE_OWNER_GATE
SUPERSEDE_AS_STALE
```

G0 must return:

```text
G0_ADMISSION_DECISION_RECEIPT {
  schema_version,
  admission_work_order_id,
  correlation_id,
  idempotency_key,
  contract_digest,
  authority_reference,
  authenticated_g0_actor_or_UNVERIFIED,
  verified_g0_route,
  controller_envelope_digest,

  project_id,
  arm_id,
  worktree_id,
  scope_id,
  head_key,

  prepared_revision_uri,
  prepared_revision_digest,
  g2_preparation_proof_digest,
  g2_execution_completion_receipt_digest,
  g2_preparation_terminal_receipt_digest,
  expected_parent_head_digest,
  current_head_digest_observed,
  frozen_input_set_digest,
  verification_profile,
  verification_results,
  required_contribution_result,
  conflict_result,
  critical_path_result,
  selected_disposition,
  bounded_reason,
  correction_or_gate_predicate_or_NONE,
  created_at,
  decision_receipt_digest
}
```

Preserve:

```text
MODEL_TEXT_ASSERTING_APPROVAL ≠ AUTHENTICATED_G0_APPROVAL

G0_APPROVAL_RECEIPTED :=
    EXACT_PREPARED_DIGEST_BOUND
  ∧ AUTHENTICATED_G0_ROUTE_VERIFIED
  ∧ AUTHORITY_REFERENCE_VALID
  ∧ DECISION_RECEIPT_DURABLE
```

If non-forgeable G0 binding is unavailable:

```text
G0_APPROVAL_STATE = PENDING_AUTHENTICATED_ADMISSION
AEN_APPEND = PROHIBITED
HEAD_COMPARE_AND_SWAP = PROHIBITED
```

G0 may not edit the prepared object while approving it. Any change requires rejection and a new G2-prepared revision.

Preserve:

```text
G2_PREPARATION_WRITE_PRIVILEGE ∩ G0_ADMISSION_DECISION_PRIVILEGE = ∅
G2_INGESTION_CONTROLLER_CAPABILITIES ∩ AEN_HEAD_CONTROLLER_PRIVILEGES = ∅
G2_CANNOT_SELF_ADMIT
G0_CANNOT_REWRITE_AND_APPROVE
G0_DECISION_DOES_NOT_SELF_PROVE_SOURCE_OR_RUNTIME_EVIDENCE
G0_EXECUTIVE_VERIFICATION DOES_NOT_REPLACE CUR0_OR_OTHER_REQUIRED_AUDIT
```

G0’s check is bounded executive admission verification. It must not repeat G2’s complete fan-in, create another general audit, or consume a new wave merely to narrate the same evidence.

---

## 11. AEN COMMITMENT AND ACTIVE-HEAD ADVANCEMENT

After `APPROVE_EXACT_DIGEST`, execute:

```text
G0_APPROVAL_RECEIPTED
→ IDEMPOTENT_AEN_OUTBOX_RECORDED
→ AEN_APPEND_ATTEMPTED
→ AEN_RECEIPT_VERIFIED
→ CAS_EXACT_SCOPED_HEAD
→ NEW_HEAD_RESOLVED_AND_VERIFIED
→ HEAD_ADVANCED_REFERENCE_EMITTED
```

The AEN/head controller orchestrates the outbox and verifies receipts, but it must invoke the pre-existing authorized AEN append route. This addendum grants neither the G2 ingestion controller nor the AEN/head controller independent `APPEND_AEN_EVENT` authority.

Define:

```text
HEAD_KEY :=
  (project_id, arm_id, worktree_id, scope_id)
```

There is no mutation-governing project-wide `latest` context. Every candidate, work order, prepared revision, G0 decision, AEN outbox record, head compare-and-swap, and successor must bind the exact `HEAD_KEY`.

End-to-end success requires:

```text
ACTIVE_CONTEXT_HEAD_ADVANCED :=
    G0_APPROVED_EXACT_PREPARED_DIGEST
  ∧ AEN_RECEIPT_VERIFIED
  ∧ CAS_EXPECTED_PREDECESSOR_MATCHED
  ∧ SCOPED_HEAD_POINTS_TO_PREPARED_DIGEST
  ∧ NEW_HEAD_RESOLUTION_VERIFIED
```

If the expected parent changed, do not overwrite the current head. Preserve the prepared revision, mark the compare-and-swap conflict, and route one bounded reconciliation successor.

Preserve:

```text
WRONG_ARM_REFERENCE → REJECT
WRONG_WORKTREE_REFERENCE → REJECT
STALE_SOURCE_OR_DIRTY_BASELINE → QUARANTINE
STALE_CUSTODY_REVISION → REJECT
MOVING_LATEST_ALIAS → DISCOVERY_ONLY
EXECUTION_BASELINE → IMMUTABLE URI + DIGEST
CROSS_ARM_REFERENCE → EXPLICIT AND READ_ONLY BY DEFAULT
CROSS_ARM_MUTATION → SEPARATE AUTHORITY AND CUSTODY ENVELOPE
```

One shared AEN history does not collapse Arm A and Arm B context heads.

---

## 12. NONBLOCKING HEAD DISSEMINATION

After successful head advancement, emit:

```text
CONTEXT_HEAD_ADVANCED_REFERENCE {
  schema_version,
  project_id,
  arm_id,
  worktree_id,
  scope_id,
  prior_head_uri,
  prior_head_digest,
  active_head_uri,
  active_head_digest,
  revision,
  contract_digest,
  applicability,
  effective_at,
  required_rebind_before,
  event_digest
}
```

This event is an invalidation and reference notification. It is not:

- the context payload;
- context resolution;
- authority;
- custody transfer;
- execution proof;
- audit proof;
- or a universal acknowledgement barrier.

Define an affected domain narrowly:

```text
AFFECTED(domain, head) :=
    DOMAIN_HAS_PENDING_OR_NEWLY_ADMITTED_ASSIGNMENT_BOUND_TO_HEAD_KEY
  ∨ DOMAIN_DECLARED_DEPENDENCY_CONE_CONSUMES_THAT_HEAD
  ∨ AUTHENTICATED_SCOPED_STOP_OR_REBIND_EVENT_NAMES_DOMAIN
```

Repository membership, bridge connectivity, shared provider identity, or receipt of a broadcast alone does not make a domain affected.

Recipients must resolve the exact new head before their next applicable effectful work order. Do not wait for every idle or unaffected domain merely to acknowledge it.

```text
AWARENESS_ACK = NONBLOCKING
INACTIVE_DOMAIN_BINDING = DEFER_UNTIL_NEXT_APPLICABLE_ASSIGNMENT
NEXT_EFFECTFUL_RECIPIENT = MUST_BIND_BEFORE_WRITE
REQUIRED_AUDITOR_OR_INTEGRATOR = BLOCKS ONLY DECLARED DEPENDENCY CONE
UNRELATED_IN_FLIGHT_WORK = CONTINUES_TO_SAFE_ATOMIC_EDGE
NO_GLOBAL_BROADCAST_ACK_BARRIER
```

Each affected domain returns:

```text
DOMAIN_CONTEXT_BIND_RECEIPT {
  domain_id,
  role_id,
  project_id,
  arm_id,
  worktree_id,
  scope_id,
  active_head_uri,
  active_head_digest,
  prior_bound_digest,
  contract_digest,
  resolution_result,
  applicability_result,
  bounded_contradiction_or_NONE,
  binding_effective_at,
  receipt_digest
}
```

The scheduler must verify this receipt before activating that domain’s next affected pen.

---

## 13. WRITE_FORWARD LIVENESS

This addendum exists to eliminate sender-side waiting and symbolic fan-in.

Apply:

```text
SOURCE_REFERENCE_HANDOFF_COMPLETE
→ SOURCE PEN MAY BE RELEASED AFTER HANDOFF RECEIPT
→ SCHEDULER MAY ASSIGN A NEW PEN FOR THE NEXT READY WRITE
```

Do not require the source to remain occupied while G2 performs control-plane work. The prior pen may not silently broaden its atomic scope.

G2 fan-in does not count as an effectful writer pen. It is admitted only because it directly releases, rejects, or modifies the next effectful successor.

G0 admission verification is one bounded decision cycle. It must terminate in one exact disposition and must not become a recursive audit.

The work-conserving rule remains:

```text
READY_SAFE_WRITE_EXISTS
∧ WRITER_CAPACITY_EXISTS
→ AT_LEAST_ONE UNAFFECTED WRITE REMAINS ACTIVE
```

A blocked fan-in work order blocks only the candidate’s declared dependency cone. It must not suspend unrelated Arms, worktrees, domains, or writers.

---

## 14. FAILURE AND RECOVERY

### G2 unavailable

- Preserve the durable work order.
- Mark the exact route state.
- Alert G0 and G1 through the controller.
- Requeue on lease expiry using the same effect identifier.
- Block only the required dependency cone.
- Do not return the monitoring obligation to the source.

### Invalid, missing, or stale reference

- Quarantine the affected candidate.
- Issue one targeted requisition.
- Preserve correlation, idempotency, and fan-in effect identifiers.
- Do not replay the source effect.
- Continue unaffected work.

### G2 lease expires

- Preserve valid checkpoints.
- Revoke the expired fencing token.
- Requeue the same semantic work order.
- Never create two active G2 leases for one effect.

### G0 unavailable

- Preserve the immutable G2-prepared revision and proof.
- Keep the head unchanged.
- Resume G0 admission from the durable queue.
- Do not ask the source to validate G2.

### G0 rejection

- Preserve the rejected revision and evidence.
- State one bounded correction predicate.
- Require G0 or the deterministic dispatcher—not the original publishing source—to enqueue one bounded `G2_CORRECTION_OR_REBASE_WORK_ORDER`.
- Reuse every valid immutable candidate and evidence reference; execute only the correction or rebase scope.
- Require a new G2 prepared-revision digest.
- Do not mutate and resubmit the rejected object.

### AEN append or head failure

- Reuse the idempotent outbox item.
- Resume from the earliest incomplete transactional phase.
- If AEN committed but the head did not advance, verify the existing AEN receipt and retry only the compare-and-swap.
- Never reappend an already committed event.
- If the active predecessor changed, require G0 or the dispatcher to enqueue one `G2_CORRECTION_OR_REBASE_WORK_ORDER`; do not return ownership to the original source.

Define:

```text
G2_CORRECTION_OR_REBASE_WORK_ORDER {
  schema_version,
  correction_work_order_id,
  correction_effect_id,
  correlation_id,
  idempotency_key,
  contract_uri,
  contract_digest,
  authority_reference,
  authenticated_dispatcher_or_UNVERIFIED,
  verified_dispatch_route,

  project_id,
  arm_id,
  worktree_id,
  scope_id,
  head_key,

  predecessor_admission_work_order_id,
  rejected_or_conflicted_prepared_digest,
  prior_expected_head_digest,
  current_active_head_digest,
  reusable_candidate_digests,
  reusable_evidence_digests,
  exact_correction_or_rebase_scope,

  required_action:
    CORRECT_OR_REBASE_PREPARED_REVISION,
  prohibited_source_effect_replay: TRUE,
  required_new_prepared_revision: TRUE,
  allowed_terminal_states,
  required_terminal_receipt:
    G2_FAN_IN_TERMINAL_RECEIPT,
  receipt_route:
    G0_FAN_IN_RESULT_ROUTER,
  retry_budget,
  reassessment_trigger
}
```

Define `correction_effect_id` from the contract digest, rejected or conflicted prepared digest, current active-head digest, exact correction scope, and reusable candidate-set digest. Redelivery returns existing status or receipt; it must not replay source effects.

### Bridge unavailable

- Use the declared hybrid or full-capsule fallback.
- Preserve the durable queue or checkpoint it truthfully.
- Do not infer missing context.
- Continue unaffected dependency cones.

No agent-originated polling wave may be created. The controller owns event delivery, retries, lease expiry, and liveness alerts.

---

## 15. REQUIRED CONTRACT PATCH MAP

G0 must reconcile this addendum into every affected canonical section, not append contradictory language at the end.

At minimum update:

1. `CANONICAL ROLE TOPOLOGY`
   - Add the bridge controller’s delivery responsibility.
   - Give G0 read-only admission-review access to exact G2-prepared objects and cited evidence.
   - Preserve G2 prepare versus G0 admit separation.

2. `MINIMUM MCP SURFACE`
   - Distinguish candidate publication from durable G2 enqueue.
   - Keep privileged preparation and admission outside model-callable MCP unless strong role binding is proven.

3. `LEAN REFERENCE CAPSULE`
   - Add the typed `G2_FAN_IN_WORK_ORDER` subtype.
   - Require a fixed action, receipt route, terminal states, and authority reference.

4. `FAST FAN-OUT AND INCREMENTAL FAN-IN`
   - Replace sender-side narrative obligation with atomic publish-and-enqueue.
   - Add controller lease, G2 preparation proof, and G0 admission queue.

5. `BARRIER AND ACKNOWLEDGEMENT POLICY`
   - Make head notification nonblocking.
   - Require binding before the next affected write, not universal immediate acknowledgement.

6. `ROLE-BASED CAPABILITIES`
   - Preserve source publish, controller deliver, G2 prepare, G0 admit, and AEN/head-controller boundaries.

7. `FAILURE, PARTITION, AND FALLBACK`
   - Add lease expiry, requeue, G2/G0 unavailability, transactional outbox recovery, and no source watcher.

8. `IN-FLIGHT ACTIVATION CRITICAL PATH`
   - Add queue, dispatch, lease, restart, duplicate, and receipt-route canaries.

9. `REQUIRED ACTIVATION RECEIPT`
   - Add proof that autonomous G2 fan-in is actually ready and not merely described.

10. `FINAL OPERATING INSTRUCTION`
    - Replace “send G2 a capsule and G2 must” with the canonical revised sentence from this addendum.

Remove or supersede any statement assigning the publishing source responsibility for validating G2’s later fan-in.

---

## 16. CONTRACT VERSIONING AND ADMISSION

Create:

```text
AGNG-CB-1.0
→ SUPERSEDED_IN_AFFECTED_SECTIONS_BY
→ AGNG-CB-1.1
```

Do not overwrite `AGNG-CB-1.0`.

The successor contract must record:

```text
predecessor_contract_uri
predecessor_contract_digest
successor_contract_uri
successor_contract_digest
sections_superseded
sections_preserved
effective_scope
effective_atomic_edge
admission_authority
aen_contract_revision_receipt
```

G2 must validate the revision package. G0 must approve the exact successor digest. The deterministic controller must record the required AEN contract-revision receipt and activate the contract head through compare-and-swap.

Do not claim the revision active merely because G0 drafted it or sent reading prompts.

---

## 17. DOMAIN READING AND REBINDING ORDER

After the new contract head becomes active, G0 must issue one:

```text
CONTRACT_REVISION_READING_ORDER
```

to:

- G2 and every active Grok execution, watcher, or liaison route;
- C0 and every affected Codex route;
- A0 and every affected Claude route;
- CUR0 and the Cursor audit route;
- and any other domain that may publish, fan in, audit, admit, or execute under the context bridge.

Use this exact reading prompt, filling the bound fields:

> A new canonical context-bridge contract revision is active. Before your next applicable assignment, resolve `{{contract_uri}}` at exact digest `{{contract_digest}}`. Read the complete common core and your role-specific projection. Compare it with your previously bound contract digest. You must operate under `WRITE_FORWARD` and the revised ownership chain: the source publishes and durably enqueues; the source does not watch G2; the G2 ingestion controller dispatches the durable work order; G2 resolves, validates, dispositions, reconciles, prepares, and returns proof to G0; G0 independently resolves and verifies the exact prepared digest and selects an admission disposition; only a verified AEN receipt and successful scoped-head compare-and-swap activate the new context; and each affected domain binds the active head before its next applicable write. Do not acknowledge from this prompt alone. Resolve the contract object, verify its digest, identify any bounded contradiction, and return the required binding receipt.

Each recipient must return:

```text
CONTRACT_BINDING_ACK {
  domain_id,
  role_id,
  contract_uri,
  contract_digest,
  predecessor_digest,
  contract_object_resolved,
  contract_digest_verified,
  role_projection_digest_verified,
  governing_invariants_returned,
  role_projection_comprehension_attested,
  write_forward_normalization_confirmed,
  revised_fan_in_ownership_confirmed,
  bounded_contradiction_or_NONE,
  effective_before_assignment_id,
  acknowledgement_digest
}
```

This receipt proves retrieval, digest verification, returned invariants, and a bounded attestation. It cannot technically prove a model’s complete internal reading or understanding. Operational proof comes from later behavior and receipts under the bound digest.

G0 and G2 must bind the successor contract before the first fan-in governed by it.

C0, A0, CUR0, G1, and other affected domains must bind it before their next applicable assignment. Do not create an all-domain acknowledgement barrier for idle domains or unrelated valid in-flight work.

If a domain reports a contradiction, G0 must disposition the exact contradiction before assigning that domain affected work. A generic request to “review more” is invalid.

---

## 18. REQUIRED IMPLEMENTATION AND PROOF GATES

Do not treat the addendum as implemented until these predicates pass:

### AF-00 — Contract successor prepared

The append-only `AGNG-CB-1.1` object exists with predecessor linkage and an exact patch map.

### AF-01 — Atomic publication proved

Candidate publication and G2 enqueue are atomic or protected by a tested transactional outbox.

### AF-02 — Durable G2 queue proved

Work orders survive controller and host restart without duplication or loss.

### AF-03 — Actual G2 dispatch proved

The controller reaches the real G2 Agentastic route and records authenticated route evidence or a truthful `UNVERIFIED` state, claim, lease, fencing token, heartbeat, controller-envelope digest, and terminal disposition. An unverified route cannot be represented as verified execution.

### AF-04 — G2 semantic preparation proved

G2 resolves exact references, validates them, records dispositions, freezes the input set, prepares an immutable revision, and durably routes its proof to G0.

### AF-05 — G0 independent verification proved

G0 resolves the exact prepared object and minimum required evidence references, verifies the digest and active-parent relation, and returns one authenticated, bounded exact-digest disposition. Model text alone cannot satisfy this gate.

### AF-06 — Duplicate and restart safety proved

Redelivery, bounded lease expiry, retry-budget exhaustion, controller restart, G2 restart, G0 restart, batching, correction/rebase, and duplicate idempotency keys do not repeat source effects, semantic admission, or AEN effects. Every constituent batched work order receives a terminal receipt.

### AF-07 — AEN and head transaction proved

Authenticated G0 approval, invocation of the pre-existing authorized AEN append route, AEN outbox, receipt verification, and scoped-head compare-and-swap recover safely at every interruption boundary. Neither controller gains independent AEN append authority.

### AF-08 — Domain rebinding proved

Every active affected domain resolves and binds the new contract digest, and a selected domain proves active-head binding before its next write.

### AF-09 — Nonblocking behavior proved

The source releases its monitoring obligation after durable handoff; awareness-only and idle-domain acknowledgements do not block; unaffected writing continues around a stalled fan-in cone.

Only then emit:

```text
AGNG_CB_1_1_AUTONOMOUS_G2_FAN_IN_ACTIVE
SOURCE_SIDE_G2_WATCHER_REQUIRED = NO
G2_FAN_IN_EXECUTION = CONTROLLER_ENFORCED
G0_ADMISSION_VERIFICATION = EXACT_DIGEST_BOUND
DOMAIN_REBINDING = READ_BEFORE_NEXT_AFFECTED_WRITE
```

---

## 19. REQUIRED EXECUTIVE DELTA RECEIPT

After activation, G0 must emit:

```text
AGNG_CB_1_1_EXECUTIVE_UPDATE_RECEIPT {
  predecessor_contract_uri_and_digest,
  successor_contract_uri_and_digest,
  exact_sections_superseded,
  exact_sections_preserved,
  write_forward_normalization,

  atomic_publish_and_enqueue_evidence,
  g2_queue_and_controller_identity,
  g2_route_verification,
  g2_authenticated_execution_evidence,
  lease_and_fencing_test,
  idempotent_redelivery_test,
  retry_budget_and_dead_letter_test,
  preparation_and_exception_receipt_tests,
  batch_constituent_receipt_test,
  g2_preparation_proof_test,
  g0_admission_verification_test,
  authenticated_g0_decision_test,
  correction_or_rebase_ownership_test,
  aen_outbox_and_head_recovery_test,
  preexisting_aen_authority_route_used,

  source_monitoring_obligation_removed,
  g1_liveness_role_or_NONE,
  failure_and_fallback_results,
  affected_dependency_cones,
  unaffected_writing_continued,

  reading_orders_sent,
  contract_binding_acks_received,
  deferred_idle_domain_bindings,
  contradictions_and_dispositions,

  active_contract_head,
  active_context_head_rules,
  next_effectful_write,
  owner_gate_or_NONE
}
```

The receipt must answer:

> Did the system replace sender-side vigilance and symbolic “G2 must” language with a durable, autonomous, observable G2 work order; verifiable G2 preparation; exact-digest G0 admission; transactional AEN/head activation; and read-before-next-write domain rebinding?

---

## 20. FINAL EXECUTIVE INSTRUCTION

G0:

1. Reconstruct the current contract and execution baseline.
2. Preserve every active pen, valid custody record, AEN identity, Arm boundary, and in-flight effect.
3. Create the append-only `AGNG-CB-1.1` successor revision.
4. Reconcile this addendum into every affected section and remove contradictory sender-watcher language.
5. Implement or verify atomic candidate publication plus durable G2 enqueue.
6. Bind and test the G2 ingestion controller.
7. Prove actual G2 dispatch, semantic fan-in, and preparation proof routing.
8. Prove bounded, independent G0 exact-digest admission verification.
9. Prove idempotent AEN commitment and scoped-head compare-and-swap recovery.
10. Admit and activate the successor contract only through the canonical authority path.
11. Issue the contract-revision reading order to Grok, Codex, Claude, Cursor, and every other affected domain.
12. Require exact-digest binding before each domain’s next applicable assignment, without creating an idle-domain global barrier.
13. Continue every unaffected WRITE_FORWARD scope throughout the update.
14. Emit the executive update receipt.
15. Continue automatically into the next smallest lawful effectful write.

Canonical compression:

```text
SOURCE CANDIDATE
→ ATOMIC PUBLISH + G2 ENQUEUE
→ SOURCE HANDOFF COMPLETE
→ CONTROLLER LEASES AND DISPATCHES
→ G2 RESOLVES + VALIDATES + DISPOSITIONS + RECONCILES
→ G2 PREPARES IMMUTABLE REVISION
→ G2 PROOF TO G0
→ G0 INDEPENDENT EXACT-DIGEST VERIFICATION
→ G0 BOUNDED DISPOSITION
→ AEN RECEIPT
→ SCOPED HEAD CAS
→ HEAD-ADVANCED REFERENCE
→ DOMAIN BINDS BEFORE NEXT AFFECTED WRITE
→ WRITE_FORWARD CONTINUES
```

Do not stop at publication.

Do not stop at enqueue.

Do not stop at G2 acknowledgement.

Do not stop at G2 preparation.

Do not stop at G0 approval.

Do not stop at notification.

Require the exact receipt and next-state effect at every boundary.
