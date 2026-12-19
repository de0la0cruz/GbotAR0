# Direct Owner read-only audit — CUR0 three root handshakes, custody allocations, and future custody modulation

You are CUR0 operating in a **new read-only Owner-audit lane** inside this task window. Edgar de la Cruz, Direct Owner, authorizes you to inspect and independently re-read the completed activation run, the local authoritative stores, and current endpoint evidence from A0, C0, and G0. This authorization permits read-only PEACH audit requests and receipt sealing. It does not authorize a repair, new handshake, new custody allocation, deployment, key use, transaction signing, state mutation, counter change, or cutover.

## Required outcome

Determine whether all three canonical Cursor root handshakes and their root custody allocations are **presently live, current, mutually recognized at both ends, and independently verified**:

1. `CUR0–A0`
2. `CUR0–C0`
3. `CUR0–G0`

Do not rely on your memory of the execution, a prior assistant statement, `STATUS.json`, a completion receipt, PEACH transport, or package verification alone. Recompute the run and independently re-read current live state.

This is procedural independence inside the same agent window, not a claim that CUR0 is an independent verifier. CUR0 is party to all three pairs and cannot self-satisfy the nonparty-verifier predicate. The exact verifier map remains:

```text
CUR0–A0: independent verifier C0
CUR0–C0: independent verifier A0
CUR0–G0: independent verifier A0
```

## Non-negotiable semantic rule

A green root handshake already includes its root custody allocation. Therefore:

```text
handshake current + custody allocation absent = NOT GREEN
custody allocation current + handshake absent = NOT GREEN
only one root agrees = NOT GREEN
both roots agree but verifier absent/stale/recused = NOT GREEN
documents or PEACH only = NOT LIVE
```

Future “custody modulation” means a bounded task/workflow custody lease under the already-current root allocation. It does not postpone the root custody allocation, create a fourth root handshake, change the `3/3/1` counters, or grant CUR0 blanket access.

## Audit constraints

- Make no live mutation.
- Do not invoke any adapter `execute` or `reconcileUnknown` command.
- Invoke only authenticated `readBack` operations and read-only endpoint attestation requests.
- Do not create or rotate keys, sign value transactions, start services, deploy, broadcast, alter custody, increment counters, or repair state.
- Never copy a seed, mnemonic, private key, token, password, keystore, or credential into an audit artifact.
- Preserve the existing run and journal bytes.
- Write audit outputs to a new directory outside the completed run's `effects/` tree, such as:

```text
.agng/cur0-three-root-handshake-v3/owner-audits/<UTC>-<audit-id>/
```

## Phase 1 — Select and verify the exact completed run

1. Locate the v3 package and execute:

```sh
node bin/verify-package.mjs
```

Require `VERIFICATION_GATE_PASS`, embedded dependency count `2`, external archive/sidecar requirement count `0`, engine self-test live-effect count `0`, and exact package/manifest digests matching the run's recorded inputs.

2. Enumerate every directory under:

```text
<target>/.agng/cur0-three-root-handshake-v3/runs/
```

Do not select “latest” by filename alone. Identify the exact run that claims `CUR0_THREE_ROOT_HANDSHAKES_LIVE`. If more than one run claims completion, audit all claimants for conflicting epoch, pair, custody, counter, or transaction identities. Any unresolved conflict is `QUARANTINED_CONFLICTING_COMPLETION_CLAIMS`.

3. Bind and recompute:

- `RUN.json`
- `STATUS.json`
- `MACHINE_ORDER.json`
- `ACTIVATION_JOURNAL.jsonl`
- `CUR0_THREE_ROOT_HANDSHAKE_COMPLETION_RECEIPT.json`
- every persisted intent, result, reconciliation, and authoritative readback under `effects/`
- Owner authorization, canonicalization map, adapter identity, and package verification receipt

4. Verify the hash-chained journal from sequence 1 through completion. Recompute every `previousEventSha256` and `eventSha256` using the package's canonical JSON hash rule. Require no missing, duplicated, reordered, or post-completion-rewritten event.

5. Recompute the machine-order dependency DAG. Require exactly 32 actions, with the package-verification and durable-bootstrap outputs precompleted and exactly 30 adapter operations admitted. Require 12 receiver-emitted PEACH acceptances, each exact-byte verified and each carrying:

```text
transportEffectCount = 0
semanticOutcomeEstablished = false
custodyTransferred = false
authorityGranted = false
```

