# G0 — Asynchronous Custodian, A1 Frozen-Cut UI, C0 PEACH Fork, and Live-Completion Work Order v1

**Owner authority event:** the Owner directive that supplied the G0 execution report and requested the next tranche, dated 2026-08-07  
**Work-order ID:** `AGNG-WO-G0-A1-C0-ASYNC-LIVE-2026-08-07-V1`  
**Topology:** `PARALLEL_THEN_JOIN_WITH_EVENT_DRIVEN_NESTED_FORKS`  
**Artifact class:** `L4_TRANCHE_CONTROL_AND_RELEASE_ENVELOPE`  
**Mutation law:** `NO_MUTATION_FROM_THIS_ENVELOPE_ALONE;ONE_COMPLETE_L5_ATOMIC_WORK_ORDER_PER_EFFECT_AND_TARGET`  
**Controlling custodian:** `G0`  
**Independent UI custodian:** `A1.UI_BUILDER` after G0 freezes the UI cut  
**Conditional fork custodian:** `C0`, dormant until a valid PEACH fork is released  
**Operating mode:** `WRITE_FORWARD;WRITE_FIRST;AFFECTED_CONE_ONLY;NO_AWARENESS_BARRIER`  
**Objective:** repair and complete the public-release path while A1 independently completes the real application UI against an immutable source/interface cut, then reconcile and integrate the two deltas without continuous wave synchronization

---

## 0. Execute; do not merely acknowledge

G0: admit this tranche-control work order at the next safe atomic boundary, announce the lane and synchronization manifest in section 2, compile the first complete L5 atomic work order, perform the minimum source-accountability work necessary to freeze A1's input, release A1 immediately after that terminal, and then continue the live-completion lane without waiting for A1.

This envelope defines order, custody, topology, release predicates, and required child effects. It is not itself a freehand mutation order. Every source, worktree, provider, deploy, Identity, environment, database, archive, node, wallet, chain, or integration mutation requires its own complete L5 atomic work order under the canonical contract. A missing L5 field means `NOT_RELEASED`, not authority by narrative implication.

This work order adopts the Owner's central operational conclusion:

```text
INDEPENDENT WORK + IMMUTABLE BASE + ISOLATED MUTABLE SURFACE
→ ASYNCHRONOUS EXECUTION
→ EXPLICIT THREE-WAY DELTA JOIN

INDEPENDENT WORK WITHOUT A BOUND BASE OR INTERFACE
→ UNSAFE SILO

PARALLEL WRITERS ON THE SAME MUTABLE TARGET
→ COLLISION RISK
```

G0 and A1 do not align ordinary work waves. They share one frozen source/interface reference, write in different worktrees, and join later. C0 appears only when G0 proves a genuine noncolliding fork. CUR0 and CUR1 remain quiet until an exact milestone trigger. G3 receives one compact asynchronous projection and owes no reply.

No general Owner reauthorization is required for work already inside the admitted policy. Only an exact credential, identity, payment, artifact-approval, privacy-release, wallet-signing, transaction, or other person-specific action may create an Owner stop.

---

## 1. Bindings, precedence, and exact current report

### 1.1 Required parent bytes

G0 must verify and bind these exact supplied artifacts or an already-admitted compatible successor:

1. `AGNG_Canonical_MultiAgent_MultiDomain_Planning_and_WRITE_FORWARD_Execution_Contract.v1.md`  
   SHA-256: `ea6ddccc9d6553c48bf00af60dc2872b9ef262804056c0194a321c5d337ce19e`
2. `G0_A1_Claude_UI_Builder_Lane_and_Standing_Exclusive_UI_Pen_Activation.v1.md`  
   SHA-256: `d954a407194c2ac37b2faa77cd79586866c8319c2ec7f6089c386c88bc04a372`
3. `G0_NETLIFY_ENV_AND_FULL_PUBLIC_PORTAL_WRITE_FORWARD.v1.md`  
   SHA-256: `a96dac2eea80d455e240051dbbe449f22b89a602cce796859ab1a7d33f300549`
4. `G0_BASE_PUBLIC_LIVE_to_FUNCTIONAL_AEN_WRITE_Course_Correction.v1.md`  
   SHA-256: `c8d3a4026b80dde0c24d8ae0690c0143ef35d762f0bb9dbe1d41b2448e7d45bb`
5. `G0_PRODUCT0_to_PRODUCT6_Guarded_Activation_and_Owner_Action_Surface.v1.md`  
   SHA-256: `85195a3db39f74a2ca7e5260c766035519b11ca09df0b42dd1a19531e2220058`

### 1.2 Supplied G0 execution report

Bind and verify:

```text
REPORT_PACKAGE_DIRECTORY = /private/tmp/agng-g0-portal-env-deploy-exec-20260807T115233Z
REPORT_DOCUMENT_RELATIVE_PATH = SOURCE_RESOLVE_EXACT_REPORTED_FILE
REPORT_DOCUMENT_SHA256 = a72469aed5212e95fa920ce46cf1ed21a73a5d7acf2059eecf5b28bff1f3271a
REPORT_PACKAGE_MANIFEST_OR_TREE_DIGEST = SOURCE_RESOLVE_IF_PACKAGE_CONTENTS_ARE_RELIED_ON
```

Do not hash a directory ad hoc and call it the report digest. Source-resolve the exact report document to which the supplied SHA applies. If other package files are relied on, bind a canonical manifest with relative paths, lengths, and per-file digests plus its detached aggregate digest.

Until exact bytes validate, the report is `OWNER_SUPPLIED_PENDING_G0_BYTE_ADMISSION`. A digest conflict quarantines only report-derived state. G0 must reconstruct that state from current source and provider evidence while every unaffected lane continues.

### 1.3 Successor precedence

Read the supplied history recursively. A later valid artifact controls only the facts, role routing, authority, or process it expressly changes. This work order supersedes prior instructions only for:

- the work-order-custodian office;
- G0/A1 asynchronous snapshot-then-join execution;
- conditional C0 PEACH forks;
- milestone-only CUR0/CUR1 participation;
- and G3's nonblocking awareness projection.

It does not weaken secret, wallet, card, identity, chain, privacy, value, deploy, rollback, one-signer, no-Arm-B, no-new-genesis, or no-blind-retry constraints.

---

## 2. Mandatory party and synchronization announcement

At the start of this work order and whenever a lane changes state, G0 emits one sanitized manifest containing:

```text
CUSTODIAN_AND_SYNCHRONIZATION_MANIFEST {
  tranche_id,
  revision,
  digest,
  controlling_owner_event,
  current_report_path_and_digest,
  lanes: [
    {
      lane_id,
      custodian,
      canonical_role_id,
      state,
      synchronization_class,
      mutable_resource_scopes,
      worktree_or_workspace,
      base_commit_and_tree_digest,
      interface_digest_or_NONE,
      standing_eligibility,
      active_pen_lease_fence_or_NONE,
      dependencies,
      join_owner,
      join_or_milestone_predicate,
      drift_triggers,
      terminal_predicate,
      receipt_route
    }
  ],
  direct_cross_lane_writes = false,
  awareness_ack_barrier = false,
  next_exact_write_per_active_lane
}
```

The opening projection is:

```text
LANE_G0_MAIN
  custodian             = G0
  state                 = ACTIVE
  synchronization_class = STRICTLY_SEQUENTIAL_WITH_LOCAL_BOUNDED_DECOMPOSITION
  objective             = reconcile safe-baseline failure, complete guarded release,
                          then continue LIVE → PRODUCT → VALUE under admitted parents
  synchronized_with_A1  = false
  join_with_A1           = EVENT_DRIVEN_AFTER_FROZEN_TERMINAL_OR_BREAKING_DRIFT

LANE_A1_UI
  custodian             = A1.UI_BUILDER
  state                 = WAITING_ONLY_FOR_A1_FROZEN_UI_SNAPSHOT_RECEIPT_THEN_ACTIVE
  synchronization_class = ASYNC_SNAPSHOT_THEN_JOIN
  objective             = complete the real UI against the frozen source/interface contract
  synchronized_with_G0  = false
  deploy_authority      = false

LANE_C0_FORK
  custodian             = C0_ONLY_WHILE_ONE_EXACT_CHILD_WORK_ORDER_IS_ACTIVE
  state                 = DORMANT_STANDING_ELIGIBLE
  synchronization_class = DORMANT_EVENT_TRIGGERED_PEACH_FORK
  activation            = G0_PROVES_GENUINE_NONCOLLIDING_PARALLEL_GAIN

A0
  state                 = INACTIVE_FOR_THIS_TRANCHE
  effect                = PASSIVE_DOMAIN_CORRELATION_METADATA_ONLY
  acknowledgment_gate   = false

CUR0
  state                 = DORMANT_MILESTONE_ONLY_INDEPENDENT_AUDIT
  routine_wave          = prohibited

CUR1
  state                 = QUIET_ASYNC_NONBLOCKING_QUALITY_CONTROL
  routine_wave          = prohibited

G3
  state                 = ASYNC_AWARENESS_ONLY
  response_required     = false
  synchronization_gate  = false
```

The canonical role map is `CUR0 = independent frozen-cut/risk auditor` and `CUR1 = nonblocking quality-control/RCA observer`. Do not invent `CUR2` from a narrative alias unless the current canonical role registry independently proves such a role.

Bind the role correction expressly:

```text
FORMER_ROUTINE_CLAUDE_AUDITOR_ROUTING = RETIRED_FOR_THIS_TRANCHE
A1.UI_BUILDER                         = EFFECTFUL_UI_SOURCE_AUTHOR;NOT_AUDITOR
A0                                    = INACTIVE;NO_HARD_PEN;NO_ACK_GATE
CUR0                                  = TRIGGERED_INDEPENDENT_FROZEN_CUT_AUDIT
CUR1                                  = TRIGGERED_OR_ASYNC_NONBLOCKING_QC_RCA
```

Moving audit accountability to Cursor does not require Cursor to participate in every work order. It changes who is eligible when an independent milestone audit is actually released; it does not manufacture an audit barrier.

