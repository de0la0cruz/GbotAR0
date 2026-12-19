# Step 5.5 to public live: software-only work-order waves

## Governing execution rule

G0 is the main operative root and journal owner. C0 owns source, signer-broker,
schema, service, and test implementation. A0 independently replays public
readbacks, evidence, recovery, and final predicates. CUR0 owns application/UI and
outbound-bridge integration when that lane is present. A root may delegate
bounded child work, but its result is not green until the root rechecks it.

Each wave is a PEACH-style work order with one immutable input digest set, one
bounded write cone, one executor, one independent checker where specified, and
one typed terminal. A green terminal automatically dispatches the next wave.
`NOT_COMMITTED` preserves the prior green state. `UNKNOWN` freezes signer and
broadcast capability until reconciled. No wave may synthesize an absent fact.

## Wave 0 — Admit the Owner override and reconcile v1

Executor: G0. Checker: A0.

1. Verify the v1 archive SHA-256
   `6d17d57ea19376fba52b285466d1e411a5618ed0b5b82dab2e6779a3d1b1629d`.
2. Verify this v2 package.
3. Locate the active v1 machine order, schemas, templates, finalizer, prompts,
   and current run status.
4. Apply the semantic replacements in `V1_TO_V2_SUPERSESSION_MAP.v2.json` to a
   new successor source/intent—never silently edit a sealed receipt.
5. Scan active execution artifacts for a positive hardware-wallet requirement.
   A match produces `PROHIBITED_HARDWARE_DEPENDENCY_FOUND`, is patched to the
   software branch, regression-tested, and does not become a wait state.

Green: `STEP5_5_V2_OVERRIDE_ADMITTED_GREEN`.

## Wave 1 — Public-only signer inventory and address proof

Executor: C0. Checker: A0.

1. Locate the actual Step-1 record, Step-3 genesis/result, Step-4 acceptance,
   AGNG binary, signer home, keyring backend, aliases, and service identity.
2. Query only public key/address/algorithm metadata through the actual AGNG
   binary or library.
3. Prove exactly five key-backed roles, `eth_secp256k1`, HRP `agng`, 20-byte
   address payloads, uniqueness, and byte equality to Step 1 and genesis.
4. Prove module accounts remain deterministic and have private-key count zero.
5. Record permissions, owner UID, process reachability, backend, and secret
   exposure counts without recording secret bytes.

If all existing keys are present, select `PRESERVE_ACCEPTED_ADDRESSES`. If any
key is irrecoverably absent, select `SOFTWARE_KEY_REPLACEMENT_AND_LINEAGE_REPEAT`.
Guessing a secret, substituting a key, or labeling an unavailable key present is
forbidden.

Green: `SOFTWARE_SIGNER_INVENTORY_GREEN`.

## Wave 2 — Wallet/backend compatibility and intent freeze

Executor: C0. Checker: G0.

1. Probe the exact AGNG binary/library's keyring backend and transaction-signing
   support.
2. Select a persistent encrypted `pass` or `file` backend for the headless
   signer unless a repository-supported software backend is demonstrably safer
   and equally autonomous.
3. Reject `test`, `memory`, plaintext JSON, browser storage, Sparrow, and generic
   MetaMask custom-network configuration.
4. Freeze the signer home, aliases, public keys, backend, encryption KDF/cipher
   metadata where observable, service UID, filesystem modes, message allowlist,
   policy quorum, amount/rate limits, recovery mode, and rollback.
5. Bind the exact accepted addresses or the exact new-address lineage branch.

Green: `SOFTWARE_CUSTODY_INTENT_GREEN`.

## Wave 3 — Secret-preserving software signer migration and hardening

Executor: C0. Checker: G0.

Address-preserving branch:

1. Back up the encrypted source keyring bytes and public metadata.
2. Migrate only through the AGNG/keyring API or a private pipe/file descriptor;
   never serialize plaintext secret material to disk, stdout, logs, evidence,
   shell history, clipboard, or AI context.
3. Requery every public address and prove it is unchanged.

Replacement branch:

1. Create five new `eth_secp256k1` keys in the selected encrypted software
   backend.
2. Capture public address and public key only.
3. Execute Wave 7 before any chain/service/canary effect.

Both branches:

- signer home `0700`; encrypted key material and runtime credentials `0600` or
  stricter; no symlinks or group/other access;
- dedicated unprivileged service identity;
- no public inbound port and no general shell command surface;
- one single-writer signer process with a bounded local IPC API;
- unlock material delivered by private descriptor/FIFO/credential file or
  software credential agent, never repository/env/log/chat;
- default deny for every message not expressly admitted.

Green: `SOFTWARE_SIGNER_HARDENING_GREEN`.

## Wave 4 — Software approval broker and exact signing policy

Executor: C0. Checker: A0.

The broker requires an exact policy approval threshold before it releases one
signing intent. Its approval principals are software identities; the evidence
must state whether they share a host/admin boundary.

The initial allowed transaction is only:

- chain `agng-aen-value-1`;
- source `DEVNET_LIQUIDITY_FIXTURE` exact Step-1 address;
- destination `DEVELOPER_CONTRIBUTOR_ALLOCATION` exact Step-1 address;
- denom `aagng`;
- amount `1`;
- fee no more than `1000000000000` base units;
- one exact idempotency key, account number, sequence, expiry, and prebalance;
- committed-count maximum one.

