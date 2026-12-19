# G0 AEND Long-Wave Terminal Stop — Executive Comparison and Root-Cause Report v1

**Prepared:** 2026-08-08  
**Compared report:** `AGNG_G0_AEN_AEND_LONG_WAVE_TO_VERIFIED_LEDGER_2026_08_08_V1` terminal stop  
**Purpose:** determine whether the stop was legitimate, identify uncompleted predicates, and establish the correct next edge toward a live AEN product

## Executive finding

G0 made substantial, monotonic progress and correctly refused to fabricate signer custody, reuse the validator key, claim `AEND_6`, or report a real ledger write. The reported highest functional edge remains:

```text
AEND_5_PRIVATE_RELAY_AND_RECONCILIATION_GREEN
```

The stop is therefore not evidence that G0 wasted the wave or repeated the same failed task. A genuine nondelegable Owner credential boundary exists.

However, the stop report is procedurally incomplete, and its claim that the public-key file is the immediate next action is premature. Two unresolved predecessor cones come first:

1. the running CometBFT `v1.0.1` line is now officially retracted and unsupported; and
2. no compatible Owner-controlled Ed25519 application signer or exact source signing domain has been proven.

The next safe edge is therefore not “place the key and sign.” It is:

```text
SUPPORTED_SOURCE_COMPATIBLE_COMETBFT_BASELINE_RESOLUTION
→ EXACT_APPLICATION_SIGNER_AND_SIGNING_DOMAIN_COMPATIBILITY_RESOLUTION
→ OWNER_CREDENTIAL_CEREMONY
```

No Owner signature should be requested against the current runtime because the runtime digest and transaction domain may change during the required supported-baseline correction.

## What G0 completed

Subject to binding the omitted receipt paths and digests, the report credibly establishes:

- the D1A typed canary candidate was retained rather than rebuilt;
- the same chain, genesis, history, durable home, and validator identity were preserved through the application upgrade;
- application state reached `canary-v1`, `AppVersion 2`, state version 3;
- AEND runtime/recovery predicates were reproven after the upgrade;
- the narrow private relay and reconciliation mechanism reached AEND_5;
- native validator RPC and the relay remained loopback/private;
- no canary transaction, principal transfer, Netlify action, UI edit, or second ledger was performed;
- application authority remained `EMPTY_FAIL_CLOSED`;
- zero production canary transmissions occurred; and
- G0 did not use the consensus validator key as the application signer or falsely report finality.

These are real accomplishments. The correct monotonic projection is AEND_5, not AEND_7 and not failure-to-start.

## What remained undone or unproven

### 1. Exact prior-order admission was not reconciled

The terminal report names prior-order digest:

```text
ec722c16f2074da156375a194358cb61b4db0e424d5518aaeed272efcec48cda
```

The reference long-wave work order available in this workspace hashes to:

```text
2b6bf9bf75b2578cca08aff5df09b6eeb43ce6eea89317b99528cdc3b9f150cb
```

These bytes may represent different revisions. G0 must identify the exact admitted order bytes and admission receipt. Digest equivalence may not be inferred from similar titles or missions.

### 2. The CometBFT security/support predicate is not green

The report treats `CometBFT v1.0.1 (not v0.38 line)` as a resolved fact, but it does not provide a current release-family/support disposition.

Cosmos Labs' canonical release-family page states that CometBFT v1.x was retracted, is unsupported, and belongs to no supported release family. Active-family versions are time-variant and must be reread from that canonical page at G0's observation cutoff; no copied version list is authoritative. Therefore:

```text
COMETBFT_V1_0_1_IDENTIFIED = true
COMETBFT_SECURITY_AND_SUPPORT_BASELINE_GREEN = false
OWNER_SIGNATURE_RELEASED = false
CANARY_SUBMISSION_RELEASED = false
```

This does not authorize a blind downgrade or upgrade. G0 must derive the smallest supported, source-compatible target from the exact AEND, Cosmos SDK, protobuf, database, Go-toolchain, and history graph, then prove it on a non-signing same-history rehearsal.

### 3. The prior preactivation packet was not explicitly retired

The previous order required any packet frozen before the production binary, application version, authority, signer, fee, and runtime baseline were current to become:

```text
PREACTIVATION_ONLY_NONEXECUTABLE_SUPERSEDED_TEMPLATE
```

Preserving `aen-canary-prod-initial-20260807` requires evidence of all of the following:

- no private signature or signed bytes;
- no opaque broker, relay, queue, or signer record;
- no consumed just-in-time submission receipt;
- no byte transmitted to the node;
- no mempool, CheckTx, block, event, or state effect;
- no unknown outcome; and
- unchanged semantic payload.

`PRIVATE_NODE_CANARY_TRANSMISSION_ATTEMPTS=0` and an empty effect query are necessary but do not alone prove the complete retirement contract.

### 4. Existing compatible application-signer custody was not proven

The proposed file requires a raw 32-byte Ed25519 public key encoded as 64 lowercase hex characters. The report does not prove that the Owner already controls a compatible application key or that any existing wallet can sign the exact AEND domain.

A normal Cosmos account wallet is commonly secp256k1 and cannot be presumed interchangeable with this Ed25519 application signer. The validator consensus key, node identity key, SSH key, and any other-purpose Ed25519 key are ineligible.

If no compatible Owner-controlled application signer exists, the truthful boundary is:

```text
NEW_APPLICATION_SIGNER_OR_KEY_OWNER_SCOPE_EXPANSION
```

G0 may prepare a secure ceremony, but it may not generate, select, import, recover, observe, or custody the Owner's private key.

### 5. The advertised Owner action was not yet executable

