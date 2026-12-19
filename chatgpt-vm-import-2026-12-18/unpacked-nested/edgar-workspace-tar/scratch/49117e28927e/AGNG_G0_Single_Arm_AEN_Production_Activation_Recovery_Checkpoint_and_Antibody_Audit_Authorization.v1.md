# AGNG G0 Single-Arm AEN Production Activation, Recovery Checkpoint, and Antibody Audit Authorization

**Recipient:** `G0 — CANONICAL PLAN CONTROLLER / OPERATIVE ROOT`  
**Applies to:** `G0`, `C0`, `A0`, `CUR0`, `CUR1`, and `G3`  
**Owner decision date:** `2026-08-06`  
**Mode:** `WRITE_FORWARD + WRITE_FIRST + ACTUAL_PRODUCTION_EFFECTS`  
**Parent planning contract:** `AGNG_Canonical_MultiAgent_MultiDomain_Planning_and_WRITE_FORWARD_Execution_Contract.v1.md`  
**Parent contract SHA-256:** `ea6ddccc9d6553c48bf00af60dc2872b9ef262804056c0194a321c5d337ce19e`  
**Status:** `OWNER_AUTHORIZED — APPLY AT THE NEXT SAFE ATOMIC BOUNDARY`  

---

## Executive command

G0: append an immutable successor revision to the canonical execution plan and controlling contract that adopts this directive. Preserve valid receipts and active custody. Supersede only the earlier assumptions that:

- Arm B must be created before production activation;
- “cloning” is the required way to preserve the present state;
- `do_not_execute_aend=true` remains controlling after the production-apply predicates are closed;
- the next action is another proxy-live, simulation, staging, or non-effectful rehearsal;
- or a healthy single-validator network must be stopped merely so an audit can begin.

The Owner now directs one real production activation of the existing AEN application with one active Arm, one canonical ledger, a public AEN service, a protected public RPC surface, the privileged portal, funded provider/API use, and a bounded real-value production effect. First create and restore-prove a recovery checkpoint. Then execute the production transition. Do not stop at planning, prompting, acknowledgement, dry-run evidence, or another proxy-live exercise.

Use the shortest lawful route:

```text
VERIFY CURRENT RELEASE IDENTITY
→ CREATE RECOVERY CHECKPOINT
→ PROVE ISOLATED RESTORE
→ FREEZE EXACT PRODUCTION APPLY MANIFEST
→ ACTIVATE THE REAL PRODUCTION SYSTEM
→ PROVE LIVE_GREEN_1
→ OBSERVE A BOUNDED FIRST PRODUCTION EXPOSURE
→ FREEZE THE EVIDENCE WINDOW
→ PERFORM A BOUNDED ANTIBODY AUDIT WHILE LIVE
→ APPLY ONLY REQUIRED MINIMUM CORRECTIONS
→ PROVE LIVE_GREEN_2
→ SEAL ARM_A_POST_EXPOSURE_AUDITED_RELEASE
```

No Arm B is created by this directive.

---

## 1. Binding decision and corrected terminology

### 1.1 What the Owner wants now

The current need is a recoverable save point followed by an actual production launch. It is not a clone event.

Use:

```text
PRE_LIVE_RECOVERY_CHECKPOINT
```

Do not describe that checkpoint as:

```text
CLONE
FORK
ARM_B
NEW_GENESIS
SECOND_LEDGER
SECOND_CHAIN
PARALLEL_PRODUCTION_LINEAGE
```

### 1.2 Future Arm B

Arm B may begin later and may have a later historical origin than Arm A. That is expected and does not weaken it. A future Arm B must derive from:

```text
ARM_A_POST_EXPOSURE_AUDITED_RELEASE
```

It must not derive from the pre-live recovery checkpoint or an earlier handshake-only snapshot.

### 1.3 First exposure is not a classical canary

Because this directive activates the only current production node rather than a small population alongside a control, call the phase:

```text
BOUNDED_PRODUCTION_FIRST_EXPOSURE
```

Do not call it a canary unless a genuine control population exists. It is nevertheless real production: real endpoints, real production identities, real provider/API use, and one bounded real-value effect.

### 1.4 Antibody audit

`ANTIBODY_AUDIT` means a bounded post-exposure review of immutable evidence from the first real production window. It seeks actual deviations, exposures, failure modes, and performance variance. It does not invent an incident or RCA when none occurred.

```text
NO_DEVIATION_OBSERVED_WITHIN_DECLARED_WINDOW
```

is a valid result.

---

## 2. Permanent topology and honesty invariants

Set and preserve:

```text
CANONICAL_LEDGER_COUNT              = 1
AEN_NETWORK_COUNT                   = 1
CANONICAL_GENESIS_COUNT             = 1
ACTIVE_ARM_COUNT                    = 1
ACTIVE_ARM                          = ARM_A
ARM_B_STATE                         = NOT_CREATED
LEDGER_FORK                         = PROHIBITED
CHAIN_FORK                          = PROHIBITED
NEW_GENESIS                         = PROHIBITED_UNDER_THIS_DIRECTIVE
SECOND_ACTIVE_VALIDATOR_IDENTITY    = PROHIBITED_FOR_THIS_ACTIVATION
PUBLIC_NETWORK_CLASS                = PUBLIC_SINGLE_VALIDATOR_AEN
```

The public RPC gateway, reverse proxy, load boundary, or later non-validating replica is not an Arm, ledger, genesis, chain fork, or second validator.

For this release:

```text
PUBLIC_AEN
= the canonical AEN chain running under its production identity
  and externally reachable through the explicitly admitted public data/transaction surfaces.
```

It does not mean that validator administration, the native validator RPC listener, metrics, profiling, databases, signers, or every P2P/RPC method becomes public. Bind P2P peer admission and listener exposure separately; expose it only if the exact production network manifest requires it.

### 2.1 Single-validator truth

One validator can commit blocks while healthy because it holds all voting power. It provides:

- no validator redundancy;
- zero tolerance for loss or compromise of that validator;
- no independent multi-party validation;
- no high availability at the consensus layer;
- and no honest basis for claiming decentralization or Byzantine resilience.

If the validator stops, block production stops. Report this plainly. Use `FINALITY_OBSERVED_UNDER_SINGLE_VALIDATOR` rather than suggesting independent multi-party finality.

### 2.2 Production version binding

Bind the installed AEN/aend and CometBFT versions and use the official documentation for those exact tagged versions. Do not upgrade CometBFT, Supabase, Netlify adapters, dependencies, gateways, or other platform components in the same production-activation effect unless an exact incompatibility makes that upgrade a direct prerequisite and G0 admits it as a separate effect.

---

## 3. Owner authorization envelope

Record this message as the authority source for the following effects:

```text
OWNER_AUTHORIZATION_ACTUAL_PRODUCTION_LAUNCH                 = GRANTED
OWNER_AUTHORIZATION_PUBLIC_AEN                               = GRANTED
OWNER_AUTHORIZATION_PROTECTED_PUBLIC_RPC                     = GRANTED
OWNER_AUTHORIZATION_PRIVILEGED_PORTAL_PRODUCTION_ACTIVATION  = GRANTED
OWNER_AUTHORIZATION_START_STOP_RESTART_EXISTING_SERVICES     = GRANTED
OWNER_AUTHORIZATION_EXISTING_PROVIDER_API_CREDITS            = GRANTED_ONLY_WITHIN_PREVIOUSLY_OWNER_APPROVED_OR_PROVIDER_ENFORCED_LIMITS
OWNER_AUTHORIZATION_BOUNDED_REAL_VALUE_EFFECT                = GRANTED_ONLY_WHERE_EVERY_ECONOMIC_FIELD_CITES_PRIOR_EXPLICIT_OWNER_AUTHORITY_OR_AN_OWNER_PRODUCTION_APPLY_PACKET_HAS_BEEN_EXPLICITLY_ACCEPTED_BY_THE_OWNER
OWNER_AUTHORIZATION_BOUNDED_FIRST_EXPOSURE                   = GRANTED
OWNER_AUTHORIZATION_ANTIBODY_AUDIT                           = GRANTED
OWNER_AUTHORIZATION_MINIMUM_CORRECTIVE_REDEPLOYMENT          = GRANTED_ONLY_FOR_REVERSIBLE_SAME_TARGET_SOURCE_CONFIGURATION_AND_DEPLOYMENT_CORRECTIONS_WITH_NO_CHANGE_TO_ECONOMIC_EFFECT_IDENTITY_KEY_CUSTODY_AUTHORIZATION_POLICY_DESTRUCTIVE_DATA_STATE_DESTINATION_OR_SPEND_LIMIT
OWNER_AUTHORIZATION_RECOVERY_CHECKPOINT_AND_RESTORE_PROOF    = GRANTED
```

