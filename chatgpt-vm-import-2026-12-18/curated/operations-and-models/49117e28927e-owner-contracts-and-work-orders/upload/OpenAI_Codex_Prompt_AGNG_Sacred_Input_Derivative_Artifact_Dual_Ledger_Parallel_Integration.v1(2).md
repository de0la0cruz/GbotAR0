# OpenAI Codex continuation task: Sacred Input / Derivative Artifact / Dual-Ledger parallel integration for AG:NG

Prompt identity: `agng-sacred-input-derivative-artifact-dual-ledger-parallel-v1`

Task type: additive implementation workstream inside the existing application; continuation, not restart or replacement

Application: `• AntiGod_:_NotGod •` (`AG:NG`) Corpus Architect / Regular Exchange

Relationship to current work: begin read-only discovery immediately; begin code only at the first verified safe checkpoint after the in-flight Phase 6B work is recoverable

Required outcome: a feature-flagged, privacy-preserving archival-attestation subsystem that can accept only sanitized, user-approved derivative artifacts; commit artifact batch roots to the User Output Ledger (`UOL`) and owner-approved release manifests to the operationally separate Owner Change Ledger (`OCL`); annotate artifacts without access to raw input; and feed only aggregate, noncanonical candidates into a quarantined “What’s New” layer

## Executive instruction

You are OpenAI Codex operating inside the **same AG:NG repository, history, local owner application, Cloud Member Portal work, Regular Exchange ontology, databases, provider boundaries, and Phase 6B task context** already under development.

Do not restart the six-phase build. Do not recreate Phase 7. Do not replace Phase 6B. Do not create a second product, repository, owner backend, canonical ontology, retrieval pipeline, or cloud compute authority. Do not treat this prompt as proof that the current Phase 6B task has finished on disk. Inspect the actual repository and processes.

This is a parallel additive workstream. Its immediate action is a read-only audit. Its implementation action begins at the first safe checkpoint and proceeds in an isolated worktree from the accepted Phase 6B commit. It must never edit files that another active agent or process is rewriting.

The owner’s revised privacy resolution is constitutional:

```text
Input is sacred.
Raw output is private.
Only a sanitized, user-approved derivative output may become an artifact.
The owner may inspect that artifact only after an unlinkability boundary.
The ledger attests to batches of artifacts; it does not acquire the person.
```

This supersedes any earlier idea of recording prompts, input hashes, input tokens, pre-declassification input-derived tags, raw model output, universal owner decryption, or one blockchain transaction per exchange.

The requested “Bitcoin + Ethereum + Solana hybrid” is to be implemented as a **property hybrid, not a consensus-code hybrid**:

- Bitcoin-derived chronological commitments, previous-root linkage, Merkle inclusion proofs, and independent witnessing;
- Ethereum-derived deterministic registries, signatures, roles, and monotonic state transitions;
- Solana-derived application-layer batching, explicit ordering, conflict-aware scheduling, and bounded parallel preprocessing;
- no merged Bitcoin/Ethereum/Solana consensus;
- no custom proof of work, proof of stake, proof of history, validator client, virtual machine, or token economy.

The exact technical name in code and documentation should be:

> Privacy-preserving, EVM-compatible archival attestation system with Bitcoin-derived batch commitments and high-throughput application-layer processing.

Do not market it as a new Ethereum–Solana blockchain.

### Philosophical calibration of the ledger

Preserve the AG:NG distinction between a living context and an archived trace:

- the artifact is not the person;
- the commitment is not the artifact;
- the tag is not the experience;
- inclusion is not truth;
- recurrence is not causation;
- a chain’s ordering is not an ontological hierarchy;
- an AI annotation is a situated proposal, not a transcendental node;
- consonance, resonance, and dissonance are typed relations to a current system state, not moral or metaphysical verdicts;
- a rhizomic cross-link preserves plurality and directionality rather than collapsing related senses into synonyms;
- the ledger may preserve differential traces, but it must not recast phenomenological modulation as diagnosis, hidden entity, paranormal proof, or absolute metaphysics.

The blockchain must never become the epistemic sovereign of the Regular Exchange. It records admissible state transitions and provenance under explicit policies; owner-reviewed source work remains the only path to canonical change.

## 1. Binding continuity and current-state boundary

Treat these as historical/contextual facts to revalidate, not as substitutes for inspection:

- Phase 7 was reported committed and recoverable at `331eefe2ceffa4b04fe3c7b1010160f3b28406b5`.
- Phase 6B has been developed on `codex/phase6b-hybrid-portal` as an additive hybrid cloud extension.
- At an earlier checkpoint Phase 6B was intentionally uncommitted because Stage 1 was not green.
- The active Phase 6B task may still be running and may have changed since that checkpoint.
- The local owner station remains authoritative for the private owner corpus, ontology, local PostgreSQL, Redis/BullMQ, normalized storage, provider mappings, Dropbox/OpenAI credentials, provenance, owner authentication, and administrative control.
- The cloud member surface is a reduced interface and control plane, not a second owner backend.
- The cloud-to-local bridge is outbound-only. Never expose localhost, local Redis, local PostgreSQL, or the owner app to public ingress.
- The Regular Exchange composition and immutable ontology/terminology artifacts must remain unchanged unless the owner separately authorizes a reviewed core release.
- Lexical or regex correspondence identifies language and relations; it does not by itself prove truth, intent, consent, causation, diagnosis, or metaphysical existence.
- Dropbox inputs remain source/read-only; generated outputs remain in a distinct output boundary; source and output roots never overlap.
- Existing secrets remain in the currently approved ignored local environment, Keychain, encrypted local database records, or provider secret controls. Do not rotate, print, relocate, or duplicate them for this task.
- The existing economic ceilings remain binding: no more than **$20 one-time** and **$5/month recurring** for the combined whole application across Phase 6B cloud infrastructure, this ledger work, relay/mixer/mailbox, storage, domains, and other infrastructure, with free/local/open-source components preferred. These are one shared ceiling, not separate allowances and not targets. Metered OpenAI usage remains under its separately existing owner-approved project cap but must still be reported; this prompt authorizes no increase.
- No public-chain gas, validator host, anonymity relay subscription, domain, paid key service, or hosted blockchain may be purchased without a later exact-price owner approval.

If actual state differs, report the discrepancy and use actual evidence. Never overwrite live facts with this prompt.

## 2. Constitutional data classes

Represent these classes explicitly in architecture, types, schemas, UI copy, tests, threat models, and documentation.

### S0 — Sacred Input

Includes, without limitation:

- typed prompts and edits;
- voice/audio and transcriptions;
- deleted text and clipboard-derived prompt text;
- user-supplied documents, excerpts, and filenames;
- retrieval queries and expansions;
- prompt-derived embeddings, vectors, summaries, classifications, and tags;
- local prompt history;
- model request bodies and provider request identifiers;
- any value that allows dictionary testing, equality testing, semantic inference, or reconstruction of the input.

S0 handling is parameterized by the explicitly selected processing mode. In `SACRED_LOCAL`, S0 may exist only inside the user-authorized device boundary. Transient tokenization, local retrieval state, or local embeddings may exist in volatile user-device memory solely to perform the requested operation. They must never be persisted, synchronized, telemetered, reused across tasks, or transmitted. In `DIRECT_PROVIDER`, S0 crosses only into the disclosed provider boundary. In `OWNER_HOSTED`, it crosses into the explicitly disclosed owner/provider boundary. Do not describe either of those modes as Sacred.

There is exactly one policy-gated semantic declassification path: `S0/S1 → S2`. That path occurs through local derivation, minimization, privacy testing, exact preview, and user approval. S2 and its controlled tags are not treated as S0 after successful declassification, but they remain sensitive derivatives and receive the S2 controls below. This is the sole approved exception to the general prohibition on transmitting input-derived material. It does not authorize retaining, transmitting, or hashing S0 itself.

In `SACRED_LOCAL`, S0 must never enter:

- owner infrastructure;
- Netlify/Supabase application records;
- the outbound local bridge;
- local owner PostgreSQL/Redis/BullMQ;
- OpenAI Files, vector stores, Responses, Realtime, embeddings, moderation, hosted tools, traces, or Conversations in Sacred mode;
- analytics, telemetry, session replay, crash reporting, tracing, metrics labels, logs, browser history, service-worker cache, IndexedDB, localStorage, database, object storage, temporary files, backups, Git, Dropbox, or support exports;
- AI annotation or moderation services controlled by the owner;
- Merkle leaves, chain calldata, events, storage, transaction metadata, tags, receipts, or commitments.

In every mode there is no input ledger, input token, input receipt, input hash, input commitment, input archive, input audit key, input shadow key, or administrative bypass. Any processing-mode retention outside Sacred mode must be separately disclosed and must never feed the artifact ledger.

### S1 — Private Raw Output

The first generated response is private because it may quote, paraphrase, or reveal S0. It may contain names, dates, locations, medical details, family relationships, rare events, quotations, or a linguistic fingerprint.

In `SACRED_LOCAL`, S1 remains on the user device. In `DIRECT_PROVIDER`, the disclosed provider necessarily produces/processes S1 but the owner must not receive it. In those two new privacy modes, S1 must never be automatically archived, tagged, committed, or promoted. In `OWNER_HOSTED`, the owner/provider can receive it and the mode is explicitly non-sacred. L0 must determine the existing Phase 6B message/result retention contract before changing it: preserve existing versioned behavior unless the owner separately authorizes a disclosed, migrated retention change. Regardless of existing retention, owner-hosted S1 never enters this new publication/archive/ledger path without the same separate S1→S2 declassification and approval. Hidden reasoning, chain of thought, tool traces, intermediate drafts, Harmony reasoning channels, and provider metadata are never publishable and must be discarded from the publication path.

### S2 — Publication Artifact

A second-order derivative produced from S1 through local privacy transformation, local risk review, user preview, and **per-artifact explicit consent**.

S2 is `OWNER_VISIBLE` only. It is not public on the internet. A separate `PUBLIC_PUBLISHABLE` tier may be designed later but is disabled and out of scope.

The user may reject publication. Rejection causes no publication network request, owner record, transmitted tag, receipt, commitment, or ledger trace.

### S3 — Encrypted Archive Object