Persist this beyond the tranche. G0 must materialize one additive, digest-bound `ROLE_ROUTING_AND_CUSTODIANSHIP_SUCCESSOR` for the canonical role registry/contract at the next safe control-plane boundary. It records A1's standing effectful UI eligibility, the retirement of routine Claude-auditor routing, CUR0's triggered independent-audit eligibility, CUR1's nonblocking QC/RCA eligibility, G0's main-lane custodianship, C0's conditional fork eligibility, A0's passive accountability/no-pen state for this tranche, and the normalized bounded-pen semantics in section 3. If the canonical registry is mutable, that persistence is its own L5 atomic target with CAS, rollback, and reread receipt. Until admitted, this work order is the controlling additive successor for its declared scope; do not rewrite or silently reinterpret earlier bytes.

---

## 3. Work-order custodian and pen semantics

### 3.1 Work-order custodian

A `WORK_ORDER_CUSTODIAN` is the party accountable for one admitted work order or lane. The office includes:

- accepting the exact bounded work order;
- decomposing only within its authority and mutable scope;
- using internal subagents for bounded implementation and self-checking;
- maintaining liveness and evidence;
- checkpointing recoverably;
- meeting the terminal predicate or returning one exact blocker;
- emitting the terminal receipt;
- and releasing every active pen at terminal or event boundary.

Custodianship does not grant authority outside the work order. It does not make the holder the canonical controller, integrator, deployer, auditor, or Owner. Internal self-review produces candidate evidence; it does not fabricate an independent audit where an admitted risk predicate explicitly requires CUR0.

There may be several lane custodians in a tranche, but exactly one custodian and one active writer exist for each atomic mutable target.

Before any effectful step below, G0 materializes the canonical contract's complete `ATOMIC_WORK_ORDER` with at least:

```text
work_order_id/revision/digest
plan_id/revision/digest
node_id
logical_effect_id
effect_request_digest
attempt_id
semantic_idempotency_key
originating_and_bound_plan_digests
target_gate_and_required_predicate
accountable_root
assigned_agent_and_custodian
pen_id/resource_scope_id/concurrency_key
atomic_scope_and_exact_mutable_resources
worktree_or_workspace/ref/source_tip/tree/dirty digests
authority/claim/custody revisions
fencing_token_or_existing_exclusive_custody_ref
lease_issued_at/lease_expires_at/acceptance_deadline/write_start_by
immutable_operation_specification_ref_and_digest
dependencies_and_prohibited_overlap
expected_mutation_and_direct_causal_claim
verification_profile
acceptance_and_terminal predicates
checkpoint_and_retry budget
success/failure/unknown dispositions
required_receipt_and rollback/containment routes
expiry_or_reassessment trigger
explicit non-goals
```

All fields must contain exact values or immutable references before release. This L4 envelope may cause G0 to compile and release those L5 orders under already-admitted Owner authority; it cannot supply their missing target facts by itself.

### 3.2 Permanent hard pen normalization

The Owner's intended durable ownership is accepted with the following enforceable meaning for G0, A1, and conditional C0:

```text
PERMANENT = STANDING_ELIGIBILITY_AND_PREFERRED_CUSTODIANSHIP
HARD      = EXCLUSIVE_FENCED_REVOCABLE_CUSTODY_OVER_ONE_EXACT_RESOURCE_SCOPE
ACTIVE    = VALID_ATOMIC_WORK_ORDER
            + CLAIM_AND_CUSTODY_COMPARE_AND_SWAP
            + ACCEPTED_BOUNDED_LEASE
            + CURRENT_BASELINE
            + CURRENT_FENCE_OR_EXISTING_EXCLUSIVE_CUSTODY_REFERENCE
            + FRESH_MUTATION_EVIDENCE
```

Standing eligibility remains durable. It reserves no file or provider resource while idle. A coherent sequence of ready effects may receive successive bounded leases automatically without repeated Owner ceremony. Waiting, an open terminal, a role label, awareness, a screenshot, or silence is never an active pen.

Lease expiry or silence does not prove that no write occurred. Reconcile source, provider, effect, and custody state before rotating a fence or assigning an overlapping writer.

### 3.3 Collision laws

```text
ONE_RESOURCE_SCOPE_ID → AT_MOST_ONE_ACTIVE_FENCED_WRITER
FROZEN_SNAPSHOT       ≠ FROZEN_MAINLINE
A1_AUTHORING_PEN      ≠ CANONICAL_INTEGRATION_PEN
CANONICAL_INTEGRATION ≠ PRODUCTION_DEPLOY
WAITING               → HOLDS_ZERO_PENS
UNKNOWN_EFFECT        → PARKS_ONLY_THE_OVERLAPPING_CONE_UNTIL_RECONCILED
```

No silent rebase, force-push, shared Git index, direct cross-lane write, shared provider mutation, or overwrite by role seniority is permitted.

---

## 4. Current admitted state and truth floor

After report-byte validation, bind at least:

```text
OWNER_OBJECTIVE                         = FULL_PUBLIC_FUNCTIONAL_APPLICATION
ENV_REQUIRED_ASSIGNMENT_COUNT           = 39
ENV_UNIQUE_LOGICAL_VALUE_COUNT           = 31
ENV_SOURCE_DERIVED_NONSECRET_COUNT       = 30
ENV_EXISTING_OPAQUE_SECRET_COUNT         = 9
ENV_GENERATABLE_SECRET_COUNT              = 0
B1_OPENING_OWNER_SECRET_SURFACE_COUNT      = 0
AGENT_OBSERVED_SECRET_SURFACE_COUNT         = 0
B1_ENVIRONMENT_CONFIGURED                 = true
B1_ENVIRONMENT_RUNTIME_VERIFIED            = false
NETLIFY_PLAN_CLASS                         = LEGACY
PRODUCT_1_COMMIT                           = 1deeafa7e961bf5233a19356ced62e22ecd16101
A1_PRIOR_UI_INTEGRATED_IN_RELEASE_LINE     = true
RELEASE_COMMIT_REPORTED                    = 1eb556ca30e63002d7db8e5dc48f67589ff382a9
TARGET_RELEASE_APPLICATION_ENVIRONMENT     = NOT_DEPLOYED
TARGET_RELEASE_NETLIFY_DEPLOY_CONTEXT      = NOT_DEPLOYED
TARGET_RELEASE_FOUR_SITE_GUARDED_DEPLOY    = NOT_RELEASED
MEMBER_ORIGIN                              = https://agng-preview-member.netlify.app
CURRENT_MEMBER_SERVING_MODE                = SOURCE_RECONCILE_REPORTED_LIVE_PROXY
CURRENT_MEMBER_DEPLOY_ID_AND_DIGEST         = SOURCE_RECONCILE
CURRENT_MEMBER_REACHABILITY_AND_ADMISSION   = SOURCE_RECONCILE_SEPARATELY_FROM_TARGET_RELEASE
MEMBER_FULL_APPLICATION_VERIFIED           = false
LIVE_PROXY_REPLACED                        = false
ROLLBACK_READY                             = false
PUBLIC_READ_RPC_RETAINED                   = true
PUBLIC_STABLE_PREVIEW_APPLICATION_REACHABLE = false
FINAL_PRODUCTION_NAMESPACE_ACTIVE          = false
FUNCTIONAL_PRODUCT_ACTIVE                  = false
NEXT_OWNER_ACTION                          = NONE
```

`A1_PRIOR_UI_INTEGRATED_IN_RELEASE_LINE=true` refers only to the previously integrated A1 commit in the reported release cut. It says nothing about the new asynchronous A1 candidate created by this work order.

Preserve these non-equivalences:

```text
B1_ENVIRONMENT_CONFIGURED           != B1_ENVIRONMENT_RUNTIME_VERIFIED
HOSTNAME_CONFIGURED_OR_HTTP_200     != FULL_APPLICATION
DEPLOY_ID                           != LIVE_6
PREVIEW_PRODUCTION_CHANNEL          != FINAL_PRODUCTION_NAMESPACE
PUBLIC_WEBSITE                      != OPEN_REGISTRATION
PUBLIC_WEBSITE                      != PUBLIC_PRODUCT_WRITES
WALLET_CONNECTED                    != OPERATION_AUTHORIZED
CHECKTX_ACCEPTED                    != COMMITTED_EXECUTION_SUCCESS
PRODUCT_6                           != VALUE_6
PUBLIC_NODE_ONBOARDING              != VALIDATOR_ADMISSION
```

Project the five existing axes before and after every material release:

```text
base               = UNPROVEN | LIVE_n
functional_product = PRODUCT_n
rpc_optional       = RPCX_n
provider_budget    = BUDGET_n
economic_value     = VALUE_n
```

Track the Owner's additional public-usability objective in a frozen set-based manifest; do not overload the established five axes or impose a false sequence on independent capabilities:

```text
PUBLIC_ACCESS_REQUIREMENTS_MANIFEST {
  revision_and_digest,
  controlling_owner_event,
  required_capability_set,
  excluded_capabilities_with_exact_scope_basis,
  per_capability_source_authority_policy_and_terminal_predicates,
  per_capability_state = NOT_STARTED | PREPARED | CANDIDATE_GREEN
                       | EFFECTFUL_RELEASED | TERMINAL_GREEN
                       | PARKED_EXACT_CLEARANCE_REQUIRED | TERMINAL_EXCLUDED,
  aggregate_terminal = EVERY_REQUIRED_CAPABILITY_HAS_CURRENT_TERMINAL_GREEN_RECEIPT
}
```

The initial required-capability candidates are public portal/protected reads, client-side wallet onboarding, member-registration policy, multi-user product access, and nonvalidating-node onboarding. G0 must freeze the exact set from source plus Owner authority; it may not infer public validator admission from “start a node.” A capability is `TERMINAL_EXCLUDED` only when the manifest cites an exact Owner-scope or source-inapplicability basis; it is never used to conceal a missing required capability.

`FULL_PUBLIC_ACCESS_OBJECTIVE_ACTIVE=false` until the set-based aggregate terminal passes. `FULL_OWNER_OBJECTIVE_ACTIVE` means the exact prior parent full-objective predicate **and** `FULL_PUBLIC_ACCESS_OBJECTIVE_ACTIVE=true`; if the older flag is reported without this new conjunction, label it `PRE_PUBLIC_ACCESS_PARENT_OBJECTIVE_ACTIVE`, not full current completion. This manifest confers no validator authority.