This authority includes only the exact manifest-bound external mutations enumerated by this authority to make the already-built system actually live on its already selected production surfaces. Technical necessity alone does not create authority. It does not authorize:

- an unspecified asset, denomination, amount, destination, source account, fee ceiling, or exposure ceiling;
- unlimited provider/API/cloud spending;
- a new economic policy, token issuance, supply change, treasury allocation, or market action not already bound in the production release manifest;
- a new Arm, ledger, chain, genesis, repository, cloud project, provider account, or hosting topology;
- disclosure of a private repository or private source code;
- destructive reset of canonical state or public history;
- copying, logging, prompting, or ledger-recording private keys, tokens, passwords, credentials, or secret values;
- weakening authentication, authorization, RLS, session controls, custody, or signing controls;
- public exposure of raw validator administration, unsafe RPC, profiling, metrics, database, signer, or debug interfaces;
- or blind retry of an irreversible or economically material effect.

### 3.1 No generic reauthorization churn

If exact irreversible fields already exist in the current admitted release manifest and each cites compatible prior Owner authority, use them and execute without asking the Owner to approve the same effect again.

If any exact irreversible field is missing, G0 must surface one consolidated:

```text
OWNER_PRODUCTION_APPLY_PACKET
```

containing only the missing values and their consequences. Do not ask a generic “shall I go live?” question. Continue every independent ready mutation while the exact missing field is gated.

The Owner’s statement that accounts are funded and APIs are ready does not supply an invented amount or spend cap. Use existing admitted caps; otherwise request the exact missing cap once.

No economic or irreversible effect becomes Owner-authorized merely because G0 places it in `PRODUCTION_APPLY_MANIFEST`. Every asset, denomination, amount, source, destination, fee cap, exposure cap, provider account, and spend cap must cite a prior explicit Owner authority event or appear in an `OWNER_PRODUCTION_APPLY_PACKET` that the Owner subsequently accepts through a correlated `OWNER_PRODUCTION_APPLY_ACCEPTANCE` event. Agent admission, technical configuration, account funding, or a stale release manifest is not Owner approval.

```text
PACKET_CREATED ≠ PACKET_ACCEPTED ≠ EFFECT_AUTHORIZED
```

G0 creation, transmission, admission, or internal validation of `OWNER_PRODUCTION_APPLY_PACKET` cannot authorize its contents. Execution is released only by an explicit Owner acceptance bound to the packet ID, digest, revision, exact economic fields, source/target baseline, and expiry or single-use condition.

Any new transfer, compensation, key-identity change, destructive migration, changed hosting/DNS destination, authorization-policy change, or changed spend limit requires its own exact authority. A compensation never inherits authority from the failed original effect.

---

## 4. Canonical production state machine

Adopt this state machine without ceremonial waves:

```text
SOURCE_AND_RELEASE_IDENTITY_VERIFIED
→ PRE_LIVE_RECOVERY_CHECKPOINT_PREPARED
→ ISOLATED_RESTORE_PROVEN
→ PRODUCTION_APPLY_MANIFEST_FROZEN
→ OWNER_AUTHORITY_BOUND
→ ACTUAL_PRODUCTION_ACTIVATION_STARTED
→ ACTUAL_AEND_RUNNING_PRIVATE
→ POST_LAUNCH_HISTORY_RECOVERY_RUNNING
→ OUT_OF_PROCESS_PRE_EFFECT_VERIFIED
→ PROTECTED_PUBLIC_RPC_READ_ONLY_RUNNING
→ PRIVILEGED_PORTAL_MUTATIONS_FAIL_CLOSED
→ PRODUCTION_PERIMETER_PROBES_GREEN
→ PUBLIC_SINGLE_VALIDATOR_AEN_RUNNING
→ MANIFEST_AUTHORIZED_MUTATION_SURFACE_ENABLED
→ BOUNDED_REAL_VALUE_EFFECT_FINALIZED
→ OUT_OF_PROCESS_POST_EFFECT_VERIFIED
→ POST_COMMIT_RECOVERY_POINT_VERIFIED
→ LIVE_GREEN_1
→ BOUNDED_PRODUCTION_FIRST_EXPOSURE_OBSERVED
→ POST_EXPOSURE_EVIDENCE_WINDOW_FROZEN
→ ANTIBODY_AUDIT_COMPLETE
→ NO_MATERIAL_FINDING | MINIMUM_CORRECTION_VERIFIED | CONTAINED_WITHOUT_NEW_EXTERNAL_EFFECT | COMPENSATION_SEPARATELY_AUTHORIZED_AND_VERIFIED
→ LIVE_GREEN_2
→ ARM_A_POST_EXPOSURE_AUDITED_RELEASE_SEALED
→ ARM_B_ELIGIBLE_BUT_NOT_CREATED
```

No later state may be inferred from an earlier state. In particular:

```text
BACKUP_CREATED                    ≠ RESTORE_PROVEN
PROCESS_STARTED                   ≠ BLOCKS_COMMITTING
RPC_REACHABLE                     ≠ RPC_SECURE
PORTAL_RENDERED                   ≠ PRIVILEGED_AUTHORIZATION_GREEN
MEMPOOL_ACCEPTED                  ≠ TRANSACTION_FINALIZED
TRANSACTION_FINALIZED             ≠ BALANCE_OR_STATE_RECONCILED
LIVE_GREEN_1                      ≠ ANTIBODY_AUDIT_COMPLETE
ANTIBODY_AUDIT_COMPLETE           ≠ LIVE_GREEN_2
PRE_LIVE_RECOVERY_CHECKPOINT      ≠ FUTURE_ARM_B_CLONE_SOURCE
```

The prior `do_not_execute_aend=true` guard remains protective only until `ISOLATED_RESTORE_PROVEN ∧ PRODUCTION_APPLY_MANIFEST_FROZEN ∧ OWNER_AUTHORITY_BOUND`. At that exact boundary, G0 must retire the guard for the manifest-bound production effect and execute aend. Do not leave a superseded safety guard active after its release predicate passes.

---

## 5. WRITE_FORWARD plan amendment and immediate dispatch

G0 must append one material plan amendment because the Owner changed the objective from pre-live cloning to single-Arm production activation.

The plan amendment must:

1. retire any not-yet-executed Arm B creation effect from the active frontier;
2. preserve all historical Arm B precursor evidence as immutable, non-activating history;
3. insert the recovery-checkpoint and restore predicates before the production apply;
4. bind the exact production apply manifest and Owner authority;
5. replace proxy-live or staging successors with actual production effects;
6. preserve one canonical integration target and one production-apply custodian;
7. compute a conflict-free dispatch set for checkpoint, portal, RPC perimeter, telemetry, and release preparation work;
8. reuse every valid source, test, proxy, cloud, and audit receipt whose baseline remains compatible;
9. rerun only verification invalidated by the exact production boundary;
10. dispatch the earliest dependency-ready effect in the same control cycle.

If the current canonical plan still names the product cursor `OPEN33_R10_AA03_AEND_FINALITY_FIRST_PASS` or an equivalent `AA-03` gate, preserve that gate identity and amend its predicates rather than inventing a parallel numbering system. The recovery checkpoint is an antecedent safety predicate; actual aend execution, committed blocks, production finality evidence, and G0 admission close the AA-03 live predicate. Map later portal, archive, and integrated-release effects to their existing canonical AA identifiers where they still apply.

Do not open a plan-only wave. Do not delay checkpoint or production-perimeter preparation for awareness acknowledgements. Do not re-audit unchanged source merely to produce another receipt.

### 5.1 Required causal chain

Every admitted work order must state:

```text
EXPECTED MUTATION
→ REQUIRED LIVE PREDICATE
→ CURRENT PRODUCTION GATE
→ LIVE_GREEN_1 OR LIVE_GREEN_2 CONTRIBUTION
→ NEXT MINIMUM EFFECTFUL WRITE
```

### 5.2 Prior evidence

