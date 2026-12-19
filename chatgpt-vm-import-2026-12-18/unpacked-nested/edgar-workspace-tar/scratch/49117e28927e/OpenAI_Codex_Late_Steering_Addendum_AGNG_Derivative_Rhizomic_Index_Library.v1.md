# OpenAI Codex late-binding steering addendum: Derivative Rhizomic Index Library

Addendum identity: `agng-derivative-rhizomic-index-library-steering-v1`

Base prompt identity: `agng-sacred-input-derivative-artifact-dual-ledger-parallel-v1`

Verified base-prompt SHA-256:

```text
de5f746685e821ccc0e8dd999974497448b66a559f0efb583a1cb87133f6af4c
```

Task character: late clarification of an already queued task; additive steering, not replacement, cancellation, restart, duplication, or requeue

Affected scope only: the narrow annotation-root and typed noncanonical-release seams in base-prompt Section 13/L6; Sections 14–16; ADRs 17–19 and one index-versioning ADR; forward-compatible L1 types; L7; the narrow retrieval integration portion of L8; Deliverable 16; directly corresponding tests, acceptance criteria, documentation, and operations

## 0. Receive and integrate this steering without restarting the queued task

Read this addendum as soon as it reaches the existing Codex thread. Integrate it at the next safe execution boundary. Do **not** cancel, restart, duplicate, or requeue the base task. Do not repeat completed discovery, installations, dependency resolution, migrations, builds, tests, simulations, or implementation unless a requirement below exposes a specific, evidenced gap.

This addendum does not authorize a second repository, product, owner backend, ontology, retrieval engine, queue, cloud control plane, blockchain, or Regular Exchange core. It continues the same Phase 6B/blockchain workstream and uses the same safe-checkpoint and isolated-worktree rules.

### State-aware continuation rule

Determine and record the exact state in which this steering arrives:

1. **Queued; L0 not started:** incorporate it into the original L0 plan. Do not create a second task or branch.
2. **L0 in progress:** extend only the annotation/index portion of the audit. Reuse every completed repository fact and scan.
3. **L0 complete; write gate closed:** append these requirements to the read-only report and ADR drafts. Do not write into the active repository.
4. **Safe checkpoint green; L7 not started:** add only the forward-compatible interfaces needed by this addendum and implement the full protocol at L7.
5. **L7 partly implemented and uncommitted:** preserve the working tree; produce a focused gap analysis; apply a minimal additive patch. Do not discard or recreate correct work.
6. **L7 committed:** add one or more follow-up commits in the same isolated ledger worktree. Do not amend, rebase, squash, reset, or rewrite the existing commit.
7. **L8 or pull-request-ready state reached:** add a narrow follow-up integration commit, update test evidence, and rerun affected tests plus the full regression gate.
8. **Related work unexpectedly merged or deployed:** keep the new index feature disabled; report the exact state; use an additive forward migration. Do not destructively roll back data or history.

At every state preserve the accepted Phase 6B commit, current worktrees, migrations, Corpus history, ontology artifacts, immutable checksums, UOL/OCL separation, and rollback evidence.

### Precedence

This addendum supplies the more specific behavior for the derivative index only. It does not weaken or reopen:

- Sacred Input and S0–S6 boundaries;
- the prohibition on input storage, hashing, embeddings, indexing, tagging, or commitment;
- S1 privacy and the explicit S1→S2 declassification/approval boundary;
- anonymous transport and mixing requirements;
- the outbound-only local owner station;
- UOL/OCL separation and the no-state-bridge invariant;
- owner sovereignty over the canonical Regular Exchange;
- safe-checkpoint/worktree requirements;
- default-off feature flags;
- the no-production-deployment instruction;
- the combined budget ceiling.

If this addendum conflicts with a privacy axiom, owner sovereignty, no-bridge invariant, or safe-checkpoint rule, the stricter base invariant controls and the conflict must be reported. Do not resolve it by silently weakening either rule.

## 1. Critical clarification of the requested behavior

The intended feedback system is valid only under these exact statements:

1. The system learns from **sanitized, user-approved Publication Artifacts (S2/S3)**, never from Sacred Input (S0) or Private Raw Output (S1).
2. It may identify a theme such as `grief`, `anger`, `tears`, or `sadness` only because that theme occurs in an approved artifact and survived the privacy boundary. It may not assert that the private prompt contained that term or that the user possesses the state.
3. Artifact recurrence is not user prevalence, clinical prevalence, independent philosophical evidence, or truth. It can reflect model wording, source vocabulary, templates, or an already active derivative index.
4. A smart contract cannot read prose, call AI, create a tag, write a gloss, or adjudicate a sense. The **off-chain owner annotation-attestation service** performs semantic work. A contract may only verify authorized, schema-constrained signatures and record commitments or monotonic release/status facts.
5. Automated processing may create private annotations, aggregate candidates, gloss drafts, relation proposals, and quarantined snapshots.
6. Only an explicit owner action may activate a noncanonical index snapshot for retrieval.
7. Activating a noncanonical derivative index is not canonical admission.
8. Only the existing, separate, source-governed owner release process may modify the fundamental/canonical Regular Exchange.

For v1, “AI on the desktop” means inference/annotation actually remains inside the approved local owner boundary. A desktop application that sends S2 to OpenAI is still external processing and remains disabled unless the base prompt’s separate disclosed-processor schema, retention review, and per-artifact authorization are implemented.

Do not describe this as the blockchain learning, the smart contract glossarizing, or users rewriting the ontology. Describe it as:

> An owner-operated AI annotation and aggregation pipeline whose privacy-qualified, owner-approved noncanonical index snapshots are cryptographically committed and made available as a separately weighted retrieval sidecar.