The approved S2 artifact after anonymous transport, mixing, a second privacy/safety gate, assignment of a random post-mix object identifier, and envelope encryption in the owner-controlled archive.

S3 is not blockchain state. In the initial architecture it remains in the protected local owner archive. Do not put S2/S3 plaintext, archive keys, or per-artifact metadata in Netlify, Supabase, Dropbox, OpenAI storage, GitHub, a public CDN, or a blockchain. Existing owner-approved Dropbox synthesis workflows remain separate and unchanged.

### S4 — User Output Ledger commitment

A batch-level, blinded Merkle commitment plus schema/policy/status metadata on the User Output Ledger (`UOL`). It contains no plaintext artifact or user/device/network identity.

### S5 — “What’s New” quarantine layer

Privacy-thresholded aggregate tags, candidate terms, candidate relations, recurring patterns, and comparative reports. S5 is noncanonical and owner-reviewable.

### S6 — Regular Exchange core

The owner-curated canonical Regular Exchange and its immutable/versioned ontology layers. No user artifact, model, oracle, contract, aggregate, or blockchain event modifies S6 automatically.

## 3. Three honest processing modes

Implement mode separation in types, UI, routing, provider adapters, tests, and privacy copy. Never silently fall back from one mode to another.

### `SACRED_LOCAL`

- Retrieval, query transformation, inference, safety checks, S0/S1 handling, quote-overlap analysis, sanitization, and publication preview occur on the user’s device.
- Neither the owner nor OpenAI receives S0 or S1.
- Only an owner-approved, signed, nonprivate Regular Exchange/corpus package may be distributed to the client.
- Private Corpus-18 text, active owner revisions, normalized bodies, provider mappings, or citations must not be copied into the client merely because they are searchable locally by the owner.
- Unsupported devices receive an honest compatibility result. They do not silently route work to the owner Mac or a provider.

### `DIRECT_PROVIDER`

- The client communicates directly with an explicitly disclosed model provider using an officially supported client/delegation mechanism.
- The owner backend receives neither S0 nor S1.
- The provider necessarily receives and processes S0/S1; this is owner-blind, not provider-blind or device-local.
- Enable only after verifying the live provider API, retention behavior, tool capabilities, output length, cost control, and client credential flow.
- OpenAI Realtime ephemeral client secrets must not be generalized into a nonexistent browser-safe Responses credential.
- If a required browser-safe text workflow is unsupported, leave this mode disabled and report the exact gap.

### `OWNER_HOSTED`

- The owner station and configured provider process the input.
- Preserve this mode only as a separately disclosed existing/non-sacred workflow where the current application requires it.
- Never label it Sacred, owner-blind, anonymous, or device-local.

The UI must display the active mode before input, the processors that can see input, and the applicable retention boundary. Mode changes require a fresh, visible user action.

## 4. OpenAI provider constitution

Follow current official OpenAI capabilities; do not invent product features.

1. Never put `OPENAI_API_KEY`, a project/service key, or another standard credential in browser code, a PWA, Electron renderer, mobile bundle, downloadable JavaScript, user configuration, or logs.
2. Never use `dangerouslyAllowBrowser` in a production path.
3. An OpenAI request is external disclosure to OpenAI even if it bypasses the owner backend.
4. `store:false` is not Zero Data Retention. Verify actual project controls. Default API abuse-monitoring logs may contain prompts, responses, and classifier-derived metadata and may be retained for up to 30 days. Modified Abuse Monitoring and Zero Data Retention require approval.
5. `SACRED_LOCAL` must not use OpenAI-hosted embeddings, file search, Files, vector stores, Responses, Realtime, Conversations, moderation, hosted MCP, web search, Code Interpreter, computer use, traces, or query expansion with S0/S1.
6. Realtime WebRTC client secrets may be prototyped only for a separately disclosed `DIRECT_PROVIDER` path and only if the actual use case fits Realtime. The standard key remains server-side; the prompt must not be included in the mint request.
7. Do not add a stable `OpenAI-Safety-Identifier` to anonymous mode without a reviewed privacy decision. If abuse control for owner-funded ephemeral tokens requires an identity/IP linkage that violates the privacy model, keep anonymous owner-funded issuance disabled.
8. Do not claim OpenAI never retains data. Display verified current retention language.
9. For local OpenAI models, evaluate `gpt-oss-20b` or a current repository-approved equivalent only after measuring actual device memory, latency, thermals, context needs, quality, license, runtime security, and artifact output parsing. Do not assume phones, browsers, or ordinary laptops can run it.
10. OpenAI reference inference implementations are references, not automatically production-ready runtimes. Place any local model behind the existing provider abstraction after runtime, license, signature, sandbox, dependency, and vulnerability review.
11. Parse channelized model output correctly. Never publish reasoning/chain-of-thought, tool traces, hidden instructions, or intermediate states.

## 5. Owner transparency is not user surveillance

The owner must have complete visibility into:

- deployed code/release versions;
- signed runtime and model package versions;
- enabled capabilities and permissions;
- aggregate health, queue, capacity, cost, and failure states;
- batch and ledger integrity;
- S2/S3 artifacts after the mix boundary;
- controlled annotations and moderation/status history;
- owner-approved Regular Exchange releases.

The owner must not receive:

- S0/S1;
- individual device fingerprints or hardware identifiers;
- stable anonymous-user identifiers;
- per-artifact IP, account, session, wallet, device, browser fingerprint, network timing, provider request ID, or pre-mix identifier;
- telemetry capable of reconstructing input or linking a post-mix artifact to a person.

Netlify/Supabase may distribute the owner-approved public package and generic non-sensitive bulletin projections. After L0 and only through an isolated schema/bucket with explicit retention, Supabase or another approved cloud component may also act as the opaque batch mailbox containing only end-to-end encrypted, mixer-signed whole-batch containers. Neither platform is an S2/S3 plaintext archive; neither receives archive/ledger decryption keys, per-artifact owner records, or user-linking metadata.

For anonymous Sacred mode, “compatible device” means a local capability test passes. It does not mean the owner identifies or remotely controls the device. The supported-runtime matrix is transparent; the individual user’s hardware identity remains private.

## 6. User-device execution and micro-app boundary

The cloud web page alone does not guarantee local inference on arbitrary devices. Inspect the actual client architecture and implement the smallest honest delivery mechanism.

A cloud-delivered JavaScript client is code supplied by the owner. Signed packages protect against accidental or third-party substitution; they do not protect a user from a malicious owner signing exfiltration code. Before making a strong owner-blind claim, provide an independently inspectable, reproducibly built, version-pinned client or locally installed verified application; publish build/source commitments; prevent silent mid-session updates; and document the remaining update-authority trust. Until then, scope the Sacred claim to honest execution of the audited reference client. A compromised device, browser, extension, model/runtime package, CDN, build pipeline, or owner-supplied client can violate the boundary.

At minimum:

- run a local capability probe for required browser/runtime features, memory class, storage availability, worker support, WebAssembly, and optional WebGPU;
- do not transmit a unique capability fingerprint;
- verify signed model, index, taxonomy, and runtime manifests before execution;
- use content hashes only for public signed software/corpus artifacts, never S0;
- isolate computation in a dedicated worker/process with no analytics or session replay;
- prohibit persistence of S0/S1 in browser stores and service-worker caches;
- terminate the worker and perform best-effort memory clearing after a task; document that JavaScript/OS memory erasure cannot be proven absolutely;
- enforce strict CSP, dependency integrity, origin isolation, and no dynamic remote code;
- distribute only owner-approved public Regular Exchange packages with provenance, license/publication status, version, compatibility range, and signature;
- provide local package revocation and rollback.

User-created micro-apps or code must never execute on the owner station. Use a denied-by-default capability model:

- sandboxed iframe, Web Worker, WebAssembly component, or audited local companion boundary;
- no native executable upload;
- no `eval`, arbitrary shell, host filesystem, local-network discovery, owner bridge access, credential access, or unrestricted outbound network;
- explicit capability manifest;
- CPU, memory, time, output-size, and recursion quotas;
- signed approved modules or locally authored code that remains local;
- malware and dependency scanning for anything proposed for publication;
- no claim that “not obviously malware” is a sufficient compatibility or safety policy.

## 7. Publication derivation on the user device

The S1-to-S2 pipeline must occur locally and be reviewable.

### Required stages

1. Generate S1 privately.
2. Produce a publication candidate that removes or generalizes personal context not required by the philosophical artifact.
3. Run deterministic detection for names, usernames, addresses, emails, phone numbers, account/case numbers, exact dates, exact locations, employers, schools, rare diagnoses, quotations, and other direct identifiers.
4. Run local semantic re-identification analysis for rare events, family configurations, occupations, unusual chronology, linguistic fingerprint, and intersecting attributes.
5. Compare S0 and the candidate directly in transient local memory for verbatim/near-verbatim overlap. Do not create a persistent input digest.
6. Generate tags only from an owner-signed controlled vocabulary. No free-form transmitted tags.
7. Assign privacy/safety risk buckets locally.
8. Show the exact S2 text and exact controlled tags to the user.
9. Explain that sanitization reduces but cannot eliminate re-identification risk.
10. Require an explicit per-artifact approval action.
11. On rejection, destroy the candidate locally and send nothing.
12. On approval, canonicalize S2 and construct the anonymous publication envelope.

### `PublicationArtifact` schema

Adapt to existing repository conventions but enforce an equivalent closed schema:

```ts
type PublicationArtifactV1 = {
  schemaVersion: "agng-publication-artifact.v1";
  sanitizedText: string;
  outputType: ApprovedOutputType;
  controlledTagIds: ApprovedTagId[];
  visibility: "OWNER_VISIBLE";
  annotationProcessing: "LOCAL_OWNER_ONLY";
  clientDeclaredApproval: ClientDeclaredApproval;
  privacyRiskBucket: ApprovedRiskBucket;
  safetyStatus: ApprovedSafetyStatus;
  publicModelFamilyBucket: ApprovedModelFamilyBucket;
  sanitizerPolicyVersion: ApprovedPolicyVersion;
  publicationPolicyVersion: ApprovedPolicyVersion;
};
```