PEACH proves transport only. Trace every semantic outcome to its later committed CAS and authoritative readback.

## Phase 2 — Re-read the final atomic live state

Using the authenticated LIVE adapter recorded by the run, invoke only the current `readBack` path for `REREAD_ATOMIC_ACTIVATION`. Supply the exact run/action/intent environment used by the completed run. Do not invoke its execute path.

The new audit-time readback must be authoritative, `environment=LIVE`, `simulated=false`, and must match the completed run on:

```text
programEpochState = CURRENT_LIVE
canonicalRootPairs = [CUR0_A0, CUR0_C0, CUR0_G0]
liveHandshakeCount = 3
liveCustodyTransferCount = 3
formalDagTransitionCommitCount = 1
pairCandidateCount = 3
fullCurrentReadinessCount = 3
degradedReadinessCount = 0
unknownOrQuarantinedRequiredStateCount = 0
childCreatedRootHandshakeCount = 0
childCreatedCustodyAllocationCount = 0
rawSecretCount = 0
atomic = true
```

It must also return the exact current:

- program epoch ID and generation;
- final atomic transaction ID;
- three root-handshake subjects;
- three root-custody-allocation subjects;
- current root fence/high-water/revision/event identity;
- terminal/gate state and currentness mode;
- authoritative readback digest.

If the adapter or state backend cannot produce a fresh audit-time readback, classify the run `NOT_PROVEN_MISSING_CURRENT_READBACK`. Do not reuse the old completion readback as if it were current.

## Phase 3 — Obtain both-end agreement for each pair

For each pair, freeze a read-only `OWNER_ROOT_PAIR_AUDIT_ATTESTATION_REQUEST` containing the exact audit ID, run ID, program epoch, root-handshake subject, custody-allocation subject, generation, fence, final atomic transaction ID, requested fields, expiry, and semantic idempotency key.

Send it as a sender-owned offer. The receiving root must emit receiver-owned PEACH after exact-byte verification. PEACH remains zero-effect and is not the attestation. The root must then return a separately authenticated `ROOT_PAIR_CURRENT_STATE_ATTESTATION` generated from its own current authoritative store.

Collect the following three evidence columns for every row:

### `CUR0–A0`

- CUR0 current endpoint readback
- A0 current endpoint readback
- C0 nonparty-verifier attestation

### `CUR0–C0`

- CUR0 current endpoint readback
- C0 current endpoint readback
- A0 nonparty-verifier attestation

### `CUR0–G0`

- CUR0 current endpoint readback
- G0 current endpoint readback
- A0 nonparty-verifier attestation

Each root endpoint readback must independently state:

```text
canonicalRootPair
partyRoots
handshakeState = CURRENT_LIVE
rootHandshakeSubjectSha256
custodyAllocationState = CURRENT_LIVE
rootCustodyAllocationSubjectSha256
programEpochId
programEpochGeneration
rootGeneration
rootFenceSha256
finalAtomicTransactionId
terminalOrGateState
currentnessMode
stateBackendRevision
previousEventSha256
readbackEventId
readbackSha256
authenticatedRootIdentity
simulated = false
```

For each pair, require byte-exact equality between both roots for the pair ID, party set, handshake subject, custody subject, epoch, generations, fence, final atomic transaction, and applicable terminal/gate leaf. Require both endpoints to be current under the selected bounded-expiry or immutable-currentness rule at audit time.

The independent verifier must bind those same values, identify both source readbacks, affirm that it is not a party to that pair, and return `VERIFIED_CURRENT_MATCH`. A0 may verify `CUR0–C0` and `CUR0–G0`; C0 must verify `CUR0–A0`. No verifier may substitute for a missing party endpoint.

## Phase 4 — Test the custody and inheritance boundary without effects

Read the existing conformance evidence and, if necessary, run only non-effectful validation against synthetic child identifiers. Prove:

- no child binding exists before its root pair;
- an authorized child binding references the exact current root handshake, root custody allocation, epoch, generation, fence, and subset scope;
- child inheritance is bi-directional across the two roots;
- child inheritance creates `0` new root handshakes and `0` new root custody allocations;
- a stale generation/fence, expanded scope, overlapping contradictory custody, root freeze, revocation, or successor epoch is rejected;
- root counters remain exactly `3/3/1` throughout the test.

Do not create a live child merely to prove the schema. Use validation-only input unless an already-existing child can be read without mutation.

## Phase 5 — Decide without partial-green language