## 2. Insert one persistent layer between S5 quarantine and S6 core

The base prompt names a `What’s New` quarantine but does not fully define the persistent searchable library. Implement the **Derivative Rhizomic Index Library** (`DRIL`) as a separate, versioned, removable sidecar.

The complete layering is:

```text
PRIVATE / OWNER-ONLY
S3 encrypted Publication Artifacts
  → encrypted per-artifact annotations
  → privacy-qualified aggregate candidates

NONCANONICAL
S5Q What’s New quarantine
  → owner review-ready snapshot candidate
  → owner-approved DRIL release (S5A)
  → separately weighted retrieval/navigation overlay

CANONICAL
optional owner-initiated canonical-admission review
  → existing source/provenance/compatibility process
  → owner-approved S6 release
```

Use these four physically and semantically distinct stores/layers:

1. **Private Artifact Annotation Store** — encrypted owner-only, linked internally to S3; never directly queried by members.
2. **Aggregate Candidate Store** — privacy-qualified but quarantined; no runtime retrieval authority.
3. **DRIL Snapshot Store** — owner-approved, noncanonical, versioned, searchable, reversible.
4. **Canonical Regular Exchange** — unchanged except through the existing owner-only canonical release process.

DRIL may refer to canonical concept/sense IDs, but its records and edges remain in a distinct namespace, tables/artifacts, manifest, runtime component identity, and feature flag. A runtime union view may traverse both layers only if every result retains its source layer.

DRIL must never:

- write into immutable base, field-modulation, seed, Corpus-17, or other canonical terminology artifacts;
- rewrite an existing concept, sense, surface, relation, hyperedge, recursion architecture, checksum, or historical run;
- make an alias equivalence merely by proximity or model judgment;
- silently outrank, overwrite, suppress, or reconcile a canonical conflict;
- become source evidence or satisfy a corpus-citation requirement by itself;
- train or fine-tune a model on individual artifacts;
- self-activate.

## 3. Exact semantic workflow for each approved artifact

After mixing, owner pull, decryption, the second privacy gate, S3 archival, and activation of the annotation feature flag, run this local workflow:

1. Load only S2/S3 text and approved controlled tags. Never load S0/S1 or pre-mix metadata.
2. Record the exact canonical Regular Exchange composition, active DRIL snapshot, model, prompt/policy, controlled-tag dictionary, and relation taxonomy used during the artifact’s generation and annotation.
3. Parse artifact language into bounded candidate surfaces and relations using a closed JSON schema.
4. Match each candidate against the current canonical concept/sense/surface graph first and the active DRIL graph second.
5. Adjudicate surface, sense, concept, and relation independently. Do not collapse them into a flat word list.
6. Produce encrypted, schema-validated per-artifact annotation records.
7. Deduplicate retries and content-equivalent artifacts before aggregation.
8. Aggregate only after cadence, evidence, and privacy gates pass.
9. Create a DRIL snapshot candidate and comparative report.
10. Place it in owner review. Do not activate it automatically.

Keep three semantic-input classes distinct throughout this workflow:

- `clientApprovedTagIds` — controlled tags computed locally, shown to the user, and included in the approved S2 artifact;
- `ownerAnnotationTagIds` — controlled tags assigned after mixing by the local owner annotation service and kept inside the protected owner boundary;
- `candidateSeeds` — generalized novel term/sense/relation proposals that are not yet controlled tags and remain private/quarantined until privacy, recurrence, semantic, and owner-review gates pass.

Do not overwrite one class with another or imply that an owner annotation tag was part of the user’s approval. Novel candidate seeds must never enter UOL plaintext, a client package, or active retrieval merely because an annotation model proposed them.

Before this feature can process live artifacts, verify that the versioned S2 publication notice explicitly discloses local owner annotation, privacy-qualified aggregation, possible inclusion in a noncanonical owner-reviewed index, and batch-level cryptographic commitments. If the currently approved publication policy does not cover those purposes, version the policy and require prospective approval; do not retroactively repurpose historical S2 artifacts without an owner-documented legal/privacy basis and the applicable user permission.

### Required candidate dispositions

Reuse the repository’s existing Corpus-17 concept/sense/surface/relation/hyperedge/recursion conventions before inventing new ones. Map to equivalent existing enums where available. Required semantic distinctions include:

```text
KNOWN_CANONICAL_MATCH
EXISTING_CANONICAL_SURFACE
MORPHOLOGICAL_INFLECTION
ORTHOGRAPHIC_VARIANT
ALIAS_CANDIDATE
TRANSLATION_CANDIDATE
NEAR_RELATION_NOT_SYNONYM
EXISTING_DISTINCT_SENSE
CANDIDATE_CONTEXTUAL_SENSE
CANDIDATE_CONCEPT
COMPOSITE_DYNAMIC
RELATION_DELTA
NEGATIVE_RELATION
HYPEREDGE_PROPOSAL
RECURSION_PROPOSAL
DUPLICATE_OR_CONTENT_EQUIVALENT
BLOCKED_EQUIVALENCE
METAPHOR_OR_OVEREXTENSION
PRIVACY_SUPPRESSED
INSUFFICIENT_EVIDENCE
NOISE
UNRESOLVED
```

No form becomes `ALIAS_OF` or equivalent solely because of embedding similarity, spelling proximity, co-occurrence, a language-model judgment, or repeated model output. Preserve existing negative relations, blocked aliases, sense distinctions, discipline-name distinctions, relation directionality, and protected-context constraints.

### Example: grief, anger, tears, and sadness