`ClientDeclaredApproval` must be a non-identifying statement of the reviewed policy/version and affirmative local action. It must not contain a name, account, signature tied to identity, device key, precise time, IP, session, or stable consent identifier. It is a client assertion, not cryptographic proof that a particular human previewed or consented. The reference-client flow can be tested; a modified anonymous client can forge the field. Recompute every deterministic privacy/content rule at the owner’s second gate without S0, reject inconsistent artifacts, and never claim that the server, receipt, or ledger proves legally durable consent. If legally durable identity-bound consent becomes required, record that it conflicts with this anonymous protocol and pause for a separate design.

Reject unknown fields. Bound all strings, arrays, and counts. Do not include exact model settings or rare versions that would fingerprint one artifact.

The outbound envelope must reject fields equivalent to:

```text
rawInput, inputHash, inputEmbedding, queryExpansion, privateRawOutput,
reasoning, userId, accountId, wallet, sessionId, deviceId, IP,
exactTimestamp, preciseLocation, providerRequestId, browserFingerprint,
analyticsId, freeFormTags, exactInputTokenCount, exactGenerationTiming,
authenticatedCookie, memberBearerToken, CSRF identity token
```

## 8. Anonymous transport: nested encryption, independent roles, and batching

Do not implement `OHTTP → owner gateway decrypts S2 → owner mixes`. That topology lets the owner observe each plaintext artifact and individual arrival event.

The target topology is:

```text
USER DEVICE
  1. derives and approves S2 locally
  2. pads S2 to an approved size bucket
  3. encrypts S2 to the common owner archive-ingress epoch public key
       => opaque INNER envelope
  4. wraps the inner envelope in OHTTP
       => OUTER OHTTP request
          |
          v
INDEPENDENT OHTTP RELAY
  - sees source network address
  - cannot see inner envelope plaintext or S2
          |
          v
SEPARATELY OPERATED NON-OWNER OHTTP GATEWAY / MIXER
  - removes the OHTTP outer layer
  - still cannot decrypt the owner-encrypted inner envelope
  - holds, pads, delays, shuffles, and batches opaque inner envelopes
  - creates a signed, whole-batch encrypted delivery container after shuffling
  - deposits only that opaque batch container in an isolated mailbox
  - destroys transient ordering/mapping state after the full replay and batch TTL
          |
          v
ISOLATED OPAQUE BATCH MAILBOX
  - accepts writes only from the authenticated mixer role
  - contains no plaintext S2 and no relay source metadata
          |
          | owner station initiates an outbound authenticated pull
          v
LOCAL OWNER BATCH PROCESSOR
  - receives only a shuffled, threshold-gated opaque batch
  - decrypts inner envelopes only after mixing
  - performs second S2 privacy/safety scan
  - assigns random post-mix archive IDs
  - never receives relay source metadata
```

### OHTTP rules

- Follow RFC 9458, RFC 9292 Binary HTTP, current maintained libraries, and HTTPS on both hops. The client must encode a fixed target request such as `POST /v1/anonymous-publication/enqueue` as a Binary HTTP message, with the opaque inner envelope as its bounded body; encapsulate it with a fresh OHTTP HPKE context; send `message/ohttp-req` in a POST to a fixed relay endpoint; and parse only an encapsulated Binary HTTP `message/ohttp-res` response. Use the registered OHTTP labels/media types and generic error behavior. Arbitrary HPKE encryption of a body called “OHTTP” is not conformance.
- Relay and gateway/mixer must be different, independently operated, non-colluding roles.
- The owner must not operate the production gateway/mixer if the product claims owner-facing unlinkability.
- Use no cookie, account authentication, stable pseudonym, per-user key, unique configuration, browser fingerprint, or identity-bearing rate-limit class.
- Strip forwarding/source headers.
- Authenticate common gateway key configuration without creating a per-user configuration.
- Publish one common owner archive-ingress public-key configuration to a sufficiently large client population; rotation must not create a per-user key/configuration fingerprint.
- Isolate anti-replay data in a short-lived pre-mix store. The OHTTP high-entropy encapsulation value may be used only as required to reject replay; it must never reach logs, S3, manifests, tags, receipts, or ledgers.
- Decide and test treatment of client `Date` and other fingerprinting headers.
- Prevent the gateway from being an open arbitrary relay/target.
- Differential rate limiting must not expose identity classes downstream.
- Enforce fixed maximum envelope size, content type, cryptographic format, global capacity, and cheap rejection before expensive buffering/decryption. The local owner batch processor must decrypt and parse in a resource-bounded sandbox and reject malformed ciphertext, schema violations, compression bombs, executable payloads, and oversized text without persisting content.
- Address anonymous abuse/denial-of-service in an ADR. Relay-side network rate limiting may protect the relay, but the relay must not send identity-bearing or differential client classes downstream. Do not solve abuse by adding a stable identity to the publication envelope.

### Outbound-only owner retrieval

Preserve Phase 6B’s no-public-ingress invariant. The local Mac never exposes an anonymous submission endpoint and the mixer never connects into localhost. Instead:

- the mixer signs and encrypts a complete shuffled batch container and writes it to an isolated opaque mailbox;
- the owner station initiates a periodic outbound pull with a dedicated batch-pull service credential unrelated to member identity, OHTTP clients, or the existing Phase 6B job bridge;
- the owner verifies mixer identity, batch-container integrity, protocol/schema version, expiry, uniqueness, and replay state before decryption;
- acknowledgements identify only the batch-delivery container, never an individual artifact;
- the mailbox deletes acknowledged/expired containers under a documented retention policy and retains only coarse content-free operations evidence;
- the mailbox, credentials, queues, and tables are isolated from Phase 6B authenticated jobs and cannot carry owner commands back to anonymous clients.

If an implementation instead creates public ingress into a nonlocal owner-controlled service, it requires a separate authorization and trust-boundary review and must not be described as the local owner station.

Use short-lived, population-wide ingress epoch keys rather than one lifetime decryption key. Rotate only on coarse public epochs shared by all clients; retain the private epoch key in the approved protected owner key boundary only as long as needed to decrypt threshold-satisfying mixed batches, re-encrypt accepted artifacts as S3 under independent DEKs, and complete a tested recovery window. Destruction/rotation must not create a unique client configuration or make an unprocessed consented artifact silently unrecoverable.

### Mixing rules

- fixed, versioned padding buckets;
- randomized hold delay;
- batch shuffling;
- submission schedule independent of the last user arrival;
- fixed or dummy-padded batch capacity;
- coarse epoch only;
- minimum opaque-envelope cohort and separate post-decryption valid-artifact cohort;
- fail closed when the threshold is not met;
- no one-submission/one-transaction mapping;
- no exact real-item count on-chain;
- no pre-/post-mix order mapping retained in logs, databases, metrics, backups, or traces;
- timing, size, frequency, configuration, and intersection-correlation simulations.

The mixer can measure only an **opaque-envelope cohort**, not distinct people, valid S2 artifacts, or independent users. It cannot inspect the inner plaintext, and one actor can submit many envelopes. Never label an envelope count an anonymity set. After owner-side decryption and bounded validation, require a separately configured minimum valid-artifact cohort before any S3 retention or UOL commitment. If that post-decryption threshold is not met, purge/quarantine under the documented fail-closed policy, produce no artifact bulletin or chain commitment, and explicitly acknowledge that the owner processor already observed the candidate plaintext during validation.

An initial envelope or valid-artifact cohort value such as 20 is a prototype parameter, not proof of user anonymity. Model Sybil fill, malformed-envelope fill, duplicate content, relay flooding, and rare-content self-identification. A production claim about independently contributed artifacts requires a separately reviewed privacy-preserving admission mechanism (for example, unlinkable rate-limited anonymous credentials with organizational separation) or must state that participant independence is unknown. Do not add identity, stable credentials, or linkable issuance/redemption merely to improve a metric.

### Tor

Tor Onion ingress may be an optional additional access route. It does not replace OHTTP separation, mixing, padding, or batching. Tor does not defeat all end-to-end timing/volume correlation, and authenticated and anonymous traffic must not share an application identity or circuit context.

### Production claim gate

Local containers or owner-operated relay/gateway processes prove protocol wiring only. Label them `SIMULATED_NONCOLLUSION=false` or equivalent. They do not prove production unlinkability.

Before any claim that owner records are unlinkable, verify:

- independent relay and gateway/mixer operation;
- written non-collusion/trust assumptions;
- disabled content/request logs;
- no authenticated context;
- successful padding, delay, batch, and traffic-analysis tests;
- outbound-only owner batch pull, mailbox isolation, mixer authentication, replay handling, and bounded metadata retention;
- explicit reporting of opaque-envelope count, post-decryption valid-artifact count, and unknown distinct-contributor count;
- privacy-impact and legal review.

Use precise claim language:

> Under the reviewed production topology, honest operation, role separation, non-collusion assumptions, disabled content logging, and successful batching, owner-facing records contain no user, network origin, stable session, or durable pre-mix/post-mix mapping.

Do not claim perfect anonymity or protection from a global observer, malicious content self-identification, relay/gateway/owner collusion, compromised endpoints, or owner control of every trust domain.

The unchanged inner ciphertext is itself a correlation handle between the gateway/mixer’s pre-batch view and the owner’s post-pull batch. Encrypting the complete shuffled batch container protects individual ciphertexts from ordinary transport observers, but it does not defeat gateway retention or gateway–owner collusion. The unlinkability claim therefore depends on independent operation, non-retention, and non-collusion unless a separately reviewed rerandomizing/threshold mix protocol replaces this prototype.

## 9. The blinded proof value and the receipt protocol

A prior absolute ban on every value surviving the mix is incompatible with later Merkle inclusion proof. Resolve this explicitly.

Permit one **artifact-scoped blinded commitment** that:

- is chosen/derived on the client only after S2 exists and publication is approved;
- is not derived from S0, user, account, session, device, IP, time, provider request, or network event;
- includes a fresh cryptographically random 256-bit blinding salt;
- before mixing, appears only in the user’s local receipt and inside the owner-encrypted inner envelope;
- is never placed in headers, URLs, cookies, authentication, rate-limit keys, pre-mix logs, or OHTTP configuration;
- is never reused for a different artifact; the same leaf may be used only to deduplicate bounded retries of the same approved artifact;
- functions as an artifact proof value, not a user identity.

After mixing and owner-side validation, the same blinded commitment may appear in the owner record and signed generic batch bulletin so the user can verify inclusion. It must never appear as an individual on-chain item. The opaque inner ciphertext is a separate transport correlation handle, not the proof value; its limitation is governed by Section 8.

