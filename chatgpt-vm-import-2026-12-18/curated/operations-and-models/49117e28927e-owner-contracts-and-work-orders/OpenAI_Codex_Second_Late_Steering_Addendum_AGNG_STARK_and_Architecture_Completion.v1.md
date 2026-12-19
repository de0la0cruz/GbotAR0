# OpenAI Codex second late-binding steering addendum: transparent ZK-STARK proof layer and architecture completion

## Document identity and execution order

This is a **second steering addendum**, not a replacement prompt and not a new project.

It applies to the queued base prompt:

- `OpenAI_Codex_Prompt_AGNG_Sacred_Input_Derivative_Artifact_Dual_Ledger_Parallel_Integration.v1.md`
- exact SHA-256: `de5f746685e821ccc0e8dd999974497448b66a559f0efb583a1cb87133f6af4c`

It must be read **after** the first steering addendum:

- `OpenAI_Codex_Late_Steering_Addendum_AGNG_Derivative_Rhizomic_Index_Library.v1.md`
- exact SHA-256: `7adb580596bb917b34448cef21e868df7a2ad07f27649e6387ffae5b2d0500cc`

The binding instruction order is therefore:

1. queued Sacred Input / Derivative Artifact / Dual-Ledger prompt;
2. Derivative Rhizomic Index Library, or DRIL, steering addendum;
3. this STARK and architecture-completion steering addendum.

Do not cancel, restart, duplicate, requeue, or discard correct work from either earlier instruction. Read this immediately and integrate it at the earliest safe checkpoint in the already active task. Preserve all validated work. Make only additive or versioned changes. If a named file, stage, branch, migration, contract, service, or test has changed since the earlier prompts were written, inspect the actual repository and use the current repository fact rather than assuming the historical name remains exact.

The protected Phase 7 baseline, the completed local owner application, the in-flight Phase 6B hybrid extension, Sacred Input, owner-only canonical Regular Exchange authority, separate UOL and OCL ledgers, and the no-automatic-canonization rule remain binding.

## 0. State-aware integration without interruption

First classify the live task state, without modifying it merely to make it resemble this document:

- `QUEUED_NOT_STARTED`
- `L0_DISCOVERY_ACTIVE`
- `SAFE_CHECKPOINT_PENDING`
- `IMPLEMENTATION_ACTIVE_BEFORE_CONTRACT_FREEZE`
- `CONTRACT_OR_SCHEMA_PROTOTYPE_EXISTS`
- `DRIL_IMPLEMENTATION_ACTIVE`
- `PR_READY_NOT_MERGED`
- `OTHER`, with an evidence-backed explanation

Apply the following continuation rule:

- If discovery has not begun, incorporate this addendum into L0.
- If L0 is active, extend its report and data-flow inventory; do not restart it.
- If L0 is complete but implementation has not started, amend the implementation plan and ADR list.
- If schemas or contracts are being designed but are not frozen, introduce the proof adapter, proof-policy registry, state machines, and cryptographic inventory before those interfaces become difficult to change.
- If a prototype contract or migration already exists, do not rewrite history. Add a versioned successor, additive migration, compatibility adapter, or disabled feature path.
- If DRIL work is active, bind proof commitments to the already-defined DRIL records and snapshots without recreating or renaming their correct semantics.
- If the work is already PR-ready, make this a clearly separated follow-up commit on the same isolated branch or a dependent branch, after preserving a recoverable checkpoint.
- If another agent is actively changing overlapping files, wait for a safe checkpoint or use an isolated worktree. Never compete for the same mutable files.

Before any write, record:

- current branch and worktrees;
- current commit and dirty state;
- active processes and agents;
- migration status;
- current test status and accepted baseline failures;
- the precise integration path chosen from the rules above;
- a rollback point.

This addendum may change the planned architecture. It does not authorize production deployment, public traffic, account provisioning, secret creation, package installation, paid service activation, main-branch merge, or destructive migration.

## 1. Critical terminology and claim correction

The requested long-lived proof property is a **direct transparent zero-knowledge STARK proof path**. Do not translate that requirement into a generic instruction that “the blockchain must have ZK-SNARKs.”

Use these distinctions throughout code, documentation, UI, tests, and completion claims:

| Requested idea | Binding technical interpretation |
|---|---|
| “Vitalik Buterin's ZK-STARK feature” | STARKs were developed by Eli Ben-Sasson and collaborators. Vitalik Buterin provided influential explanations. Attribute the research accurately. |
| “ZK-SNARKs because we prefer STARKs” | Select a direct STARK path. Do not add a SNARK wrapper by default. A Groth16 or pairing-based outer proof may reintroduce trusted setup and non-post-quantum assumptions. |
| “transparent” | No trusted setup or secret toxic waste for the proof system. It does **not** mean public access to private artifacts. |
| “zero knowledge” | The exact proof implementation is configured and evaluated not to reveal the private witness beyond the declared public inputs. A generic STARK is not automatically zero-knowledge. |
| “quantum resistant” | The STARK proof-soundness layer can be post-quantum-oriented under explicit hash, FRI, Fiat-Shamir, field, and parameter assumptions. This does not make Besu, QBFT, TLS, HPKE, signatures, key wrapping, backups, or the entire application quantum-resistant. |
| “speed up the process” | STARKs may reduce repeated verification work and amortize archival batch verification, but proving adds CPU, memory, storage, and latency. Measure it on the actual Mac. Do not claim a categorical speedup. |
| “smart contract proves AI correctness” | A contract or STARK proves only a precisely encoded deterministic predicate. It cannot establish that an AI gloss is philosophically correct, that a user consented in lived reality, or that an artifact is true or clinically safe. |

The permitted product description before a complete cryptographic migration is:

> **STARK-backed, transparent-proof-capable, and cryptographically agile.**

Do not use:

> “quantum-proof application,” “quantum-resistant blockchain,” “perfectly anonymous,” “mathematically proven safe,” or “AI-verified truth.”

The low-frequency archival use case is a reason to tolerate measured proof overhead in exchange for transparent verification and long-term auditability. It is not evidence that the overhead is negligible.

## 2. Precedence and preserved constitutions

This addendum narrows or extends the earlier prompts only where it explicitly says so. It does not weaken them.

The following remain absolute:

1. S0 Sacred Input never enters owner infrastructure in Sacred Local Mode.
2. There is no S0 input ledger, input hash, input tag, input embedding, input commitment, or administrative override.
3. S1 Private Raw Output remains private by default.
4. Only user-approved, locally sanitized S2 Publication Artifacts may enter the publication path.
5. The blockchain receives commitments and statuses, not S0, S1, or artifact plaintext.
6. UOL and OCL remain operationally separate, with no bidirectional state bridge.
7. DRIL remains noncanonical, retractable, versioned, evidence-linked, and owner-governed.
8. Only the owner may admit a reviewed change to the canonical Regular Exchange core.
9. AI is an off-chain annotator and recommender, never a self-authorizing contract oracle or canonizer.
10. The existing local owner application remains the computational and administrative authority.
11. The cloud member interface does not become a second owner backend.
12. The combined Phase 6B infrastructure ceiling remains `$20` one-time and `$5/month` recurring unless the owner separately approves a change.

If a proposed STARK implementation would require S0, S1, identity-bearing metadata, raw S2 text, exact event times, per-user wallets, or per-artifact public transactions to become public inputs, reject that implementation.

## 3. Critical audit of the remaining architecture

The base prompt and DRIL addendum establish a strong conceptual architecture, but the following operational edges are not yet sufficiently closed. Treat this as a material gap register. A gap is complete only when it has repository-native types, state transitions, ownership, failure behavior, tests, and documentation—not merely prose.

### G01 — Anonymous publication and authenticated profiles must not collapse

The cloud portal may support accounts, preferences, and private user archives. The anonymous publication channel must not reuse:

- portal cookies;
- account IDs;
- session tokens;
- authorization headers;
- analytics IDs;
- stable device IDs;
- provider request IDs;
- profile storage keys;
- wallet addresses;
- a shared timing-correlated API path.

Create two explicit modes:

- `PRIVATE_PROFILE_WORK`: account-linked and disclosed as such; not anonymous publication;
- `ANONYMOUS_ARTIFACT_PUBLICATION`: uncredentialed at the publication boundary, receipt-based, and unlinkable to the profile by design.

If a user chooses to save an artifact into a profile, disclose that this creates an account link. Never silently call that artifact unlinkable.

### G02 — Client trust and Sacred Mode distribution are incomplete

Sacred Local Mode depends on the user running trustworthy client code and signed corpus/model/index packages. Define:

- the actual supported client runtime;
- browser, desktop, or installed-PWA trust limits;
- signed package roles and trust roots;
- package and model compatibility matrices;
- atomic update and rollback behavior;
- expiry and clock-skew handling;
- minimum supported and revoked versions;
- protection against rollback, freeze, and mix-and-match attacks;
- service-worker and browser-cache behavior;
- CSP, SRI, COOP/COEP, and origin isolation where applicable;
- reproducible build evidence;
- the user-visible processing-mode indicator.

Use TUF-equivalent rollback/freeze/mix-and-match protections or document an equally strong repository-native alternative: offline or threshold root trust, signed targets/snapshot/timestamp metadata, root-key rotation and recovery, metadata expiry, minimum and revoked versions, atomic install, per-chunk and whole-package verification, and a compatibility-bound task snapshot.

A signed web bundle delivered by the owner can still be changed by a compromised owner. Document that limitation. Do not promise owner blindness against a malicious future client release unless an independently reproducible and user-verifiable distribution model actually exists.

Also document device/OS limits outside application control: input methods, cloud dictation, accessibility tools, browser extensions, autofill/form restoration, OS swap and hibernation, GPU/runtime caches, crash dumps, malware, and device backups may retain S0/S1. Sacred Mode must disable app-controlled persistence and cloud speech paths, but it cannot prove third-party device erasure.