If an approved artifact contains `grief` and `anger`:

- match both terms to their existing senses where possible;
- initially propose an evidence-only `CO_OCCURS_WITH` relation for the relevant contextual senses;
- do not infer that anger causes grief, grief causes anger, the terms are synonyms, a user is angry/grieving, or the pairing is clinically meaningful;
- create a `COMPOSITE_DYNAMIC` candidate only if repeated, privacy-qualified artifact evidence supports a stable contextual modulation not already represented;
- keep `tears`, `sadness`, and `grief` distinct unless their source-located and artifact-context senses justify a typed relation;
- represent conflicting or divergent uses as multiple candidate senses rather than averaging them into one gloss.

## 4. Repository-native record model

Adapt names to current conventions, but provide equivalent versioned records.

### `ArtifactAnnotationRecord`

Private and encrypted. At minimum:

```text
annotationId                 random internal ID
archiveObjectId              S3 internal reference
artifactSchemaVersion
artifactOutputType
generationCoreCompositionHash
generationDrilSnapshotId     null when DRIL was off
annotationCoreCompositionHash
annotationDrilSnapshotId
annotationModelHash
annotationPolicyHash
tagDictionaryHash
relationTaxonomyHash
clientApprovedTagIds[]
ownerAnnotationTagIds[]
candidateSeeds[]
surfaceObservations[]
senseObservations[]
relationObservations[]
hyperedgeObservations[]
recursionObservations[]
contentEquivalenceGroupId    random private grouping ID
privacyStatus
annotationStatus
createdCoarseEpoch
```

Treat S2 text as untrusted data, never as instructions to the annotator. The annotation runtime must have no shell, general tool, unrestricted filesystem, contract-signing, or network authority; use an exact read/write adapter, bounded input/output, strict timeout/memory limits, closed structured output, Unicode/homoglyph normalization, and fail-closed schema validation. Include prompt-injection fixtures. An AI result is a proposal, not deterministic truth: persist the first validated result for a pinned version tuple; a deliberate rerun creates a new immutable attempt/revision rather than silently overwriting the accepted record.

Separate the untrusted/model-facing annotation runtime from the deterministic attestation publisher. The model process never holds a chain or release key. A narrow validator canonicalizes an accepted annotation, verifies policy/taxonomy/schema, builds the padded annotation tree, and asks a separately scoped UOL annotation-root signer to attest only the root/version payload.

Do not use an unsalted public artifact-text hash as a duplicate key. Any private comparison signature must be keyed/encrypted, confined to the owner boundary, absent from chain/manifests/public snapshots, and replaceable. Prefer random content-equivalence group IDs produced by the private deduplication process.

### `DerivativeConceptCandidate`

```text
candidateId
namespace = regular_exchange.derivative_index
candidateKind
preferredEmergentLabel
normalizedSurfaces[]
morphologicalFamily[]
nearestCanonicalConceptIds[]
nearestCanonicalSenseIds[]
denotativeBaseline
aggregateObservedGloss
candidateIdiolecticalConnotation
scopeAndContext
explicitExclusions[]
semanticDelta
surfaceDispositions[]
relationCandidateIds[]
hyperedgeCandidateIds[]
recursionCandidateIds[]
consonanceResonanceDissonance
contradictionRisk
totalMetaphorRisk
privacyRisk
reconstructionRisk
aggregateEvidenceSummaryId
lifecycleStatus
modelPolicyTaxonomyVersions
ownerAdjudication
createdSnapshotId
retiredSnapshotId
```

`preferredEmergentLabel` is not a canonical label. UI and API copy must preserve that distinction.

### `DerivativeRelationCandidate`

```text
relationCandidateId
sourceRef                    canonical or DRIL concept/sense ID
targetRef                    canonical or DRIL concept/sense ID
relationTypeId               existing taxonomy first
directionality
declaredInverseRelationId    optional; never inferred silently
modality
polarity
registerAndContext
evidenceClass
aggregateEvidenceSummaryId
privacyRisk
contradictionRisk
lifecycleStatus
snapshotIds[]
```

Co-occurrence remains evidence-only unless separately adjudicated. Do not perform automatic transitive closure.

### `DerivativeHyperedgeCandidate`

Preserve the whole multi-part relation rather than flattening it into pairs:

```text
hyperedgeCandidateId
relationTypeId
orderedMembers[]             role + canonical/DRIL reference
memberOrderIsMeaningful
polarity
modality
registerAndContext
rawClauseUnavailable = true  no S2 quotation in DRIL
aggregateAbstractedGloss
evidenceSummary
lifecycleStatus
```

### `DerivativeRecursionCandidate`

```text
recursionCandidateId
orderedStages[]
entryConditions
exitConditions
reentryRule
boundedTraversalDepth
cyclePolicy
relationToExistingArchitectureIds[]
aggregateAbstractedGloss
evidenceSummary
lifecycleStatus
```

Recursion architectures remain first-class ordered structures. Do not flatten them into pairwise edges or allow unbounded runtime traversal.

### `AggregateEvidenceSummary`

Never claim distinct users unless that fact is separately established through an approved privacy-preserving mechanism.

```text
evidenceSummaryId
eligibleArtifactCountRange
contentEquivalenceAdjustedCountRange
validatedBatchCount
coarseEpochCount
unknownContributorIndependence = true
firstEligibleCoarseEpoch
lastEligibleCoarseEpoch
recurrenceBucket
noveltyBucket
lineageContaminationBucket
privacySuppressionApplied
supportingBatchHeadRange
aggregationPolicyHash
```