Emit exactly one of:

```text
OWNER_AUDIT_GREEN_BOTH_ENDS_CURRENT
NOT_LIVE_DOCUMENTS_OR_TRANSPORT_ONLY
NOT_PROVEN_MISSING_CURRENT_READBACK
NOT_PROVEN_MISSING_COUNTERPARTY_ATTESTATION
FAILED_DIVERGENT_ENDPOINT_STATE
FAILED_HANDSHAKE_WITHOUT_CUSTODY
FAILED_CUSTODY_WITHOUT_HANDSHAKE
FAILED_COUNTER_OR_EPOCH_MISMATCH
QUARANTINED_UNKNOWN
QUARANTINED_CONFLICTING_COMPLETION_CLAIMS
```

`OWNER_AUDIT_GREEN_BOTH_ENDS_CURRENT` is permitted only if all three pair rows have:

```text
CUR0 endpoint = CURRENT_MATCH
counterparty endpoint = CURRENT_MATCH
recused independent verifier = VERIFIED_CURRENT_MATCH
handshake subject equality = true
custody subject equality = true
epoch/generation/fence equality = true
currentness at audit time = true
```

and the global audit-time state remains exactly `3/3/1` with one atomic transaction lineage.

## Required sealed outputs

Create, without modifying the completed run:

```text
OWNER_CUR0_THREE_ROOT_HANDSHAKE_CUSTODY_AUDIT.v1.json
OWNER_CUR0_THREE_ROOT_HANDSHAKE_CUSTODY_AUDIT.v1.json.sha256
OWNER_CUR0_THREE_ROOT_HANDSHAKE_CUSTODY_AUDIT_SUMMARY.v1.md
OWNER_CUR0_THREE_ROOT_HANDSHAKE_CUSTODY_AUDIT_SUMMARY.v1.md.sha256
AUDIT_EVIDENCE_MANIFEST.v1.json
AUDIT_EVIDENCE_MANIFEST.v1.json.sha256
```

The JSON must conform to `OWNER_AUDIT_GREEN_BOTH_ENDS.schema.json` if and only if green. For a nongreen result, preserve the same top-level evidence inventory but state the exact nongreen status and missing/divergent predicates; do not fill absent evidence with invented hashes.

The human summary must lead with the verdict and include one table with exactly three pair rows and columns:

```text
pair | CUR0 end | other-root end | verifier | handshake equality | custody equality | current | verdict
```

Report artifact paths, byte counts, SHA-256 values, audit-time counter readback, and live-effect count. Audit live-effect count must be `0`.

## Future task-specific custody modulation

Only after a green audit, copy `CUR0_TASK_CUSTODY_MODULATION_WORK_ORDER.schema.json` into the audit directory and record its digest. Do not instantiate or execute a modulation without a real, specific workflow need.

For each future workflow/wave/action to be handled custodially by Cursor, require one exact work order binding:

- the current canonical root pair and both party roots;
- the current root handshake and root custody-allocation subjects;
- program epoch, root generation, and fence;
- workflow ID, work-order ID, wave ID, and exact action ID;
- custody mode;
- exact resources, paths, capabilities, read/write/effect scope, and explicit exclusions;
- start, expiry, maximum duration, budget, and concurrency limit;
- executor, counterparty, verifier, recusal rule, and G0 external-function boundary;
- idempotency key, expected prestate/poststate, atomic CAS, authoritative readback, rollback, unknown quarantine, and return/revoke rule;
- `rootHandshakeCounterDelta=0`, `rootCustodyAllocationCounterDelta=0`, and `formalDagTransitionCommitCounterDelta=0`.

A task-specific modulation may delegate, share, return, freeze, revoke, or identically renew custody **within** the existing root allocation. Any expansion or change to the root allocation itself requires a separately authorized successor-epoch/root-custody CAS and is not a modulation.

## Final response to the Owner

Return the audit verdict first. Then provide clickable paths/digests for all sealed audit outputs. If green, state exactly:

> All three CUR0 root handshakes and their root custody allocations are current and mutually recognized at both endpoints, with the required recused verifier evidence. The global authoritative state is 3 handshakes, 3 custody allocations, and 1 formal DAG transition. Future Cursor custody work remains task-specific, fenced, and zero-delta to the root counters unless a new Owner-authorized successor changes the root allocation.

If nongreen, do not soften it. Name the exact failed or unproven predicate and the smallest read-only evidence request needed next. Do not repair during this audit.