Use versioned canonical encoding and domain separation, equivalent to:

```text
artifact_digest = HASH(canonical_publication_artifact_bytes)

leaf_commitment = HASH(
  canonical_encode(
    "AGNG-UOL-LEAF-v1",
    schema_hash,
    publication_policy_hash,
    random_256_bit_blinding_salt,
    artifact_digest
  )
)
```

After decryption, the owner processor must recompute the artifact digest and leaf from the exact received canonical S2, salt, and bound hashes. It must never silently edit S2 while retaining the user’s commitment. If the second gate requires textual change or finds a mismatch, reject/quarantine and purge the candidate under policy; publication of revised text requires a new client preview, approval, salt, and leaf.

The salt must never appear on-chain and must never be reused. Specify canonical serialization, text normalization, domain separators, tree version, leaf ordering, duplicate handling, dummy-leaf encoding, and proof verification.

### User receipt v1

Before submission, use a non-identifying, local-only pending receipt containing:

- exact artifact schema ID and schema hash;
- exact publication-policy hash and any other hash bound into the leaf;
- hash algorithm/domain-separation version;
- canonicalization/text-normalization version;
- per-batch tree algorithm/version and dummy-leaf rule;
- the user’s exact canonical S2 bytes/copy;
- the random salt;
- leaf commitment;
- expected coarse bulletin window;

After publication, merge into that local receipt the signed generic bulletin evidence:

- batch ID;
- leaf index;
- fixed batch-tree size/padded capacity;
- ordered sibling path and batch root;
- exact batch-record canonical bytes/hash;
- append-only batch-head-log sequence/tree size/root/prior-head hash;
- consistency proof from the client’s previous trusted checkpoint, where available;
- signed tree head and signer/witness identity/version;
- UOL finality proof bundle, if the stronger chain claim is implemented.

The receipt verifier must recompute the canonical artifact digest and blinded leaf from S2, salt, and the exact bound hashes; verify the leaf→batch-root path using leaf index/tree size; verify the batch record→batch-head-log proof; verify signed-head continuity/consistency and trust-anchor rotation; and then verify either the UOL finality proof or the explicitly weaker owner-bulletin claim.

If the user chooses to persist the receipt, encrypt it under a user-controlled local key/store where the platform supports that safely. Do not cloud-sync it by default. The owner cannot recover a lost local receipt.

Do not implement an artifact-specific callback or polling token in v1.

Publish/download generic batch bulletins for coarse epochs. A client downloads a broad bulletin set and locally searches for its leaf commitment. Do not make an artifact-specific request to the owner. All participating clients should fetch the same fixed-size bulletin windows on a common schedule or through the anonymous transport; do not leak which leaf or precise batch is relevant. Serve bulletins without owner analytics, identity, or per-leaf access logs.

A Merkle root alone is not searchable and cannot supply a missing branch. For v1, each fixed-size bulletin must include the complete ordered fixed-capacity vector of blinded real and dummy leaf commitments (without marking which are dummy), or an equivalently reviewed authenticated discovery structure that permits entirely local lookup and branch construction. Pad bulletin count/size windows as necessary. The client locates its leaf locally, derives its index/sibling path, recomputes the batch root, and never asks the owner for that leaf.

Each signed bulletin must bind chain ID, contract address/version, batch ID, exact batch record, artifact-batch root, fixed tree capacity, batch-head-log tree size/root/prior-head hash, schema/policy hashes, coarse epoch, bulletin version/expiry, committer signature, witness checkpoint/signature, and all necessary Merkle paths. It must support split-view, stale-root, signer-rotation, equivocation, and consistency verification from a pinned genesis/trust checkpoint.

If independent verification that the root was finalized by UOL is feasible without exposing public RPC, include a versioned chain-attestation proof bundle: trusted genesis and validator-set checkpoint; finalized block header/hash; receipts-root or state-root membership proof; successful transaction/receipt, event, or storage-slot binding to the exact contract/batch/root; parent/header continuity or an explicitly bounded trusted checkpoint; every relevant validator-set transition; and the unique authorized QBFT commit seals needed for the applicable quorum. Raw JSON transaction/receipt objects are not authenticated offline proof. If this complete path is not implemented and independently tested, the UI must say that the receipt proves inclusion in an owner-published, witness-signed batch bulletin—not independently verified UOL finality.

### Submission and retry state machine

Define and test closed states such as:

```text
DRAFT → APPROVED_NOT_SENT → SUBMITTED_PENDING
SUBMITTED_PENDING → INCLUDED | EXPIRED_UNPUBLISHED | REJECTED_AFTER_VALIDATION
```

- A lost/generic response may be retried only inside a fixed disclosed retry window.
- Each retry uses fresh inner encryption randomness and a fresh OHTTP HPKE context but carries the same artifact-scoped blinded leaf so the owner can deduplicate after mixing.
- The gateway cannot deduplicate hidden leaves; retries may inflate opaque-envelope counts and must never count as independent artifacts.
- Owner-side idempotency keys only on the blinded leaf after decryption; duplicates never create multiple S3 objects, batch leaves, receipts, or chain effects.
- Anti-replay and deduplication retention must cover the maximum retry, batch, delayed-delivery, and bulletin windows. State precisely what is retained at each role and purge it afterward where the ledger/archive does not require it.
- After expiry or a local content change, the client creates a new approval, salt, leaf, and receipt; it must not silently resubmit altered content under an old leaf.
- Generic bulletins communicate inclusion/expiry windows without artifact-specific owner requests.

The mixer returns only a generic acceptance response. If either the opaque-envelope cohort gate or post-decryption valid-artifact cohort gate is not reached, the artifact remains unpublished or expires according to disclosed policy; do not release a small batch merely to produce a receipt.

If a `DIRECT_PROVIDER` session-credential mint endpoint exists, treat its IP/account/timing record as a possible correlation side channel. Do not link it to anonymous publication, do not reuse its cookies or identifiers, and do not claim the later artifact is owner-unlinkable merely because its text traveled directly to the provider. The mix/batch threat model must include this side channel.

### Owner Shadow Receipt

Replace “shadow token” with **Owner Shadow Receipt**:

- generated after mixing;
- conveys no transferable, bearer, ownership, or financial rights; an ordinary off-chain record can still be copied, so do not claim technical non-copyability;
- not a cryptocurrency or user asset;
- maps a random post-mix archive ID to S3, controlled annotations, moderation history, batch membership, and policy versions;
- contains no system-generated link to S0/S1, user, account, session, wallet, IP, device, provider request, exact ingress time, or pre-mix envelope identity;
- is not a universal decryption key.

The linked S2/S3 text may nevertheless self-identify or enable re-identification; the receipt cannot guarantee otherwise. The user receipt and owner record necessarily share the blinded leaf commitment for inclusion verification. This is permitted because it is artifact-scoped, randomized, non-identity-bearing, and invisible to the owner until after mixing. If the user voluntarily reveals the full local receipt, the user intentionally links themselves to that artifact; state this clearly.

## 10. Archive encryption and erasure

Store S2/S3 off-chain only.

Required controls:

- random post-mix object ID unrelated to leaf order or arrival;
- authenticated encryption using an established library;
- per-object or per-batch data-encryption key (`DEK`);
- narrowly scoped key-encryption/wrapping key (`KEK`);
- separation of encrypted objects, wrapped keys, database metadata, ledger credentials, and audit credentials;
- key rotation and versioning;
- least-privilege service accounts;
- content-free access audit;
- restore-tested backup policy;
- replica, cache, search-index, thumbnail, temporary-file, and backup-key inventory;
- owner-confirmed key destruction and purge workflow.

Do not create one exportable universal owner decryption key. For a local prototype, prefer existing secure Keychain/approved secret infrastructure and well-reviewed envelope-encryption libraries; do not introduce a paid HSM merely to satisfy terminology.

Use the status name `CRYPTO_ERASED_WITHIN_DECLARED_CONTROL_SCOPE`, not an absolute `CRYPTO_ERASED`. Bind each attestation to a versioned inventory of application-controlled key stores, plaintext locations, caches, replicas, backups, search indexes, and derived copies plus the collected erasure evidence. It is warranted only when that declared inventory can no longer recover the object. The chain retains the blinded commitment and append-only scoped-erasure attestation. It never pretends the old block disappeared or proves that an undiscovered, external, photographed, exported, or previously compromised copy cannot exist.

## 11. Ledger architecture: adapter first, Besu as a gated implementation

Implement the application-level canonical event/commitment layer independently of a particular chain, with two explicit Merkle layers:

1. closed canonical event schema;
2. blinded leaf construction;
3. fixed-capacity, dummy-padded **artifact batch trees** for S2-leaf-to-batch-root inclusion;
4. an append-only **batch-head log** whose leaves are canonical batch records, not artifacts;
5. versioned signed log heads containing at least `{logTreeSize, logRoot, priorSignedHeadHash, schemaVersion, signerKeyVersion}`;
6. artifact inclusion, batch-record inclusion, and RFC 9162-style batch-head-log consistency proof libraries;
7. append-only local event journal;
8. `LedgerAdapter` interface;
9. deterministic replay and recovery;
10. independent consistency monitor/witness with pinned checkpoints and equivocation detection.

Specify canonical bytes, hash algorithm, empty-tree/root semantics, duplicate handling, dummy-leaf generation, leaf ordering, batch-record schema, signed-head format, trust-anchor/key rotation, and split-view handling. Dummy leaves must be domain-separated, pseudorandom, and indistinguishable from real leaf commitments to anyone without the private batch manifest; bulletins must not mark them. A consistency proof applies only to the append-only batch-head log, not between independent artifact batch trees.

Define the witness protocol rather than merely naming a witness. A witness consumes generic signed heads and consistency proofs, pins its last accepted checkpoint, rejects inconsistent growth/key rotation, records equivocation evidence, and signs an observed checkpoint under a separate domain/key. A production “independent witness” must be controlled outside the owner’s host, keys, deployment account, and backup domain. The local prototype may simulate this interface but must label an owner-run witness as non-independent. Clients must be able to pin/gossip checkpoints or the documentation must state that split-view resistance remains owner-dependent.

Then compare and document:

- signed append-only Merkle transparency log;
- ephemeral local EVM for contract testing;
- two private Hyperledger Besu networks using QBFT.

Because the owner explicitly requests a blockchain component, implement Besu as a **feature-flagged local integration prototype** if repository and dependency review supports it. Do not make core application correctness depend on Besu before the adapter and recovery path are proven.

### Besu facts that must remain explicit

- QBFT is proof of authority; approved validators sign blocks.
- At least two-thirds of validators sign a block.
- Four validators are the protocol minimum for Byzantine fault tolerance only when key, operator, storage, network, and failure domains are meaningfully independent.
- Four containers on one Mac satisfy a process count, not independent Byzantine fault tolerance. One host outage stops them; one host compromise can acquire all keys.
- An owner controlling all validators can replace or rewrite the network. Describe this as a private auditable ledger, not decentralized trust.
- Permissioning restricts compliant nodes/accounts. It does not make calldata, events, or state confidential from validators, and a modified authorized node may redisclose chain data.
- Validator key management is a separate subsystem. Do not leave production keys in ordinary repository files.

Under the `$20`/`$5` ceilings, do not provision eight external validators or claim production fault tolerance. Local prototype topology may use the smallest documented development arrangement and, where useful, four same-host validator processes, but label it `NON_BFT_SAME_HOST_DEVELOPMENT`.

No public RPC, block explorer, faucet, bridge, public-chain anchoring, gas purchase, mining, staking, tradable token, or user wallet is permitted.

## 12. Two operationally separate ledgers

### UOL — User Output Ledger

Stores only batch commitments and monotonic status transitions for mixed Publication Artifacts.

### OCL — Owner Change Ledger

Stores commitments to owner-approved application, ontology, Regular Exchange, schema, migration, and release manifests.

UOL and OCL must have separate:

- genesis files and chain IDs;
- validator/node keys;
- RPC endpoints and credentials;
- data directories and volumes;
- contract addresses and deployer/committer keys;
- queue namespaces;
- backup/restore sets;
- signing domains;
- health identities;
- environment variables;
- test fixtures.

If they share one Mac, Docker daemon, administrator, backup medium, or orchestration account, document that common compromise domain. “Separate chains” is not the same as independent physical trust.

### No-bridge invariant

No UOL→OCL or OCL→UOL state bridge, token bridge, address mirror, shared validator key, shared contract, shared database table, shared queue, shared RPC credential, arbitrary cross-chain message, or reverse read/write path is allowed.

This prohibits mechanical chain-state coupling; it does not deny the separately governed human-review path in which privacy-safe S3 aggregates may inspire a proposed Regular Exchange revision and a later owner-approved release is independently committed to OCL. That semantic influence is mediated by quarantine, source/provenance review, and owner judgment—never by reading UOL state into OCL or automatically promoting a ledger event.

An optional one-way release announcement from OCL to UOL is disabled and out of scope by default. If later enabled, call it exactly:

> Disabled-by-default, one-way, allowlisted release-attestation channel with no reverse read or write capability.

It may carry only release number, public manifest hash, compatibility range, public notes hash, and owner signature. It requires an off-chain relayer and is an information bridge. Do not continue calling the system “unbridged” if enabled.

## 13. Minimal immutable contract suite

Use Solidity and Foundry or the repository’s proven equivalent. Prefer immutable, versioned deployments plus a release registry. Do not use upgradeable proxies without a separate owner-approved ADR, timelock/multisignature policy, upgrade events, threat analysis, and rollback semantics.

### `OutputBatchRegistry` — UOL only

Store only an equivalent closed record:

```solidity
struct OutputBatch {
    bytes32 batchId;
    bytes32 merkleRoot;
    bytes32 encryptedManifestCommitment;
    uint64 coarseEpoch;
    uint32 paddedLeafCapacity;
    bytes32 schemaHash;
    bytes32 publicationPolicyHash;
    bytes32 tagDictionaryHash;
    bytes32 annotationPolicyHash;
    bytes32 currentStatusRoot;
    BatchStatus status;
}

struct BatchHeadCheckpoint {
    uint64 logTreeSize;
    bytes32 logRoot;
    bytes32 priorSignedHeadHash;
    bytes32 signedHeadHash;
}
```

`batchId` must be random or domain-separated from the blinded root and chain/version state; it must not encode an arrival time, sequence from the mixer, user value, archive object ID, or pre-mix identifier. The encrypted manifest must use randomized authenticated encryption so its commitment is not a deterministic plaintext oracle.

Do not store the real artifact count if it differs from padded capacity. Do not emit artifact text, individual tag sets, object IDs, leaf salts, leaf commitments, archive keys, exact time, or per-artifact status in events.

The canonical `OutputBatch` record—excluding its resulting checkpoint—is the leaf of the separate append-only batch-head log. `registerBatch` must atomically register that record and advance `BatchHeadCheckpoint`. Enforce the expected prior signed-head hash and monotonic tree size on-chain; verify the Merkle consistency proof and independent witness signature off-chain before submission and again in the consistency monitor. Do not imply that an unchecked new root proves append-only consistency.

`OutputBatchRegistry` is the single authoritative UOL contract for batch-wide state and append-only per-artifact status-root attestations. Every status-root update records a sequence and prior-root commitment in events; it never overwrites historical evidence.

Functions may include:

- `registerBatch`
- `appendStatusRoot`
- `quarantineBatch`
- `revokeBatch`
- `recordScopedCryptoErasureRoot`
- `verifyBatchMetadata`

### `TagDictionaryRegistry`

Store approved taxonomy commitments/IDs, version, risk class, and active state. Keep human-readable dictionaries signed and off-chain. Never store free-form identifying labels.

### Moderation transition rules

Do not deploy a second competing status authority. Implement the transition graph as an inlined/internal library enforced atomically by `OutputBatchRegistry`, or document an equivalent single-authority design. Human-readable wording for the final state is `CRYPTO_ERASED_WITHIN_DECLARED_CONTROL_SCOPE`; a concise contract enum may be `SCOPED_CRYPTO_ERASURE_ATTESTED`.

Monotonic states only:

```text
PENDING → ACCEPTED
PENDING → QUARANTINED
ACCEPTED → QUARANTINED
ACCEPTED → REVOKED
QUARANTINED → REVOKED
QUARANTINED → SCOPED_CRYPTO_ERASURE_ATTESTED
REVOKED → SCOPED_CRYPTO_ERASURE_ATTESTED
```

Define every permitted transition explicitly. Do not rewrite history or move backward.

### `OracleSignerRegistry`

Separate keys/roles for:

- batch publication;
- privacy attestation;
- annotation attestation;
- moderation recommendation;
- erasure attestation.

Use EIP-712 domain separation and chain-specific replay protection. Signed payloads must bind chain ID, verifying contract, schema, batch ID, unique consumed nonce, signer role/key version, expiry where appropriate, and content commitment. Support signer revocation/rotation without rewriting old attestations.

Signature verification proves source and integrity, not semantic truth.

### `ReleaseManifestRegistry` — OCL only

Commit to:

- Git commit and release tag;
- source-tree hash;
- lockfile hash;
- SBOM hash;
- container/build artifact digests;
- migration-set hash;
- test-attestation hash;
- Regular Exchange/ontology composition hash;
- public release-notes hash;
- rollback target;
- owner signature;
- coarse deployment epoch.

### Contract/network placement table

| Network | Contract | Authority |
|---|---|---|
| UOL | `OutputBatchRegistry` | Batch records, batch-head checkpoints, authoritative monotonic status/status-root history |
| UOL | `TagDictionaryRegistry` | UOL-local approved taxonomy commitments only |
| UOL | `OracleSignerRegistry` | UOL-local batch/privacy/annotation/moderation/scoped-erasure signer roles |
| OCL | `ReleaseManifestRegistry` | Owner-approved application and Regular Exchange release commitments only |
| OCL | OCL-specific signer/role registry if needed | OCL release authorities only; never shared with UOL |

No registry, storage mapping, signer contract, deployment key, or administrative role is shared across networks. Similar public schemas may be independently committed on both chains, but one contract never reads the other.

### Contract prohibitions

- no ERC-20, ERC-721, ERC-1155, transferable token, yield, market, ownership claim, or investment language;
- no persistent user wallet/address;
- one service-controlled batch committer, never one sender per user;
- no AI call from a contract;
- no plaintext or sensitive hash in calldata/events/storage;
- no deletion fiction;
- no unilateral AI administrator.

## 14. AI annotation-attestation boundary

Call this component the **owner-operated annotation-attestation service**, not an autonomous truth oracle.

It runs off-chain and receives only S2/S3 after mixing and the second privacy gate. It never sees S0/S1 or pre-mix metadata.

It may propose only schema-constrained:

- controlled tags;
- coarse novelty bucket;
- consonance/resonance/dissonance relation to the current Regular Exchange;
- privacy-risk bucket;
- safety/moderation recommendation;
- candidate glossary delta;
- candidate typed relation/hyperedge;
- source-relationship proposal where an approved public source exists;
- model/policy/taxonomy version.

It must not:

- infer or assert a user identity;
- create free-form identifying tags;
- treat lexical match as truth;
- diagnose or give medical advice;
- claim metaphysical/paranormal entities as fact;
- change the Regular Exchange core;
- administer contracts or validator keys;
- execute arbitrary host commands;
- access Dropbox/private owner corpus unless the existing owner review workflow separately authorizes exact public revisions;
- publish hidden reasoning or chain of thought.

V1 annotation is local-owner-only. Do not send `OWNER_VISIBLE` S2 to OpenAI or another external processor under the original publication approval. A later external-annotation mode requires a new versioned artifact/consent schema, exact provider and subprocessors, fields disclosed, purpose, retention/data-control statement, cost, opt-in per artifact, and a distinct value such as `OWNER_AND_DISCLOSED_PROCESSOR`. The user must be able to choose owner-only processing without penalty. Even then, send only S2 and never S0/S1. Record that a model signature or contract acceptance proves provenance, not correctness.

## 15. Privacy-safe tags and aggregate admission

Individual controlled tags remain inside the encrypted owner archive. The chain stores dictionary/version commitments and batch roots, not per-artifact tags.

Prohibit tags containing or encoding:

- names/usernames;
- precise locations/dates/times;
- addresses/contact data;
- employer/school/court case;
- rare diagnosis or unique family event;
- raw quotation or unusual phrase;
- exact model request time/configuration;
- user-defined unique identifier.

Intersection risk matters. Test combinations, not just single labels.

Suggested high-level controlled classes may include:

- affective state;
- body/environment;
- boundedness/grounding;
- grief/anxiety/attention;
- gait/bearing;
- archive/artifact;
- relation/register/field custody;
- philosophical term/system term;
- possible contradiction/refinement;
- source/visualization/output request.

`CONSONANT`, `RESONANT`, and `DISSONANT` describe a candidate relation to the present system. They do not establish truth.

No tag, definition, or relation enters S5 until minimum cohort, time-bucket, intersection-risk, and privacy tests pass. No fixed threshold alone proves privacy. Use configurable thresholds, report observed batch/artifact cohorts and the limits of contributor-independence evidence, and consider differential privacy only for aggregate statistics after a separate mathematical/privacy review.

S5 must not reproduce a novel phrase, verbatim example, rare metaphor, unusual chronology, or free-form semantic description taken from one or a small number of S2 artifacts. Require minimum counts across distinct validated batches and coarse epochs; phrase-overlap and semantic-reconstruction testing against every constituent S2; suppression/generalization of rare terms and combinations; and owner privacy review before a report leaves quarantine. Do not confuse repeated submissions with independent evidence.

## 16. Regular Exchange “What’s New” pipeline

Implement:

```text
mixed S2/S3 artifacts
  → controlled annotation
  → privacy-thresholded aggregation
  → noncanonical “What’s New” quarantine
  → AI comparative report
  → owner review queue
  → optional owner-approved terminology/relation release
  → signed OCL release commitment
```

Every candidate report must include:

- proposed term/relation;
- aggregate occurrence range after privacy filtering, not a re-identifying exact count where unsafe;
- coarse source-batch epoch range only when it cannot narrow to a rare contributor set;
- denotative baseline, where available;
- candidate idiolectical connotation;
- semantic delta from existing senses;
- typed relations/rhizomic cross-links/recursion architecture affected;
- consonance, resonance, dissonance, and contradiction risk;
- provenance/evidence class;
- privacy and tag-intersection risk;
- total-metaphor/overextension risk;
- duplicate/alias/sense-separation analysis;
- recommended disposition: ignore, retain as trace, quarantine, request evidence, or propose canonical admission.

Reports use abstracted, controlled terminology. They do not quote, closely paraphrase, or expose individual S2 artifacts, and any candidate idiolectical connotation must be generalized enough to pass reconstruction and rarity tests.

The canonical Regular Exchange changes only through the existing owner-controlled source review, immutable overlay/versioning, compatibility tests, checksum manifest, provenance, approval, and release process.

Use retrieval/indexing before training. Do not train or fine-tune on individual S2/S3 artifacts by default.

## 17. Health, grief, and non-clinical boundary

The application may discuss grief, anxiety, trauma, attention, paranoid/hypercharged experience, bodily regulation, hydration, heat, hearing, gait, and boundedness. Do not represent it as diagnosis, treatment, medical advice, crisis care, or a substitute for a clinician/emergency service.

Required before public exposure:

- exact privacy notice matching actual modes and processors;
- non-clinical scope statement;
- local/static emergency-resource affordance appropriate to supported jurisdictions, without transmitting S0;
- data inventory and retention schedule;
- privacy-impact assessment;
- breach-response runbook;
- review of FTC Health Breach Notification Rule applicability and other applicable laws;
- review of whether any HIPAA statement is applicable; do not claim HIPAA compliance without formal evidence;
- de-identification/re-identification assessment acknowledging that sanitization cannot reduce risk to zero;
- qualified legal/privacy review recorded as a release gate.

Consent does not cure a misleading privacy claim. Do not advertise perfect anonymity, guaranteed de-identification, or therapeutic efficacy.

## 18. Immediate Track L0 — read-only discovery while Phase 6B is active

Begin here. Do not edit files, install dependencies, alter lockfiles, create migrations, stop processes, change provider state, or provision infrastructure during L0.

### Repository and task-state audit

Inspect:

- `pwd`, repository root, Git status, current branch/HEAD, remotes, tags, and worktrees;
- active Codex/agent tasks and files being rewritten, insofar as safely observable;
- current Phase 6B completion/commit/test state;
- running web/worker/bridge/build/test/package-manager processes;
- migration journals and actual applied migration state, read-only;
- package manifests, pnpm lockfile, Node/pnpm/Corepack versions;
- `AGENTS.md`, README, architecture, security, privacy, operations, data model, Phase 6B, Phase 7, ontology, and migration documentation;
- existing feature-flag/config patterns;
- current provider interfaces, browser bundle, PWA/service-worker behavior, logging/telemetry/crash-reporting, auth/session/CSRF, file upload, retrieval, inference, synthesis, output, and Cloud Control flows;
- existing Docker/Compose project names, ports, volumes, networks, DB/Redis namespaces, and local secret controls;
- `.openai/hosting.json`, Netlify, Supabase, GitHub, CI, or deployment state without mutating them.

### Complete S0/S1 data-flow audit

For every place input or raw output can pass, identify:

- process and trust owner;
- file/function/module;
- route/protocol;
- database/table/queue/object store;
- browser storage/cache;
- temporary files;
- logs/metrics/traces/errors;
- analytics/session replay/crash reporting;
- provider and retention;
- embeddings/query expansions/classifications;
- admin/support/export visibility;
- backup/replica behavior.

Treat embeddings, summaries, tags, classifiers, request identifiers, hashes, and expansions as derivatives, not as privacy-neutral metadata.

### Public-package audit

Determine:

- which ontology/Regular Exchange artifacts are already safe and licensed for anonymous distribution;
- whether source texts can legally and intentionally be distributed;
- how private Corpus-18 and active owner revisions remain excluded;
- package size, index format, signature, update/revocation, and device-memory requirements;
- whether current client retrieval can operate completely locally.

### Provider feasibility audit

State exactly which processing modes are actually possible. Verify current official APIs. Do not invent OpenAI OAuth, Responses ephemeral keys, browser-safe standard keys, local model capability, or user subscription-to-API conversion.

### Output of L0

Produce one read-only report with:

1. confirmed repository facts;
2. current Phase 6B collision risk;
3. complete trust-boundary diagram;
4. S0/S1/S2 data-flow diagrams;
5. current privacy violations/gaps;
6. public-package feasibility;
7. device/runtime feasibility matrix;
8. provider-mode feasibility;
9. dependency/license inventory;
10. exact overlapping files/interfaces;
11. recommended accepted commit from which to branch;
12. exact safe-checkpoint condition;
13. rollback/isolation plan;
14. unresolved questions that code cannot answer.

A blocked write checkpoint does not block L0 completion. If Phase 6B remains active/unrecoverable, stop after L0 and state the exact repository condition needed before code begins.

While the write gate is blocked, keep ADR drafts inside the returned read-only report or an explicitly approved scratch location outside the repository. Do not create repository ADR files, task ledgers, lockfiles, or planning artifacts in the active worktree merely to document that it is read-only.

## 19. Safe-checkpoint gate and isolated implementation

Code begins only after all are verified:

1. Phase 6B has an accepted recoverable commit/tag/snapshot. “Accepted” means the active Phase 6B task/lead has explicitly reported its relevant gate green at an exact commit SHA, or the application owner has explicitly designated the SHA; a commit existing is not enough.
2. Its baseline test/CI evidence artifact is recorded at that SHA; known failures are explicit.
3. No migration is half-applied.
4. No process/agent is operating in the same physical worktree that this task will use. Parallel work in a different worktree may continue, but file ownership and later integration conflicts must be coordinated explicitly.
5. The relevant application interfaces are stable enough to adapt narrowly.
6. A separate worktree can be created from the accepted Phase 6B commit.
7. Rollback is documented and tested proportionately.
8. Immediately before branch/worktree creation, the task rechecks the accepted SHA, worktree list, active coordination state, migration state, and lockfile state and records the result.

Create a branch/worktree such as:

```text
codex/sacred-derivative-dual-ledger
```

inside the same repository. Do not create a second product/repository. Do not alter the active Phase 6B worktree.

Use isolated:

- Compose project name;
- ports;
- Docker networks/volumes;
- PostgreSQL database/schema;
- Redis namespace if needed;
- object/archive directories;
- Besu UOL/OCL data directories;
- environment file/templates;
- test keys and chain IDs;
- build caches.

Do not run dependency installation concurrently with Phase 6B lockfile work. Do not copy `.env`. Do not call live OpenAI, Dropbox, Netlify, Supabase, or production services during the prototype. Keep every new feature default-off and undiscoverable from existing production routes.

Never reset, clean, force checkout, rebase, amend, force push, discard, or rewrite Phase 6B history/user work. Establish an explicit file/interface ownership note with the active Phase 6B task before touching shared contracts, migrations, lockfiles, or generated artifacts, and recheck it before integration. If Phase 6B later changes an interface, adapt through a narrow reviewed integration commit from its accepted history; do not overwrite either track.

## 20. Required ADRs before security-sensitive implementation

During L0, draft these inside the read-only report. After the safe checkpoint, create repository ADR files in the isolated worktree and mark them `IMPLEMENTATION_REVIEWED` only after at least one independent privacy/security review and one protocol/application review have resolved or explicitly accepted every high-severity objection. This internal status is not owner approval for production exposure, spending, legal claims, or canonical Regular Exchange change.

1. Sacred Input trust boundary
2. Private Raw Output vs Publication Artifact
3. Processing modes and provider disclosure
4. Public Regular Exchange package and source-publication boundary
5. User-device runtime, capability, and sandbox model
6. Anonymous publication transport and nested encryption
7. Relay/gateway/mixer independence and non-collusion threat model
8. Padding, opaque/valid cohort, Sybil, contributor-independence, and traffic-analysis policy
9. Blinded leaf commitment and receipt protocol
10. Canonical serialization and Merkle tree versioning
11. Encrypted archive and key hierarchy
12. Cryptographic erasure limitations
13. Ledger adapter vs transparency log vs Besu
14. UOL/OCL operational separation and common compromise domains
15. No-bridge invariant
16. Contract immutability/versioning
17. Annotation-attestation semantics and AI authority limit
18. Tag privacy and aggregate promotion
19. Regular Exchange quarantine/admission
20. Owner key/host compromise model
21. Health-app/privacy/consent boundary
22. Feature-flagged migration, rollback, and removal
23. Cost/resource budget

