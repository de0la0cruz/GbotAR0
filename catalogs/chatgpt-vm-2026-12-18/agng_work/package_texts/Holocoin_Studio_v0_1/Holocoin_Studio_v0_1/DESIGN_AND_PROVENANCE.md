# Holocoin — implementation boundary

**v0.1.0 · direct software prototype · 2026-10-30 · not canonical**

The Owner's current instruction is: “Make Holocoin — the holographic blockchain — on STUDIO.” Prior instructions prohibit Mini execution. The available browser call failed because the originating connected-browser context was unavailable; plugin discovery did not return a usable Studio executor. Personal context contained historical proposals and source leads, not a verified remote route. No old M-C0 pane was reused or injected.

## Inheritance and actual scope

A targeted Library search inspected selected passages in `JS VIII Book 1 Holographic Bitcoin 17Apr2025.txt`, file ID `file_000000009380822fbe3cc63135654164`. The inspected “Technological Specifications” and manifesto passages propose optical satellites, micro-nodes, haptic interfaces, and Proof-of-Coherence. Their numerical claims, promotional statements, and asserted proofs were not independently validated. The entire large manuscript was not read. The similarly titled duplicate is not another corroborating witness.

The proposal's name, visual intent, transaction-history theme, and desire for inspectability inform this prototype. Its asserted satellite, quantum, biometric, regulatory, performance, and consciousness mechanisms are NOT implemented or confirmed. A cosmetic display is not a security primitive. A classical hash-linked ledger does not prove the feasibility of the historical optical proposal.

The earlier `AGNG_MAGIC_Playable_v0_2.zip` was inspected for its member list and opening launch documentation only. It is an encrypted reading app, not a blockchain engine. It remains unchanged. No vault or recovery key was opened, no private corpus was copied, and no model was invoked. Holocoin is a separate sibling application rather than an undisclosed migration of that archive.

## Implemented model

- Network string: `holocoin-local-demo-v1`.
- A fresh chain UUID is created only when the user explicitly initializes.
- Genesis allocates 1,000 whole HLC-DEMO units to the local Studio account; Workshop and Commons start at zero. The design does not establish a token price or redeemability.
- Three test accounts are controlled by one operator, without transaction signatures. Every accepted transfer increments the sender's nonce. No event mints additional units.
- A receipt stores a user-submitted SHA-256 digest, byte count, optional label, and descriptive class. The original file is not stored or uploaded.
- Serialization is compact JSON with sorted keys, ASCII escaping, and no nonfinite numbers. Strings are not Unicode-normalized; the exact serialized representation controls the digest. This is a versioned Python-oriented format, not an implementation claim for RFC 8785/JCS.
- Event ID: SHA-256 of `HOLOCOIN_TX_V1\0` followed by the canonical object containing chain ID, operation ID, and event.
- Merkle nodes: SHA-256 of `HOLOCOIN_NODE_V1\0` and two raw child digests. An odd last node is duplicated. A single leaf's root is its event ID.
- Block hash: SHA-256 of `HOLOCOIN_BLOCK_V1\0` and the canonical block body excluding the stored hash. The body includes version, network, chain ID, height, timestamp, predecessor, operation ID, transactions, and Merkle root.
- Timestamps are monotonically ordered local claims, not independently trusted time.
- SQLite commits each validated append atomically. Replay reconstructs balances and nonces; there is no independently authoritative balance cache.
- Verification checks shape, exact fields, genesis, identity, ordering, fingerprints, Merkle roots, balances, nonces, unique IDs, and an optional independently retained checkpoint.

## Deliberately not implemented

Peer discovery; distributed ordering/finality; fork choice; adversarial or Sybil resistance; validator membership; signed user transactions; user-key custody; cross-device state synchronization; public payments; bridges; exchanges; monetary issuance; independent time attestations; quantum-resistant signatures; optical communication; biometric validation; immutable storage against a host administrator; encryption at rest; recovery/import into an active ledger.

A local operator can rewrite the whole history and recompute hashes. The test suite explicitly demonstrates that an unanchored rewritten chain can be internally valid. A historical checkpoint only helps to the extent that its identity and independent custody are trusted. A blockchain's distributed security does not arise from the mere presence of hashes.

## HTTP and storage boundary

The launcher is Studio-gated before data creation. The local service binds to 127.0.0.1 on an assigned port, serves only three allowlisted assets, rejects unexpected Host and Origin values, requires a launch capability for API reads and writes, and requires same-Origin mutation requests. It does not enable CORS or expose shell commands. The capability lives only in browser/process memory and is removed from the displayed URL. It is not an encrypted multi-user authentication service and does not defend against compromise of the local account.

Both local database and JSON exports are plaintext, protected only by local access controls. Do not put sensitive text in the ledger. No code, corpus, wallet secret, or model request is sent to an external service. External network/Browser integration acceptance remains untested; the code has no intended outbound client.

## Technical references actually inspected

All accessed 2026-10-30; these support technology definitions/design choices, not completion of this implementation's tests.

- NIST, **Blockchain**: https://www.nist.gov/blockchain — blocks, cryptographic links, and distinction between a ledger and a distributed validation/consensus network.
- Python, **hashlib**: https://docs.python.org/3/library/hashlib.html — standard-library SHA-256 interface.
- Python, **sqlite3**: https://docs.python.org/3/library/sqlite3.html — local storage and transaction interface; parameters are used for values rather than SQL interpolation.
- OWASP, **Authorization Cheat Sheet**: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html — default-deny authorization and checks on individual requests.

No standards certification, independent audit, full literature review, or production security guarantee is implied by these references.