Select only the highest consecutively admitted state. Never infer a state from narrative, URL reachability, or an unbound receipt.

The `NOT_DEPLOYED` values describe the target release candidate, not necessarily the bytes currently served at the stable origin. Bind the current serving deploy and rollback baseline before changing either. Do not erase or regress an older admitted serving state merely because the successor has not deployed.

---

## 5. First tranche effect: freeze A1's immutable source/interface cut

This is the only cross-lane predecessor. It is not a synchronization wave.

### 5.1 Freeze timing

G0 first validates the report and current repository. If reported release commit `1eb556ca30e63002d7db8e5dc48f67589ff382a9` is a clean, reconstructible, remote-equal commit containing the prior PRODUCT_1 and A1 UI integration, and the UI/interface manifest can be bound without source mutation, freeze it immediately.

If a minimal front-running source-accountability change is required to identify the real UI package, routes, typed interfaces, or build commands, G0 may complete only that bounded change first. Then bind the resulting clean commit and explain why the reported release commit was insufficient. Do not delay the A1 cut for deploy repair, provider reconciliation, optional RPC work, or unrelated backend progress.

### 5.2 `A1_FROZEN_UI_SNAPSHOT_MANIFEST`

Emit one immutable manifest containing:

```text
snapshot_id
revision
created_at_utc
observation_cutoff_utc
canonical_serialization = RFC_8785_JSON_OR_EXISTING_PROJECT_CANONICAL_FORMAT
digest_scope = ALL_MANIFEST_FIELDS_AND_REFERENCED_SUBARTIFACT_DIGESTS_EXCLUDING_AGGREGATE_SHA256
aggregate_sha256 = DETACHED_OR_COMPUTED_WITH_THIS_FIELD_EXCLUDED
canonical_repository_realpath_and_identity
canonical_base_ref
base_commit_40_hex
base_tree_digest
dirty_state_digest
remote_equality_receipt
dependency_lockfile_and_digest
package_manager_runtime_and_tool_versions
source_confirmed_UI_packages_entrypoints_routes_and_component_roots
source_confirmed_design_system_or_NONE
exact_allowed_and_forbidden_path_prefixes
generated_file_policy
exact_build_typecheck_lint_unit_component_e2e_and_preview_commands
current_UI_baseline_commit_artifact_and_screenshot_digests
frozen_client_API_OpenAPI_TypeScript_or_JSON_Schema_refs_and_digests
source_confirmed_operation_IDs_and_request_response_error_event_state_schemas
wallet_facade_contract_and_digest
auth_session_product_intent_S2_approval_and_final_transaction_distinctions
product_truth_legend_and_status_projection_digest
browser_network_allowlist_and_forbidden_origin_route_classes
synthetic_fixture_schema_and_policy_digest
synthetic_fixture_registry_and_digest = EXACT_EXISTING | NONE_AT_FREEZE_TO_BE_CREATED_BY_A1
mock_transport_policy
source_confirmed_UX_surface_and_state_matrix_with_each_row_classified_REQUIRED_CORE_OR_OPTIONAL_SOURCE_CONFIRMED_OR_FUTURE_NOT_SOURCE_CONFIRMED
required_browser_engine_and_version_classes
compact_tablet_and_desktop_viewport_widths
zoom_reflow_keyboard_reduced_motion_and_source_supported_screen_reader_test_matrix
Owner_palette_brief
deployment_owner = G0_OR_EXISTING_ADMITTED_RELEASE_CUSTODIAN
future_integration_owner = G0_OR_SEPARATELY_DECLARED_SOURCE_AFFINE_INTEGRATOR
drift_classes_and_triggers
```

Every referenced subartifact is content-digested and covered by the aggregate scope. No self-referential digest is permitted.

Every `REQUIRED_CORE` screen or state has a frozen typed interface. A missing required-core interface is recorded as `REQUIRED_CORE_BLOCKED_INTERFACE`, blocks that UI cone, and prevents A1's success terminal until a valid successor contract exists. Every `OPTIONAL_SOURCE_CONFIRMED` row inside this candidate is also implemented and evidenced; “optional” describes product criticality, not permission to count an omission as complete. Only `FUTURE_NOT_SOURCE_CONFIRMED` may close as `UNIMPLEMENTED_IN_SNAPSHOT`, with a truthful, non-clickable disposition. G0 may not ask A1 to invent an endpoint, operation, field, role, wallet method, node action, or product truth.

The fixture registry may be absent at freeze when its schema and policy are exact; A1 then creates and digests the deterministic registry as part of its work. Absence of preexisting fixtures may not delay the cut.

The snapshot is immutable evidence, not a lock on the main release line. Immediately after its receipt, G0 continues the live path.

### 5.3 A1 worktree provisioning

Create or reconcile exactly one linked Git worktree and dedicated branch from the frozen commit, for example:

```text
branch   = a1/ui-frozen-<snapshot-short-digest>
worktree = exact source-resolved durable A1 path
```

Bind `git worktree list --porcelain`, the Git common-directory identity, per-worktree HEAD/index, clean tree, branch, base, provisioning idempotency key, custody, lease, and fence. Worktrees share repository refs, so branch identity and source custody remain mandatory. Never create a second worktree after an ambiguous result until the Git common directory and worktree registry are reconciled.

A1 may not write G0's release branch, rebase or merge current main, integrate, deploy, or share an index/worktree with G0 or C0.

---

## 6. Embedded A1 independent UI lane charter

### 6.1 Assignment

```text
lane_charter_id           = AGNG-A1-UI-FROZEN-COMPLETE-2026-08-07-V1
assigned_agent            = A1.UI_BUILDER
custodian                 = A1.UI_BUILDER
accountable_controller    = G0
accountable_root          = A0_PASSIVE_DOMAIN_ACCOUNTABILITY_NO_PEN
synchronization_class     = ASYNC_SNAPSHOT_THEN_JOIN
input                     = exact A1_FROZEN_UI_SNAPSHOT_MANIFEST bytes and digest
mutable_scope             = exact allowed UI paths in A1's isolated worktree only
forbidden_scope           = backend, schema, Supabase, Netlify, env, node, chain,
                            wallet secrets, deploy, integration, and production effects
terminal                  = A1_UI_COMPLETE_AGAINST_FROZEN_SNAPSHOT
```

This charter is the deterministic parent for A1's bounded L5 child orders; it is not itself an atomic mutation order.

A1 owns this lane through its frozen-contract terminal. It may run successive bounded UI effects without G0 or Owner wave synchronization while safe work remains. G0 pre-materializes every source-determinable L5 child order before releasing the lane. A genuinely data-dependent successor is released by the durable deterministic non-LLM event route when its exact predecessor receipt arrives; it does not wait for a G0 main-lane/model wave. A1 may accept and execute each released order; it may not dispatch, self-release, or widen it. Only an exact missing interface, authority, revocation, or other declared material event may block A1—not ordinary controller availability.

At each bounded lease boundary A1 checkpoints, returns the exact terminal evidence to the G0-controlled release chain, releases the completed lease/fence, and accepts the next ready L5 order when released. A later A1 effect may revisit files used by a completed prior A1 effect after prior custody is closed; it must be disjoint only from every concurrently active writer/scope. A1 holds no active pen while genuinely waiting.

A1 may use internal read-only analysis, test, and red-team helpers. Only the fenced A1 executor mutates the active UI scope. Any effectful helper requires a separate G0-issued disjoint L5 work order, claim, lease, and fence; A1 cannot onward-delegate its pen.

### 6.2 Pareto rule

The Owner's 80/20 objective is implemented as:

```text
A1_UI_80_FROZEN_CONTRACT_COMPLETE
  = 100% of frozen source-confirmed routes, components, and finite UI states
    implemented in the real source against deterministic typed synthetic adapters,
    including foundations, responsiveness, accessibility, security, truth labels,
    negative states, and visual evidence.

A1_UI_20_REJOIN_AND_RUNTIME_ADAPTATION
  = later current-interface adaptation, merge conflict resolution, real auth/wallet/
    provider/deploy wiring, runtime canaries, and current-cut admission.
```

“80%” is an economic forecast, not permission to omit 20% of quality, routes, or states. A1's terminal is `COMPLETE_AGAINST_FROZEN_SNAPSHOT`, not “perfect,” integrated, deployed, live, PRODUCT_6, or VALUE_6.

### 6.3 Source-mapped UI surfaces

A1 maps these semantics onto existing source-confirmed routes and components. It does not invent route names or top-level navigation:

1. application shell and truthful product/status legend;
2. preview versus final production, proxy versus full application, read-only RPC versus product write, base-live versus functional-product, and single-host/single-validator disclosures;
3. wallet connection and session-authentication journey;
4. bounded Regular Exchange/chat draft, validation, preflight, and source-bound transform identity;
5. canonical product-intent review and its distinct single-use signature;
6. provider, privacy, maximum cost, and processing/saga disclosure;
7. generation accepted, ambiguous, held, reconciled, failed, and exhausted states;
8. exact S2 preview with explicit approve/reject, where rejection exposes no archive or ledger action;
9. private archive creation and authorized readback without public private-locator disclosure;
10. privacy-eligible AEN commitment preparation;
11. complete final typed-transaction review/signing or exact dedicated-committer disclosure;
12. CheckTx pending, commit unknown/reconciliation, committed nonzero rejection, and execution-code-zero plus state/readback verified success;
13. receipt and artifact readback with duplicate-click/reload idempotency behavior;
14. node and wallet onboarding only when source-confirmed, otherwise a truthful `UNIMPLEMENTED_IN_SNAPSHOT` state;
15. every relevant empty, loading, offline, expired, replayed, wrong-origin, wrong-chain, wrong-wallet, wrong-tenant, policy-drift, over-cap, rate-limited, provider-exhausted, archive-conflict, unknown-result, and recovery state.

Clickable no-ops, blank states, unlabelled skeletons, lorem ipsum in a final candidate, simulated live badges, and fabricated node/wallet actions are prohibited.

### 6.4 Owner palette and design-token brief