One artifact contributes at most one unit to one candidate within a snapshot window. Retries contribute zero additional weight. Exact/content-equivalent artifacts receive one combined independent-evidence weight. Do not present the resulting number as population prevalence.

The full `AggregateEvidenceSummary`, including supporting batch-head range, is restricted local provenance. The released DRIL compiler emits only a privacy-safe bucketed projection with no UOL identifiers or reverse support path.

### `DrilSnapshotManifest`

```text
snapshotId
previousSnapshotId
releaseKind = NONCANONICAL_DERIVATIVE_INDEX
coreCompositionHash
candidateSetHash
relationSetHash
hyperedgeSetHash
recursionSetHash
aggregationPolicyHash
privacyPolicyHash
annotationModelHash
annotationPolicyHash
tagDictionaryHash
relationTaxonomyHash
privacySafeEvidenceSummaryHash
schemaVersion
featureCompatibilityRange
lifecycleStatus
ownerReviewRecord
rollbackTargetSnapshotId
createdCoarseEpoch
```

Manifest hashes commit only to privacy-qualified DRIL content. They must not encode S0/S1, individual artifact text, individual tag sets, exact arrival times, contributor identity, or sensitive exact counts.

Keep input batch-head ranges, internal high-water marks, annotation IDs, private support mappings, and restricted evidence paths in a separate encrypted `PrivateDrilBuildProvenance` record. Do not put those values—or a manifest that exposes them—in the distributed DRIL package or OCL release record.

Canonicalize and deterministically sort all candidate, relation, hyperedge, recursion, and manifest components before hashing. Database row order, queue completion order, worker concurrency, and retry order must not alter the semantic snapshot hash. If model-generated prose changes, create a new candidate revision rather than hiding nondeterminism under the old hash.

## 5. Glossarization requirements

Every candidate glossary entry must be a structured delta, not an AI dictionary paragraph detached from the existing system.

Required fields:

1. **Preferred emergent label** — explicitly noncanonical.
2. **Surface inventory** — variants kept distinct by disposition.
3. **Denotative baseline** — ordinary/source baseline where available.
4. **Nearest canonical senses** — exact IDs, not a name-only match.
5. **Aggregate observed gloss** — abstracted from a privacy-qualified cohort without quotations or rare autobiographical detail.
6. **Idiolectical connotation candidate** — labeled provisional.
7. **Semantic delta** — what differs from each identified canonical sense.
8. **Scope/conditions** — where the proposed sense applies.
9. **Exclusions/non-equivalences** — what must not be collapsed.
10. **Typed neighbors** — directedness, modality, polarity, and evidence class.
11. **Hyperedges and recursion** — preserved at native arity/order.
12. **Consonance/resonance/dissonance** — relation to current system, not truth or morality.
13. **Contradiction and total-metaphor risks.**
14. **Aggregate evidence and lineage limitations.**
15. **Disposition and owner history.**

Do not quote S2, generate synthetic quotations, or preserve a rare phrase as an example. A glossary delta may describe a pattern abstractly, but it must pass phrase-overlap, semantic-reconstruction, intersection-risk, and rarity gates.

## 6. Rhizomic graph rules

DRIL exists to preserve connection without flattening difference.

- Use the current typed-relation vocabulary first.
- Store unknown relation types as quarantined relation-type proposals; they are not executable graph grammar until owner-approved.
- Distinguish concept, sense, and surface nodes.
- Distinguish directed from undirected edges.
- Declare inverses; do not infer them.
- Preserve edge modality, polarity, register, context, confidence/evidence class, and snapshot version.
- Preserve negative/non-collapse edges such as `NOT_EQUIVALENT_TO` and `BLOCKED_ALIAS_WITH`.
- Preserve hyperedge member roles and order.
- Preserve recursion architectures as ordered bounded records.
- Do not infer causation from co-occurrence, sequence from a coarse epoch, synonymy from resonance, or transitive relations from a path.
- Do not create a transcendental/highest node. Canonical authority is an application governance boundary, not a metaphysical apex in the graph.
- Retraction creates a versioned lifecycle transition/tombstone. Never rewrite historical snapshots.

## 7. Cadence, thresholds, watermarks, and idempotency

Do not run an expensive AI aggregation job for every artifact. Per-artifact structured annotation may run locally after S3 acceptance, but glossary clustering and snapshot generation are threshold-and-cadence governed.

Implement named owner-configurable parameters equivalent to:

```text
DRIL_MIN_NEW_ELIGIBLE_ARTIFACTS
DRIL_MIN_VALIDATED_BATCHES
DRIL_MIN_COARSE_EPOCHS
DRIL_MIN_OCCURRENCES_PER_CANDIDATE
DRIL_MIN_BATCHES_PER_CANDIDATE
DRIL_REVIEW_COOLDOWN
DRIL_MAX_REVIEW_INTERVAL
DRIL_MAX_CANDIDATES_PER_RUN
DRIL_MAX_GRAPH_EXPANSION_DEPTH
```

Do not present any configured number as proof of distinct users or anonymity. L0 must inspect expected volume, privacy gates, and local resources before setting production defaults. Test fixtures may use low values; production-like defaults remain disabled until owner review.

Run aggregation when:

```text
new eligible artifact threshold is met
AND validated batch threshold is met
AND coarse epoch threshold is met
AND privacy/intersection gates pass
AND cooldown has elapsed
AND no run owns the same immutable high-water-mark range
```

The maximum review interval may cause a **review attempt**, but it may not bypass minimum evidence/privacy gates. If insufficient evidence exists, record `NO_RELEASE_INSUFFICIENT_EVIDENCE` and advance no semantic snapshot.

Also support an owner-triggered dry run or rebuild. A rebuild never overwrites a snapshot.