### G03 — Independent anonymity roles are an unresolved production dependency

An owner-operated relay, mixer, gateway, and mailbox do not provide the claimed separation. Before production, identify the operator and trust relationship for every anonymity role. Require:

- an independent transport relay;
- an independent mix boundary where the design depends on it;
- no owner operation, administrative access, or log access to the production relay when the stated claim is that the owner cannot receive source IP or network-origin data;
- an owner-encrypted inner envelope that the relay and mixer cannot read;
- no collusion claim stronger than the deployment can support;
- a cost and availability assessment;
- a documented fallback that disables anonymous publication rather than collapsing roles.

OHTTP alone separates relay-visible network origin from gateway-visible content. It does not by itself provide mix batching, content anonymity, Sybil resistance, or protection from collusion and traffic analysis.

### G04 — The delivery mailbox lacks a durable protocol

Use separate cryptographic keys for OHTTP encapsulation, owner delivery encryption, mixer signatures, mailbox pull credentials, and ledger submission. Never reuse any of them.

Define a canonical batch-delivery container and this minimum mailbox state machine:

```text
AVAILABLE
  -> CLAIMED_LEASED
  -> LOCALLY_DURABLE
  -> ACKED_DELETE_PENDING
  -> DELETED

AVAILABLE or CLAIMED_LEASED
  -> EXPIRED
  -> QUARANTINED_CIPHERTEXT
```

Use at-least-once delivery plus owner-side idempotency. Do not claim exactly-once delivery. A lease must expire safely. A redelivery must not create a second archive object, proof witness, Merkle leaf, UOL transition, DRIL annotation, or billable AI call.

The owner station must persist a content-free idempotency journal and durably store the encrypted delivery before acknowledging deletion from the mailbox.

### G05 — Offline-owner timing constraints are undefined

The Mac may sleep or be offline. Establish and test one explicit inequality tying together:

- maximum mix delay;
- mailbox object TTL;
- mailbox claim lease;
- retry window;
- maximum supported owner outage;
- delivery-key overlap/grace period;
- acceptable clock skew.

Do not destroy a delivery private key while any accepted container encrypted to it can still arrive, be retried, or be restored from an authorized backup.

The cloud UI must distinguish:

- `OWNER_STATION_ONLINE`;
- `OWNER_STATION_STALE`;
- `OWNER_STATION_OFFLINE_QUEUEING_ENCRYPTED`;
- `QUEUE_CAPACITY_EXHAUSTED`;
- `PUBLICATION_TEMPORARILY_DISABLED`.

Enforce a documented relationship equivalent to:

```text
delivery-key grace period
  >= maximum mix delay
   + mailbox TTL
   + maximum supported owner outage
   + retry window
   + clock-skew margin
```

Sacred local generation may continue from a verified pinned package while the owner station is offline. Publication may proceed only while the signed ingress configuration, mailbox capacity, and recovery windows remain valid. If a user elects to preserve a pending S2 locally, require explicit opt-in and user-controlled local encryption; otherwise closing or reloading loses it. Never silently persist S0, S1, or pending S2.

Expose only coarse availability. Do not expose precise queue counts, arrival times, or per-submission status that creates a correlation oracle.

### G06 — Cross-component transactions and crash recovery are undefined

The archive, database, idempotency journal, Merkle structure, proof job, UOL, bulletin, and DRIL pipeline cannot share a single ACID transaction. Implement a deterministic local outbox/saga with explicit transitions:

```text
RECEIVED_ENCRYPTED
  -> VALIDATED_S2
  -> ARCHIVE_DURABLE
  -> JOURNALED
  -> BATCH_ASSIGNED
  -> PROOF_PENDING
  -> PROOF_VERIFIED_LOCAL
  -> UOL_PENDING
  -> UOL_FINALIZED
  -> BULLETIN_PUBLISHED
  -> DRIL_ELIGIBLE
```

Every transition must be idempotent, retryable where safe, and recoverable after power loss. Never issue a receipt claiming UOL inclusion before verified UOL finality. If only a signed bulletin exists, label the receipt as bulletin-level evidence.

Use PostgreSQL or the repository's verified durable journal as operational truth. Redis/BullMQ carries work and retry scheduling; it is not the sole source of durable state. Never acknowledge mailbox deletion merely because a BullMQ job exists.

### G07 — Artifact, batch, proof, and index lifecycles need one source of truth

Create repository-native transition tables and database constraints for:

- publication envelope;
- archive object;
- delivery batch;
- proof attempt;
- UOL commitment;
- moderation status;
- DRIL annotation;
- DRIL snapshot;
- deletion or revocation request;
- owner release.

Reject impossible transitions at the service layer and database layer. Record only content-free transition events. Define the reconciliation job that detects orphaned objects, missing rows, missing commitments, duplicate proofs, stalled outbox entries, and chain/database divergence.

### G08 — Key lifecycle and recovery are incomplete

Create a typed cryptographic inventory covering at least:

- OHTTP gateway HPKE keys;
- owner delivery epoch keys;
- mixer signing keys;
- mailbox pull credentials;
- archive DEKs and KEKs;
- bulletin and tree-head signing keys;
- user-receipt verification material;
- UOL validator, deployer, committer, oracle, and admin keys;
- OCL validator, deployer, releaser, and admin keys;
- client-package and corpus-package signing keys;
- owner release-manifest keys;
- STARK prover configuration integrity keys, where needed;
- post-quantum dual-signature keys introduced by an approved prototype.

For each key type define:

```text
GENERATED -> PENDING -> ACTIVE -> RETIRING -> RETIRED -> DESTROYED
                                       \-> COMPROMISED -> REVOKED
```

Specify generation source, storage, access role, non-exportability claim, backup, rotation overlap, revocation, compromise response, destruction, disaster recovery, and audit evidence. Key identifiers must be exposed only where they cannot become artifact-linking identifiers.

Do not simultaneously promise a non-exportable sole key and complete disaster recovery. Choose and document either recoverable wrapping with protected backup or deliberate unrecoverability.

### G09 — Erasure, retention, quarantine, and backups conflict unless resolved

Define retention by data class, including maximum durations for:

- mailbox ciphertext;
- transient decrypted S2;
- archive ciphertext;
- logs and low-cardinality metrics;
- proof witnesses and temporary traces;
- proofs and public inputs;
- DRIL annotations and snapshots;
- backups;
- deletion-request receipts.

Where an anonymity cohort is too small, the default must be:

- purge S2 plaintext;
- purge derived free text;
- destroy its DEK if an encrypted object was created;
- purge proof witness material;
- retain only coarse, content-free failure counters.

Do not place failed plaintext into an indefinite “quarantine” merely because the word quarantine exists elsewhere. A future content-quarantine mode requires a new data class, user disclosure, retention policy, and owner approval.

Cryptographic erasure must cover caches, replicas, local snapshots, Time Machine, and any authorized backups. A backup that can restore an erased KEK defeats the erasure claim.

### G10 — Local storage boundaries need positive enforcement

The repository has historically existed under an iCloud-synchronized Documents path. Ledger databases, archive objects, keys, proof witnesses, temporary traces, Besu state, and idempotency journals must not silently inherit iCloud, Dropbox, Google Drive, or repository synchronization.

Require startup validation that sensitive runtime roots are:

- outside synchronized folders;
- outside the Git worktree;
- permission-restricted;
- covered by the intended full-disk-encryption posture;
- excluded from Spotlight and unapproved backup/index services where feasible;
- on a filesystem with sufficient free space.

Fail closed on an unsafe path.

### G11 — Anonymous abuse control is currently conceptual, not executable

Define fixed upper bounds for:

- envelope bytes;
- decrypted S2 bytes;
- tag count;
- archive object bytes;
- mailbox objects and aggregate bytes;
- mix queue depth and TTL;
- decrypt and sanitizer concurrency;
- proof trace size, proof time, proof bytes, verifier time, and verifier calldata;
- AI calls, tokens, output size, and retries;
- database rows per batch;
- ledger gas and block resource use;
- temporary disk and memory.

Use cheap validation before expensive work. Disallow compressed user publication payloads in v1 to avoid decompression bombs. Add backpressure, low-disk circuit breakers, proof timeouts, process memory limits, a cost kill switch, ciphertext-only poison-object quarantine, and bounded dead-letter metadata.

Do not add CAPTCHAs, trackers, browser fingerprinting, stable abuse IDs, or public wallets merely to solve anonymous abuse. If safe anonymous admission cannot be maintained, disable publication and report the blocker.

### G12 — Observability must be allowlisted, not merely redacted

Create a schema allowlist for logs, metrics, traces, health endpoints, and alerts. Permit only low-cardinality stage counters, broad error classes, coarse time buckets, resource utilization, and suppressed aggregate counts.

Prohibit:

- S0, S1, or S2 text;
- tags or glosses;
- leaf, object, receipt, envelope, batch, proof, or user identifiers;
- exact event times;
- exact payload lengths;
- exact small queue counts;
- exception bodies containing payloads;
- provider IDs;
- chain calldata dumps;
- third-party analytics or session replay.

Treat Besu, reverse-proxy, browser, and proof-process logs as potentially correlating. Add automated content and cardinality scans.

### G13 — Chain operations and failure semantics are incomplete

For each ledger independently define:

- genesis and chain-ID verification;
- validator membership policy;
- validator key custody;
- deployer and contract-admin authority;
- zero-economic-gas policy if used;
- finality rule;
- chain-stall and quorum-loss detection;
- contract bytecode and address manifest verification;
- versioned contract activation;
- backup and restore from genesis plus signed checkpoints;
- journal replay while the chain is unavailable;
- upgrade and rollback semantics;
- emergency writer halt;
- compromise recovery.