Proxy-live, preview, staging, unit, integration, and prior audit evidence are prerequisites and reusable evidence. They are not the current terminal state. Their existence must shorten production activation rather than cause repetition.

---

## 6. PRE_LIVE_RECOVERY_CHECKPOINT contract

Create one immutable, content-addressed recovery checkpoint of the exact current release candidate. It must cover every state plane necessary to reconstruct the service without reconstructive guessing.

Before capture, declare one `CHECKPOINT_CAUSAL_CUT` binding the source/release digest, AEN committed height/block/application hash, database transaction/WAL-LSN or PITR timestamp, object/archive inventory revision, cloud deploy IDs, AEN/context head, and observation cutoff. Quiesce only writes that cannot be journaled or reconciled across that cut, then release quiescence immediately. `PRE_LIVE_RECOVERY_CHECKPOINT_GREEN` requires the isolated restore to reproduce and reconcile this complete causal cut.

### 6.1 Source and build plane

Record:

- repository and canonical integration worktree;
- ref, commit, tree digest, and dirty-state digest;
- tracked modifications, untracked required artifacts, and explicit exclusions;
- dependency lockfiles and toolchain/runtime versions;
- exact build instructions;
- released binary, container, bundle, and artifact digests;
- provenance linking artifacts to source, builder, and build parameters;
- release manifest digest;
- and a software bill of materials when already supported by the project.

Secret values must not appear in the source archive, provenance, logs, or checkpoint receipt.

### 6.2 AEN state plane

Record:

- chain ID and genesis digest;
- AEN/aend and CometBFT binary versions and digests;
- application and consensus configuration digests;
- environment override names, secret-manager reference/version identifiers, presence state, and rotation status, plus a digest of canonical sanitized configuration containing secret placeholders; never a digest computed directly from a secret value;
- validator public-key fingerprint, never the private key;
- node identity fingerprint;
- last committed height, block hash, and application hash;
- application state/store checkpoint at one coherent committed height;
- consensus state and last-sign-state custody references;
- current AEN/capsule head and last admitted effect identity;
- and the exact restore compatibility requirements.

The snapshot must be application-consistent at one stable height. Do not copy a live database, WAL, or mutable state directory with an unsafe file copy when the application or datastore provides a coherent snapshot/backup mechanism.

### 6.3 Application and cloud data plane

Record:

- application database backup or point-in-time recovery reference;
- object/archive storage inventory and independent backup or integrity manifest;
- schema and migration state;
- authentication configuration and role-policy digests;
- cloud project/site identifiers;
- exact prior-known-good and candidate Netlify deploy IDs, current auto-publish/locked-deploy state, and rollback pin/unpin procedure when Netlify is in the admitted topology;
- Supabase project, backup/PITR, schema, RLS, grant, function, separately captured Storage object bytes/inventory, and custom-role credential-recreation references when Supabase is in the admitted topology;
- DNS, TLS, public hostname, portal, and RPC-gateway configuration digests;
- and redacted provider configuration references.

Do not assume a database backup includes object-storage bytes. Do not assume rolling a site deployment back also rolls the database back.

### 6.4 Custody and secrets plane

The checkpoint may contain:

- secret identifiers;
- key fingerprints;
- custody records;
- encrypted backup references;
- recovery procedures;
- and revocation or rotation instructions.

It must not contain plaintext secrets. If signing-key recovery material is backed up, it must remain encrypted, access-controlled, and unable to operate concurrently with the live signer.

Direct secret-value hashes are prohibited; low-entropy secret values may be recoverable by offline guessing. Use opaque secret references or provider-issued non-secret fingerprints only. If equality verification is unavoidable, use a keyed comparison mechanism whose key and secret remain outside the ledger, capsule, checkpoint, and receipt, and record only the comparison result.

Exactly one production validator signer may be active. A restored rehearsal environment must have signing disabled, be cryptographically fenced, or use a non-production key. Never launch two copies of the production validator identity.

### 6.5 Restore proof

`PRE_LIVE_RECOVERY_CHECKPOINT_GREEN` requires an actual isolated recovery rehearsal that proves, as applicable:

- archive integrity;
- source and artifact reconstruction;
- application boot;
- database/schema/object resolution;
- chain state, height, and application-hash compatibility;
- portal read and authorization boundaries;
- historical transaction/state readback;
- secret exclusion;
- and no duplicate production signer.

The restore rehearsal must not replay an irreversible production effect. Bind the required RPO and RTO before capture; record start/end time, actual recovered point, actual recovery duration, restored state digests, and every limitation. `PRE_LIVE_RECOVERY_CHECKPOINT_GREEN` is false if the recovered point misses the declared RPO, recovery exceeds the declared RTO, or cross-plane state cannot be reconciled.

```text
BACKUP_EXISTS_WITHOUT_RESTORE_PROOF = PROVISIONAL_ONLY
```

Store the checkpoint outside the active mutable surface with integrity protection and at least one failure-independent durable recovery route already authorized by the current topology.

### 6.6 Post-launch canonical-history recovery

`PRE_LIVE_RECOVERY_CHECKPOINT` ceases to be sufficient as the sole recovery anchor as soon as the first new production block commits. A single-node chain has no peer from which to recover missing post-checkpoint history.

Before executing the bounded real-value effect, activate and verify a durable recovery route for all post-launch canonical state, including:

- committed block/history data;
- application state at a correlated committed height;
- block hash and application hash;
- transaction and receipt indexes required for reconstruction;
- current validator last-sign state;
- signer-key recovery custody, stored separately and encrypted;
- portal, database, archive, and object state correlated to the same cutoff;
- and an off-active-host integrity-protected copy or admitted non-validating replica.

```text
POST_LAUNCH_HISTORY_RECOVERY_GREEN :=
    RECOVERY_ROUTE_ACTIVE_AND_DURABLE
  ∧ INITIAL_COMMITTED_HEIGHT_RECOVERY_BASELINE_VERIFIED
  ∧ OFF_ACTIVE_HOST_OR_ADMITTED_NONVALIDATING_COPY_CURRENT
  ∧ BLOCK_HISTORY_AND_APPLICATION_STATE_CORRELATED
  ∧ SIGNER_LAST_SIGN_STATE_CAPTURED_UNDER_SEPARATE_CUSTODY
  ∧ POST_LAUNCH_RPO_RTO_PREDICATES_PASS
```

Immediately after every economically material effect, create one immutable `POST_COMMIT_RECOVERY_POINT` containing the committed height, block hash, application hash, transaction hash, state delta, and correlated recovery-artifact digests. `LIVE_GREEN_1` cannot pass until a post-commit recovery point at or after the bounded real-value effect is verified.

Never restore a stale `priv_validator_state` or pre-live signer state and begin signing. A recovered validator must:

1. fence the former signer;
2. reconstruct or synchronize canonical history through the current trusted head;
3. reconcile the latest signed height, round, and step;
4. prove no other signer is active;
5. pass an out-of-process canonical-head verification; and
6. only then regain signing custody.

If no peer, archive, or recovery artifact can reconstruct every canonical post-checkpoint effect, `REAL_VALUE_ACTIVATION` is blocked. Application state-sync snapshots may omit historical blocks, so preserve the block/history plane separately wherever complete audit history is required.

---

## 7. PRODUCTION_APPLY_MANIFEST

Before any public or real-value mutation, freeze one immutable exact manifest containing:

```text
manifest_id
manifest_revision
manifest_digest
parent_plan_id_and_digest
owner_authority_event
source_commit_tree_dirty_digests
release_artifact_digests
toolchain_and_runtime_versions
chain_id
genesis_digest
expected_starting_height_and_app_hash
validator_public_key_fingerprint
signer_and_custody_reference
node_and_service_identity
private_native_rpc_listener
public_rpc_hostname_and_gateway_profile
public_rpc_endpoint_allowlist
public_rpc_negative_endpoint_manifest
rpc_topology_status
p2p_listener_and_peer_admission_profile
p2p_public_boolean
p2p_external_address
seeds_and_persistent_peers
p2p_connection_and_rate_limits
public_port_inventory
portal_domain_and_deploy_target
portal_authentication_and_authorization_profile
database_schema_and_storage_state
cloud_deploy_ids
tls_and_dns_identity
monitoring_and_alert_profile
time_sync_and_clock_drift_profile
minimum_consecutive_committed_blocks
maximum_permitted_commit_gap
external_observation_predicate
public_AEN_reachability_predicate
exact_real_value_effect
provider_and_API_spend_caps
exposure_window_predicates
abort_and_containment_predicates
software_rollback_targets
ledger_recovery_and_separately_authorized_compensation_route
checkpoint_and_restore_receipts
post_launch_history_recovery_route
checkpoint_and_post_launch_RPO_RTO
canonical_integrator
production_apply_custodian
idempotency_keys
required_terminal_receipts
```