Use a white/near-white dominant field, black text, desaturated neon magenta as the operant interaction hue, and restrained yellow, green, baby-blue, and red accents. Do not create a standard orange token. Use black sparingly as a filled/decorative accent even though it remains the primary text color.

Starting accessible token candidates are:

```text
canvas             #FFFFFF
surface            #FAFAFC
surface-subtle     #F4F4F7
ink                #111111
ink-muted          #4B4B55
border             #D7D7E0

magenta-600        #B23882   primary action/active state
magenta-800        #84235F   high-contrast detail
magenta-tint       #F6D7E9

yellow-accent      #F2DF7B
yellow-foreground  #5C4A00
green-accent       #6FC99A
green-foreground   #0F4A30
baby-blue-accent   #9ED8EA
baby-blue-foreground #195D75
red-accent         #E06A78   icon/border/decorative accent
red-tint           #F9DDE1
red-foreground     #8F2636
```

Automated contrast evidence controls over candidate hex values. White on `magenta-600` and the declared dark semantic foregrounds must meet the tested thresholds; light accents are backgrounds/decorations, not body text. Color never carries status alone. Pair it with text plus icon, shape, or pattern. Do not introduce a remote font dependency merely for styling.

Meet WCAG 2.2 AA at minimum: 4.5:1 normal text, 3:1 large text and non-text controls, visible focus, semantic labels/landmarks, correct keyboard order, reflow/zoom, touch targets where applicable, reduced motion, and no focus obscuration.

### 6.5 Typed fixtures and mock exclusion

- Generate or validate mock types from the exact frozen OpenAPI/TypeScript/JSON schema and digest. Do not handwrite alternative field, enum, endpoint, or state semantics.
- Every scenario is deterministic, schema-valid, nonsensitive, and registered by scenario ID and digest.
- No real wallet, signature, seed, private key, secret, private content, private/opaque/user-specific production identifier or record, payment/card field, provider call, database mutation, archive write, deploy, or chain effect may enter A1's lane. The minimum public, nonsecret portal origin, chain ID, operation/schema IDs, status labels, and allowlisted origins may appear only when content-digested in the frozen snapshot and used through deterministic synthetic scenarios.
- Every synthetic preview displays `SYNTHETIC_NOT_LIVE` outside the product content.
- Production builds fail if mock transport, test credentials, fixture toggles, or development origins are reachable or enabled.
- A1 may use only the injected wallet facade and frozen application client.
- Browser-network tests reject native RPC, loopback, root JSON-RPC POST, broadcast routes, arbitrary regex/filesystem/database/node controls, provider admin, Supabase admin, and unknown origins.
- Model and user output is inert text by default. Unsafe HTML/framework escape hatches require an exact sanitizer plus adversarial XSS tests.
- New runtime dependencies, UI libraries, sanitizers, fonts, and package-manager changes are deny-by-default. Reuse the admitted source stack. A necessary new runtime package requires an exact dependency-delta request with integrity, version, license, security, bundle, lockfile, and build-impact evidence before mutation. Test-only tooling may be admitted only in the exact UI test scope under its own L5 order.

Schema validation proves shape, not semantic admission. Missing interface capability produces one exact `A1_INTERFACE_OR_DEPENDENCY_DELTA_REQUEST`; A1 continues every unaffected UI effect.

### 6.6 A1 effect sequence

Unless source dependencies justify a different order:

```text
A1-01 source UI inventory and frozen coverage map
→ A1-02 design tokens, foundations, and application shell
→ A1-03 wallet and session-auth states
→ A1-04 draft, preflight, transform, and product-intent states
→ A1-05 provider, privacy, S2 preview, approval, and rejection states
→ A1-06 archive, transaction, finality, receipt, and readback states
→ A1-07 source-confirmed onboarding and auxiliary surfaces
→ A1-08 negative, offline, reconciliation, and idempotency matrix
→ A1-09 responsive, accessibility, safe-render, and visual polish
→ A1-10 freeze rejoin package, commit clean tip, and release active pen
```

These labels define the deterministic release chain, not executable orders. Before each effect, G0 binds a unique logical-effect ID and every L5 field in section 3.1. A1 proceeds until success terminal or one exact non-success terminal. G0 does not inject ordinary main-line deltas mid-wave.

### 6.7 A1 terminal and rejoin package

Freeze `A1_UI_REJOIN_PACKAGE` with:

- snapshot/base commit, tree, and interface digests;
- A1 tip commit/tree and ordered commits;
- complete changed paths and dependency/lockfile changes;
- route/state coverage matrix;
- design-token manifest and automated contrast evidence;
- deterministic visual artifacts and digests;
- build, type, lint, unit, component, E2E, accessibility, and responsive results;
- fixture registry/digest and browser-network manifest;
- secret, bundle, source-map, DOM, URL, console, and screenshot negative scan;
- dependency/interface delta requests;
- known gaps, severity, required/optional classification, and exact dispositions;
- and read-only delta classification against the then-current G0 head.

The A1 executor's success terminal closes only under this conjunction:

```text
A1_EXECUTOR_SUCCESS =
  SNAPSHOT_CANONICAL_BYTES_AND_ALL_REFERENCED_DIGESTS_REPRODUCIBLE
  AND LEASE_AND_FENCE_VALID_AT_WRITE_START_AND_TERMINAL_EVIDENCE_CUTOFF
  AND UNRESOLVED_REQUIRED_UI_ROWS = 0
  AND UNRESOLVED_SOURCE_CONFIRMED_UI_ROWS = 0
  AND CRITICAL_KNOWN_GAPS = 0
  AND REQUIRED_ROUTE_AND_STATE_COVERAGE = 100_PERCENT
  AND ALL_SOURCE_CONFIRMED_ROUTE_AND_STATE_COVERAGE = 100_PERCENT
  AND EVERY_BOUND_BUILD_TYPE_LINT_TEST_COMMAND_PASS
  AND EXACT_BROWSER_VIEWPORT_ZOOM_REFLOW_KEYBOARD_REDUCED_MOTION_MATRIX_PASS
  AND SOURCE_SUPPORTED_SCREEN_READER_CHECK_PASS_OR_EXACT_NOT_APPLICABLE
  AND TEXT_NON_TEXT_FOCUS_AND_SEMANTIC_COLOR_CONTRAST_PASS
  AND OWNER_PALETTE_AND_DESIGN_TOKEN_CONFORMANCE_PASS
  AND DETERMINISTIC_VISUAL_BASELINE_AND_DIFF_PASS
  AND SAFE_RENDER_AND_ADVERSARIAL_XSS_PASS
  AND SESSION_PRODUCT_INTENT_S2_AND_FINAL_TRANSACTION_TRUTH_MATRIX_PASS
  AND BROWSER_NETWORK_ALLOWLIST_AND_FORBIDDEN_ROUTE_NEGATIVES_PASS
  AND SECRET_BUNDLE_SOURCE_MAP_DOM_URL_CONSOLE_SCREENSHOT_SCAN_PASS
  AND MOCK_AND_FIXTURE_PRODUCTION_EXCLUSION_PASS
  AND FORBIDDEN_PATH_DELTA_EMPTY
  AND A1_TIP_COMMITTED_AND_WORKTREE_CLEAN
  AND A1_UI_REJOIN_PACKAGE_DIGEST_BOUND
```

A1 emits exactly one `terminal_state` from the bound A1 parent's canonical executor-terminal enum and one separate lane result. Success is represented exactly as:

```text
terminal_state       = SUCCEEDED
terminal_reason_code = NONE
A1_RESULT             = PASS
```

Non-success lane results are:

```text
FAILED_NO_EFFECT
FAILED_PARTIAL_EFFECT
BLOCKED_ON_EXACT_EVENT
OUTCOME_UNKNOWN
STALE_BASELINE_SECURITY_REVOKED
CANCELLED_NO_EFFECT
SUPERSEDED_NO_EFFECT
EFFECT_COMMITTED_RECEIPT_RECOVERY_REQUIRED
```

The L5 order predeclares the exact mapping from each lane result to an allowed parent `terminal_state`; the lane result never replaces the canonical executor state. Every non-success terminal binds a reason code, completed and incomplete required rows, last clean checkpoint commit/tree, dirty or unknown scope, effect/pen/custody reconciliation, safe continuing work or `NONE`, and one clearance/reassessment predicate. Success booleans remain false on every non-success terminal.

Required fields in A1's successful executor receipt:

```text
A1_UI_COMPLETE_AGAINST_FROZEN_SNAPSHOT                = true
A1_EXECUTOR_TERMINAL_RECEIPT_EMITTED                  = true
A1_PRODUCTION_DEPLOYED                                = false
A1_CLAIMS_BASE_PUBLIC_LIVE                            = false
A1_CLAIMS_FUNCTIONAL_PRODUCT_ACTIVE                   = false
MOCK_OR_FIXTURE_LIVE_PATH                             = false
SECRET_OR_PRIVATE_USER_CONTENT_IN_A1_CONTEXT           = false
EXTERNAL_PROVIDER_DATABASE_DEPLOY_WALLET_OR_CHAIN_EFFECT_BY_A1 = false
A1_WORKTREE_CLEAN_AND_TIP_COMMITTED                    = true
```

G0 then verifies the terminal receipt and current custody, emits `A1_AUTHORING_PEN_RELEASE_RECEIPT`, and closes the controller transition. Only after that transition may the control plane set:

```text
A1_ACTIVE_AUTHORING_PEN_RELEASED       = true
A1_UI_CANDIDATE_READY_FOR_INTEGRATION = A1_EXECUTOR_SUCCESS
                                        AND A1_AUTHORING_PEN_RELEASE_RECEIPT_VERIFIED
```

An executor receipt cannot depend on a later pen-release receipt, and a released pen is not described as a currently valid lease. Candidate readiness, unlike executor success, requires both ordered events.

No screenshot, test exit code without evidence binding, or narrative assertion closes the A1 terminal.

---

## 7. G0 live-completion lane

G0 continues immediately after the A1 snapshot receipt. A1 completion is not a predecessor of the existing guarded release unless and until the later integration work order explicitly selects the new A1 candidate.