Test deny paths for wrong chain, source, destination, denom, amount, fee,
sequence, expiry, message type, duplicate idempotency key, missing approval,
excess rate, malformed bytes, and an unknown outcome. Rejected inputs must not
mutate keyring, sequence, balances, database, or projection.

Green: `SOFTWARE_POLICY_QUORUM_AND_SIGNING_SURFACE_GREEN`.

## Wave 5 — Recovery and unattended restart

Executor: C0. Checker: A0.

1. Create an encrypted, versioned recovery bundle containing only the material
   necessary for software restoration; keep its unlock material separate.
2. Restore into an isolated temporary home with network/broadcast disabled.
3. Verify all five public addresses, public keys, aliases, and challenge
   signatures.
4. Destroy the temporary restored private material after recording public
   digest/readback evidence.
5. Restart the real signer broker and dependent service without an interactive
   device or biometric prompt; prove it remains locked to exact policy.
6. Test failed unlock, truncated/corrupt bundle, stale policy, duplicate broker,
   and two-writer exclusion.

Green: `SOFTWARE_RECOVERY_AND_RESTART_GREEN`.

## Wave 6 — Software-only custody ceremony

Executor: G0. Implementation witness: C0. Independent checker: A0.

For each of the five key-backed roles, create a domain-separated, expiring,
non-transaction challenge containing the role, address, chain, Step-1 digest,
custody-intent digest, nonce, and timestamp. Sign through the production broker
without broadcast. Independently verify each signature against the recorded
public key and address.

Seal the manifest and evidence. Required truth includes:

- custody mode `SOFTWARE_ENCRYPTED_SINGLE_CHAIN_KEY_WITH_POLICY_APPROVAL_QUORUM`
  or exact true software on-chain multisig;
- `softwareOnly = true`;
- `dedicatedHardwareSignerCount = 0`;
- `hardwareCeremonyRequired = false`;
- `chainSignatureThreshold = 1` and `onChainMultisig = false` for the default;
- five address matches, five valid challenges, zero secret exports;
- recovery, restart, denial, replay, idempotency, and single-writer tests green;
- host-compromise risk explicitly acknowledged;
- no false cold-storage/hardware-equivalence/multisig claim.

Green: `OWNER_ACCEPTED_SOFTWARE_ONLY_PRODUCTION_CUSTODY_GREEN`.

## Wave 7 — Conditional lineage repeat

Executor: G0/C0. Checker: A0. Applicable only if any public address, validator
identity, genesis byte, or accepted digest changed.

1. Produce a superseding Step-1 public-only binding.
2. Rebuild and hermetically test the executable value-profile freeze.
3. Seal the exact Step-3 binary/genesis/source/toolchain/test digests.
4. Produce the detached Step-4 acceptance for those exact bytes under the
   Owner authorization; do not reuse an old acceptance.
5. Reprove all five signer addresses against the new accepted genesis.

Green: `SOFTWARE_CUSTODY_LINEAGE_CURRENT_GREEN`. If no bytes changed, prove the
existing lineage exact and emit the same status with `lineageRepeatCount = 0`.

## Wave 8 — Validator independence (separate gate)

Executor: G0. Checker: A0.

Continue the admitted v1/§B9 validator work. A software wallet decision neither
creates nor waives independent failure domains, administrator separation,
unique consensus identities/sign-state writers, or `BFT_FAULT_TOLERANCE >= 1`.
No validator is counted merely because it is another process, VM, or key on the
same control boundary.

Green: `VALIDATOR_INDEPENDENCE_GREEN`.

## Wave 9 — Continue safe public deployment

Executors: C0 for chain/bridge; CUR0 for application/UI; G0 for providers;
A0 for checks.

Execute the surviving v1 Steps 6–9: exact accepted blockchain service, loopback
or private RPC, Supabase migrations/RLS/grants/auth, local application and
outbound bridge, Netlify preview, production publish, secret scan, read-only
pilot, rollback target, monitoring, and restart recovery. Provider capability
fences remain exact.

Green: all Step 6–9 green predicates and read-only pilot green.

## Wave 10 — Exact canary and authoritative readback

Preconditions: Waves 0–9 green, including both custody and validator gates.

1. Freeze one exact intent and idempotency key.
2. Acquire the software approval threshold.
3. Sign through the broker and broadcast once.
4. Wait for committed-chain readback.
5. Prove source decreases by `1 + fee`, destination increases by `1`, supply is
   unchanged, duplicate commit count is zero, and Supabase/UI projection equals
   the chain.
6. Any unknown outcome freezes signing and reconciles by chain search; it never
   generates a second transaction.

Green: `STEP10_PUBLIC_CUTOVER_GREEN`.

## Wave 11 — Stabilization and terminal

Run at least three public/chain/bridge probes, restart recovery, projection
repair, backup restore, signing freeze/unfreeze, and application/provider
rollback tests. A separate execution identity independently rechecks provider
IDs, URLs, chain ID/height/app hash, custody evidence, validator evidence,
canary, secret scans, and rollback.

Final green:

`FORK_A_PUBLIC_DEPLOYMENT_GREEN_SOFTWARE_ONLY_CUSTODY`

No other terminal is equivalent.