Keep Besu RPC and P2P on private Docker networks and loopback-only interfaces for the local prototype; expose only the minimum RPC modules; apply host allowlists/authentication where supported; never mount the Docker socket into an application or validator container; and pin images by digest. Use static prototype validators unless a tested validator-governance procedure exists. A zero-economic-value gas configuration is not a currency or user token.

Do not use an upgradeable proxy for a cryptographic verifier or ledger registry without a separate ADR, delay/control model, compatibility proof, and owner approval. Prefer immutable versioned deployments plus an append-only activation registry.

Four validator containers on one Mac are not four independent fault domains and do not create meaningful decentralization or Byzantine protection from owner compromise. State that honestly. The prototype may still use isolated nodes for interface and recovery testing, but production fault-tolerance claims require independent failure domains and a separate cost decision.

### G14 — Disaster recovery needs executable objectives

Require owner-approved RPO and RTO values before production. Define restore order:

1. trust roots and authorized key material;
2. database and idempotency/outbox journal;
3. encrypted archive objects and manifests;
4. UOL and OCL state;
5. bulletins and signed tree heads;
6. DRIL snapshots and retrieval indexes.

Backups must be encrypted, versioned, integrity-checked, and periodically restored in a disposable environment. Track a cross-component watermark. A rollback must never resurrect erased content, retired credentials, revoked verifiers, or a superseded canonical release.

### G15 — Supply-chain controls must include the client and proof system

Pin all cryptographic repositories, container images, model packages, client packages, contract compiler versions, prover/verifier binaries, and public indexes by release and digest. Require:

- maintained upstream;
- acceptable license;
- security policy;
- reproducible or independently repeatable build where possible;
- SBOM;
- vulnerability and provenance scan;
- known-answer tests;
- no arbitrary `curl | sh` installation;
- no unreviewed copy-pasted cryptography;
- a rollback and revocation path.

### G16 — Ledger value and cost must be demonstrated

Two Besu networks, an independent relay, an independent mixer, mailbox storage, Netlify, and Supabase may not fit the shared recurring ceiling. Before provisioning, produce an exact cost and quota worksheet including free-tier suspension, bandwidth, egress, object count, database, logs, and proof artifacts.

Keep the existing `LedgerAdapter`. Compare:

- signed append-only local transparency log;
- direct private Besu UOL/OCL;
- delayed STARK-backed Besu commitment;
- optional later external root anchoring.

Do not delete the requested dual-ledger design. Determine, with evidence, which implementation can honestly operate under the current budget. If independent anonymity or resilient validator operation cannot fit, leave production disabled rather than silently weakening the model.

### G17 — A proof cannot close semantic or social gaps

The architecture must distinguish:

- cryptographic validity;
- application-policy validity;
- privacy review;
- safety moderation;
- AI annotation;
- philosophical correspondence;
- canonical owner approval.

No single boolean named `verified` may collapse these dimensions. Use typed statuses and show them separately in owner UI and provenance.

### G18 — Public-package and private-corpus capabilities must be explicit

Sacred Local Mode cannot secretly query the private owner Corpus-18 without sending a query or input derivative to owner infrastructure. Create a mode/capability matrix showing which functions and citations are available from:

- signed public corpus/index packages on the user device;
- user-supplied local files;
- direct-provider mode;
- owner-hosted mode;
- private owner Corpus-18.

Disable unavailable functions honestly. Source-label every answer. Do not copy private corpus text into a public package without an explicit owner publication and rights decision, and do not silently route an unavailable Sacred Local request to `OWNER_HOSTED`.

### G19 — Low frequency conflicts with anonymity thresholds

The application is intentionally low-frequency and archival, while the anonymity design requires minimum opaque-envelope and valid-artifact cohorts. At launch, a valid artifact may wait until expiry and never publish. Dummy traffic does not create independent contributors, and repeated submissions do not prove independent people.

Define:

- minimum envelope cohort;
- minimum valid-artifact cohort;
- maximum coarse batching window;
- maximum retention/expiry window;
- padding capacity;
- user-facing nonpublication outcome;
- whether a receipt remains only local when no batch forms;
- one-, three-, and five-year volume/storage projections.

Never lower thresholds, count dummies as contributors, or treat Sybil envelopes as independence merely to make the ledger appear active. The honest production choices are longer wait windows, a separately reviewed privacy-preserving admission mechanism, or disabled unlinkable publication.

### G20 — User micro-app execution requires a real sandbox

A Web Worker or WebAssembly module is not inherently a security boundary. If users can create or run micro-apps, untrusted code must execute in a separately reviewed sandbox with an opaque origin and denied-by-default capabilities.

Require:

- no owner host execution;
- no bridge, shell, Dropbox, OpenAI, archive, Corpus-18, or canonical ontology credentials;
- no ambient filesystem, network, clipboard, camera, microphone, geolocation, or device access;
- explicit per-capability user grant only where supported;
- CPU, memory, storage, and execution limits;
- package signature and malware scan;
- process termination and cleanup;
- no path from artifact text to executable code;
- dedicated adversarial escape tests.

If the browser/device cannot enforce the sandbox, disable arbitrary micro-app execution and permit only declarative, schema-validated customization.

### G21 — Consent, purpose, rights, and crisis limits are not a hash

A version hash and `ClientDeclaredApproval` do not by themselves create informed consent, copyright permission, or legal sufficiency. The publication policy must disclose:

- owner visibility of S2;
- storage and retention;
- local AI annotation;
- aggregate/DRIL use;
- non-public default;
- withdrawal and erasure limits;
- model-output quotation and intellectual-property risk;
- the fact that no input is monitored in Sacred Mode;
- anonymity and traffic-analysis limits;
- whether a publication may never reach a cohort;
- age/minor and jurisdiction policy before public release.

Because the owner is blind to S0 and cannot link an anonymous artifact back to a person, the service cannot monitor a crisis, contact the user, or intervene in real time. Provide static local emergency-resource affordances and precise non-clinical/non-emergency wording. Do not pierce S0 privacy in the name of intervention. Owner moderation begins only at received S2 and must follow an incident policy for illegal, exploitative, or malicious content without placing plaintext on-chain.

### G22 — Manifest commitments are ambiguous

Distinguish:

1. the encrypted private batch manifest stored off-chain;
2. the digest of its ciphertext, used to bind integrity of that exact ciphertext;
3. any semantic/content-stable manifest commitment.

A deterministic hash of a low-entropy plaintext manifest is forbidden. If a semantic commitment is required, use explicit domain separation and random blinding retained only in the permitted off-chain trust boundary.

Define how DEK/KEK rewrap, ciphertext migration, archive compaction, and backup restore affect each value. Never rewrite an old chain record. Add a new migration/attestation record that links the old ciphertext digest to the new one under an approved policy.

Create a closed post-mix `ArchiveManifest` schema. It may contain random post-mix archive IDs, blinded leaves, encrypted-object digests and key references, batch/policy/schema versions, and disposition state. It must not contain source IP, user/session/device/provider data, exact ingress time, or any S0/S1 derivative.

### G23 — Bulletin and receipt durability are unspecified

Define the promised verification horizon for user receipts and public/generic bulletins. Provide:

- signed bulletin format and retention;
- mirroring or backup policy;
- signed tree-head/checkpoint cadence;
- offline verifier specification and test vectors;
- preservation of legacy verifier code and protocol schemas;
- behavior after chain or service retirement;
- distinction between owner bulletin evidence and UOL-finalized inclusion;
- corruption and equivocation detection.

A receipt cannot promise durable verification if its bulletin, proof policy, verifier, or test vectors may disappear without a preservation plan.

### G24 — Production relay origin metadata must be disclosed

A browser request to the relay can expose source IP, application origin through CORS, and site/referrer information even when the OHTTP payload is opaque. Require:

- `Referrer-Policy: no-referrer`;
- fixed public relay endpoint;
- credential-free requests;
- audited CORS/preflight behavior;
- no per-user headers;
- disclosure that the relay sees source IP and application origin;
- no production relay on an owner-controlled Netlify account if the owner-unlinkability claim forbids owner access to those logs.

If operator or log independence cannot be established, narrow the privacy claim and keep anonymous production disabled.

## 4. Add the STARK layer at the earliest safe architectural point

“Fundamental” means the proof interfaces, identifiers, policy registry, state transitions, and compatibility fields are introduced before immutable batch and contract interfaces are frozen. It does not mean that an unaudited proof library is immediately trusted with live sensitive artifacts.

Add a repository-native proof subsystem behind feature flags:

```text
STARK_PROOF_MODE=DISABLED
STARK_PROOF_MODE=AUDIT_ONLY
STARK_PROOF_MODE=REQUIRED
```

- `DISABLED`: preserves the existing application and allows no STARK completion claim.
- `AUDIT_ONLY`: builds and verifies proofs alongside the ordinary local path but does not change accepted ledger state. Use synthetic or non-sensitive fixtures until zero-knowledge is validated.
- `REQUIRED`: a future production gate. No UOL `ACCEPTED` state, bulletin finality, or DRIL eligibility occurs without a proof accepted under the exact active proof policy.

The mode must be server-side, owner-controlled, fail closed, and visible in Cloud Control. Never allow a public user to select or downgrade it.

Introduce these abstractions before selecting a library:

```ts
type ProofSystemId = string;
type ProofProgramId = string;
type ProofParameterSetId = string;
type ProofPublicInputSchemaId = string;
type ProofHashSuiteId = string;

interface StarkProofPolicy {
  proofSystemId: ProofSystemId;
  exactUpstreamReleaseOrCommit: string;
  verifierBinaryOrBytecodeHash: string;
  programOrAirHash: string;
  publicInputSchemaHash: string;
  parameterSetHash: string;
  hashSuiteId: ProofHashSuiteId;
  fiatShamirChannelId: string;
  canonicalEncodingVersion: string;
  claimedClassicalSoundnessBits: number;
  claimedPostQuantumSoundnessBits: number | null;
  zeroKnowledgeMode: "NONE" | "CLAIMED" | "AUDITED";
  wrapperMode: "DIRECT_STARK" | "STARK_WRAPPED_SNARK";
  status: "DRAFT" | "AUDIT_ONLY" | "ACTIVE" | "REVOKED" | "SUPERSEDED";
}

interface StarkProofAdapter<Statement, Witness, Proof, PublicInputs> {
  createStatement(input: unknown): Statement;
  buildWitness(input: unknown): Witness;
  prove(statement: Statement, witness: Witness): Promise<{ proof: Proof; publicInputs: PublicInputs }>;
  verifyNative(statement: Statement, proof: Proof, publicInputs: PublicInputs): Promise<boolean>;
  verifyEvm?(statement: Statement, proof: Proof, publicInputs: PublicInputs): Promise<boolean>;
}
```

Names may be adapted to repository conventions, but these semantic fields must remain explicit.

## 5. STARK proof semantics and non-goals

Every proof manifest, API result, UI label, provenance record, and contract event must use this semantic statement:

> A valid proof establishes only that the pinned program or AIR accepted some private witness under the pinned proof system and parameter set and produced the declared public outputs. It establishes no claim outside that encoded predicate.

A STARK in this application must not be described as proving:

- that an artifact is true;
- that a person is healthy or safe;
- that content is nonclinical;
- that AI tags or glosses are semantically correct;
- that a philosophical relation is canonical;
- that a human genuinely gave informed consent;
- that two submissions came from independent people;
- that the relay and owner did not collude;
- that PII is absent unless the entire deterministic detector and its limits are encoded;
- that deleted keys have no undisclosed copy;
- that an external model call happened as reported;
- that a test suite or build ran unless that computation itself is inside the proven program;
- that the owner or client software is benevolent;
- that the whole application is quantum-resistant.

Do not attempt to prove OpenAI or other generative-model inference in the first implementation. AI remains an off-chain, schema-constrained annotation service. The proof may bind its signed annotation payload, taxonomy version, and policy version to a batch and may prove deterministic processing of those records.

## 6. Required proof statements

Implement proof statements incrementally. Use one proof per padded batch or snapshot, never one public transaction per artifact.

### 6.1 `ArtifactBatchPolicyStatementV1`

Purpose: prove deterministic construction of the content-free batch state from permitted post-mix records.

Permitted public inputs:

- proof protocol and statement version;
- UOL chain ID and verifying-contract domain;
- random batch domain ID generated after mixing;
- previous and next batch-state roots;
- artifact commitment root;
- annotation commitment root, if present;
- S2 schema hash;
- publication-policy hash;
- taxonomy and annotation-schema hashes;
- canonical-encoding hash;
- proof program/AIR hash;
- proof parameter-set hash;
- hash-suite and Fiat-Shamir channel IDs;
- coarse epoch;
- padded capacity bucket;
- a minimum-cohort-satisfied boolean or coarse range, not an exact small count.

If the existing `OutputBatchRegistry` schema contains an `itemCount`, define and migrate its privacy meaning explicitly. It must represent padded capacity or a disclosure-approved coarse count bucket—not an exact small real-artifact count. Preserve verification of historical records without silently changing their interpretation.

Prohibited public inputs:

- S0 or S1 in any form;
- S2 plaintext;
- free-form annotations or glosses;
- exact tag sets for an individual artifact;
- raw archive IDs, object keys, receipt IDs, or delivery IDs;
- salts or DEKs;
- exact real-item count when it weakens the anonymity set;
- user, account, session, device, wallet, IP, provider, or network identifiers;
- exact ingress, mix, archive, proof, or transaction time;
- input- or output-derived stable identifiers.

Private witness may contain only the post-mix data needed for the exact predicate:

- canonical permitted S2 record commitments or structured metadata;
- random per-leaf blinders generated after mixing;
- real/dummy flags;
- controlled annotation IDs;
- signed annotation attestations;
- Merkle paths and deterministic state-transition data.

The V1 program may prove:

- canonical structured-record encoding;
- commitment and root reconstruction;
- fixed-capacity padding and valid dummy encoding;
- each real record has exactly one permitted annotation record where required;
- all tag IDs belong to the pinned controlled taxonomy;
- all enum and range fields are allowed;
- no duplicate blinded leaf exists within the batch;
- the real count satisfies the configured minimum without revealing the count;
- the declared old-to-new state transition is monotonic and deterministic;
- the proof is bound to this chain, contract, batch domain, program, schema, policy, and parameter set.

The V1 program must **not** parse or prove arbitrary natural-language truth or privacy. If proving full sanitized text would make the circuit, AIR, trace, or leakage model unsafe, prove its blinded commitment and the deterministic metadata relationship instead.

### 6.2 `ArchiveStatusTransitionStatementV1`

Purpose: prove that a declared archive-status root changed according to allowed monotonic transitions.

It may prove:

- `PENDING -> ACCEPTED`;
- `PENDING or ACCEPTED -> QUARANTINED`;
- `ACCEPTED or QUARANTINED -> REVOKED`;
- `REVOKED -> CRYPTO_ERASURE_RECORDED`;
- root reconstruction and non-duplication.

It cannot prove that every key copy was destroyed. `CRYPTO_ERASURE_RECORDED` means that the configured service produced and recorded the declared erasure evidence under its policy. Name it honestly.

### 6.3 `DrilAdmissionPolicyStatementV1`

Purpose: prove deterministic structural admission into a DRIL snapshot—not semantic correctness and not canonical Regular Exchange admission.

It may prove:

- source records were eligible, accepted S2-derived annotations under the pinned policy;
- cohort and recurrence thresholds were applied correctly;
- exact duplicate records were not double weighted;
- aggregation arithmetic and watermarks are deterministic;
- every candidate and edge has the required typed provenance-class field;
- disallowed free-form or identifying tag fields are absent from the canonical structured input;
- prior and next DRIL snapshot roots are correctly related;
- snapshot manifest, schema, taxonomy, policy, and ontology-runtime hashes are bound.

It cannot prove:

- that a gloss is philosophically adequate;
- that a proposed rhizomic edge is insightful;
- that multiple artifacts represent independent people;
- that the candidate should enter the canonical ontology.

### 6.4 Optional `ReleaseManifestBuildStatementV1`

Evaluate this only after the other statements. OCL may prove deterministic construction of a release manifest from declared hashes. It cannot prove that tests truly ran or that the source is correct unless those operations are encoded. OCL may remain a signed attestation ledger if a STARK adds no meaningful assurance.

Never share proof registries, contracts, credentials, chain domains, statement nonces, or replay domains between UOL and OCL.

## 7. Proof lifecycle and persistence

Create an idempotent proof-attempt state machine:

```text
NOT_REQUESTED
  -> QUEUED
  -> WITNESS_BUILDING
  -> PROVING
  -> PROOF_CREATED
  -> NATIVE_VERIFIED
  -> DIFFERENTIAL_VERIFIED
  -> EVM_VERIFIED
  -> SUBMISSION_PENDING
  -> CHAIN_FINALIZED

Any nonfinal state
  -> RETRYABLE_FAILURE
  -> PERMANENT_FAILURE
  -> QUARANTINED_PROOF_ARTIFACT
  -> SUPERSEDED
```

Persist content-free attempt metadata, exact policy IDs, program and parameter hashes, input commitment roots, proof digest, verifier results, resource measurements, error class, and retry count. Do not persist witness plaintext longer than necessary.

Proof witnesses and execution traces are sensitive even when based on S2. Store them only in a dedicated local temporary root outside synchronized folders; use restrictive permissions; bound size and lifetime; remove them after the required verification and diagnostic window. Do not claim secure erasure from SSD, swap, crash dumps, or VM snapshots unless verified.

## 8. Prover, verifier, and contract boundary

The first safe topology is:

```text
post-mix permitted batch records
        |
        v
local deterministic statement builder
        |
        v
sandboxed local STARK prover
        |
        +--> proof + content-free public inputs + manifest
        |
        v
independent native verifier
        |
        v
differential verifier / test implementation
        |
        v
versioned EVM verifier adapter on UOL, if viable
        |
        v
OutputBatchRegistry state transition
```

The local prover must:

- run as a least-privilege process;
- have no S0 or S1 access;
- have no Dropbox, OpenAI, owner-shell, or canonical-ontology write credentials;
- receive a closed, versioned input schema;
- have CPU, memory, temporary-disk, time, and concurrency limits;
- pin the exact program and parameters;
- produce a signed, content-free proof manifest;
- support deterministic retry or idempotent deduplication;
- never silently enter a no-proof development mode.

The verifier path must reject:

- unknown programs;
- unknown or revoked parameter sets;
- wrong chain or contract domain;
- noncanonical public-input serialization;
- stale policy versions;
- mismatched roots;
- oversized or truncated proofs;
- unsupported wrappers;
- a direct-STARK claim backed by a SNARK wrapper;
- any proof whose zero-knowledge mode is not adequate for its witness class.

Add separate, immutable, versioned registries on UOL and OCL, using repository naming conventions equivalent to:

- `StarkProofPolicyRegistry`;
- `IStarkVerifierAdapter`;
- `ProofProgramRegistry`;
- `ProofParameterRegistry`.

Bind each active policy to:

- exact upstream dependency release or commit;
- verifier binary and deployed bytecode hash;
- program, AIR, or image hash;
- public-input-schema hash;
- parameter-set hash;
- hash and channel suite;
- soundness claim;
- zero-knowledge status;
- wrapper mode;
- activation and revocation state.

`OutputBatchRegistry` may add a versioned entry point conceptually equivalent to:

```solidity
registerBatchWithProof(batchMetadata, publicInputs, proof)
```

The entry point must bind the proof to the exact active policy and verify it before recording a proof-required transition. Store the batch roots, policy ID, and proof/public-input digest. Proof bytes do not need to be stored or emitted, but calldata is still visible to ledger participants and backups; therefore proof bytes and public inputs must be privacy-safe.