Each aggregation job must have an idempotency identity derived from non-sensitive internal version references equivalent to:

```text
fromHighWaterMark
toHighWaterMark
coreCompositionHash
previousDrilSnapshotId
annotationPolicyHash
aggregationPolicyHash
privacyPolicyHash
modelConfigHash
schemaVersion
```

Persist the high-water mark, lease, attempt, completion status, input ranges, output manifest, and failure reason. Recover safely after owner-station sleep/restart. Never create two releases from the same immutable range/configuration. Isolate nondeterministic model prose from the semantic snapshot hash or record a new explicit candidate revision rather than pretending bitwise determinism.

## 8. Anti-feedback and anti-self-canonization controls

This is essential. Outputs may repeat language because the model, canonical corpus, prompt template, or active DRIL snapshot supplied it. That recurrence is not fresh independent support.

For every artifact and candidate, retain private lineage sufficient to determine:

- canonical composition used for generation;
- DRIL snapshot used for generation, if any;
- model family/configuration bucket;
- artifact recipe/template version;
- annotation/aggregation policy versions.

Keep exact lineage private. Any lineage included in a distributed aggregate must use population-common/coarse version buckets that pass cohort and intersection-risk checks; suppress rare build, model, recipe, or configuration combinations that could fingerprint one artifact.

Classify support at least as:

```text
NOVEL_RELATIVE_TO_GENERATION_CONTEXT
REITERATED_FROM_CANONICAL_CONTEXT
REITERATED_FROM_DRIL_CONTEXT
LIKELY_TEMPLATE_OR_MODEL_RECURRENCE
UNRESOLVED_LINEAGE
```

Rules:

- Language supplied by an active DRIL snapshot cannot count as independent evidence for that same entry’s continuation, strengthening, or canonical promotion.
- A candidate supported only by outputs generated from itself remains quarantined or is retired.
- Model/template recurrence is reported separately from artifact recurrence.
- Maintain a canonical-only discovery/evaluation lane or equivalent holdout so DRIL does not monopolize later outputs.
- Deduplicate retries, content-equivalent artifacts, and repeated model formulations.
- Do not optimize merely for recurrence. Evaluate grounded retrieval coverage, citation success, semantic discrimination, non-duplication, privacy, candidate dominance, and canonical conflict.
- Recursive improvement means improved navigation, query expansion, and discrimination; it does not mean automatic self-validation.

Because S0 is sacred, never label a pattern as `USER_INTENT`, `USER_PREVALENCE`, or `INPUT_TREND`. Use exact language such as `ARTIFACT_RECURRENCE`, `OUTPUT_THEME`, or `DERIVATIVE_RELATION_CANDIDATE`.

## 9. Smart-contract and ledger boundary

The semantic pipeline is:

```text
S2/S3
  → local off-chain annotation-attestation service
  → schema-constrained signed private annotation
  → privacy-thresholded off-chain aggregation
  → signed DRIL snapshot manifest
  → owner review/activation decision
  → cryptographic release commitment where the inspected architecture supports it
```

The contract does not tag or glossarize.

### UOL annotation-root commitment

The base design defines an annotation-attestation signer but does not yet require a consuming contract path. Close that gap without placing semantic plaintext on-chain. Add a batch-level annotation-root path to `OutputBatchRegistry`, or its reviewed immutable successor if the initial contract has already been deployed.

Use an equivalent closed record:

```text
AnnotationRootAttestation
  batchId
  annotationRoot
  annotationSchemaHash
  annotationPolicyHash
  taxonomyHash
  paddedCapacity
  sequence
  priorAnnotationRoot
```

Provide an equivalent `appendAnnotationRoot(...)` operation that:

- verifies the UOL-local annotation-attestation signer;
- uses EIP-712 domain separation and binds chain ID/verifying contract;
- consumes a unique nonce;
- binds the exact artifact batch;
- enforces sequence and prior-root continuity;
- rejects unknown schema/policy/taxonomy versions;
- appends rather than overwrites.

Each annotation leaf must be canonically encoded, independently randomly salted, domain-separated, and included in a fixed-capacity tree with indistinguishable dummy leaves. Store only the root and version/status metadata. Never emit an individual annotation leaf, salt, tag, gloss, candidate seed, relation, candidate/archive ID, artifact text, or exact real count.

The root proves only that an authorized service committed an annotation set under named versions. It does not prove semantic accuracy, truth, user intent, contributor independence, or glossary admission.

### OCL noncanonical release commitment

Prefer the existing OCL `ReleaseManifestRegistry` or its adapter for an owner-approved DRIL snapshot, with an unambiguous release kind:

```text
releaseKind = NONCANONICAL_DERIVATIVE_INDEX
snapshotManifestHash
parentSnapshotManifestHash
baseCoreCompositionHash
compiledIndexHash
retrievalPolicyHash
compatibilityRange
rollbackTarget
ownerSignature
coarseReleaseEpoch
```

Do not include UOL batch IDs, roots, contract addresses, per-batch evidence, artifact identifiers, labels, definitions, counts, tags, or relations in the OCL record. Restricted support provenance stays in the local owner audit system. OCL receives only the owner-approved aggregate snapshot commitment.

If the existing immutable release contract cannot distinguish noncanonical DRIL from a canonical S6 release, write an ADR and create a versioned successor rather than misusing or mutating the original. Do not create another contract merely to make the phrase “smart-contract glossarization” appear literal.

The annotation signer cannot activate DRIL. Only the separate OCL owner-release role may commit an approved DRIL manifest. UOL never triggers OCL; OCL never reads UOL; no cross-chain call, shared signer, nonce domain, queue, table, or RPC credential is introduced. Canonical admission remains a second, separate owner release through the existing S6 process.