For the real-value effect, bind at minimum:

```text
chain_id
genesis_digest
transaction_or_operation_type
asset_or_denomination
exact_amount
source_identity
destination_identity
signer_fingerprint_and_custody
sequence_or_nonce
fee_cap
total_exposure_cap
authority_digest
logical_effect_id
idempotency_key
expected_pre_state
expected_post_state
finality_predicate
readback_predicate
```

The manifest is stale if any source, artifact, target, key, chain, amount, destination, endpoint, or authority field changes. Baseline drift requires a new manifest revision; it does not permit reuse of the old authority for a changed economic effect.

---

## 8. Public AEN and RPC production perimeter

Define:

```text
PUBLIC_SINGLE_VALIDATOR_AEN_RUNNING :=
    EXTERNAL_OBSERVER_RESOLVES_MANIFEST_BOUND_CHAIN_IDENTITY
  ∧ GENESIS_DIGEST_VERIFIED_THROUGH_ADMITTED_IMMUTABLE_REFERENCE
  ∧ RECENT_SIGNED_COMMIT_VERIFIED
  ∧ HEIGHT_ADVANCEMENT_OBSERVED_UNDER_DECLARED_BLOCK_COUNT_AND_COMMIT_GAP_THRESHOLDS
  ∧ PUBLIC_AEN_REACHABILITY_PREDICATE_PASS
```

This state does not imply decentralization, independent consensus, high availability, or fault tolerance.

Public AEN does not implicitly authorize public P2P ingress. The manifest must declare:

```text
P2P_PUBLIC = TRUE | FALSE
P2P_LISTENER
P2P_EXTERNAL_ADDRESS
PEER_ADMISSION_POLICY
SEEDS_AND_PERSISTENT_PEERS
INBOUND_AND_OUTBOUND_LIMITS
SEND_AND_RECEIVE_RATE_LIMITS
PUBLIC_PORT_INVENTORY
```

If `P2P_PUBLIC=FALSE`, the P2P listener must be externally firewall-closed. If `TRUE`, only the declared P2P surface may be reachable; RPC, signer, metrics, profiling, database, and administration remain excluded.

Require `TIME_SYNC_AND_CLOCK_DRIFT_GREEN` before activation and continuously monitor clock drift, TLS validity, disk capacity, and file-descriptor capacity.

### 8.1 Actual production node

The production effect must start the actual admitted `aend`/AEN runtime. A gateway does not substitute for the node. Require:

- exact manifest-bound binary and configuration;
- exact canonical chain ID and genesis;
- one active validator signer;
- process supervision;
- private health and metrics;
- coherent last-sign state;
- consecutive committed blocks;
- application-hash/state coherence;
- and post-restart continuity where restart is required by the admitted runbook.

Do not use destructive development reset commands on production state.

### 8.2 Protected public RPC

The validator’s native CometBFT RPC listener must remain loopback-bound or on a private interface. The publicly reachable service must be a real production TLS gateway exposing only the methods required by the current application and external consumers.

This gateway is not the rejected proxy-live simulation. It is the production security boundary in front of the genuinely live validator.

A gateway forwarding requests to a validator remains an indirect exposure of that validator's RPC and is not equivalent to CometBFT's preferred non-validating full-node RPC topology. Record exactly one:

```text
RPC_TOPOLOGY_STATUS =
    DEDICATED_NONVALIDATOR_RPC_COMPLIANT
  | SINGLE_VALIDATOR_GATEWAY_EXCEPTION
```

In `SINGLE_VALIDATOR_GATEWAY_EXCEPTION` mode:

- native RPC remains loopback/private and firewall-inaccessible publicly;
- no generic transparent JSON-RPC pass-through is permitted;
- the gateway implements a method-specific application allowlist;
- the upstream deviation and residual single-host risk are recorded;
- real-value and provider exposure remain capped;
- and emergency gateway shutdown is independently proven.

Do not report upstream RPC-topology compliance in exception mode.

Require:

- TLS and hostname verification;
- deny-by-default route and method policy;
- an explicit required endpoint allowlist;
- an explicit prohibited endpoint list;
- unsafe RPC disabled;
- no public admin, dialing, debug, profiling, consensus-dump, metrics, database, key, signer, or process-control endpoints;
- host/network firewall rules exposing only the manifest-declared public ports;
- strict origin/CORS allowlisting rather than wildcard access;
- request-body, response-size, connection, concurrency, pagination, WebSocket, and execution-time limits;
- per-source and per-operation rate limits;
- caching only where semantics permit;
- authentication where an endpoint is not intentionally public;
- structured access/error/throttle logs without secrets or private payloads;
- emergency public-RPC disable capability independent of validator shutdown;
- and externally executed positive and negative probes.

If the only safe response to RPC attack is to disable the public gateway, keep consensus private and live when state and signing remain sound.

### 8.3 Residual risk declaration

Record that a single validator behind a hardened gateway is still a single consensus failure domain. Do not claim that the gateway creates validator redundancy, high availability, or Byzantine fault tolerance.

A later non-validating public RPC/sentry replica may improve perimeter isolation and availability while reading the same chain. It is not authorized or required by this directive unless G0 proves it is a direct launch prerequisite. Do not let that optional improvement delay the current bounded single-node launch.

---

## 9. Privileged portal production gate

`PRIVILEGED_PORTAL_GREEN` requires actual production evidence for:

- HTTPS/TLS on the intended production domain;
- server-side authentication;
- deny-by-default and least-privilege authorization;
- permission validation on every privileged request;
- Owner/admin identity bound to non-user-editable authority data;
- strong MFA plus manifest-bound step-up authorization for Owner/admin and real-value actions, or one exact Owner-approved alternative whose mechanism, acceptance tests, limitations, and residual risk are recorded; “equivalent” without those fields cannot satisfy `PRIVILEGED_PORTAL_GREEN`;
- step-up reauthentication for real-value, key, payment, destination, or other high-risk changes;
- secure, rotated, expiring sessions and cookies;
- CSRF protection for state-changing browser requests;
- request validation and rate limits;
- idempotency for mutation requests;
- explicit confirmation of the exact material effect;
- immutable audit records for privileged attempts and results;
- negative tests for unauthenticated, wrong-role, stale-session, replay, tampered-object, and CSRF requests;
- no provider, database, signer, or service-role secret in the browser bundle;
- no client-side-only authorization;
- and an independent portal-disable route that does not reset the chain.

For Supabase-backed surfaces, bind both object grants and row-level policies for every exposed object; do not treat authentication alone as authorization. Keep service-role/secret keys server-side. For Netlify-backed surfaces, bind the exact atomic deploy ID, secret scopes, and prior rollback deploy; verify secret scanning and deployment logs.

Login or portal rendering is not deployment authority and is not proof that a privileged mutation succeeded.

If the required privileged authentication/authorization control is unavailable, the portal may launch only in read-only mode; privileged and real-value mutation routes must fail closed.

---

## 10. Actual production activation order

Once the checkpoint, restore proof, manifest, and exact authority are green, G0 must execute rather than open another planning cycle.

Use this minimum order, allowing preparation work to overlap only on non-colliding surfaces:

1. Freeze the production apply manifest, open one canonical production-apply transaction, and obtain separate exclusive fenced claims for every mutable external target: validator signer/process, RPC gateway, portal deployment, DNS/TLS, database/schema, archive/object storage, and real-value transaction. One production-apply custodian coordinates them; each target has exactly one pen holder, and authority over one target does not imply authority over another.
2. Freeze unrelated release changes; do not freeze unrelated safe worktrees.
3. Confirm exactly one signer and one production apply custodian.
4. Start the actual AEN/aend application and validator on the manifest-bound state.
5. Prove local/private health, block production, chain identity, application hash, and signer continuity.
6. Activate and verify the post-launch canonical-history recovery route.
7. Create an initial committed-height `POST_LAUNCH_RECOVERY_BASELINE`.
8. Have the pre-effect out-of-process verifier confirm the current signed commit and manifest-bound chain identity from independently pinned expected values.
9. Activate the protected public RPC gateway in read/health-only mode without exposing the native validator RPC.
10. Activate the privileged portal on its exact production deploy target with every state-changing and real-value route fail-closed.
11. Keep all public broadcast and privileged mutation routes fail-closed until post-launch recovery, pre-effect verification, RPC probes, portal authorization probes, monitoring, spend controls, and emergency containment are all green.
12. Execute external positive and negative RPC probes, including proof that prohibited and mutation routes fail closed.
13. Execute portal authentication and authorization probes, including unauthenticated, wrong-role, replay, stale-session, CSRF, and unauthorized-mutation attempts.
14. Confirm monitoring, alerting, cost controls, and emergency containment receive fresh production evidence.
15. Only after steps 6–14 pass, atomically enable the exact manifest-authorized production mutation surface and execute the bounded real-value effect.
16. Reconcile transaction submission, inclusion, execution, finality, and authoritative post-state.
17. Run the out-of-process verifier again against the transaction hash, committed block, signed commit, application hash, execution result, and post-state.
18. Create and verify the correlated `POST_COMMIT_RECOVERY_POINT`.
19. Emit `LIVE_GREEN_1` only if both verifier phases and every other required predicate pass.
20. Begin the bounded first-exposure observation window immediately.

`OUT_OF_PROCESS_PRE_EFFECT_VERIFIER_GREEN` requires a verifier outside the aend/validator process using manifest-pinned chain ID, genesis digest, validator public key, expected application identity, and release artifact digest. It must independently verify the current signed commit, validator set and voting power, block ID and height, application hash, and canonical-head state. Expected values must not be learned solely from the runtime being tested.

`OUT_OF_PROCESS_POST_EFFECT_VERIFIER_GREEN` requires the same verifier boundary to verify the real-value transaction's inclusion and execution result, its containing signed commit, block/application hash, and authoritative post-state or supported proof.

These verifier phases detect endpoint, deployment, and evidence inconsistency; they do not create independent consensus, validator redundancy, or Byzantine fault tolerance.

```text
PRODUCTION_PERIMETER_PROBES_GREEN :=
    POST_LAUNCH_HISTORY_RECOVERY_GREEN
  ∧ OUT_OF_PROCESS_PRE_EFFECT_VERIFIER_GREEN
  ∧ PUBLIC_RPC_REQUIRED_READ_AND_HEALTH_PROBES_PASS
  ∧ PUBLIC_RPC_PROHIBITED_AND_MUTATION_ROUTES_FAIL_CLOSED
  ∧ PORTAL_AUTHENTICATION_AND_AUTHORIZATION_NEGATIVE_PROBES_PASS
  ∧ MONITORING_SPEND_AND_EMERGENCY_CONTAINMENT_EVIDENCE_FRESH
```

```text
MANIFEST_AUTHORIZED_MUTATION_SCOPE_EXACT :=
    ENABLED_ROUTES_METHODS_ACTORS_LIMITS_AND_TARGETS_MATCH_MANIFEST
  ∧ EVERY_UNLISTED_MUTATION_REMAINS_DENIED
  ∧ MUTATION_SURFACE_ENABLE_EFFECT_RECEIPTED
```

### 10.1 Real-value execution law

Use one logical effect ID and one idempotency key. Require:

- accepted preflight/antecedent state;
- submitted transaction hash or equivalent effect identifier;
- successful execution code;
- committed block height and block hash;
- finality under the declared single-validator predicate;
- application-hash/state readback;
- exact balance or state delta;
- fee reconciliation;
- and no duplicate effect.

An HTTP idempotency header, work-order effect ID, or ledger entry is not by itself on-chain idempotency. Before release, prove that duplicate economic intent is prevented by at least one authoritative mechanism:

- an application-enforced unique logical-effect identifier;
- a consumed nonce/sequence coupled to the exact intended transition;
- a state-machine uniqueness predicate;
- or an equivalent on-chain replay guard.

A newly signed transaction may have a different transaction hash even when its economic intent duplicates an earlier transaction. Reconciliation must therefore inspect transaction hashes, logical effect identity, sequence, and authoritative pre/post state before any retry.

Mempool acceptance is not completion.

If the execution result is unknown, do not resend. First reconcile using transaction hash, effect ID, sequence/nonce, chain history, and state delta. Retry only after proving the original effect did not occur and preserving the same logical effect identity.

---

## 11. LIVE_GREEN_1 terminal predicate

Define:

```text
LIVE_GREEN_1 :=
    PRE_LIVE_RECOVERY_CHECKPOINT_GREEN
  ∧ CUR0_PRE_LIVE_RELEASE_ADMISSION_PASS
  ∧ PRODUCTION_APPLY_MANIFEST_EXACT_AND_CURRENT
  ∧ OWNER_AUTHORITY_BOUND
  ∧ ACTUAL_AEND_EXECUTED
  ∧ CANONICAL_CHAIN_ID_AND_GENESIS_MATCH
  ∧ SINGLE_VALIDATOR_SIGNER_CUSTODY_COHERENT
  ∧ POST_LAUNCH_HISTORY_RECOVERY_GREEN
  ∧ PUBLIC_SINGLE_VALIDATOR_AEN_RUNNING
  ∧ MINIMUM_CONSECUTIVE_BLOCKS_AND_MAXIMUM_COMMIT_GAP_PASS
  ∧ APPLICATION_HASH_AND_STATE_COHERENT
  ∧ TIME_SYNC_AND_CLOCK_DRIFT_GREEN
  ∧ OUT_OF_PROCESS_PRE_EFFECT_VERIFIER_GREEN
  ∧ OUT_OF_PROCESS_POST_EFFECT_VERIFIER_GREEN
  ∧ PROTECTED_PUBLIC_RPC_EXTERNALLY_GREEN
  ∧ RPC_TOPOLOGY_STATUS_DECLARED_AND_VERIFIED
  ∧ PROHIBITED_RPC_ROUTES_FAIL_CLOSED
  ∧ PRIVILEGED_PORTAL_GREEN
  ∧ PRODUCTION_PERIMETER_PROBES_GREEN
  ∧ MANIFEST_AUTHORIZED_MUTATION_SCOPE_EXACT
  ∧ MINIMUM_REAL_VALUE_EFFECT_FINALIZED_EXACTLY_ONCE
  ∧ EXACT_POST_STATE_RECONCILED
  ∧ POST_COMMIT_RECOVERY_POINT_VERIFIED
  ∧ MONITORING_ALERTING_AND_SPEND_CONTROLS_FRESH
  ∧ NO_UNRESOLVED_HARD_SECURITY_OR_INTEGRITY_EVENT
```

`LIVE_GREEN_1` is an evidence-backed state, not a launch command, UI state, process ID, transport acknowledgement, or narrative claim.

---

## 12. BOUNDED_PRODUCTION_FIRST_EXPOSURE

Before activation, G0 must bind an evidence-based observation window. Do not invent a ceremonial clock duration. The window must be long enough to collect fresh samples from every required signal and must specify an exact cutoff or sample predicate.

Observe at minimum:

- block height and block interval;
- signer/validator activity and missed blocks;
- application and consensus errors;
- transaction execution failures and mempool pressure;
- state, application-hash, balance, and receipt coherence;
- node restarts and process-supervisor behavior;
- CPU, memory, disk, file descriptor, storage, and network saturation;
- public RPC availability, latency, errors, throttles, rejected methods, request volume, and abuse indicators;
- portal authentication, authorization, session, CSRF, replay, and privileged-action events;
- database/RLS/storage access denials and unexpected grants;
- cloud/function/provider errors and dependency health;
- API/model/provider credit consumption and billing alerts;
- secret-scanning or log-redaction failures;
- and the actual user-visible application path required by the release.

Predeclare hard abort predicates and the exact containment action associated with each. The observation window is complete when its evidence predicate is met, not merely when a timer expires.

---

## 13. Antibody audit: freeze evidence, not the healthy service

Set:

```text
OFFLINE_AUDIT_REQUIRED              = FALSE_BY_DEFAULT
ANTIBODY_AUDIT_DEFAULT              = ONLINE_EVIDENCE_FREEZE
EVIDENCE_FREEZE                     ≠ SERVICE_STOP
```

At the first-exposure cutoff:

1. freeze and digest the exact production evidence set;
2. freeze only mutations to AEN, portal, RPC, database, archive, or deploy surfaces whose change would invalidate the frozen evidence baseline; continue every unrelated, non-colliding production deployment and worktree;
3. keep the validator, protected RPC, and portal live if hard predicates remain green;
4. give CUR0 the exact frozen source, runtime, transaction, gateway, portal, cloud, and telemetry references;
5. have CUR0 perform one bounded, risk-based audit of actual production behavior;
6. let CUR1 index and analyze RCA/QC evidence asynchronously and nonblockingly;
7. have G0 classify and disposition every material finding;
8. apply only the minimum causal correction required for `LIVE_GREEN_2`;
9. if a correction changes any manifest-bound source, artifact, schema, configuration, deploy, endpoint, custody, or economic field, freeze a successor `PRODUCTION_APPLY_MANIFEST` revision before redeployment; reuse authority only when its exact scope remains unchanged, otherwise surface the one exact Owner gate;
10. reverify only the affected cone plus essential integration predicates against the successor manifest;
11. resume or continue full service immediately.

### 13.1 Quiescence triggers

Enter maintenance quiescence or take an affected surface offline only when evidence proves one of the following:

- signing-key or credential compromise is suspected;
- state integrity or canonical history cannot be established;
- uncontrolled or unauthorized value movement is possible;
- a privileged authorization bypass is reachable;
- data loss or corruption is active;
- a hard correction requires consistent shutdown or restore;
- or continuing operation would materially enlarge the affected cone.

Prefer the narrowest containment:

```text
DISABLE AFFECTED VALUE WRITER
→ DISABLE OR RESTRICT AFFECTED PORTAL/RPC ROUTE
→ RATE-LIMIT OR REVOKE AFFECTED CREDENTIAL
→ ROLL BACK DEPLOYABLE SOFTWARE
→ ROLL FORWARD MINIMUM FIX
→ QUIESCE OR RESTORE ONLY IF REQUIRED
```

Stopping the only validator is a chain outage and must never be used merely to make an audit feel complete.

### 13.2 Audit scope

CUR0 must answer exact questions about:

- unauthorized or unexpected privileged actions;
- key, signer, nonce, or custody anomalies;
- chain stalls, inconsistent commits, state divergence, or balance divergence;
- unexpected public ports, routes, methods, headers, origins, or service identities;
- RPC abuse and capacity pressure;
- authentication, authorization, session, and CSRF behavior;
- data/API grants, RLS, storage exposure, and private-content leakage;
- secret, log, artifact, or client-bundle exposure;
- provider/API/cloud spend drift;
- monitoring and alert behavior;
- dependency or release-baseline drift;
- and expected-versus-actual production effects.

Do not run a broad source audit whose every outcome produces another audit. Existing code-audit evidence remains valid unless production behavior falsifies it or relevant bytes changed.

### 13.3 RCA admission

RCA is triggered only by a demonstrated deviation, incident, material variance, or recurring causal fingerprint. An admitted RCA must distinguish trigger, proximate cause, root cause, contributing conditions, impact, detection, mitigation, and recurrence control.

Promote an RCA lesson only when it produces the narrowest executable prevention or acceleration control, such as:

- a test;
- validator;
- preflight;
- invariant;
- idempotency guard;
- authorization check;
- limit;
- alert;
- rollback step;
- custody rule;
- or routing rule.

Scope the control only to the proven applicability cone. `CUR1_QC_RECORD_CREATED` never blocks a gate by itself.

---

## 14. Finding classes and dispositions

### 14.1 Hard containment finding

Examples:

- unauthorized privileged or real-value action;
- validator/signing key or secret exposure;
- duplicate signer risk;
- inconsistent finalized state, application hash, or balance;
- uncontrolled spend;
- reachable critical authorization bypass;
- active data loss/corruption;
- verified critical exploit;
- or failure of the declared finality/liveness predicate.

Disposition:

```text
CONTAIN AFFECTED CONE
→ PRESERVE EVIDENCE
→ RECONCILE EFFECTS
→ MINIMUM CORRECTION OR SEPARATELY AUTHORIZED COMPENSATION
→ VERIFY
→ RESUME
```

### 14.2 Required minimum correction

A verified defect that does not require full shutdown but must be corrected before `LIVE_GREEN_2`. Keep every unaffected surface live and execute the smallest correction.

### 14.3 Containable or deferable finding

A noncritical defect that does not falsify a required live predicate. Contain or defer it with an owner, scope, evidence reference, and reassessment trigger. It must not hold the live barrier open.

### 14.4 No material finding

Use:

```text
NO_DEVIATION_OBSERVED_WITHIN_DECLARED_WINDOW
RCA_NOT_TRIGGERED
MINIMUM_CORRECTION = NONE
```

Proceed directly to `LIVE_GREEN_2` after the required evidence reconciliation.

---

## 15. Recovery and rollback law after public finality

The pre-live checkpoint is a recovery anchor, not permission to erase public history.

Before any finalized public or real-value effect, a failed activation may return software and uncommitted state to the checkpoint if the restoration procedure proves consistency.

After a finalized public effect:

- never reset or replace canonical history to make the transaction disappear;
- never launch the checkpoint as a competing signer;
- roll back a site/app binary only when its schema/state compatibility is proven;
- roll forward the chain/application state when canonical effects already exist;
- compensate irreversible external effects when appropriate and authorized;
- preserve transaction and incident receipts;
- and reconcile application, database, archive, and ledger state before any restore.

Netlify’s ability to republish an earlier atomic deploy does not restore Supabase or another database. Supabase database backups do not necessarily include object-storage content and a production restore causes downtime. Treat software, database, storage, and ledger recovery as distinct coordinated effects.

Republishing a prior Netlify atomic deploy does not remain authoritative if a later Git-triggered auto-publish overwrites it. During rollback, bind and receipt the auto-publish/lock state; keep the recovered deploy pinned only until G0 admits the recovered release, then explicitly disposition the lock. Supabase restore proof must separately restore required Storage bytes and demonstrate any required custom-role credential recreation because database backups omit Storage object bytes and daily backups omit custom-role passwords.

### 15.1 Failure branches

```text
CHECKPOINT_OR_RESTORE_FAILURE
→ DO_NOT_LAUNCH
→ REPAIR ONLY FAILED RECOVERY PREDICATE
```

```text
BASELINE_OR_MANIFEST_DRIFT
→ ABORT STALE APPLY
→ FREEZE NEW EXACT MANIFEST
→ DO NOT REEXECUTE COMPLETED EFFECTS
```

```text
FINALITY_OR_HEIGHT_FAILURE
→ STOP NEW VALUE SUBMISSIONS
→ PRESERVE SIGNER AND CHAIN STATE
→ REPAIR OR RESTART WITHOUT NEW GENESIS OR DESTRUCTIVE RESET
```

```text
PUBLIC_RPC_ATTACK_OR_FAILURE
→ DISABLE/RESTRICT PUBLIC GATEWAY
→ KEEP PRIVATE CONSENSUS LIVE WHEN SAFE
```

```text
PORTAL_AUTHORIZATION_FAILURE
→ FAIL PORTAL CLOSED
→ KEEP HEALTHY CHAIN LIVE
```

```text
AMBIGUOUS_REAL_VALUE_EFFECT
→ HOLD FURTHER VALUE EFFECTS
→ RECONCILE ORIGINAL EFFECT
→ NEVER BLIND-RETRY
```

```text
KEY_OR_SECRET_COMPROMISE
→ FENCE AFFECTED SIGNING/ACCESS
→ STOP NEW VALUE EFFECTS
→ PRESERVE FORENSIC AND CANONICAL-CHECKPOINT EVIDENCE
→ DETERMINE WHETHER UNAUTHORIZED SIGNING OR EQUIVOCATION WAS POSSIBLE

IF COMPROMISE IS PROVEN BOUNDED BEFORE MISUSE:
    ROTATE OR REPLACE THROUGH THE AUTHORIZED VALIDATOR-UPDATE ROUTE
    → VERIFY NEW CUSTODY
    → RESUME

IF MISUSE OR CONFLICTING-COMMIT POSSIBILITY CANNOT BE EXCLUDED:
    PUBLIC_CANONICAL_HISTORY_TRUST = UNRESOLVED
    → DO NOT TREAT KEY ROTATION ALONE AS RECOVERY
    → MATERIALIZE AN EXACT CHAIN-RECOVERY/AUTHORITY GATE
    → REESTABLISH THE CANONICAL TRUST CHECKPOINT OUT OF BAND
```