Each ADR must include context, confirmed facts, decision, alternatives, rejected options, privacy/security/operational/cost consequences, migration, rollback, tests, non-guarantees, and unresolved questions.

## 21. Delivery gates after L0

Once the safe checkpoint is green, continue without pausing for another design exercise unless an external account/spend/legal decision is genuinely unavoidable.

### L1 — types, taint boundaries, and feature flags

- branded/opaque types for S0–S6;
- closed schemas with forbidden-field tests;
- logger/tracer redaction and content-free errors;
- serialization prohibitions for S0/S1;
- flags default false for Sacred mode, anonymous publication, archive, annotation, UOL, OCL, and any direct-provider path;
- no UI route can invoke unfinished code.

### L2 — signed public package and local execution proof

- owner-approved public Regular Exchange package only;
- signed manifest, provenance, compatibility, rollback, and revocation;
- device capability gate;
- local retrieval/inference prototype on at least one supported class;
- honest unsupported-device behavior;
- no S0/S1 network serialization/transmission demonstrated by taint/serialization assertions, controlled endpoint decryption, packet review, and content-free log tests together.

### L3 — S1-to-S2 privacy and consent pipeline

- local sanitizer;
- local overlap/re-identification analysis;
- controlled tags;
- preview/consent/reject paths;
- red-team fixtures containing names, rare events, dates, health details, quotations, and intersections;
- no automatic publication.

### L4 — anonymous transport prototype

- nested owner encryption;
- OHTTP outer envelope;
- independently modeled relay and gateway/mixer interfaces;
- padding/delay/shuffle/batch;
- anti-replay TTL isolation;
- simulated local wiring clearly labeled non-production/non-unlinkable;
- timing/size/frequency/collusion tests.

### L5 — archive, blinded commitments, Merkle log, and receipts

- canonical encoding;
- random blinded leaves;
- dummy-padded batches;
- signed tree heads;
- generic bulletin/inclusion-proof flow;
- encrypted S3 archive;
- key rotation/erasure/restore proof;
- no sensitive deterministic hash exposure.

### L6 — dual local ledgers and contracts

- ephemeral EVM contract tests;
- Foundry unit/fuzz/invariant tests;
- feature-flagged Besu UOL/OCL prototypes;
- separate chain configuration/keys/ports/storage;
- same-host non-BFT label;
- no user wallet/token/public RPC/bridge;
- independent consistency monitor.

### L7 — annotation and “What’s New”

- owner annotation-attestation service sees S2/S3 only;
- controlled schemas and separate signer roles;
- signatures prove provenance, not truth;
- aggregate privacy threshold;
- quarantine/report/review flow;
- no canonical mutation.

### L8 — narrow integration with accepted Phase 6B

- additive UI/status surfaces only after all prior gates pass;
- no replacement of owner station, Cloud Control, auth, bridge, queue, retrieval, ontology, or migrations;
- no authenticated-session linkage into anonymous publication;
- exact overlap/diff report;
- full existing test suite plus new privacy/security suites;
- pull-request-ready commits, not merged.

### L9 — production-readiness decision, not automatic deployment

Do not expose anonymous traffic or claim unlinkability until independent relay/mixer, privacy/legal review, budget approval, monitoring, incident response, and production threat-model gates pass. A working local block or contract is not production completion.

## 22. Required security and privacy tests

The build must fail if any test finds:

- S0/S1 in server/network logs, telemetry, analytics, traces, crash reports, databases, queues, object stores, temp files, fixtures committed as realistic sensitive data, backups, browser storage, or service-worker cache;
- input hash, input embedding, query expansion, or pre-declassification input-derived tag leaving the device in Sacred mode;
- hidden reasoning/chain of thought entering S1 publication or S2;
- standard OpenAI key in client code;
- external S2 annotation without the distinct disclosed-processor schema and per-artifact approval;
- silent fallback from Sacred to direct-provider/owner-hosted mode;
- the cloud client changes during a task, lacks reproducible/source/build commitments, or can exfiltrate S0 while the product makes an owner-blind claim;
- private Corpus-18/source bodies in a distributed public package;
- S2 with prohibited PII, rare-event risk, or high input overlap passing automatically;
- the audited reference client allowing publication without exact preview/affirmative approval, or the owner accepting an artifact lacking the client-declared field and second-gate validation;
- authenticated cookie/token/CSRF identity on the anonymous endpoint;
- stable user/device/session/wallet identifier in the envelope, archive, tag, receipt, or ledger;
- unpadded or uniquely sized envelopes;
- unauthenticated, stale, per-user, downgraded, or inconsistently rotated owner archive-ingress key configuration;
- exact timestamps or immediate ledger writes enabling correlation;
- a batch below the configured opaque-envelope gate being delivered, or a post-decryption batch below the valid-artifact gate being retained/committed;
- malformed, duplicate, or Sybil-filled opaque envelopes being counted as distinct valid artifacts;
- pre-/post-mix mapping retained;
- relay and gateway sharing production ownership while the UI claims unlinkability;
- one submission creating one chain transaction;
- deterministic unsalted artifact hash used as a public leaf;
- owner recomputation of `(canonical S2, salt, exact bound hashes) → leaf` disagrees with the client test vector;
- leaf salt on-chain or reused;
- artifact-specific callback/poll identifier in v1;
- lost-response retry, delayed replay, duplicate leaf, or expired retry creating multiple archive/chain effects;
- generic bulletin fetching, CDN/access logs, request timing, or cache keys revealing the user’s target leaf/batch;
- a bulletin with bad signature, stale checkpoint, fork, inconsistent tree size, invalid consistency proof, signer rotation error, validator-set error, or equivocation being accepted;
- a receipt claiming UOL finality from unauthenticated raw transaction/receipt JSON;
- dummy leaves being marked or statistically distinguishable in public bulletins;
- plaintext artifact/individual tags/object IDs/keys in calldata, event, or state;
- UOL calling/reading OCL or OCL calling/reading UOL;
- shared UOL/OCL chain IDs, keys, RPC credentials, storage, or signer domain;
- reverse release channel;
- unapproved/revoked oracle signer or replayed attestation;
- impermissible status reversal;
- AI mutation of canonical Regular Exchange;
- revoked/erased plaintext recoverable after declared erasure;
- a scoped-erasure attestation lacking its versioned controlled-storage/key inventory and evidence set;
- a second-gate-rejected candidate remaining in plaintext, temp storage, logs, queues, backups, search indexes, or a batch commitment;
- a forged `ClientDeclaredApproval` bypassing owner-side deterministic content/privacy validation or being represented as proof of human consent;
- an S5 candidate reproducing or reconstructing a rare phrase/event from constituent S2 artifacts;
- arbitrary micro-app access to host filesystem, local network, owner bridge, credentials, or shell;
- a same-host validator topology described as decentralized/BFT;
- a privacy claim stronger than measured deployment facts.

Run, as applicable:

- unit and integration tests;
- property-based tests;
- contract unit/fuzz/invariant tests;
- canonical-encoding cross-language vectors;
- Merkle inclusion/consistency vectors;
- Playwright user journeys;
- log/database/object-store content scans;
- packet capture in a synthetic test environment;
- timing/size/frequency-correlation simulation;
- ingress-key authentication/rotation/downgrade test;
- opaque-mailbox authentication, replay, acknowledgement, deletion, and Phase 6B bridge-isolation test;
- malformed/Sybil/duplicate cohort-collapse and post-validation purge tests;
- lost-response/retry/expiry state-machine tests;
- signed-bulletin, trust-anchor, finality-proof, fork, split-view, witness, and equivocation tests;
- generic-bulletin access-pattern/CDN-log test;
- dummy-leaf indistinguishability test;
- reference-client bypass/forged-approval test;
- S5 phrase-overlap and semantic-reconstruction tests;
- relay/gateway/owner collusion analysis;
- tag-intersection and re-identification tests;
- replay/idempotency/concurrency tests;
- key rotation/destruction and backup restore tests;
- no-bridge tests;
- owner-host compromise tabletop;
- malware/capability sandbox tests;
- rollback/removal tests;
- SBOM, license, secret, and vulnerability scans.

Use synthetic fixtures only. Never put actual user mental-health disclosures in tests or logs. Scope every negative-test conclusion to the application-controlled components actually inspected. A packet capture can show that tested traffic contains no visible plaintext or forbidden request, but ciphertext alone cannot prove that the encrypted payload omitted S0/S1; pair network tests with client serialization/taint tests and controlled decryption assertions.

## 23. Source and dependency discipline

Reuse maintained, licensed upstream components through narrow adapters. Do not “copy-paste” consensus code or unreviewed cryptography.

Before adding a component:

- inspect whether the repository already provides the capability;
- verify maintained release/source and exact version;
- verify license and transitive licenses;
- pin exact version/digest;
- verify signatures/checksums where supplied;
- inspect lifecycle scripts and browser bundle impact;
- generate/update SBOM;
- run vulnerability review;
- document replacement/removal path.

Candidate technologies are not mandates until repository audit:

- Hyperledger Besu/QBFT for private EVM prototype;
- Solidity + Foundry for contracts/tests;
- maintained Merkle/cryptography library;
- existing PostgreSQL/object storage/queue where boundaries permit;
- existing Keychain/secret controls;
- maintained OHTTP implementation;
- optional Tor Onion ingress adapter;
- existing AI/provider abstraction;
- existing Playwright/CI/Docker tooling.

Do not install arbitrary shell scripts, abandoned forks, vendored tarballs, unofficial blockchain binaries, or new providers merely to satisfy a diagram.

## 24. Cost and resource governance

Track separately for visibility, then reconcile to the one combined whole-system infrastructure ceiling:

- Phase 6B cloud infrastructure;
- local ledger CPU/RAM/disk;
- any anonymity relay/gateway cost;
- OpenAI/provider usage;
- backup/storage growth;
- public-chain cost, which must remain zero.

The ledger prototype must have incremental infrastructure spend of `$0` and use local/open-source components. Report current Phase 6B committed recurring spend before proposing anything else. Do not provision paid validators or anonymity services. If an independently operated production mixer cannot fit the remaining portion of the existing combined `$5/month` ceiling, report the incompatibility and keep production anonymous publication disabled. Never weaken the privacy model to fit the budget silently.