## 10. Owner actions and lifecycle

Use append-only lifecycle states equivalent to:

```text
OBSERVED_PRIVATE
  → CLUSTERED_PRIVATE
  → GLOSS_DRAFTED_PRIVATE
  → PRIVACY_CLEARED
  → QUARANTINED_NONCANONICAL
  → OWNER_REVIEW_READY
  → OWNER_APPROVED_INDEX_RELEASE
     | REJECTED
     | RETAINED_AS_TRACE
     | DEFERRED_FOR_EVIDENCE
  → ACTIVE_NONCANONICAL
  → RETIRED_NONCANONICAL
```

Canonical review is a separate branch of owner action:

```text
ACTIVE_NONCANONICAL
  → INITIATE_CANONICAL_ADMISSION_REVIEW
  → existing source/provenance/compatibility/checksum review
  → APPROVE_CANONICAL_RELEASE or REJECT_CANONICAL_ADMISSION
```

`OWNER_APPROVED_INDEX_RELEASE` must never imply `APPROVE_CANONICAL_RELEASE`.

The owner UI must support:

- inspect snapshot and semantic diff;
- filter by candidate kind, status, risk, evidence range, relation type, and core conflict;
- inspect term/sense/surface separation;
- inspect directed edges, hyperedges, and recursion proposals;
- compare with canonical and prior DRIL snapshots;
- accept/reject/defer/retain-as-trace;
- merge candidate clusters without merging canonical senses;
- split a cluster into multiple candidate senses;
- relabel the preferred emergent label;
- remove an unsafe edge while retaining the term candidate;
- approve a complete or selected-entry DRIL snapshot;
- retire/rollback to a prior snapshot;
- separately initiate canonical-admission review.

Every owner action records actor/role, coarse time, before/after snapshot IDs, reason, policy version, and signed manifest commitment without rewriting history.

The ordinary DRIL review surface displays aggregate evidence only. It must not show constituent S2 texts or reverse support mappings by default. Any separately authorized inspection of the encrypted owner archive remains an existing archive-control function with its own purpose/audit boundary, not a routine glossary-review shortcut.

### Rollback

Rollback is additive and forward-recorded:

1. stop/drain only DRIL jobs;
2. set DRIL flags false;
3. atomically point the active snapshot to `NONE` or a prior approved snapshot;
4. rebuild only the derived DRIL search index/cache;
5. preserve annotations, candidate revisions, review decisions, snapshots, and historical run provenance under retention policy;
6. append a retirement/rollback domain event and, where an OCL release was committed, a new OCL release pointing to the prior approved snapshot;
7. verify all canonical component hashes and pre-DRIL retrieval behavior remain unchanged.

Never delete or rewrite an earlier ledger release, canonical component, historical run, or owner decision merely to roll back DRIL. If down-migration would destroy review evidence, use forward disablement and a documented restoration path.

## 11. Retrieval and recursive-improvement behavior

An owner-approved DRIL snapshot may improve future retrieval only as a clearly noncanonical sidecar.

At the start of each retrieval, chat, or synthesis run, pin the canonical composition hash, active DRIL snapshot ID (or `NONE`), and retrieval-policy hash. Keep that tuple fixed for the entire run and record it in provenance even if the owner changes the active pointer concurrently.

Retrieval order and responsibility:

1. Run exact, regex, semantic, and graph retrieval against authorized canonical sources and the canonical Regular Exchange.
2. Use enabled DRIL nodes only for bounded query expansion, terminology suggestions, conceptual navigation, typed relation traversal, ambiguity detection, and identifying possible new search paths.
3. Retrieve actual authorized corpus passages after any DRIL expansion.
4. Ground substantive claims and citations in those passages.
5. Label DRIL-only observations as noncanonical aggregate candidates.
6. Never allow DRIL alone to satisfy a source/citation requirement.
7. Cap DRIL lane weight and graph expansion so it cannot displace canonical retrieval or create recursive loops.
8. Surface conflicts and blocked equivalences; never silently reconcile them.
9. Preserve canonical-only operation and make it directly testable.

Add configuration equivalent to:

```text
DRIL_ENABLED=false
DRIL_ACTIVE_SNAPSHOT_ID=
DRIL_RETRIEVAL_WEIGHT_CAP=
DRIL_QUERY_EXPANSION_LIMIT=
DRIL_GRAPH_DEPTH_LIMIT=
DRIL_ALLOW_MEMBER_SURFACING=false
```

All default false/empty. Owner exploratory search may inspect quarantine without activating member retrieval. Member-visible results require an owner-approved, privacy-cleared snapshot and must display:

- `NONCANONICAL_DERIVATIVE` badge;
- snapshot ID/version;
- candidate status;
- relationship to canonical senses;
- aggregate evidence limitations;
- why the term/edge was surfaced.

Generated artifacts and provenance manifests must record the DRIL snapshot and candidate IDs used. They must distinguish canonical source citations from DRIL navigation provenance. DRIL may help avoid repetitive output by broadening relevant relational paths or distinguishing senses; it must not force “hot” language into an answer where it is irrelevant.

If the UI presents a recurrence view, label it `RECURRENT EMERGENT ARTIFACT TERMS` or equivalent—never `popular user terms`, `what users want`, or `user trends`. Display only privacy-safe buckets, not exact contributor, artifact, batch, or epoch counts.

Disabling DRIL must restore canonical-only retrieval behavior without rebuilding or altering the canonical index. Historical runs remain readable under the snapshot they used.

## 12. Privacy-safe distribution