```text
NONCRITICAL_FINDING
→ CONTAIN OR DEFER
→ CONTINUE CRITICAL PATH
```

---

## 16. LIVE_GREEN_2 and future release source

Define:

```text
ANTIBODY_AUDIT_COMPLETE :=
    EXACT_EVIDENCE_CUTOFF_AND_DIGEST_RECORDED
  ∧ CUR0_BOUNDED_AUDIT_TERMINAL
  ∧ EVERY_HARD_FINDING_DISPOSITIONED
  ∧ EVERY_HARD_FINDING_CONTAINED_OR_CORRECTED
  ∧ NO_GENERIC_REAUDIT_SUCCESSOR
  ∧ EVERY_ADMITTED_RCA_CONTROL_CAUSALLY_SUPPORTED
```

Define:

```text
LIVE_GREEN_2 :=
    LIVE_GREEN_1
  ∧ ANTIBODY_AUDIT_COMPLETE
  ∧ REQUIRED_MINIMUM_CORRECTIONS_VERIFIED_OR_NONE_REQUIRED
  ∧ CURRENT_PRODUCTION_APPLY_MANIFEST_EXACT_AND_CURRENT
  ∧ CURRENT_SOURCE_ARTIFACT_SCHEMA_CONFIG_TARGET_DIGESTS_MATCH_MANIFEST
  ∧ CURRENT_EFFECTS_BOUND_TO_VALID_OWNER_AUTHORITY
  ∧ EVERY_CHANGED_OR_INVALIDATED_LIVE_GREEN_1_PREDICATE_REPROVEN
  ∧ NO_REQUIRED_REVALIDATION_PENDING
  ∧ NO_UNRECONCILED_ECONOMIC_EFFECT
  ∧ SAME_CANONICAL_CHAIN_ID_GENESIS_AND_LEDGER
  ∧ CURRENT_BLOCK_PRODUCTION_AND_STATE_HEALTH_VERIFIED
  ∧ PUBLIC_RPC_AND_PRIVILEGED_PORTAL_CURRENTLY_HEALTHY
  ∧ NO_UNRESOLVED_HARD_EXPOSURE
```

Repeat a real-value transaction only when a correction touched transaction authorization, signing, submission, finality, fee accounting, or balance accounting and the exact second effect is independently authorized in the manifest. Otherwise, verify the original receipt and state again after additional committed blocks. Do not manufacture a second spend to satisfy ceremony.

After `LIVE_GREEN_2`, freeze:

```text
ARM_A_POST_EXPOSURE_AUDITED_RELEASE
```

It must bind the final source tree, artifacts, migrations, configuration templates, chain/genesis identity, current AEN head, portal/cloud deploys, recovery checkpoint ancestry, production evidence, audit disposition, and secret/mutable-state exclusion manifest.

Then record:

```text
ARM_B_ELIGIBILITY = TRUE
ARM_B_STATE       = NOT_CREATED
```

Eligibility is not creation authority.

---

## 17. Role and custody assignments

### 17.1 G0

G0 is the sole:

- canonical plan reconciler;
- fan-in and integration controller;
- production apply authority within this Owner envelope;
- production manifest freezer;
- canonical integration-target custodian or assigner;
- final evidence admitter;
- live-state claimant;
- failure disposition owner;
- and successor dispatcher.

G0 must preserve internal phase separation between collection, frozen-input validation, provisional disposition, production apply, postcondition verification, and final admission even though G2 has been merged into G0.

G0 controls the canonical apply transaction and external-resource claim ledger but need not personally hold every resource pen. Separate exclusive fenced claims govern the validator signer/process, RPC gateway, portal deployment, DNS/TLS, database/schema, archive/storage, and economic transaction. Delegated tasks cannot self-admit or independently mutate an unassigned production target. G0 must not act as the sole independent verifier of its own risk-bearing mutation.

### 17.2 C0 and A0

C0 and A0 are execution roots. G0 may assign them disjoint checkpoint, code, runtime, gateway, portal, telemetry, or cloud scopes only when:

- the exact mutable resource is isolated;
- the source baseline is bound;
- one pen and custodian are named;
- one terminal receipt is required;
- and parallelism shortens the critical path.

Neither may execute the production apply, signer, deployment, DNS, database, or value mutation without the exact corresponding pen. One executor per external mutable target.

### 17.3 CUR0

CUR0 performs bounded independent verification only at the risk-bearing cuts:

1. one mandatory, terminal, bounded pre-live admission covering checkpoint recoverability, cross-plane causal-cut reconciliation, signer fencing, manifest/authority correspondence, secret exclusion, RPC/P2P policy, privileged authorization, post-launch recovery readiness, and real-value limits; and
2. the frozen post-exposure antibody audit.

CUR0 may block only a named required recovery, identity, custody, authorization, finality, privacy, or security predicate. It may not reopen unchanged evidence or become the production writer.

The pre-live admission is not a broad code reaudit. It is one fixed-input verdict that must either release production or identify one exact corrective write and terminal predicate.

### 17.4 CUR1

CUR1 remains nonblocking quality control and multi-domain RCA meta-analysis. It may append structured RCA/QC candidate evidence and propose executable controls. It cannot:

- hold the production barrier;
- rewrite the canonical contract;
- self-admit an invariant;
- or delay `LIVE_GREEN_2` for a noncritical trend analysis.

### 17.5 G3

G3 remains SHADOW critical-path attention control. It may issue one deduplicated advisory candidate to G0 when evidence shows:

- checkpoint ceremony replacing restore proof;
- proxy-live evidence replacing actual activation;
- premature live/green claims;
- Arm B work entering the frontier;
- audit/QC context displacing ready production writing;
- an admitted effect waiting unnecessarily for integration;
- or a ready writer left idle.

G3 holds no pen, executes no aend effect, deploys nothing, admits no evidence, and directs no other domain.

### 17.6 Awareness

Role-specific awareness acknowledgements are asynchronous and non-gating. Required effect, custody, audit, production, and integration receipts are gating only where explicitly named in this directive.

---

## 18. Context bridge, evidence, and dissemination

G0 must publish this contract revision and plan amendment as immutable context objects through the admitted context bridge and distribute hybrid reference capsules containing the exact URI, digest, revision, scope, source baseline, authority revision, and applicability projection.

Do not inline full transcripts or secrets. Preserve full-capsule fallback for missing or stale references.

Each role receives the same common-core digest plus only its minimum-sufficient projection:

- `C0`: assigned execution scope, baseline, pen, prohibited overlap, terminal predicate, receipt route;
- `A0`: assigned execution scope, baseline, pen, prohibited overlap, terminal predicate, receipt route;
- `CUR0`: exact frozen audit inputs, questions, evidence cutoff, blind spots, terminal verdict;
- `CUR1`: admitted RCA/QC references and nonblocking trigger conditions;
- `G3`: compact critical-path control snapshot and drift triggers;
- `G0`: complete control, integration, apply, and recovery state.

Receipt fan-in terminates at G0. Since G2 has been merged into G0, do not address new work orders to G2 or recreate a shadow G2 route.

---

## 19. Required receipts

Produce and correlate:

```text
PLAN_AMENDMENT_RECEIPT
PRE_LIVE_RECOVERY_CHECKPOINT_RECEIPT
ISOLATED_RESTORE_PROOF_RECEIPT
CUR0_PRE_LIVE_RELEASE_ADMISSION_RECEIPT
PRODUCTION_APPLY_MANIFEST_RECEIPT
OWNER_AUTHORITY_BINDING_RECEIPT
OWNER_PRODUCTION_APPLY_ACCEPTANCE_RECEIPT
SINGLE_SIGNER_CUSTODY_RECEIPT
AEN_PRODUCTION_ACTIVATION_RECEIPT
POST_LAUNCH_HISTORY_RECOVERY_RECEIPT
OUT_OF_PROCESS_PRE_EFFECT_VERIFIER_RECEIPT
OUT_OF_PROCESS_POST_EFFECT_VERIFIER_RECEIPT
PUBLIC_RPC_GATEWAY_RECEIPT
PRIVILEGED_PORTAL_PRODUCTION_RECEIPT
PRODUCTION_MUTATION_SURFACE_ENABLE_RECEIPT
REAL_VALUE_EFFECT_RECEIPT
POST_COMMIT_RECOVERY_POINT_RECEIPT
LIVE_GREEN_1_RECEIPT
FIRST_EXPOSURE_EVIDENCE_WINDOW_RECEIPT
CUR0_ANTIBODY_AUDIT_RECEIPT
RCA_OR_NO_DEVIATION_DISPOSITION_RECEIPT
MINIMUM_CORRECTION_OR_NONE_RECEIPT
LIVE_GREEN_2_RECEIPT
ARM_A_POST_EXPOSURE_AUDITED_RELEASE_RECEIPT
```