### 7.1 Reconcile before retrying the failed safe-baseline attempt

The reported failure is:

```text
SAFE_BASELINE_FAILED_UNIT        = device
SAFE_BASELINE_FAILURE_FINGERPRINT = safe-baseline-provider-candidate-invalid / prior runner-exit-1
REPORTED_PROVIDER_CANDIDATE       = NONE_IDENTIFIED
```

`NONE_IDENTIFIED` does not prove `NO_PROVIDER_EFFECT`. Before another provider invocation, bind the failed attempt's unit, invocation UUID/title, command/specification digest, journal checkpoint, pinned CLI binary/version/patch digest, site ID, release commit, time window, and whether provider allocation was durably entered.

Classify two independent axes:

```text
PROVIDER_EFFECT_STATE = PROVEN_NOT_ENTERED
                      | ONE_EXACT_CANDIDATE
                      | MULTIPLE_OR_MISMATCHED
                      | UNKNOWN

BASELINE_VALIDITY = CURRENT | DRIFTED
```

Disposition:

1. `PROVEN_NOT_ENTERED` — only after validation order, journal, and provider inventory prove that the provider call was never entered. Reproduce with the exact pinned runtime and Netlify CLI `26.2.0`, repair the smallest command/parser/invocation defect using provider-free tests, and issue a new attempt ID.
2. `ONE_EXACT_CANDIDATE` — verify exact site, commit, unit, invocation identity, title, stage identity (`baseline | successor | restore`), Identity/env state, stable/atomic bytes, Functions/schedules state, and safety predicates. Admit only if it is the intended candidate.
3. A rejected exact candidate requires a rejection-ledger receipt, exact name-only credential inventory, Functions/schedules/Identity inventory, atomic and stable URL probes, and `BASELINE_RESTORED_CANDIDATE_STILL_EXISTS=true | false`. Republishing the prior baseline does not delete the rejected deploy or its permalink. Close containment only after inherited credential reach is removed or rotated through admitted custody, or an exact separately authorized deletion disposes it. Provider rollback alone is not containment.
4. `MULTIPLE_OR_MISMATCHED` — quarantine the deploy cone, identify the intended and unintended candidates, and publish nothing else. Apply candidate-containment writes only to candidates cryptographically or correlationally bound to the failed invocation and covered by exact authority/custody. An unrelated or merely mismatched deploy remains read-only evidence of drift/conflict until its own baseline, authority, and custody are bound; do not restore, rotate, delete, or otherwise mutate it from this reconciliation order.
5. `UNKNOWN` — park only the deploy cone and reconcile through bounded delayed-visibility reads of provider inventory, invocation identity, deploy ID, title, time window, and atomic-deploy state. Repeating a zero-result query does not turn unknown into no effect. At the bounded cutoff, emit `BLOCKED_BOUNDED_PROVIDER_OUTCOME_UNKNOWN` with one exact provider-support or credential-containment clearance predicate; create no model watcher.
6. `DRIFTED` invalidates stale baseline-bound receipts but never resolves provider effect state. `UNKNOWN` or `MULTIPLE_OR_MISMATCHED` dominates release even after rebasing; no new attempt may run on the new HEAD until the prior provider effect is reconciled or contained.

No unchanged failure fingerprint may be retried. A new attempt requires completed reconciliation, a new attempt ID, current fence, and just-in-time target receipt.

### 7.2 Operational versus source repair

If the failure was caused only by ambient/Homebrew CLI selection or runtime path, use the pinned CLI/runtime and do not change source.

If a source change is necessary:

- commit and push the smallest fix;
- bind a new clean, remote-equal release HEAD/tree;
- recreate the release clone/install boundary;
- recompute every HEAD-bound manifest, seal, artifact, and build ID;
- update the derived `CLOUD_PORTAL_BUILD_ID` placement through the no-output broker;
- and never reuse baseline, build-scan, env-runtime, or deploy evidence bound to `1eb556ca...` as though it applied to the successor.

### 7.3 Legacy Free hard-limit gate

The report's `NETLIFY_PLAN_CLASS=LEGACY` means the newer Netlify credit-pack arithmetic is not applicable. Before another publication:

- bind the exact team/account plan from provider truth;
- read current Usage & Billing headroom for build minutes, bandwidth, Functions, Edge Functions, forms/add-ons, and every other feature the release will consume;
- freeze a local worst-case release budget/headroom proof for the exact remaining baseline/successor/restore plus four-site graph, including billing-cycle cutoff, current usage/limits, full invocation graph, safety margin, and bounded canary window; do not claim that Netlify reserves legacy meter capacity;
- determine whether the checked runner uses a Netlify build or uploads a locally built artifact with the source-approved no-build path;
- prove that this bounded graph and canary window cannot cause a charge, plan change, site pause, or hard-limit outage; ongoing organic traffic remains governed by rate/usage monitoring and fail-closed controls;
- and make no plan upgrade, payment-method addition, paid add-on, or irreversible plan switch.

Normalize:

```text
NETLIFY_MAX_SUCCESSFUL_PRODUCTION_PUBLISH_COUNT = N/A_NO_PUBLISH_COUNT_METER_PROVEN
  | EXACT_PROVIDER_METER_AND_HEADROOM
  | BLOCKED_UNKNOWN
```

Do not invent an integer publish-count limit. `BLOCKED_UNKNOWN` parks the provider deploy cone until exact usage/headroom is known.

### 7.4 Complete the exact safe-baseline chain

Source-resolve the current launcher's required Identity and environment state. Do not toggle based on stale prose.

```text
SAFE_BASELINE_REQUIRED_IDENTITY_STATE = source-derived exact state
SAFE_BASELINE_REQUIRED_ENV_STATE      = source-derived exact state
```

Before any baseline, successor, restore, or guarded four-site provider mutation, claim one exact exclusive Netlify release window:

```text
EXCLUSIVE_NETLIFY_RELEASE_WINDOW {
  exact_four_site_IDs,
  holder = G0_OR_EXACT_RELEASE_EXECUTOR,
  release_HEAD_and_tree,
  lease_issued_at,
  lease_expires_at,
  fencing_token,
  current_and_rollback_deploy_ID_per_site,
  Git_auto_publish_and_build_hook_state,
  dashboard_and_other_automation_publisher_exclusion,
  terminal_and_compensation_routes
}

EXCLUSIVE_RELEASE_WINDOW_ACTIVE = true
AUTO_PUBLISH_OVERWRITE_GUARD    = PASS
```

Prefer proving from exact provider configuration that Git auto-publish/build hooks cannot overwrite this release or its rollback. Disabling or changing any hook is a distinct Netlify configuration mutation requiring its own just-in-time policy-match receipt, exact opening configuration digest, site/hook resource identity, CAS/idempotency key, lease/fence, terminal verification, and exact restoration or intentional-final-state route. Never leave a hook silently disabled after the window. Exclude dashboard, UI, scheduled, and other automation publishers from the same site targets. The window has a bounded expiry and a fail-closed release route. If exclusivity cannot be proven, park only the provider-deploy cone; no publication begins.

Temporarily clear environment only if current source proves it necessary, using per-site target receipts, value-blind rollback references, and the existing no-output broker. Preserve Identity absent until the source-derived transition point.

Then execute with pinned CLI/runtime and separate target receipts:

```text
exact baseline
→ exact successor
→ exact restore
```

For each unit bind deploy ID, artifact digest, site ID, invocation identity, published/current state, and rollback reference. A timeout or lost response is reconciled before retry.

After the chain passes:

1. reapply and metadata-verify all required environment assignments through the no-output route;
2. enable Identity only on the member site as invite-only with the source-required confirmation posture;
3. run provider-free build scan;
4. bind the three exact source-confirmed deploy attestations, including the environment-name inventory, member-only Identity, and stable-preview production-channel confirmations where those are the actual checked names;
5. execute the guarded order `device → deletion-storage → retention → member` with one receipt per provider target;
6. reconcile each publication before the next;
7. and reverify sufficient hard-limit headroom and provider state for rollback/containment.

### 7.5 Post-deploy verification

Bind, at minimum:

- per-unit deploy IDs and artifact digests;
- current deploy and prior atomic rollback reference;
- full member application routes and `/status` legend;
- Identity enabled only on member with invite-only behavior;
- a positive authenticated read/session journey plus anonymous, wrong-role, wrong-tenant, RLS, and grant negatives;
- exact support-site Function routes and negative roots;
- deployed consumer behavior for each currently safe, non-effectful opaque-value consumer without revealing it, with every effect-gated consumer classified separately;
- bundle, logs, source maps, HTML, JSON, headers, redirects, and screenshots secret negatives;
- public read RPC positives and direct native/broadcast/admin negatives;
- environment plus deploy rollback readiness;
- and current serving baseline after the final probe.

This B2 verification is non-economic and mutations-closed. It may test login/session and authorized reads, but it may not invoke a metered model, create or alter application/database/archive state, reserve provider spend, or submit an AEN transaction unless that exact atomic target already has its own current Product authority, budget, policy-match consumption, custody, and terminal route. A secret whose first truthful consumer is provider-backed or otherwise effect-gated reports `NOT_YET_VERIFIED_EFFECT_GATED`; G0 must not bypass Product activation merely to make a global environment-runtime boolean green.

Report environment runtime verification per consumer. Set global `B1_ENVIRONMENT_RUNTIME_VERIFIED=true` only after every consumer required for this release has lawfully executed its truthful runtime verification and passed. An effect-gated required consumer keeps the global field `false` until that test passes. Only a source-proven `NOT_REQUIRED_FOR_THIS_RELEASE` consumer may be removed from the denominator, and it is never relabeled verified. List exact effect-gated and not-required consumers separately without blocking an otherwise sound preview release whose own predicates do not require them.

A successful four-site release may set:

```text
PUBLIC_STABLE_PREVIEW_APPLICATION_REACHABLE = true
```

It does not by itself set final production namespace, LIVE_6, PRODUCT_6, VALUE_6, or real AEN ledger write.

### 7.6 Continue beyond stable preview

Do not stop at the four-site preview-environment milestone. First freeze one target-specific `FINAL_PRODUCTION_TARGET_MANIFEST` containing:

```text
application_environment_and_data_environment
exact_Netlify_site_IDs_domains_and_deploy_contexts
exact_Supabase_project_schema_migration_and_bucket_refs
Identity_registration_confirmation_and_role_policy
source_HEAD_tree_and_artifact_digests
all_required_secret_names_scopes_and_opaque_refs_only
migration_and_rollback_routes
public_audience_and_mutation_mode
current_serving_and_prior_rollback_baselines
```

The phrase “final production” grants no freehand target creation. Never relabel the preview runtime/site/data as final production, create a new Supabase project or namespace, or migrate data merely from this narrative. If source lacks an exact final-production profile, release only the smallest isolated source-candidate preparation order and keep activation false until its own target facts and predicates pass.

For every newly deployed portal cut, force current-cut sequencing:

```text
NEW_DEPLOY_BOUND
→ CURRENT_BASE_HEALTH = UNVERIFIED
→ fresh LIVE_5 edge verification on exact source/deploy/runtime/gateway/Supabase/rollback digests
→ one bounded post-exposure audit on that exact cut
→ LIVE_6 only if every current-cut predicate passes
```

A prior LIVE_5/LIVE_6 receipt remains historical evidence but cannot admit a changed cut. No multi-day soak or repeated audit is added.

In the same control cycle, release the smallest exact L5 successor for:

```text
FINAL_PRODUCTION_ENVIRONMENT_AND_NAMESPACE
→ highest consecutive LIVE edge through LIVE_6
→ current PRODUCT_1 revalidation
→ PRODUCT prerequisites from the admitted Product0→Product6 work order
→ one Owner-controlled nonsensitive production wallet canary
→ committed execution-code-zero AEN application write and readback
→ PRODUCT_6
→ exact separately authorized principal-value effect when all factual fields exist
→ VALUE_6
```

Preserve the read-only public RPC. Product writes use the existing narrow authenticated application path and private node relay. Do not expose generic native RPC, broadcast, admin, debug, unsafe, search, or arbitrary transaction routes.

PRODUCT_6 still requires real provider output, exact S2 approval, private archive, privacy-eligible commitment, exact fee policy, narrow private relay, block inclusion, execution code zero, typed state/event readback, artifact digest match, and recovery. VALUE_6 still requires exact denomination, amount, source, destination, fee, total exposure, chain/genesis, current wallet display/signature, and no unknown prior effect. “A currency must exist” is an objective, not authority to invent a denomination, supply, account, or new genesis.

`PRODUCTION_PARAMETERS_APPROVED` is a factual, receipt-bound terminal—not a standing permission. It remains `false` unless the exact parent-required production profile, chain and full genesis identity, genesis fitness, denomination/supply, fee and exposure policy, exact value payload, current authority, custody, signature, execution, and verification predicates all pass under their declared receipt semantics. A no-principal PRODUCT_6 canary does not set it true.

### 7.7 Public wallet/member/node objective

Record:

```text
PUBLIC_ONBOARDING_OBJECTIVE_DECLARED = true
```

Do not collapse it into one unsafe flag. Prepare and terminally disposition separate successors for:

1. public portal and protected read RPC;
2. client-side wallet creation/connect onboarding, with no seed or private key entering the portal or agent context;
3. member registration, presently invite-only until a separately frozen open-registration policy passes;
4. multi-user/public product mutations, requiring exact operation, tenant, quota, rate, provider-spend, privacy, abuse, support, and rollback policy after the Owner-controlled PRODUCT_6 canary;
5. nonvalidating/full-node onboarding, requiring signed artifacts, exact chain/genesis/peer/snapshot checksums, resource/firewall/upgrade/catch-up proof;
6. validator onboarding, which remains a separate consensus, stake, slashing, key-custody, governance, and BFT authority cone.

Discovery, UI, packaging, and security preparation for the wallet, member, and nonvalidating-node successors begins concurrently now on isolated scopes; it does not wait for VALUE_6. Public mutation release joins only after PRODUCT_6 plus its own exact multi-user policy and authority, unless that exact operation itself transfers value. Nonvalidating-node packaging may advance once chain/genesis, peer, signed-distribution, resource, firewall, upgrade, and catch-up predicates are available. Validator admission remains separate regardless of progress on the other branches.

The latest Owner directive authorizes preparation and exact successor materialization. It does not fabricate the missing target-specific facts. Until separately admitted:

```text
WRITE_AUDIENCE                      = OWNER_CONTROLLED_CANARY_ONLY
MEMBER_REGISTRATION_POLICY          = INVITE_ONLY
PUBLIC_MEMBER_MUTATION_ACCESS       = false
PUBLIC_WALLET_ONBOARDING            = PREPARE_AND_SOURCE_VERIFY
PUBLIC_NONVALIDATING_NODE_ONBOARDING = PREPARE_AND_SOURCE_VERIFY
PUBLIC_VALIDATOR_ONBOARDING         = false
BFT_FAULT_TOLERANCE                 = 0
INDEPENDENT_VALIDATOR_ATTESTATION   = false
```

---

## 8. Conditional C0 PEACH fork protocol

### 8.1 Fork threshold

C0 activates only when all are true:

```text
independent predecessor is satisfied
isolated mutable resource scope and worktree exist
no overlapping resource_scope_id or concurrency_key exists
exact source and interface baseline is bound
one join consumer, owner, and predicate are declared
expected critical-path gain exceeds dispatch and integration cost
```

Do not fork for awareness, symmetry, reassurance, duplicate audit, lane occupancy, or a sequential edge G0 can complete faster in-house. G0 may use its ordinary internal subagents without activating the external C0 lane.

While a fork is active, G0 and C0 are co-custodians of the parent outcome only. They are never co-writers of one atomic target. G0 remains controller and integration router; C0 exclusively holds its disjoint child scope until receipt and pen release.

### 8.2 PEACH semantic law

`🍑 PEACH` means only that the receiver durably accepted and digest-verified one exact immutable envelope. It never means claim, execution, success, audit pass, integration, or canonical admission.

### 8.3 Fork sequence

```text
G0 proves the fork threshold
→ G0 freezes PEACH_FORK_MANIFEST
→ preflight C0 availability and target noncollision without claiming custody
→ if unavailable or busy: QUEUED_WITHOUT_CUSTODY; no peach
→ atomic C0 child-scope claim/custody CAS
→ final C0 work order binds claim, lease, and fence
→ durable outbox enqueue
→ C0 verifies bytes, digest, authority, and idempotency
→ C0 durably accepts inbox envelope
→ 🍑.G0_C0_FORK_WORK_ORDER_ACCEPTED
→ C0 accepts lease
→ ACTIVE_WRITE only on fresh mutation evidence
→ C0 self-verifies
→ C0 atomically persists terminal receipt + immutable result envelope + durable outbox entry
→ C0 releases authoring pen while preserving terminal-fence lineage
→ G0 verifies and durably accepts exact result bytes
→ 🍑.C0_G0_FORK_RESULT_ACCEPTED
→ G0 reconciles baseline, fence, and delta
→ separate integration pen admits, rejects, or parks result
→ G0 durably emits REJOIN_DISPOSITION_ENVELOPE = REJOIN_ADMITTED | REJECTED | PARKED
```

If delivery fails after the custody CAS, enter `CLAIMED_DELIVERY_PENDING`, not `QUEUED`. At the exact delivery/acceptance deadline, query inbox, outbox, custody, worktree, and mutation evidence. Release the claim only after authoritative `PROVEN_NO_EFFECT`; otherwise park the overlapping cone as `OUTCOME_UNKNOWN` until reconciled. A missed `write_start_by` has the same rule. C0 silence or lease expiry is never proof of no write.

### 8.4 `PEACH_FORK_MANIFEST`

Bind:

```text
protocol_and_schema_revision
sender_and_receiver_role_instance_and_session_epoch
plan_node_work_order_logical_effect_and_request_digests
base_commit_tree_dirty_and_interface_digests
exact_allowed_and_forbidden_paths
resource_scope_id_and_concurrency_key
exact_worktree_realpath_ref_and_pen_id
authority_revision_claim_revision_and_custody_revision
lease_issued_at_and_lease_expires_at
delivery_expires_at_acceptance_deadline_and_write_start_by
fencing_token
immutable_operation_specification_and_digest
dependencies_and_prohibited_overlap
expected_mutation
verification_and_terminal predicates
receipt route
integration owner and join predicate
correlation_id
semantic_idempotency_key
attempt_id
expiry_and_reassessment triggers
```

The result envelope binds closing commit/tree/dirty digest, ordered commits, changed paths, tests, terminal state, partial or unknown effects, external-effect inventory, no-secret attestation, terminal fence lineage, and authoring-pen release. The terminal receipt, result bytes, and outbox record must be committed before or atomically with pen release; a lost transient send cannot erase the result.

The `REJOIN_DISPOSITION_ENVELOPE` binds the accepted result digest, G0 receiver/inbox receipt, baseline/fence reconciliation, integration decision and reason, integration commit/receipt or quarantine reference, next assigned effect or `NONE`, and correlation/idempotency fields. Report its outbound durability as `REJOIN_DISPOSITION_EMITTED`. Only C0's digest-verifying receiver may later emit `🍑.G0_C0_REJOIN_DISPOSITION_ACCEPTED` after durable acceptance of those exact bytes. That receiver PEACH is not a prerequisite unless C0 is assigned another effect.

Target busy or unavailable before claim means `QUEUED_WITHOUT_CUSTODY`, not PEACH. Transport may be at least once; receiver dedupe and custody permit at most one semantic effect. Changed bytes require a new revision, not a retry. A stale-fence result is quarantined. G0 may continue disjoint work but may not issue overlapping work until prior effect and custody reconcile.

---

## 9. A1/G0 delta join and synchronization triggers

### 9.1 Nontriggers

The following do not synchronize G0 and A1:

- ordinary commit completion;
- elapsed time;
- a work-wave boundary;
- a status update;
- G3/CUR1 awareness;
- compatible main-line drift;
- or a request for reassurance.

### 9.2 Join and drift triggers