Do not silently fall back from on-chain to off-chain verification. If only native/off-chain verification is viable, label the result `OFFCHAIN_STARK_ATTESTED`, retain `AUDIT_ONLY`, and do not claim UOL contract enforcement.

## 9. The STARK boundary begins after S2 and after mixing

The STARK must not prove the S0/S1-to-S2 sanitization or declassification transformation.

Proving that transformation would normally require a durable public or private relation to the raw input—a hash, commitment, witness, or retained mapping. That would create precisely the input bridge prohibited by Sacred Input.

The proof domain begins only after:

1. S2 exists on the client;
2. local privacy checks have completed;
3. the user has approved publication;
4. the publication envelope has crossed the independent mix boundary;
5. the owner has performed S2-only validation;
6. the record has been assigned a new post-mix commitment domain.

The proof may establish deterministic handling of post-mix S2-derived commitments. It must not attest:

- prompt/output correspondence;
- that a hidden prompt was correctly sanitized;
- that an input existed;
- that user consent was authentic;
- that the owner could reconstruct the transformation.

Client-side privacy checks remain local assertions. Owner-side validation sees only S2. Neither is converted into an input commitment.

## 10. Zero-knowledge is a separate deployment gate

Represent proof privacy with two distinct execution classes:

- `STARK_INTEGRITY_ONLY`: permitted only for synthetic fixtures, already public blinded commitments, or witnesses that contain nothing more sensitive than the approved public disclosure. Never describe this as zero-knowledge.
- `ZK_STARK`: permitted for a private S2-derived witness only after the exact implementation has a documented zero-knowledge mode, witness-leakage regression tests, secure randomness handling, and an external specialist review recorded in the proof policy.

Do not infer zero knowledge from the word STARK, from transparent setup, from a library name, or from successful verification.

Until `ZK_STARK` is approved:

- do not use live S2 text as a witness;
- use synthetic fixtures or content-free blinded-record structures;
- keep `STARK_PROOF_MODE=AUDIT_ONLY`;
- do not put proof bytes generated from sensitive witnesses into EVM calldata, logs, storage, bulletins, CI artifacts, or support bundles.

The zero-knowledge review must address at least:

- witness masking and randomization;
- transcript leakage;
- public-input inference;
- fixed-capacity and dummy distinguishability;
- proof-size and timing side channels;
- repeated-proof linkability;
- random-number generation and reuse;
- Fiat-Shamir channel construction;
- prover crash artifacts;
- serialization;
- library-specific caveats;
- statistical comparison tests;
- the exact formal or documented security definition the implementation claims.

## 11. Proof-system selection is a gated engineering decision

Do not select a proof system because its README contains the words STARK, zero knowledge, production, or EVM. Produce an ADR and evidence matrix comparing maintained candidates against the actual requirements.

At minimum evaluate:

- Stwo and its application/Cairo layers;
- Stone as a reference or legacy implementation;
- Winterfell as a research comparison;
- a maintained zkVM candidate only if its settlement proof is characterized exactly;
- direct STARK verification used by SHARP/Starknet as feasibility evidence, not as code to copy wholesale;
- a repository-native narrow AIR/program if maintained libraries can support it safely;
- the signed transparency-log fallback.

Evaluate each candidate for:

| Dimension | Required evidence |
|---|---|
| Directness | Is the final accepted proof a direct STARK or wrapped by a SNARK? |
| Setup | Is any trusted ceremony or toxic-waste assumption introduced? |
| Zero knowledge | Is it supported for the exact program and enabled by default, optionally, or not at all? |
| Soundness | What exact classical and post-quantum-oriented target is claimed under which parameters? |
| EVM/Besu verification | Is a maintained verifier available, and what exact contract/code path is used? |
| Apple Silicon | Can the prover and native verifier run on the actual owner Mac? |
| Linux/container support | Is a pinned container path viable without hidden remote proving? |
| Audit status | What has been externally reviewed, and does that review cover the custom program? |
| License | Is the license compatible with this repository and distribution model? |
| Reproducibility | Can the prover, verifier, program, and bytecode be independently rebuilt? |
| Performance | Proving time, peak RAM, disk, proof size, native verification, calldata, EVM gas, and block time. |
| Maintenance | Release cadence, security policy, open issues, and upgrade path. |
| Privacy | Does the proof or wrapper reveal or permanently publish witness-derived data? |
| Budget | Does it require paid remote proving, GPUs, or recurring infrastructure? |

Known constraints must remain explicit:

- a documented “production” use in another system does not establish fitness for this custom privacy program;
- Stone is Linux-oriented and must not be assumed to fit the Mac directly;
- Winterfell identifies itself as unaudited research and does not currently provide perfect zero knowledge;
- a zkVM may generate STARKs internally while its EVM verifier accepts a Groth16 outer receipt;
- a wrapped SNARK mode is not equivalent to the direct transparent long-horizon path;
- direct Solidity STARK verification is feasible in principle but may be too large or expensive for this custom private Besu configuration.

If no maintained candidate simultaneously satisfies audited zero knowledge, direct transparent STARK verification, local resource limits, and EVM compatibility, do not fabricate one. Deliver the adapter, ADR, fixtures, benchmarks, and truthful blocker. Preserve the direct-STARK objective for a versioned successor.

## 12. Security parameters, domain separation, and soundness

Never use library test parameters in a live or archival proof policy.

Every proof policy must pin and checksum:

- finite field;
- trace layout and maximum trace length;
- extension field, if any;
- FRI folding and blowup factors;
- query count;
- grinding factor;
- Merkle/hash function;
- Fiat-Shamir channel and transcript encoding;
- commitment arity;
- leaf and node encodings;
- dummy-record encoding;
- public-input encoding and order;
- canonical byte representation;
- statement and program version;
- verifier implementation;
- claimed soundness calculation;
- maximum proof, trace, and calldata size.

Use explicit domain separation for at least:

- UOL versus OCL;
- artifact commitment versus dummy leaf;
- annotation commitment versus artifact commitment;
- archive manifest versus proof manifest;
- batch root versus status root;
- DRIL snapshot versus canonical Regular Exchange release;
- proof statement versions;
- chain and contract replay protection;
- user receipt versus owner receipt;
- deletion capability versus artifact commitment.

Set a long-horizon owner-approved target only after a proof-system-specific soundness analysis. Do not derive “128-bit post-quantum security” mechanically from a 256-bit digest. FRI, list decoding, Fiat-Shamir, grinding, collision/preimage properties, and quantum-query effects all contribute.

Any change in parameters creates a new immutable `ProofParameterSetId`. Never mutate the meaning of an existing ID.

## 13. Cryptographic agility and the real post-quantum boundary

Create a machine-readable cryptographic-agility matrix. For every surface record:

- current primitive and library;
- key or digest size;
- purpose;
- data lifetime;
- classical security claim;
- post-quantum status;
- harvest-now/decrypt-later exposure;
- whether STARK protects it;
- replacement interface;
- rotation and migration plan;
- backward-verification requirement;
- blocker and owner decision.

Inventory at least:

1. STARK hash, FRI, Fiat-Shamir, field, and transcript;
2. artifact and annotation Merkle commitments;
3. EVM Keccak and contract addressing;
4. Besu transaction signatures and QBFT validator seals;
5. EOA, EIP-712, oracle, witness, bulletin, and tree-head signatures;
6. TLS and OHTTP HPKE;
7. client-package and corpus-package signatures;
8. archive encryption, DEK wrapping, and KEK custody;
9. database and backup encryption;
10. owner release and Git/build attestations;
11. Dropbox, OpenAI, Netlify, and Supabase transport and credentials;
12. SSH, Keychain, and local administrative credentials.

A STARK does not replace encryption, signatures, authenticated transport, key management, or consensus.

Prepare a separate post-quantum migration ADR using standardized primitives and maintained libraries. Evaluate:

- ML-KEM for future hybrid key establishment or archive-key wrapping;
- ML-DSA and SLH-DSA for dual-signed long-lived checkpoints and release manifests.

For the prototype, a useful bounded step is to evaluate dual archival attestations outside the EVM:

```text
current operational signature
    +
NIST-standard post-quantum signature
    over the same versioned UOL/OCL checkpoint or release manifest
```

This creates a separately verifiable long-lived checkpoint trail. It does not retrofit PQ security into QBFT consensus. Contract-side PQ verification is a later ADR and benchmark, not an assumption.

If archive confidentiality must resist harvest-now/decrypt-later risk, evaluate hybrid classical-plus-ML-KEM wrapping separately. Do not claim that a STARK encrypts stored artifacts.

## 14. Anonymous origin and browser isolation

The authenticated cloud portal and the anonymous publication boundary must use distinct origins or an equivalently strong, tested isolation boundary. Same-origin browser requests can attach cookies and service-worker state even when application code did not intend correlation.

For anonymous publication require:

- `credentials: omit` or the framework-equivalent enforced and tested;
- no cookies or account bearer tokens;
- no CSRF token tied to a member session;
- no profile-derived headers;
- no redirects through authenticated routes;
- no shared client analytics;
- no shared service-worker cache namespace;
- separate CSP and `connect-src` policy;
- generic immutable versioned asset URLs;
- no user query strings in package/config fetches;
- no stable browser storage identity;
- no branch-preview or deploy-preview anonymous ingress;
- a Playwright test executed while signed in that proves no authenticated context crosses.

Netlify or any CDN necessarily sees package/config download IP and time. Include those platform logs and correlation possibilities in the privacy inventory and disclosure. Do not imply that OHTTP hides ordinary web-page or asset-fetch metadata.

## 15. Supabase mailbox permission boundary

If the mailbox uses Supabase, it must be a private server-side relay component, not a user-facing Supabase feature.

Require:

- private schema and private bucket;
- no public listing or object URL;
- no `anon` or normal `authenticated` role access;
- no Realtime subscription;
- no CDN delivery;
- no browser service key;
- no user cookie or profile token;
- distinct least-privilege mixer-write and owner-claim capabilities;
- mixer cannot read, list unrelated objects, claim, or delete;
- owner bridge cannot upload as a mixer;
- random fixed-shape object keys, never timestamps or user data;
- exact RLS, GRANT, storage-policy, and RPC tests;
- Supabase security advisors reviewed after provisioning;
- platform log and retention limitations documented.

Do not assume that distributing one unrestricted Supabase `service_role` key creates role separation. If the platform cannot express the required capabilities safely, place the mailbox behind narrow server-side routines or select another implementation.

Netlify must not proxy, decrypt, inspect, or log publication artifacts or mailbox containers.

## 16. Publication, owner validation, and untrusted-content safety

S2 remains untrusted content after sanitization. The owner gateway and UI must not treat it as instructions.

Use a closed owner-validation state machine:

```text
DECRYPTED_EPHEMERAL
  -> VALIDATED_ACCEPT
  -> REJECT_PURGE
  -> MANUAL_QUARANTINE_ENCRYPTED
```

`MANUAL_QUARANTINE_ENCRYPTED` must have a short maximum TTL, isolated encryption, a reason code, no annotation, no proof, no index contribution, no backup unless expressly approved, and an owner resolution path. The owner has already seen S2 at this stage; no later mixing claim can undo that fact.

Render S2 inertly:

- escape HTML and Markdown by default;
- no scripts, iframes, active media, executable attachments, or file payloads;
- disable or safely mediate links;
- no Quick Look, Spotlight, thumbnails, or plaintext temp files;
- no clipboard or download by default in the owner UI;
- no cloud projection of S2/S3;
- protect local owner routes with existing owner auth and CSRF controls;
- use loopback/local-owner access and `Cache-Control: no-store` for content-bearing routes;
- maintain content-free access auditing.

The annotation worker must treat artifact text as data:

- fixed system instruction and separate data channel;
- no tools, shell, network, filesystem, or arbitrary retrieval;
- strict output schema and controlled-tag allowlist;
- bounded tokens, time, retries, and output size;
- prompt-injection fixtures;
- never sign a malformed or unreviewed payload;
- no authority to change DRIL or canonical Regular Exchange state directly.

## 17. Per-artifact encryption and deletion capability

Persisted S3 must use a separate DEK per artifact. A whole-batch DEK cannot support scoped erasure without re-encrypting every remaining artifact.

Use separate concepts:

- ephemeral batch-delivery key for the mailbox container;
- per-artifact archive DEK;
- archive KEK or wrapping service;
- content-free batch commitment.

The base architecture does not yet establish anonymous user-initiated withdrawal. Do not invent an identity-based deletion path and do not promise deletion-on-demand before one exists.

Choose and document one V1 policy:

1. `OWNER_MODERATION_ONLY`: only owner moderation can revoke/erase; the publication consent explicitly says anonymous user withdrawal is unavailable; or
2. `ARTIFACT_SCOPED_REVOCATION_CAPABILITY`: after S2 approval, the client generates a random, one-use capability stored only in the local encrypted receipt; only a domain-separated commitment enters the owner-encrypted envelope; later presentation through the anonymous transport authorizes an artifact-scoped request without identifying the person.

If option 2 is implemented:

- the capability is generated after S2 and never derived from S0/S1;
- it is not a user ID or reusable wallet;
- presentation intentionally identifies the artifact, not the person;
- it is replay-protected;
- its request is mixed or coarsely batched;
- it updates the per-artifact status tree without revealing an individual timing edge;
- it removes the artifact from retrieval and DRIL eligibility;
- backups apply erasure tombstones before reopening after restore;
- immutable past commitments remain and are labeled revoked/erasure-recorded.

## 18. Separate batch finality from artifact disposition

Do not conflate batch-wide status with per-artifact moderation.

Define two state structures:

### Batch lifecycle

```text
DRAFT -> PADDED -> PROVED -> SUBMITTED -> FINALIZED
                           \-> REJECTED
FINALIZED -> CATASTROPHICALLY_QUARANTINED
```

Batch-wide quarantine is reserved for proof-policy failure, key compromise, corrupt manifest, or another batch-wide incident.

### Artifact disposition tree

Each artifact has a hidden leaf in a versioned ordered or sparse status tree:

```text
PENDING -> ACCEPTED -> QUARANTINED -> REVOKED -> CRYPTO_ERASURE_RECORDED
```

Artifact updates must be padded and coarsely batched. Public records expose only the old and new status roots and policy version, not which leaf changed or when an individual request arrived.

Define leaf schema, commitment domain, update authorization, cadence, proof statement, bulletin exposure, and recovery behavior.

## 19. OCL attests owner releases; it does not govern the owner

Owner sovereignty remains primary. OCL provides append-only evidence of a release; it must not become a transcendental permission node.

Select one explicit outage policy in an ADR. The recommended default is:

- owner may create and locally activate an approved canonical release while OCL is unavailable;
- release state is `ATTESTATION_PENDING`;
- public distribution or cloud-member activation may be held until attested if that is the chosen safety boundary;
- the outbox submits the release manifest when OCL recovers;
- UI and provenance never call it OCL-attested before finality.

The alternative—failing closed on every canonical release while OCL is down—must be justified operationally. In either case, the owner remains the only canonical decision-maker.

## 20. Version negotiation and downgrade resistance

Create one compatibility registry covering:

- S2 artifact schema;
- canonical encoding;
- controlled taxonomy;
- annotation schema/model/policy;
- transport envelope;
- OHTTP/HPKE suite;
- owner delivery epoch;
- mailbox container;
- user and owner receipts;
- artifact, annotation, batch, and status commitments;
- archive manifest and encryption suite;
- STARK proof system, program, parameters, and public inputs;
- UOL/OCL chain and contract versions;
- bulletin and signed tree-head format;
- DRIL snapshot;
- canonical Regular Exchange release;
- client runtime, model, corpus, and index package.

Reject unknown, revoked, mismatched, or downgraded combinations. Pin the complete version set at task start. Do not silently update a service worker, model, corpus, sanitizer, proof program, or taxonomy in the middle of a user operation.

Preserve the ability to verify old receipts and proofs after a forward migration. A verifier revocation stops new acceptance; it does not make historical bytes unverifiable.

### 20.1 Required role and capability matrix

Implement a least-privilege matrix in code and documentation. No service may silently accumulate ingress identity, artifact decryption, archive access, proof administration, and canonical release authority.

| Role | May access | Must never access or do |
|---|---|---|
| Sacred client runtime | S0, S1, local packages, user-approved S2 | Owner credentials, private Corpus-18 in Sacred mode, ledger keys, automatic publication |
| Authenticated member portal | Account-scoped settings and disclosed profile data | Anonymous publication credentials, S0/S1, owner archive, canonical controls |
| Independent relay | Source network metadata and opaque OHTTP envelope | Plaintext, owner keys, mixer/decrypt/admin logs shared with owner |
| Independent mixer | Opaque owner-encrypted envelopes and batching metadata | S0/S1/S2 plaintext, source IP, owner archive or ledger-admin keys |
| Mailbox | Signed encrypted delivery containers | Browser/user access, plaintext, public listing, analytics |
| Outbound owner bridge | Claim lease, encrypted container, coarse health | Source IP, authenticated portal identity, arbitrary cloud write/admin |
| Owner validation gate | Ephemeral S2 and closed policy | S0/S1, shell execution from S2, canonical mutation |
| Archive writer | Accepted S2, per-artifact DEK service, manifest | Relay logs, S0/S1, chain admin, AI tools |
| Annotation worker | Accepted S2 or approved derivative plus controlled taxonomy | Tools, network, filesystem, S0/S1, contract/canonical authority |
| STARK prover | Post-mix closed witness and pinned program | S0/S1, Dropbox/OpenAI/shell, archive KEK, contract admin |
| Native/EVM verifier | Proof and privacy-safe public inputs | Private witness, S2 plaintext, policy mutation |
| UOL committer | Finalized proof result and batch commitments | Artifact plaintext, OCL authority, verifier substitution |
| OCL releaser | Owner-approved release manifest | UOL state reads/keys, user artifacts, canonical decision-making on its own |
| Owner reviewer | Local S2/S3 review, DRIL proposals, canonical release controls | Source identity that the anonymity design excludes; false proof/privacy claims |
| Observability service | Allowlisted low-cardinality counters | Content, identifiers, exact times, high-cardinality metadata |
| Backup/restore service | Encrypted versioned sets and tombstones | Serving restored content before reconciliation; bypassing erasure state |

Enforce role separation with distinct process identities, database roles, bucket policies, keys, queues, and tests—not only TypeScript interfaces. If local prototyping co-locates roles, label the collapsed trust boundary and keep the production claim disabled.

### 20.2 Required failure matrix

Codify and test at least these fail-open/fail-closed choices:

| Failure | Required behavior |
|---|---|
| Owner Mac offline | Sacred cached generation may continue; bounded encrypted publication queue only while config/TTL/capacity remain valid; no processing claim. |
| Relay or mixer unavailable | Publication paused or locally retained only by explicit user choice; never bypass anonymity roles. |
| Mailbox full/expired | Reject generically before user loses control; do not accept and silently discard. |
| Ingress/delivery configuration expired | Fail closed; no downgrade to old key or direct owner route. |
| Archive path unsafe/full | Stop acceptance before mailbox ACK; protect accepted owner application workloads. |
| Annotation unavailable | Artifact may remain accepted/archive-only; no tags, DRIL eligibility, or false annotation status. |
| STARK prover unavailable | Queue within bounds in `AUDIT_ONLY`; in `REQUIRED`, no UOL acceptance/finality. |
| Native/EVM verifier disagreement | Quarantine proof metadata, halt affected policy, no ledger state transition. |
| UOL unavailable | Archive/journal may hold bounded `LEDGER_PENDING`; no UOL-final receipt. |
| OCL unavailable | Owner release follows explicit `ATTESTATION_PENDING` policy; never report attested. |
| Bulletin unavailable | Preserve finalized outbox and retry; receipt reports chain finality without bulletin availability only if verifier supports it. |
| Clock skew/rollback | Reject unsafe epochs/configs; enter owner-review recovery state without exposing exact times. |
| Validator/key compromise | Halt writer, revoke policy/key, preserve old verification, deploy/version forward. |
| Backup corruption | Restore remains read-only and unavailable until integrity and tombstone reconciliation pass. |