The report supplies a public-file template and a later signature instruction, but the actual signing handoff still lacks:

- the full 64-hex genesis digest rather than `a92d1613…`;
- proof of the exact source signing algorithm and canonical sign bytes;
- proof whether AEND uses Cosmos `TxRaw`/`SignDoc` or a custom envelope;
- current signer fingerprint and algorithm compatibility;
- account/sequence or source-equivalent nonce, when applicable;
- exact gas, fee denomination, fee amount, and source proof that zero fee is valid;
- timeout/expiry and drift law;
- exact current binary/application/authority revision;
- a complete transaction/sign-document digest;
- a verified non-model-visible broker route; and
- a demonstrated end-to-end ceremony in which neither private material, signature bytes, nor signed transaction bytes enter agent context.

Public identity selection and production configuration installation were also conflated. The Owner supplies only a public identity or performs a secure custody action; G0 owns strict schema validation, atomic installation, permissions, reread, digesting, fencing, and restart under its configuration pen.

### 6. Fee exposure zero was asserted rather than proven

`NO_PRINCIPAL_TRANSFER` does not imply no fee. The exact AEND ante/application path must prove that this custom transaction deducts no fee and needs no funded payer. If a nonzero fee or funded account is required, G0 must materialize a separate exact fee-policy/funding gate.

### 7. Independent product-join preparation was not demonstrated

The final product-join manifest correctly cannot be sealed with terminal evidence before AEND_7. The earlier order nevertheless required all independent product-interface inventory to be completed before a human stop.

G0 should already have sealed a non-effectful preactivation product-join plan covering:

- reusable AEND foundations;
- canary-only semantics;
- current product message/interface inventory;
- privacy, wallet-intent, provider, archive, outbox, fee, and A1 dependencies;
- every missing interface with one falsifiable event; and
- the smallest next product-source candidate or exact gate.

The previous order ambiguously used one final-manifest name for both preactivation planning and post-canary evidence. The successor separates those artifacts.

### 8. The terminal report was under-indexed

“Completed and receipted” is narrative until receipt paths and digests are returned. The stop omitted or compressed:

- exact admitted-order and admission-receipt references;
- baseline and observation cutoff;
- full genesis digest;
- exact upgrade/migration/recovery receipts;
- current security/advisory disposition;
- private relay positive and public/native negative probes;
- preactivation packet retirement;
- just-in-time lifecycle receipts;
- signer/broker compatibility state;
- preactivation product-join plan; and
- an explicit `RCA=NONE` or exact RCA reference.

## Root-cause analysis

The root cause is a conjunction, not a repeated coding defect:

```text
CURRENT_COMPATIBLE_CREDENTIAL_CUSTODY_OR_BROKER_PATH_NOT_PROVEN
+ UNSUPPORTED_RETRACTED_COMETBFT_RUNTIME_LINE_NOT_DISPOSITIONED
+ NO_VERIFIED_COMPATIBLE_OWNER_APPLICATION_SIGNER
+ PUBLIC_IDENTITY_SELECTION_CONFLATED_WITH_CONFIG_DEPLOYMENT
+ TWO_STAGE_SIGNING_CEREMONY_NOT_FULLY_MATERIALIZED
+ PREACTIVATION_AND_FINAL_PRODUCT_JOIN_ARTIFACTS_NOT_SEPARATED
+ TERMINAL_REPORT_EVIDENCE_OVERCOMPRESSED
```

The immediate corrective principle is:

```text
DO_NOT_REQUEST_A_SIGNATURE_FOR_A_RUNTIME_THAT_MUST_CHANGE
DO_NOT_TREAT_A_PUBLIC_KEY_AS_SIGNER_CUSTODY
DO_NOT_TREAT_CHECKTX_OR_A_HASH_AS_A_LEDGER_WRITE
```

## Correct successor horizon

The next work order should continue across these organized waves:

```text
WAVE_1_ORDER_RECEIPT_PACKET_AND_SECURITY_RECONCILIATION
→ WAVE_2_SUPPORTED_SAME_HISTORY_COMETBFT_COMPATIBILITY_AND_MIGRATION
→ WAVE_3_REPROVE_AEND_1_THROUGH_AEND_5_AND_PREPARE_PRODUCT_JOIN
→ WAVE_4_SIGNER_ALGORITHM_CUSTODY_BROKER_AND_FEE_READINESS
→ WAVE_5_OWNER_PUBLIC_IDENTITY_AND_EXCLUSIVE_SIGNATURE_CEREMONY
→ WAVE_6_ONE_SUBMISSION_COMMIT_STATE_H_PLUS_ONE_AND_RECOVERY
→ WAVE_7_ONE_SHOT_CLOSURE_PRODUCT_JOIN_SEAL_AND_NEXT_PRODUCT_CANDIDATE
→ REPORT_ONCE
```

The credential event remains a legitimate future stop, but it is not yet the next safe Owner action.

## Primary source basis

- Cosmos Labs release families and EOL notice: <https://docs.cosmos.network/sdk/latest/release-family>
- Cosmos Stack release and maintenance policy: <https://github.com/cosmos/security/blob/main/POLICY.md>
- Signed CometBFT v1.0.1 release: <https://github.com/cometbft/cometbft/releases/tag/v1.0.1>
- CometBFT transaction-submission semantics: <https://docs.cometbft.com/v0.38/core/using-cometbft>
- CometBFT ABCI++ methods and application commitments: <https://docs.cosmos.network/cometbft/v0.38/spec/abci/Methods>
- Cosmos transaction encoding and signing: <https://docs.cosmos.network/sdk/latest/learn/concepts/encoding>