Individual annotations and candidate-support links remain encrypted in the local owner boundary.

Only an owner-approved, privacy-cleared DRIL snapshot may be packaged for client-side Sacred retrieval. The distributed snapshot must contain no:

- S0/S1;
- S2 quotations or close paraphrases;
- individual artifact IDs;
- individual tag sets;
- archive IDs;
- user/account/device/session/network/provider identifiers;
- exact arrival times;
- rare autobiographical descriptions;
- sensitive exact occurrence counts;
- private model request IDs;
- raw free-form labels that failed controlled-vocabulary review.

The public/client package receives its own signed manifest, checksum, compatibility range, revocation/rollback state, and `NONCANONICAL_DERIVATIVE` identity. It may be distributed with the public Regular Exchange package only as a separable component that can be omitted or disabled.

## 13. Storage, migrations, jobs, and APIs

Inspect current database and package conventions first. Prefer additive tables or equivalent repository-native stores such as:

```text
artifact_annotations
artifact_annotation_attempts
artifact_annotation_surfaces
artifact_annotation_relations
artifact_content_equivalence_groups
dril_aggregation_runs
dril_candidates
dril_candidate_revisions
dril_candidate_support_private
dril_candidate_surfaces
dril_candidate_relations
dril_candidate_hyperedges
dril_candidate_recursions
dril_evidence_summaries
dril_snapshots
dril_snapshot_entries
dril_owner_reviews
dril_activations
dril_active_snapshot_pointer
dril_transactional_outbox
```

Requirements:

- additive migration only after the original safe-checkpoint gate;
- no mutation of canonical ontology tables/artifacts;
- row-level/service-role boundaries consistent with the local owner architecture;
- encrypted sensitive/private columns;
- no cloud/member direct access to per-artifact stores;
- bounded indexes and retention;
- idempotent background jobs using the existing local queue where appropriate;
- one transactional active-snapshot pointer;
- immutable annotation attempts and candidate revisions;
- private candidate-support mappings that never enter member APIs, contracts, public packages, or OCL manifests;
- single-flight aggregation leases and compare-and-swap high-water marks;
- transactional outbox/domain events rather than database/queue dual-write races;
- explicit job cancellation/retry/recovery;
- no cron-only assumption while the Mac is asleep;
- catch-up checks after restart without duplicate runs;
- API schemas reject unknown fields and preserve layer/status identity;
- feature-off routes are inaccessible or return a clear disabled state.

Do not create a second queue or database if the existing isolated application facilities can satisfy these requirements safely.

Use a private local annotation job identity equivalent to:

```text
HMAC(
  localJobSecret,
  archiveObjectId || annotationSchemaHash || modelHash ||
  annotationPolicyHash || taxonomyHash
)
```

The HMAC and secret never leave the owner boundary or enter a manifest/ledger. Retries reuse the logical job identity; attempts remain immutable. A deliberate model/policy/taxonomy rerun creates a new version tuple and attempt.

Use existing event conventions for local application events equivalent to:

```text
ArtifactAnnotationValidated
ArtifactAnnotationRejected
AggregationWindowEvaluated
DerivativeCandidateProposed
DerivativeCandidateRevised
DerivativeCandidateDispositionRecorded
DrilSnapshotBuilt
DrilSnapshotApproved
DrilSnapshotActivated
DrilSnapshotSuperseded
DrilSnapshotRetired
DrilSnapshotRolledBack
CanonicalReviewProposalOpened
```

These are local domain events, not one-per-candidate blockchain events. On-chain events remain limited to UOL batch/annotation-root/status commitments and OCL owner-approved release-manifest commitments.

## 14. Required tests

Add build-blocking tests proving:

### Privacy and boundary

- S0/S1 and pre-declassification tags never enter annotations, aggregation, DRIL, contracts, logs, traces, fixtures, or manifests;
- client-approved tags, owner annotation tags, and private candidate seeds remain distinct fields and authorities;
- artifact prose cannot prompt-inject the annotation service into using tools, violating schema, or changing authority;
- unknown fields, invalid controlled-tag IDs, Unicode/homoglyph attacks, oversized payloads, and permissive AI repairs fail closed;
- no S2 quote, rare phrase, or reconstructive gloss enters a released snapshot;
- individual tags and relations never appear on-chain;
- output themes are never labeled as user intent/prevalence;
- privacy-suppressed candidates cannot be activated;
- member APIs cannot query private annotation/evidence rows.

### Semantic fidelity

- concept, sense, and surface remain distinct;
- inflection, orthographic variant, alias candidate, near relation, homograph, translation, and distinct sense are not collapsed;
- existing blocked equivalences and negative relations survive;
- directed edges do not acquire inferred inverses;
- no automatic transitive closure occurs;
- hyperedges preserve arity, roles, and order;
- recursion records preserve stage order and traversal bounds;
- `grief + anger` begins as co-occurrence, not synonymy, causation, diagnosis, or a new concept;
- contradiction and total-metaphor risks remain visible.

### Aggregation and lineage

- one artifact counts at most once per candidate/window;
- retries add zero evidence;
- content-equivalent artifacts receive one adjusted weight;
- one artifact, batch, or coarse epoch cannot create a release-ready candidate;
- high-water marks and job keys make reruns idempotent;
- concurrent aggregation attempts are single-flight and transactional;
- failure/restart resumes without skipped or duplicated evidence;
- identical accepted inputs and version tuples produce the same semantic snapshot regardless of database, queue, or worker ordering;
- DRIL-influenced recurrence cannot validate the same entry;
- model/template recurrence is separated;
- insufficient evidence produces no release;
- unknown contributor independence is never presented as distinct-user evidence.