## 21. Resource and performance truth

Benchmark on the actual owner Mac while the existing web app, worker, PostgreSQL, Redis, browser, corpus retrieval, and representative local inference workload are active.

Compare:

1. existing no-proof baseline;
2. direct STARK proof;
3. any explicitly labeled wrapped proof considered for comparison;
4. native verification;
5. EVM/Besu verification;
6. failure and retry.

Measure:

- batch capacity and real-item range;
- end-to-end latency;
- proof time;
- CPU utilization and thermal behavior;
- peak resident memory;
- temporary and persistent disk;
- proof bytes;
- native verifier time;
- EVM calldata bytes;
- gas and block execution time;
- chain growth;
- retry cost;
- impact on Corpus, Chat, Synthesize, Dropbox sync, and Phase 6B bridge latency;
- performance after power loss and restart.

Use hard service resource reservations and limits. Under pressure, pause or shed the experimental ledger/prover path before destabilizing the accepted owner application. Define disk low/high watermarks and cleanup behavior.

Eight Besu validator processes, two chains, local AI, proof generation, and the rest of the application cannot be presumed to coexist. Use the smallest non-BFT local development topology that tests the interface, while preserving the four-independent-fault-domain requirement as a separate production claim gate.

No benchmark result may weaken privacy, proof soundness, or corpus integrity merely to meet latency.

## 22. Required ADR additions

In addition to prior ADRs, create or amend these decisions before security-sensitive implementation:

1. STARK statement semantics and explicit non-guarantees;
2. direct STARK versus wrapped proof boundary;
3. proof-system and framework selection;
4. zero-knowledge deployment gate;
5. proof parameters and soundness target;
6. native and EVM verifier architecture;
7. immutable verifier versioning and revocation;
8. proof witness retention and crash handling;
9. post-quantum scope and cryptographic-agility roadmap;
10. anonymous origin versus authenticated portal isolation;
11. mailbox lease, acknowledgment, TTL, and owner-offline protocol;
12. end-to-end outbox/saga and reconciliation;
13. per-artifact DEK and erasure/backup policy;
14. anonymous artifact-scoped withdrawal or explicit lack thereof;
15. batch finality versus per-artifact disposition tree;
16. OCL outage and owner-release semantics;
17. client/package trust and rollback resistance;
18. runtime storage roots and synchronized-folder exclusion;
19. anonymous abuse limits and capacity model;
20. production cost and independent-role feasibility.

Each ADR must identify confirmed repository fact, inference, recommendation, unresolved question, decision, rejected alternatives, privacy consequence, security consequence, cost, migration, rollback, and production claim impact.

## 23. Delivery sequence

Use the following additive sequence. Do not jump from a research library spike to live sensitive data.

### S0 — Immediate read-only extension

- verify the exact two preceding prompt/addendum hashes;
- classify current task state;
- merge this gap register into the active audit;
- map cryptographic primitives and version surfaces;
- identify contract/schema freeze points;
- identify overlapping files and agents;
- produce the proof-framework evidence matrix;
- propose the narrowest integration point.

### S1 — Safe checkpoint and interface reservation

- preserve a recoverable commit or snapshot;
- add disabled feature flags;
- add proof-policy types, IDs, and compatibility fields;
- add state-machine definitions and database constraints;
- add no-op adapters where needed;
- keep existing runtime behavior unchanged;
- run the canonical baseline suite.

### S2 — Synthetic direct-STARK spike

- use synthetic/public fixtures only;
- implement the smallest `ArtifactBatchPolicyStatementV1` subset;
- generate and natively verify a proof;
- pin all dependencies and parameters;
- capture proof manifest, SBOM, licenses, and resource measurements;
- test malformed and replayed proofs;
- do not use S2 or deploy contracts.

### S3 — Differential and EVM feasibility

- verify with an independent/native path;
- build or integrate the exact EVM verifier adapter;
- deploy only to isolated local UOL test chain;
- test contract-domain and policy binding;
- benchmark gas, block limits, bytecode, and wall time;
- remain `AUDIT_ONLY`;
- reject silent wrapper substitution.

### S4 — Zero-knowledge qualification

- define the witness precisely;
- enable the framework's actual ZK construction;
- run leakage and side-channel regressions;
- obtain specialist review or record the blocker;
- only then permit post-mix S2-derived private witnesses in isolated local testing.

### S5 — Operational integration

- integrate mailbox/outbox/archive/proof/UOL state machines;
- add reconciliation and crash recovery;
- add per-artifact DEKs;
- add limits and circuit breakers;
- add owner UI visibility without cloud S2 projection;
- test power loss, disk pressure, chain outage, and duplicate delivery.

### S6 — DRIL proof binding

- prove deterministic structural aggregation only;
- bind annotation root and snapshot manifest;
- retain semantic judgment as AI proposal plus owner review;
- preserve anti-feedback and no-self-canonization controls.

### S7 — Crypto-agility prototype

- generate the inventory;
- prototype dual-signed content-free checkpoints with maintained standardized PQ libraries if feasible;
- do not replace Besu consensus or production transport;
- test backward verification and key rotation.

### S8 — Production-readiness ruling

Produce a decision, not an automatic deployment. `REQUIRED` and anonymous production remain locked until every privacy, ZK, operator-independence, cost, legal, recovery, and external-review gate is satisfied.

### 23.1 Feature dependency graph

Represent and validate the dependency graph rather than permitting arbitrary booleans. At minimum:

```text
PRODUCTION_ANONYMOUS_PUBLICATION
  requires INDEPENDENT_RELAY_APPROVED
  requires INDEPENDENT_MIXER_APPROVED
  requires MAILBOX_PERMISSION_MATRIX_VERIFIED
  requires OWNER_OFFLINE_WINDOWS_VERIFIED
  requires PUBLICATION_POLICY_APPROVED
  requires LEGAL_PRIVACY_REVIEW_RECORDED
  requires COST_CAP_VERIFIED

STARK_PROOF_MODE=REQUIRED
  requires DIRECT_STARK_POLICY_ACTIVE
  requires NATIVE_EVM_DIFFERENTIAL_VERIFICATION_GREEN
  requires PROOF_RESOURCE_GATE_GREEN
  requires ZERO_KNOWLEDGE_APPROVED when witness is sensitive

DRIL_PROOF_REQUIRED
  requires STARK_PROOF_MODE=REQUIRED
  requires DRIL_ADMISSION_PROGRAM_ACTIVE
  requires DRIL_ANTI_FEEDBACK_TESTS_GREEN
```

Impossible or incomplete combinations must fail startup and remain disabled in UI. The default is:

```text
PRODUCTION_ANONYMOUS_PUBLICATION=false
STARK_PROOF_MODE=DISABLED
DRIL_PROOF_REQUIRED=false
```

### 23.2 CI, release, and deployment evidence

Separate portable PR checks from owner-Mac-only integration gates. Use generated test keys and synthetic fixtures only; never expose production secrets to untrusted pull-request jobs.

Require:

- frozen-lock installation;
- formatting, lint, strict type checks, unit/integration/E2E tests;
- deterministic client, proof-program, contract, and verifier builds;
- pinned container and dependency digests;
- contract source/bytecode manifest;
- SBOM, license, secret, provenance, vulnerability, SAST/DAST, and contract checks;
- additive migration apply/idempotency/failure/forward-repair tests on disposable PostgreSQL;
- Supabase GRANT/RLS/Storage tests and advisor review;
- Netlify production-context headers/routes test;
- deploy-preview and branch-preview anonymous routes disabled;
- macOS Keychain, local model, Besu, packet, power-loss, and resource gates run on the owner Mac;
- every skipped gate reported as incomplete;
- owner-controlled release signing only after CI;
- a production-readiness manifest before any deployment.

Rollback may halt writers and activate an earlier application version, but it must preserve verification of immutable old contracts, proofs, bulletins, and receipts. Never rewrite or delete chain history.

## 24. Required adversarial tests

Add these tests to the earlier suites. A skipped test is not a pass.

### Proof correctness and binding

- known-answer valid proof;
- malformed, truncated, oversized, and bit-flipped proof;
- wrong program/AIR/image hash;
- wrong verifier bytecode;
- wrong public-input schema;
- wrong policy, taxonomy, annotation model, or canonical encoding;
- wrong hash/channel/parameter set;
- wrong chain, contract, batch, coarse epoch, or old/new root;
- reordered or duplicate leaves;
- invalid dummy encoding;
- real/dummy distinguishability regression;
- replay across batch, chain, contract, UOL/OCL, program, or version;
- stale, revoked, superseded, or substituted verifier;
- downgrade from `DIRECT_STARK` to `STARK_WRAPPED_SNARK`;
- `STARK_INTEGRITY_ONLY` represented as `ZK_STARK`;
- native/EVM differential acceptance mismatch;
- Fiat-Shamir and domain-separation mutation;
- malicious prover and noncanonical serialization;
- fuzz, invariant, and property tests.

### Privacy and leakage