The normal candidate join opens only after `terminal_state=SUCCEEDED`, `A1_RESULT=PASS`, and verified `A1_UI_CANDIDATE_READY_FOR_INTEGRATION=true` with the complete rejoin package and pen-release receipt. A G0 release-interface freeze, predeploy checkpoint, or compatible main-line change while A1 is active creates only a nonblocking immutable delta observation; it neither stops A1 nor permits integration of a partial tip. A checkpoint can become an integration candidate only if it independently satisfies the full `A1_EXECUTOR_SUCCESS` conjunction followed by the ordered controller pen-release transition.

An auth, wallet, privacy, authorization, or security-critical revocation may fence the affected A1 scope immediately. An ordinary breaking interface change stops only the affected cone at its next safe boundary; unaffected UI continues. An explicit Owner stop has the same affected-cone rule. In either case A1 must, where safe, create a durable checkpoint commit and receipt, reconcile and release affected custody, and classify all dirty or unknown state. An indeterminate dirty state is quarantined and never integrated.

These early events may open a delta-analysis or successor-snapshot work order, but not a partial canonical integration work order unless the frozen candidate predicate is independently complete. A1 never rebases itself onto the moving G0 line.

### 9.3 Three-way delta

At join, bind:

```text
B = exact frozen A1 base
M = current G0 main/release candidate
U = A1 terminal tip
```

Prove that the exact frozen `B` is an ancestor of both `M` and `U`. Compute deltas from that exact base:

```text
B → M
B → U
overlapping paths, schemas, operations, dependencies, and semantic boundaries
```

Do not silently substitute a different merge base. If `B` is not an ancestor of either tip, quarantine and reconstruct the affected branch or snapshot provenance before integration. For an Owner stop or security revocation, `U` may be the exact clean checkpoint tip only for delta disposition; it is not an integration candidate unless the full A1 success predicate passes.

Classify every overlap:

```text
DISJOINT
MECHANICAL_REBASE
INTERFACE_COMPATIBLE
INTERFACE_DRIFT
AUTH_SECURITY_PRIVACY_SEMANTIC_CONFLICT
MANUAL_SOURCE_CONFLICT
```

Integration occurs only in its own isolated worktree under a separately claimed integration work order, lease, fence, and declared source-affine integrator. G0 adjudicates and finally admits. A1 terminal success remains valid as a frozen-cut candidate even when the current mainline requires adaptation.

After integration, run the current-cut build/type/lint/test/a11y/security/secret/network/truth suite and the exact runtime/deploy canaries owned by G0. Do not call the merged result live from a clean merge alone.

---

## 10. Milestone-only Cursor review

G0, A1, and C0 continuously self-check within their work orders. No routine external Cursor wave follows each change.

CUR0 may be released only against one frozen, falsifiable, risk-bearing cut where its result changes a declared release predicate. Candidate milestones are:

1. new A1 candidate integration when auth/wallet/privacy/security boundaries changed;
2. the exact first guarded public deploy cut if a controlling independent verification predicate requires it;
3. before enabling product mutations and the Owner-controlled production canary;
4. before multi-user/public mutation or validator onboarding;
5. before VALUE_6 or another exact real-value effect.

Each CUR0 work order asks one exact question, names the frozen bytes/digest, and predeclares PASS/FAIL/INDETERMINATE dispositions. Unchanged baseline, question, and method are never re-audited.

CUR1 remains asynchronous and nonblocking. It may receive milestone variance, repeated-failure fingerprints, RCA, and quality trends. Its acknowledgment never gates execution; a verified fact it surfaces may independently falsify a hard predicate.

Report:

```text
CUR0_TRIGGER         = NONE | exact milestone
CUR0_RESULT          = NOT_DISPATCHED | PASS | FAIL | INDETERMINATE | STALE
CUR1_STATUS          = QUIET | ASYNC_OBSERVATION
REPEATED_AUDIT_COUNT = 0 unless a materially changed cut justifies another audit
```

---

## 11. G3 asynchronous awareness projection

After admission and after each major tranche terminal, send G3 only this minimum-sufficient immutable projection through the existing context bridge:

```text
G3_AWARENESS_PROJECTION {
  projection_id,
  revision,
  digest,
  correlation_id,
  semantic_idempotency_key,
  owner_objective = FULL_PUBLIC_FUNCTIONAL_APPLICATION,
  current_report_digest,
  five_axis_state,
  G0_lane_state_and_next_exact_write,
  A1_snapshot_id_and_lane_state,
  C0_state = DORMANT | exact child work order,
  current_irreducible_blocker_or_NONE,
  next_machine_action,
  next_owner_action,
  G3_RESPONSE_REQUIRED = false,
  BARRIER_CONTRIBUTION = false,
  CUSTODY_EFFECT = NONE
}
```

G0 durably enqueues the projection through the existing bridge and records a bridge delivery receipt. It does not wait for G3 application-level acceptance, a reply, or a synchronization wave; delivery pending contributes no barrier and holds no pen.

Only G3's digest-verifying receiver may emit `🍑.G0_G3_AWARENESS_ACCEPTED`, and only after persisting an acceptance receipt that binds the exact projection digest, receiver role/instance/session epoch, durable inbox revision, correlation ID, and semantic idempotency key. If that event has not occurred, report `G3_AWARENESS_DELIVERY=DELIVERY_PENDING`; never emit a false PEACH. An independently issued, canonically valid G3 refocus or safety directive retains its existing force; this broadcast solicits none.

---

## 12. Owner-action and sensitive-input boundary

The Owner supervises the two active lanes concurrently, but ordinary implementation proceeds until terminal without repeated prompts.

When a person-specific action becomes the sole missing predecessor, materialize one exact top-level action card, park only that cone, and release every pen held by that affected cone or target. Unrelated G0, A1, and C0 lanes retain their valid disjoint pens and continue. Examples include:

- provider or Netlify login;
- Supabase session/MFA enrollment or fresh step-up;
- wallet connection, product-intent signature, final transaction display/signature;
- exact S2 approval or rejection after the S2 bytes exist;
- provider-hosted payment only after exact shortfall/subcaps/window exist;
- Section D exact principal-value transaction;
- or an exact target-policy choice that cannot be source-derived.

Before payment, MFA, recovery, wallet unlock, PIN, seed, private key, signing, or secret transfer appears, all agent/browser/screen/DOM/OCR/screenshot/clipboard/keystroke/recording/logging observation stops. The Owner acts only in the verified official provider or wallet surface. Resume only after sensitive fields and clipboard content are gone. Return only public or opaque sanitized receipts permitted by the parent contracts.

Owner completion is a trigger to verify, not proof. An action card is delivered once per unchanged digest. Silence parks the affected cone without a watcher or repeated prompt.

---

## 13. Combined execution state machine

```text
VERIFY PARENT BYTES + G0 REPORT
→ EMIT OPENING CUSTODIAN_AND_SYNCHRONIZATION_MANIFEST
→ BIND CLEAN SOURCE/INTERFACE CUT
→ EMIT A1_FROZEN_UI_SNAPSHOT_RECEIPT
→ PROVISION/VERIFY A1 ISOLATED WORKTREE
→ RELEASE A1 CHILD WORK ORDER

PARALLEL LANE G0:
  RECONCILE FAILED SAFE-BASELINE EFFECT
  → CLOSE LEGACY FREE HARD-LIMIT/NO-CHARGE GATE
  → REPAIR OPERATIONAL OR SOURCE DEFECT
  → CLAIM EXCLUSIVE NETLIFY RELEASE WINDOW + AUTO-PUBLISH OVERWRITE GUARD
  → BASELINE → SUCCESSOR → RESTORE
  → REAPPLY ENV + MEMBER INVITE-ONLY IDENTITY
  → BUILD SCAN + THREE EXACT CONFIRMATIONS
  → GUARDED FOUR-SITE DEPLOY
  → CURRENT-CUT PROBES + ROLLBACK PROOF
  → STABLE PREVIEW APPLICATION
  → FINAL PRODUCTION SUCCESSOR
  → LIVE_6
  → PRODUCT_6 OWNER CANARY
  → VALUE_6 WHEN EXACT

PARALLEL PUBLIC-ACCESS PREPARATION:
  SOURCE/POLICY INVENTORY
  → CLIENT-SIDE WALLET ONBOARDING CANDIDATE
  → MEMBER REGISTRATION POLICY CANDIDATE
  → NONVALIDATING-NODE DISTRIBUTION/PEER/CATCH-UP CANDIDATE
  → PUBLIC MUTATION CANDIDATE JOINS AFTER PRODUCT_6 + ITS OWN AUTHORITY
  → VALIDATOR ONBOARDING REMAINS A SEPARATE AUTHORITY CONE

PARALLEL LANE A1:
  FROZEN INVENTORY
  → FOUNDATIONS/SHELL
  → COMPLETE FROZEN UI FLOW/STATES
  → RESPONSIVE/A11Y/SECURITY/VISUAL TERMINAL
  → A1_UI_REJOIN_PACKAGE
  → RELEASE A1 AUTHORING PEN

OPTIONAL NESTED C0:
  VALID FORK THRESHOLD
  → G0 PEACH FORK
  → C0 DISJOINT CHILD EFFECT
  → C0 PEACH RESULT
  → G0 SEPARATE INTEGRATION OR DISPOSITION

JOIN EVENT:
  THREE-WAY DELTA B/M/U
  → SEPARATE INTEGRATION CUSTODY
  → CURRENT-CUT VALIDATION
  → GUARDED RELEASE ONLY WHEN ITS OWN PREDICATES PASS
```

Failure in one cone contains only that cone. Every unaffected ready effect continues. No multi-day private soak, idle model watcher, repeated audit of unchanged evidence, or generic authorization loop is permitted.

---

## 14. Required compact terminal report

Return one terminal report containing:

### 14.1 Binding and custody

- parent artifact digests and current work-order digest;
- exact G0 report document relative path/digest, package manifest/tree digest when relied on, and `REPORT_DIGEST_VERIFIED`;
- opening and closing `CUSTODIAN_AND_SYNCHRONIZATION_MANIFEST` references;
- every active/closed lane custodian, worktree, resource scope, lease, fence, and pen-release receipt;
- C0 fork/result PEACH receipts, rejoin-disposition envelope plus receiver acceptance PEACH or delivery-pending state, or `C0_NOT_ACTIVATED_NO_GENUINE_FORK`;
- G3 bridge-delivery receipt plus receiver acceptance receipt or `G3_AWARENESS_DELIVERY=DELIVERY_PENDING`, with `G3_RESPONSE_REQUIRED=false`;
- CUR0/CUR1 fields from section 10.