Measure resource effects on the owner Mac. Do not starve the existing Next.js, PostgreSQL, Redis/BullMQ, worker, browser, Dropbox, OpenAI, or backup processes. Provide start/stop/status commands and disk-growth limits. The local owner app must continue to run with every ledger feature off.

## 25. Stop conditions

Stop the write phase and report precisely if:

- Phase 6B lacks a safe recoverable checkpoint;
- overlapping files are actively being rewritten;
- a migration is half-applied;
- the only available path sends S0/S1 to owner/provider while claiming Sacred mode;
- the client cannot perform required local retrieval/inference on the declared device class;
- the public package would expose unapproved/private source material;
- output sanitization cannot meet the stated release threshold;
- required opaque-envelope or post-decryption valid-artifact cohort cannot be reached, or contributor independence is claimed without evidence;
- independent relay/gateway/mixer roles cannot be obtained but unlinkability is claimed;
- implementation requires plaintext/sensitive deterministic hashes on-chain;
- a user wallet, tradable token, bidirectional bridge, or input commitment becomes required;
- UOL/OCL separation cannot be demonstrated;
- a dependency is abandoned, unlicensed, unverifiable, or critically vulnerable;
- the implementation exceeds the budget without explicit approval;
- a legal/privacy review blocks public exposure;
- any product claim would exceed demonstrated guarantees.

Do not treat these as reasons to discard completed read-only analysis or isolated safe work.

## 26. Deliverables and reporting order

Return durable artifacts in this order. Before the safe checkpoint, L0 and ADR drafts remain in the read-only response/approved scratch location; after the gate, materialize the applicable artifacts repository-natively in the isolated worktree:

1. L0 repository/current-task audit
2. trust-boundary and data-flow diagrams
3. S0–S6 invariant matrix
4. processing-mode capability matrix
5. public-package/license feasibility report
6. threat model and privacy-impact draft
7. ADR set
8. overlap/safe-checkpoint report
9. file-level implementation plan
10. S0/S1 taint types and tests
11. local Sacred-mode prototype and capability gate
12. S1-to-S2 sanitizer/consent implementation
13. anonymous transport/mixer prototype
14. archive/blinded Merkle/receipt implementation
15. contracts and dual-ledger adapters
16. annotation/“What’s New” quarantine implementation
17. full test evidence and benchmarks
18. dependency/license/SBOM/vulnerability report
19. migration and rollback plan
20. operations and incident-response runbook
21. privacy copy/non-guarantees/legal gates
22. exact cost/resource ledger
23. pull-request-ready diff and commits, not merged

At every gate distinguish:

- confirmed repository fact;
- externally verified platform fact;
- inference;
- recommendation;
- implemented proof;
- simulated proof;
- unresolved question;
- blocked action.

Use a status of:

- `COMPLETE_LOCAL_PROTOTYPE`
- `BLOCKED_SAFE_CHECKPOINT`
- `BLOCKED_PRIVACY_GATE`
- `BLOCKED_EXTERNAL_OWNER_ACTION`
- `BLOCKED_BUDGET`
- `BLOCKED_INCOMPLETE`

Never report `COMPLETE_LOCAL_PROTOTYPE` merely because a contract deployed. It requires all local acceptance criteria below.

## 27. Local prototype acceptance criteria

All must be demonstrated:

1. Existing Phase 6B history/worktree/data remain recoverable and unmodified by the parallel track.
2. The owner app runs normally with every new flag false.
3. S0 never leaves the user boundary in Sacred mode.
4. No input hash/embedding/tag/identifier enters owner/provider/cloud/ledger state in Sacred mode.
5. S1 remains private by default.
6. The audited reference client requires local sanitization, exact preview, and explicit approval before transmission; owner-side rules revalidate S2 without claiming that the anonymous field cryptographically proves human consent.
7. Private owner sources are absent from the client package.
8. Unsupported devices fail honestly with no silent server fallback.
9. The simulated OHTTP/mix topology is labeled as simulation and does not claim production unlinkability.
10. Nested encryption prevents relay/gateway/mixer from reading S2.
11. The local owner initiates only outbound pulls of signed, mixed batch containers; decryption occurs only after batch retrieval, and below-threshold post-validation candidates are not retained or committed.
12. The artifact-scoped blinded leaf is non-identity-bearing, randomly salted, canonical, retry-idempotent, and tested with self-contained receipts.
13. No individual submission creates an immediate individual chain transaction.
14. Chain state contains only padded batch commitments, batch-head checkpoints, and status metadata; signed bulletins either carry complete verified finality evidence or state the weaker bulletin-only guarantee.
15. UOL and OCL are separate networks/adapters with no reverse or shared state path.
16. Same-host validator limitations are visible in UI/docs/health output.
17. AI annotation sees only S2/S3 and produces noncanonical schema-constrained attestations.
18. No AI/contract automatically mutates the Regular Exchange core.
19. Revocation and scoped cryptographic erasure are represented honestly as append-only state plus off-chain key/purge evidence bound to a declared controlled-storage inventory.
20. No user wallet or transferable/financial token exists.
21. Full existing application tests and new privacy/security tests pass, with pre-existing failures separately attributed.
22. Resource/cost use remains within local and economic limits.
23. Rollback cleanly removes/disables the entire subsystem without harming the existing app.

## 28. Explicit non-guarantees

Place these in technical documentation and any relevant UI before exposure:

- A ledger commitment proves that an authorized committer registered a root under current contract rules. It does not prove artifact truth, safety, authorship, independence, or correct interpretation.
- A model signature proves which service supplied an annotation, not that the annotation is correct.
- A Merkle proof proves inclusion in a committed tree, not metaphysical or scientific truth.
- A private EVM network is not content confidentiality; validators replicate chain data.
- Same-host validators are not decentralized or Byzantine-independent.
- Owner-controlled chains do not protect history from a fully compromised owner without an independently controlled witness/checkpoint; an owner-run monitor is not independent immutability.
- OHTTP/Tor do not defeat all traffic analysis.
- Unlinkability depends on honest client code, role separation, non-collusion, endpoint security, content sanitization, opaque-envelope and valid-artifact cohort behavior, and unknown contributor independence; a cohort count does not prove distinct users.
- Sanitized text or tag intersections can still re-identify a person.
- Browser memory erasure cannot be guaranteed absolutely.
- Owner-supplied cloud code can exfiltrate input if malicious or compromised; reproducible/version-pinned clients reduce but do not erase update-authority trust.
- Cryptographic erasure fails if a recoverable key/plaintext copy remains.
- Client-declared approval is not cryptographic or legal proof that a person consented.
- Sacred mode cannot centrally moderate unseen user intent; it can constrain local capabilities and publication outputs.
- `DIRECT_PROVIDER` discloses input to the provider and is not Sacred mode.
- This system is philosophical/archival, not clinical care or medical advice.

## 29. Authoritative research basis

Reverify current versions at implementation time. Begin with these primary sources:

- [Bitcoin whitepaper](https://bitcoin.org/bitcoin.pdf)
- [Ethereum whitepaper](https://ethereum.org/whitepaper/)
- [Ethereum smart contracts](https://ethereum.org/developers/docs/smart-contracts/)
- [Ethereum oracles](https://ethereum.org/developers/docs/oracles/)
- [Ethereum blockchain storage strategies](https://ethereum.org/developers/docs/data-availability/blockchain-data-storage-strategies/)
- [Solana whitepaper](https://solana.com/solana-whitepaper.pdf)
- [Agave validator documentation](https://docs.anza.xyz/)
- [Besu QBFT](https://docs.besu-eth.org/private-networks/how-to/configure/consensus/qbft)
- [Besu permissioning](https://docs.besu-eth.org/private-networks/concepts/permissioning)
- [EIP-712 typed structured data](https://eips.ethereum.org/EIPS/eip-712)
- [EIP-155 replay protection](https://eips.ethereum.org/EIPS/eip-155)
- [RFC 9458: Oblivious HTTP](https://www.rfc-editor.org/rfc/rfc9458.html)
- [RFC 9292: Binary Representation of HTTP Messages](https://www.rfc-editor.org/rfc/rfc9292.html)
- [RFC 9162: Certificate Transparency Version 2 Merkle proofs](https://www.rfc-editor.org/rfc/rfc9162.html)
- [Tor anonymity limitations](https://support.torproject.org/about-tor/security/attacks-on-onion-routing/)
- [Sigstore/Rekor security model](https://docs.sigstore.dev/about/security/)
- [OpenAI Realtime WebRTC/client-secret guidance](https://developers.openai.com/api/docs/guides/realtime-webrtc)
- [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data)
- [OpenAI API-key safety](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety)
- [OpenAI gpt-oss-20b model information](https://developers.openai.com/api/docs/models/gpt-oss-20b)
- [FTC Health Breach Notification Rule](https://www.ftc.gov/legal-library/browse/rules/health-breach-notification-rule)
- [FTC mobile health app guidance](https://www.ftc.gov/business-guidance/resources/mobile-health-app-developers-ftc-best-practices)
- [HHS consumer-device/app privacy guidance](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/cell-phone-hipaa/index.html)
- [NIST de-identification overview](https://www.nist.gov/publications/de-identification-personal-information)

Do not use these sources as an excuse to import their code or to treat a historical whitepaper as current implementation documentation.

## 30. Final operating instruction

Begin with **Track L0 now**.

If the actual Phase 6B repository already satisfies the safe-checkpoint gate, continue through L1–L8 in the isolated worktree without returning to the owner for another design cycle. Pause only for a genuinely unavoidable external approval, spend, legal decision, or missing authority.

If the safe-checkpoint gate is not yet satisfied, finish the complete read-only audit, ADR drafts within that report, and overlap report; return `BLOCKED_SAFE_CHECKPOINT` with the exact condition that must become true. Do not create repository ADR files or interfere with the in-flight Phase 6B work.

Do not deploy this ledger path to production, expose anonymous traffic, merge to the default branch, provision paid infrastructure, or make public anonymity/health claims in this task. Deliver a rigorously tested, feature-flagged, pull-request-ready local prototype that advances the real application without destabilizing the work already underway.