- scan proof, public inputs, calldata, events, storage, logs, traces, DB, CI artifacts, crash outputs, and bulletins for S0/S1/S2;
- compare transcripts for witness leakage and repeated-proof linkability;
- proof-size and timing correlation simulation;
- dummy and exact-count leakage;
- signed-in portal browser anonymous submission with zero credential crossover;
- CDN/package/config fetch correlation review;
- no persistent raw witness after expiry;
- no input commitment introduced by proof code;
- no per-artifact public transaction.

### State, delivery, and recovery

- crash at every mailbox/archive/journal/proof/UOL/bulletin transition;
- lease expiry and redelivery;
- duplicate delivery produces one logical effect and no duplicate AI bill;
- Mac sleeps beyond every supported interval;
- delivery-key rotation with backlog;
- mailbox full and expired;
- disk full and low-watermark breaker;
- archive durable but UOL down;
- UOL finalized but bulletin down;
- proof produced but verifier or chain down;
- chain stall, quorum loss, validator loss, and network partition;
- backup restore in read-only mode;
- tombstone replay before object/index access;
- erased key/content does not reappear;
- orphan reconciliation;
- OCL outage and `ATTESTATION_PENDING` release.

### Content, AI, and index

- S2 prompt injection treated as inert data;
- HTML/Markdown/script/link payload renders inertly;
- annotation worker has no tools/network/filesystem;
- malformed tag/gloss output cannot be signed;
- a valid proof cannot promote DRIL to canonical core;
- a valid proof cannot convert AI opinion into truth status;
- revoked artifact loses retrieval and DRIL eligibility;
- below-cohort content is purged, not indefinitely retained;
- semantic and cryptographic statuses remain distinct.

### Post-quantum and supply chain

- complete crypto inventory check;
- PQ and non-PQ surfaces labeled correctly;
- checkpoint dual-sign and verification, if implemented;
- rotation and backward verification;
- dependency pin and digest mismatch;
- reproducible build comparison;
- SBOM, license, secret, provenance, and vulnerability scans;
- no production parameter replaced by test parameter;
- no unaudited dependency counted as production-ready.

### Resource and denial of service

- proof CPU/RAM/time/disk limits;
- malformed-proof verifier exhaustion;
- oversized calldata/gas/block rejection;
- queue/backpressure behavior;
- no compression bomb;
- thermal and memory impact with accepted owner workflows active;
- cost kill switch;
- proof worker pause preserves Corpus/Chat/Dropbox/worker health.

## 25. Production and stop conditions

Stop and report rather than weaken the architecture if:

- the only viable EVM path is a SNARK wrapper but the requirement remains direct transparent STARK;
- the chosen proof implementation is not actually zero-knowledge for a sensitive witness;
- the proof requires any S0/S1 commitment or relation;
- proof or public inputs expose S2 or identifying metadata;
- the verifier cannot bind program, parameters, policy, chain, and contract exactly;
- the verifier exceeds measured Mac or Besu limits;
- proof generation destabilizes the accepted owner application;
- no maintained/audited-enough dependency can support the intended production claim;
- independent relay/mixer separation cannot be established;
- the cloud budget cannot support the stated roles without collapsing trust boundaries;
- key rotation cannot coexist with supported offline duration;
- backups can resurrect erased keys or content;
- authenticated portal state crosses anonymous publication;
- the owner station path is inside a synchronized folder;
- anonymous abuse cannot be bounded without stable tracking;
- the task cannot be integrated without colliding with active Phase 6B work;
- a claim would be stronger than the implementation evidence.

In all such cases, preserve the completed local application, leave feature flags off, provide evidence, and identify the smallest owner decision required.

## 26. Completion evidence and report format

Return one continuation report with these sections:

1. exact base prompt and first-addendum hashes;
2. current repository/task state and integration path;
3. preserved baseline and rollback point;
4. gap-disposition table for G01–G24;
5. updated trust-boundary and component diagram;
6. anonymous/authenticated origin separation proof;
7. closed state-machine tables;
8. cryptographic inventory and PQ boundary;
9. proof-system comparison and ADR decision;
10. exact proof statements, public inputs, private witnesses, and non-guarantees;
11. zero-knowledge qualification status;
12. implementation diff grouped by additive layer;
13. contract and verifier manifests;
14. key lifecycle and retention policy;
15. mailbox/outbox and reconciliation evidence;
16. test evidence with skipped tests reported as incomplete;
17. resource benchmarks on the actual Mac;
18. cost and quota worksheet;
19. migration and rollback evidence;
20. unresolved risks and production blockers;
21. exact Git status, commits, and files changed;
22. truthful completion status.

For every claim distinguish:

- `CONFIRMED_REPOSITORY_FACT`;
- `PRIMARY_SOURCE_FACT`;
- `MEASURED_RESULT`;
- `IMPLEMENTED_AND_TESTED`;
- `INFERENCE`;
- `RECOMMENDATION`;
- `UNRESOLVED`;
- `BLOCKED`.

Do not report `COMPLETE` merely because a proof verifies on a fixture. The correct status may be `ARCHITECTURE_RESERVED`, `AUDIT_ONLY_PROTOTYPE`, `ZERO_KNOWLEDGE_BLOCKED`, `EVM_VERIFICATION_BLOCKED`, or `PRODUCTION_BLOCKED`.

## 27. Acceptance criteria

This second addendum is satisfied at the first implementation milestone only when:

1. Correct earlier work was not restarted or overwritten.
2. Proof interfaces and compatibility identifiers exist behind disabled flags.
3. The STARK boundary begins after S2 and mixing; no S0/S1 relation exists.
4. Direct STARK and wrapped SNARK modes cannot be confused.
5. Zero-knowledge status is explicit and fail-closed for sensitive witnesses.
6. A synthetic direct-STARK statement can be generated and natively verified, or a truthful evidence-backed blocker is recorded.
7. Program, parameters, public-input schema, verifier, chain, and contract are version-bound.
8. The proof semantic statement and non-guarantees appear in code-facing docs and owner UI.
9. The application is described as STARK-backed/crypto-agile, not wholly quantum-resistant.
10. A complete cryptographic inventory and post-quantum roadmap exist.
11. Authenticated portal and anonymous publication contexts are demonstrably isolated.
12. Mailbox leasing, durable acknowledgment, redelivery, idempotency, and offline timing are closed.
13. Archive, journal, proof, UOL, bulletin, and DRIL transitions are recoverable and reconciled.
14. Persisted S3 uses per-artifact DEKs.
15. Retention, erasure, restore, and tombstone behavior are explicit and tested.
16. Batch finality and per-artifact disposition are separate.
17. Untrusted S2 cannot execute, render actively, or instruct the annotation worker.
18. OCL attests but does not usurp owner canonical authority.
19. Resource and cost results are measured rather than assumed.
20. No production traffic, sensitive witness, or `REQUIRED` mode is enabled without all later gates.

## 28. Authoritative research anchors

Codex must re-check maintained primary sources at implementation time and record access date, exact release/commit, and any changed caveats.

- Original STARK research, Ben-Sasson et al.: `https://eprint.iacr.org/2018/046.pdf`
- Vitalik Buterin, STARKs Part I: `https://vitalik.eth.limo/general/2017/11/09/starks_part_1.html`
- Vitalik Buterin, STARKs Part II: `https://vitalik.eth.limo/general/2017/11/22/starks_part_2.html`
- Stwo: `https://github.com/starkware-libs/stwo`
- Stwo Cairo and its security/ZK caveats: `https://github.com/starkware-libs/stwo-cairo`
- Stone prover: `https://github.com/starkware-libs/stone-prover`
- Winterfell: `https://github.com/facebook/winterfell`
- Starknet SHARP: `https://docs.starknet.io/learn/protocol/sharp`
- Besu QBFT: `https://docs.besu-eth.org/private-networks/how-to/configure/consensus/qbft`
- Ethereum calldata permanence and storage tradeoffs: `https://ethereum.org/developers/docs/data-availability/blockchain-data-storage-strategies/`
- Oblivious HTTP, RFC 9458: `https://www.rfc-editor.org/rfc/rfc9458.html`
- The Update Framework specification: `https://theupdateframework.github.io/specification/latest/`
- NIST FIPS 203, ML-KEM: `https://csrc.nist.gov/pubs/fips/203/final`
- NIST FIPS 204, ML-DSA: `https://csrc.nist.gov/pubs/fips/204/final`
- NIST FIPS 205, SLH-DSA: `https://csrc.nist.gov/pubs/fips/205/final`

These sources inform the architecture. They do not substitute for a review of the exact implementation, custom proof program, parameters, contracts, and deployment.

## 29. Final instruction to Codex

Read and bind this second addendum now. Continue the already queued task from its actual state. Preserve the DRIL addendum and every validated Phase 6B invariant.

Make the direct transparent STARK path fundamental at the interface and versioning level at the earliest safe checkpoint. Do not make an unaudited proof implementation fundamental to live data. Prove only closed deterministic post-mix predicates. Keep semantic judgment, privacy review, AI annotation, and owner canonization distinct.

Close the operational edges—identity separation, delivery leases, offline timing, idempotent outbox, key lifecycle, per-artifact erasure, state reconciliation, resource limits, and disaster recovery—before calling the architecture operational.

The desired long-horizon result is:

```text
S0 remains sacred and uncommitted.
S1 remains private.
S2 becomes publishable only by local approval.
The independent mix breaks the submission link.
The owner archives permitted S2 under per-artifact encryption.
AI proposes controlled annotations but cannot establish truth or canon.
A direct transparent ZK-STARK may prove deterministic batch and index policy execution.
UOL records only privacy-safe batch commitments and statuses.
DRIL grows as a noncanonical, retractable rhizomic sidecar.
Only the owner may revise the canonical Regular Exchange.
OCL attests those owner releases without governing them.
Every quantum-resistance claim remains scoped to the exact primitive actually migrated.
```

Begin with the state classification and read-only integration audit. Proceed at the first safe checkpoint. Do not deploy production infrastructure or enable live sensitive proofs under this addendum.