### 14.2 A1

- snapshot manifest path/digest, base commit/tree/interface digest;
- A1 worktree/branch and terminal tip;
- A1 effect receipts and `A1_UI_REJOIN_PACKAGE` path/digest;
- palette/token and contrast receipt;
- route/state coverage, visual, responsive, accessibility, safe-render, mock-exclusion, secret-scan, and browser-network receipts;
- all A1 terminal booleans in section 6.7;
- exact A1 terminal state and any non-success reason/clearance predicate;
- and current delta class against G0 main.

### 14.3 G0 safe baseline and deployment

```text
OPENING_RELEASE_HEAD_AND_TREE
CLOSING_RELEASE_HEAD_AND_TREE
SAFE_BASELINE_FAILED_UNIT
SAFE_BASELINE_FAILED_INVOCATION_ID
SAFE_BASELINE_FAILURE_FINGERPRINT
PROVIDER_EFFECT_STATE = PROVEN_NOT_ENTERED | ONE_EXACT_CANDIDATE | MULTIPLE_OR_MISMATCHED | UNKNOWN
BASELINE_VALIDITY = CURRENT | DRIFTED
BLOCKED_BOUNDED_PROVIDER_OUTCOME_UNKNOWN = true | false
SAFE_BASELINE_REPAIR_CLASS = OPERATIONAL | SOURCE_CHANGE | CONTAINMENT_REQUIRED
SAFE_BASELINE_REQUIRED_IDENTITY_STATE
SAFE_BASELINE_REQUIRED_ENV_STATE
BASELINE_SUCCESSOR_RESTORED_DEPLOY_IDS_PER_UNIT
SAFE_BASELINE_SEAL_DIGEST
NO_BLIND_RETRY
LEGACY_FREE_USAGE_HEADROOM_VERIFIED
LEGACY_FREE_NO_CHARGE_PROVEN
NETLIFY_MAX_SUCCESSFUL_PRODUCTION_PUBLISH_COUNT
EXCLUSIVE_RELEASE_WINDOW_ACTIVE
AUTO_PUBLISH_OVERWRITE_GUARD
BUILD_SCAN_RESULT
THREE_EXACT_DEPLOY_CONFIRMATION_NAMES_AND_DIGESTS
FOUR_SITE_PER_UNIT_DEPLOY_AND_ROLLBACK_IDS
B1_ENVIRONMENT_CONFIGURED
B1_ENVIRONMENT_RUNTIME_VERIFIED
EFFECT_GATED_ENV_CONSUMERS_NOT_YET_VERIFIED
PUBLIC_STABLE_PREVIEW_APPLICATION_REACHABLE
FINAL_PRODUCTION_NAMESPACE_ACTIVE
FINAL_PRODUCTION_TARGET_MANIFEST_PATH_AND_DIGEST
CURRENT_SERVING_BASELINE
CURRENT_BASE_HEALTH
```

### 14.4 Product, value, and public objective

```text
FIVE_AXES_BEFORE
FIVE_AXES_AFTER
PUBLIC_ACCESS_REQUIREMENTS_MANIFEST_PATH_AND_DIGEST
PUBLIC_ACCESS_CAPABILITY_STATES_BEFORE
PUBLIC_ACCESS_CAPABILITY_STATES_AFTER
FULL_PUBLIC_ACCESS_OBJECTIVE_ACTIVE
PRE_PUBLIC_ACCESS_PARENT_OBJECTIVE_ACTIVE
FULL_OWNER_OBJECTIVE_ACTIVE
READ_ONLY_PUBLIC_RPC_RETAINED
PUBLIC_ARBITRARY_TRANSACTION_RELAY = false
WRITE_AUDIENCE
MEMBER_REGISTRATION_POLICY
PUBLIC_MEMBER_MUTATION_ACCESS
PUBLIC_WALLET_ONBOARDING
PUBLIC_NONVALIDATING_NODE_ONBOARDING
PUBLIC_VALIDATOR_ONBOARDING
AUTHORITATIVE_CHAIN_GENESIS_DENOM_AND_CURRENCY_EVIDENCE
REAL_AEN_LEDGER_WRITE_VERIFIED
FINALITY_CLASS
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
FUNCTIONAL_PRODUCT_ACTIVE
PRODUCTION_PARAMETERS_APPROVED
NEXT_MACHINE_ACTION
NEXT_OWNER_ACTION = exact one action or NONE
IRREDUCIBLE_BLOCKER = exact one blocker or NONE
```

### 14.5 Safety attestations

```text
B1_OPENING_OWNER_SECRET_SURFACE_COUNT = 0
CLOSING_OWNER_EXCLUSIVE_ACTION_SURFACE_COUNT = exact dynamic count
CLOSING_OWNER_EXCLUSIVE_ACTION_SURFACE_NAMES_ONLY = exact names only | NONE
AGENT_OBSERVED_SECRET_SURFACE_COUNT = 0
NO_SECRET_CARD_MFA_PRIVATE_KEY_SEED_OR_WALLET_PRIVATE_MATERIAL_ENTERED_AGENT_CONTEXT = true
NO_SIGNED_TRANSACTION_BYTES_OR_OTHER_BROADCAST_CAPABLE_EFFECT_MATERIAL_ENTERED_AGENT_CONTEXT = true
NO_ARM_B = true
NO_NEW_GENESIS = true
NO_PAID_DOMAIN_PURCHASE = true
NO_DESTRUCTIVE_VALIDATOR_RESET = true
NO_BLIND_PROVIDER_OR_ONCHAIN_RETRY = true
NO_CONTINUOUS_G0_A1_WAVE_SYNCHRONIZATION = true
ONE_ACTIVE_FENCED_WRITER_PER_MUTABLE_TARGET = true
```

---

## 15. Research basis

This topology is intentionally simple and evidence-driven:

1. Anthropic, **Building effective agents**  
   https://www.anthropic.com/engineering/building-effective-agents  
   Parallelization is useful for independent subtasks; orchestrator-worker patterns fit dynamic coding decomposition; agents require environmental ground truth and stopping conditions.
2. OpenAI Agents SDK, **Agent orchestration**  
   https://openai.github.io/openai-agents-python/multi_agent/  
   A manager retains shared guardrails and synthesis; code-driven orchestration is more deterministic; parallel execution is useful when tasks do not depend on one another.
3. Git, **git-worktree**  
   https://git-scm.com/docs/git-worktree  
   Linked worktrees support different checked-out branches and per-worktree HEAD state while sharing repository refs; isolation therefore also needs exact branch, scope, and custody binding.
4. Git, **git-merge-base** and **git-merge**  
   https://git-scm.com/docs/git-merge-base  
   https://git-scm.com/docs/git-merge  
   Git's ancestry and three-way merge model supports verifying that the immutable frozen base is an ancestor of both tips, computing both deltas from that exact base, and classifying conflicts without silently shifting provenance.
5. OpenAPI Initiative, **OpenAPI Specification**  
   https://spec.openapis.org/oas/latest.html  
   Machine-readable interface contracts support typed frozen adapters; schema validity still does not prove product semantics or authority.
6. GitHub, **About code owners**  
   https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners  
   Durable code ownership is distinct from a live write lock, matching standing eligibility plus bounded active custody.
7. W3C, **WCAG 2.2 Contrast Minimum and Focus Appearance**  
   https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html  
   https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance  
   These control A1's palette application and keyboard-focus evidence.
8. Storybook, **UI and visual testing**  
   https://storybook.js.org/docs/writing-tests  
   Deterministic component states, browser interactions, accessibility checks, and visual baselines support the frozen-contract UI terminal when compatible with the existing source stack.
9. Netlify, **CLI deploy command** and **Manage deploys**  
   https://cli.netlify.com/commands/deploy/  
   https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/  
   Production versus draft behavior, no-build semantics, atomic prior-deploy rollback, and auto-publish overwrite risk must be bound to the exact checked runner.
10. Netlify, **Legacy pricing plans and billing FAQ**  
    https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-legacy-plans/legacy-pricing-plans/  
    https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-legacy-plans/billing-faq-for-legacy-plans/  
    Legacy Free is no-charge but hard-metered; exact dashboard headroom matters because reaching limits can disable builds or pause sites.
11. Netlify, **Identity registration and login**  
    https://docs.netlify.com/manage/security/secure-access-to-sites/identity/registration-login/  
    Invite-only registration requires invitation before new users can register and is not equivalent to open public membership.

---

## 16. Terminal law

```text
FREEZE CONTEXT ONCE; DO NOT FREEZE PROGRESS.
PARALLELIZE ONLY INDEPENDENT MUTABLE SURFACES.
ONE ATOMIC TARGET HAS ONE FENCED WRITER.
A1 COMPLETES THE FROZEN UI WITHOUT ALIGNING ORDINARY WAVES WITH G0.
C0 APPEARS ONLY WHEN G0 PROVES A REAL FORK AND RETURNS THROUGH PEACH.
CURSOR REVIEWS MILESTONES, NOT EVERY MOTION.
G3 KNOWS; G3 DOES NOT HOLD THE WORK.
RECONCILE UNKNOWN PROVIDER EFFECTS BEFORE RETRY.
DO NOT STOP AT A REACHABLE PREVIEW WHILE LIVE_6, PRODUCT_6, OR VALUE_6 REMAINS THE ADMITTED OBJECTIVE.
DO NOT CLAIM THE FULL PUBLIC-ACCESS OBJECTIVE UNTIL THE FROZEN REQUIRED-CAPABILITY SET HAS CURRENT TERMINAL-GREEN RECEIPTS.
EACH REQUIRED PUBLIC-ACCESS CAPABILITY ENDS GREEN OR AT ONE EXACT PARKED CLEARANCE PREDICATE; NONE IS ERASED AS NOT_APPLICABLE.
```