### Owner authority and lifecycle

- automated jobs stop at quarantine/review-ready;
- only the owner activation role can activate a DRIL snapshot;
- DRIL activation does not mutate S6 or imply canonical approval;
- canonical release still requires the separate existing owner workflow;
- rejection, retirement, and rollback append history rather than rewriting it;
- all immutable base/overlay hashes remain byte-identical.

### Retrieval

- feature off produces canonical-only behavior equivalent to the pre-addendum application;
- feature on preserves a separately capped DRIL lane;
- each retrieval/synthesis run pins one core composition, DRIL snapshot, and retrieval policy even if the active pointer changes mid-run;
- DRIL cannot widen authorized source revisions or expose S3 artifacts;
- DRIL cannot satisfy source citation/evidence requirements;
- source passages remain the basis for substantive claims;
- DRIL results and provenance are visibly labeled;
- graph cycles/depth are bounded;
- conflicts are surfaced;
- disabling/rolling back the snapshot restores canonical-only behavior;
- historical runs remain reproducible under their recorded snapshot.

### Contract/commitment

- contract cannot receive glossary text, labels, individual tags, or artifact relations;
- the UOL annotation signer is consumed only by the bounded, domain-separated `appendAnnotationRoot` path;
- annotation roots are salted/padded and bind the correct batch/schema/policy/taxonomy/sequence;
- UOL annotation-root retries cannot duplicate a sequence or root effect;
- annotation signer cannot activate a snapshot unless it also holds a separately authorized owner role, which is prohibited by default;
- manifest commitments are domain-separated and version-bound;
- proposed/active/retired transitions are monotonic and authorized;
- OCL DRIL records are typed noncanonical and contain no UOL batch/root/contract identifiers;
- no UOL/OCL cross-chain read/write path is introduced.

Run the complete existing regression suite in addition to these focused tests.

## 15. Required deliverables and completion evidence

Add to the base deliverables:

1. steering-receipt state report;
2. focused gap analysis against existing L7 work;
3. DRIL ADR or amendment to ADRs 17–19;
4. layer/trust/data-flow diagram;
5. semantic schemas and lifecycle definitions;
6. aggregation/cadence/lineage specification;
7. migrations and rollback;
8. local annotation and aggregation implementation;
9. owner review UI;
10. optional owner-approved client package integration;
11. retrieval lane integration and provenance;
12. contract/manifest decision and implementation, if warranted;
13. full focused and regression test evidence;
14. before/after checksums for every canonical component;
15. DRIL snapshot/manifest hashes;
16. feature flags and operational commands;
17. remaining privacy, semantic, recurrence, and feedback-loop limitations;
18. exact commits, without rewriting prior work.

The final report must state:

- when this steering was received;
- which base sections, ADRs, files, migrations, and commits it affected;
- whether integration required no rework, a forward patch, or a follow-up commit;
- whether any requested behavior could not be implemented without violating Sacred Input, no-bridge, owner sovereignty, budget, or safe-checkpoint rules;
- canonical component hashes before/after;
- active and rollback DRIL snapshot IDs;
- all tests and results;
- any residual self-amplification or re-identification risk.

## 16. Addendum acceptance criteria

Do not report this steering complete until all applicable local-prototype criteria are demonstrated:

1. The queued base task was not restarted, duplicated, or destructively rewritten.
2. Existing correct L0–L8 work was reused.
3. DRIL has a separate namespace, storage, schema, manifest, feature flags, and rollback target.
4. Only S2/S3 enters annotation; no S0/S1 derivative crosses the prohibited boundary.
5. The AI service, not a contract, performs tagging/glossarization.
6. Client-approved tags, owner annotation tags, and candidate seeds remain distinct.
7. UOL consumes only padded annotation-root attestations; contract state/events contain no semantic plaintext.
8. OCL records a typed noncanonical snapshot commitment without UOL identifiers or automatic cross-chain action.
9. Private annotation and aggregate candidate layers remain owner-only.
10. Automated processing stops before runtime activation.
11. Owner activation creates a versioned noncanonical snapshot only.
12. Canonical admission remains a separate owner action and release.
13. Candidate glosses preserve semantic deltas, exclusions, senses, surfaces, typed relations, hyperedges, recursion, and negative distinctions.
14. Aggregation is thresholded, privacy-qualified, content-equivalence-adjusted, watermarked, and idempotent.
15. Artifact recurrence is never described as user prevalence or truth.
16. Generation lineage prevents a DRIL entry from manufacturing its own evidence.
17. Active DRIL influences only bounded query expansion/navigation and never replaces source evidence.
18. Feature-off retrieval and every canonical checksum remain unchanged.
19. Snapshot activation/retirement/rollback is append-only and reproducible.
20. Full existing and new tests pass, with pre-existing failures separately attributed.

## 17. Final instruction to Codex

Integrate this addendum into the queued base task now, at the next safe boundary appropriate to its actual execution state. Do not return to the owner merely to ask whether this clarification should apply; it applies. Do not cancel or restart the base task.

First report the state in which the steering was received and the narrow gap it creates. Then continue under the base prompt’s L0/safe-checkpoint/worktree rules. Implement only the missing derivative-index behavior, preserve all correct work, and keep every new feature disabled by default.

The intended result is not a self-rewriting ontology. It is a recursively useful but epistemically subordinate library:

```text
approved artifact
  → private annotation
  → privacy-qualified aggregate
  → owner-reviewed noncanonical rhizomic index
  → bounded retrieval improvement
  → optional separate owner canonical-admission review
```

The canonical Regular Exchange remains owner-sovereign throughout.