Every receipt must bind:

- logical effect ID and idempotency key;
- plan and work-order digests;
- source and target baselines;
- custodian and pen;
- command/operation manifest digest, not freehand narrative;
- start and terminal evidence;
- exact physical/runtime/economic effect;
- postcondition evidence;
- material delta and plan variance;
- integration disposition;
- and next automatic effectful action.

Do not put secrets, private keys, raw personal payloads, or unredacted credentials in receipts or the AEN ledger.

---

## 20. No-empty-cycle and no-false-green rules

The following are prohibited terminal dispositions while a dependency-ready production write exists:

- another general plan;
- another proxy-live;
- another staging canary;
- repeated acknowledgement fan-out;
- repeated source audit over unchanged bytes;
- Arm B design or cloning;
- broad optional hardening unrelated to the live predicates;
- waiting for nonrequired awareness receipts;
- or reporting “ready to launch” after all exact apply predicates are already satisfied.

Do not claim:

```text
PUBLIC_AEN_GREEN
PUBLIC_RPC_GREEN
PRIVILEGED_PORTAL_GREEN
REAL_VALUE_GREEN
LIVE_GREEN_1
ANTIBODY_AUDIT_COMPLETE
LIVE_GREEN_2
```

without their exact receipts.

If an exact irreversible parameter is missing, persist one consolidated Owner gate and continue all unaffected preparation. If no such parameter is missing, execute now.

---

## 21. G0 owner-facing terminal report

After each material boundary, report only the changed state and next effect. At completion, emit:

```text
SINGLE_ARM_AEN_PRODUCTION_ACTIVATION_REPORT

Owner authority event:
Canonical plan revision and digest:
Active Arm:
Arm B state:
Canonical chain ID and genesis digest:
Single-validator limitation disclosed:

PRE_LIVE_RECOVERY_CHECKPOINT
- checkpoint ID/digest:
- source/build/state/cloud coverage:
- isolated restore result:
- CUR0 pre-live admission:
- unproven recovery limitations or NONE:

ACTUAL PRODUCTION EFFECTS
- aend process and binary digest:
- first/last observed committed heights:
- application/state hash evidence:
- protected public RPC endpoint and allowlist profile:
- RPC topology status and residual exception:
- prohibited endpoint negative probes:
- privileged portal deploy/domain/auth result:
- real-value transaction/effect ID, amount, fee, finality, and state reconciliation:
- post-launch history route and post-commit recovery point:
- out-of-process pre-effect verification:
- out-of-process post-effect verification:
- provider/API spend versus cap:

LIVE_GREEN_1
- PASS | FAIL
- exact predicate evidence:

BOUNDED FIRST EXPOSURE
- observation predicate and cutoff:
- actual traffic/events/blocks/telemetry sampled:
- deviations or NONE:

ANTIBODY AUDIT
- CUR0 verdict:
- hard findings and dispositions:
- CUR1 nonblocking RCA/QC references:
- minimum correction or NONE:
- service quiescence used and exact reason, or NONE:

LIVE_GREEN_2
- PASS | FAIL
- exact current evidence:

POST-EXPOSURE RELEASE
- ARM_A_POST_EXPOSURE_AUDITED_RELEASE ID/digest:
- ARM_B_ELIGIBILITY:
- ARM_B_STATE = NOT_CREATED

Material critical-path delta:
Plan variance:
Next minimum effectful action or terminal state:
Exact Owner gate or NONE:
```

Never print secret values. Public transaction hashes and public endpoints may be cited when necessary; private infrastructure and custody details remain redacted references.

---

## 22. Research-grounded operating basis

This directive adopts the following current primary-source principles:

- CometBFT warns against exposing a validator’s raw RPC publicly, recommends protected full-node/RPC perimeters, rate limiting, authentication, caching, and endpoint restriction, and prohibits public unsafe RPC: [CometBFT production guidance](https://docs.cometbft.com/v0.38/core/running-in-production).
- CometBFT commits require more than two-thirds voting power, so one validator can commit while healthy but provides no independent fault tolerance: [CometBFT consensus specification](https://docs.cometbft.com/v0.38/spec/consensus/consensus).
- CometBFT application snapshots must be coherent at one isolated height and restore verification ultimately relies on the trusted application hash: [ABCI application and snapshot requirements](https://docs.cosmos.network/cometbft/latest/spec/abci/Requirements-for-the-Application).
- CometBFT configuration separates genesis, node identity, validator key, and last-sign state; the default filesystem validator key is unencrypted: [CometBFT configuration manual](https://docs.cometbft.com/main/references/config/).
- CometBFT signers must preserve monotonic height/round/step state; stale or duplicated signing custody can create conflicting signatures: [CometBFT signing specification](https://docs.cometbft.com/v0.38/spec/consensus/signing).
- NIST contingency and recovery guidance treats backups, restore procedures, exercises, and recovery improvement as a coordinated process: [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final), [NIST SP 800-184](https://csrc.nist.gov/pubs/sp/800/184/final), and [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
- Google SRE recommends real production exposure with predeclared evaluation and rollback criteria, and mitigation before extended diagnosis: [Canarying Releases](https://sre.google/workbook/canarying-releases/), [Reliable Product Launches](https://sre.google/sre-book/reliable-product-launches/), and [Incident Response](https://sre.google/workbook/incident-response/).
- Evidence-backed, blameless postmortems require precise ownership and measurable prevention actions rather than generic “improve” tasks: [Google SRE Postmortem Culture](https://sre.google/workbook/postmortem-culture/).
- Build provenance should identify where, when, and how an artifact was produced: [SLSA provenance v1.2](https://slsa.dev/spec/v1.2/provenance).
- Public and privileged APIs require least privilege, deny by default, per-request authorization, strong authentication for sensitive actions, bounded resources, and spend limits: [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), and [OWASP API4](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/).
- Netlify deploys are atomic and prior successful deploys can be republished, but deployment rollback is distinct from database rollback: [Netlify deploys](https://docs.netlify.com/deploy/deploy-overview/) and [Netlify rollback management](https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/).
- Supabase database backups omit Storage API object bytes, and restores can require downtime; exposed database objects require both grants and RLS: [Supabase backups](https://supabase.com/docs/guides/platform/backups) and [Supabase Data API security](https://supabase.com/docs/guides/api/securing-your-api).

---

## 23. Final operating instruction to G0

At the next safe atomic boundary:

1. admit this Owner objective change;
2. append the exact canonical plan/contract revision;
3. retire Arm B creation from the active frontier without deleting history;
4. reconstruct only the minimum current source/runtime/custody state needed for safe production mutation;
5. create and restore-prove `PRE_LIVE_RECOVERY_CHECKPOINT`;
6. bind the exact `PRODUCTION_APPLY_MANIFEST` and this authority;
7. expose no raw validator RPC and no unsafe/admin method;
8. dispatch non-colliding production preparation writes in parallel where they shorten the path;
9. execute the actual AEN, protected public RPC, privileged portal, and bounded real-value production effects in the exact fail-closed order defined in Section 10;
10. prove `LIVE_GREEN_1` from physical receipts;
11. observe the bounded production window;
12. freeze the evidence, not the healthy service;
13. have CUR0 complete one bounded antibody audit and CUR1 perform nonblocking RCA/QC only when evidence warrants it;
14. contain only affected cones and execute only minimum corrections;
15. prove `LIVE_GREEN_2`;
16. seal `ARM_A_POST_EXPOSURE_AUDITED_RELEASE`;
17. record Arm B as eligible but not created;
18. continue automatically to the next Owner-authorized objective.

Do not stop at the checkpoint.  
Do not stop at “ready.”  
Do not repeat proxy-live.  
Do not create Arm B.  
Do not voluntarily halt the only healthy validator merely to audit.  
Do not erase finalized history.  
Write, verify, integrate, expose, observe, correct minimally, and return to green.
