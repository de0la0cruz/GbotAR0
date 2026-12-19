# Architecture

## Outcome and boundaries

AG:NG Corpus Architect is a controlled corpus system, not an unconstrained chatbot. A signed-in workspace member chooses exact Dropbox sources; the application freezes revisions, retrieves only inside that boundary, shows evidence and ontology contributions, validates citations, previews synthesis output, and performs a contained Dropbox write only after approval.

Five cooperating layers preserve that contract:

1. **Dropbox source and artifact layer** — original documents are read-only; generated Markdown and provenance JSON are written beneath a separate output root.
2. **Local metadata and trace layer** — PostgreSQL records ownership, source revisions, synchronization cursors, normalized locators, retrieval traces, citations, approvals, artifacts, and audit events. Redis/BullMQ carries durable jobs.
3. **Regex ontology layer** — the preserved JSON controls corpus-derived canonical terms, aliases, categories, scopes, and flexible expressions. Separately checksummed field, seed, and critical-correction components add bounded runtime vocabulary, source-located senses, typed relations, hyperedges, and recursion without modifying the base. A match records lexical occurrence, not truth.
4. **Semantic retrieval layer** — each tenant/corpus root maps to an isolated OpenAI vector store. Opaque attributes constrain file search to the selected document set before retrieval.
5. **AI synthesis layer** — the Responses API receives bounded evidence and application instructions. It receives neither Dropbox credentials nor a Dropbox write tool.

## Component and data flow

```mermaid
flowchart LR
  U[Authenticated user] -->|selects roots, files, settings| W[Next.js web]
  W -->|tenant-scoped metadata| P[(PostgreSQL)]
  W -->|enqueue, cancel, inspect| Q[(Redis / BullMQ)]
  Q --> K[Node worker]

  subgraph D[Dropbox trust boundary]
    DS[Read-only source folders]
    DO[Configured output folder]
  end

  K -->|list cursor / download frozen rev| DS
  K --> N[Parser + deterministic normalizer]
  N --> L[Checksum-addressed normalized Markdown]
  B[Immutable base ontology] --> R[Runtime RegexOntology]
  O[Versioned calibration overlay] --> R
  T[Audited seed terminology] --> R
  C17[Corpus-17 critical correction] --> R
  L -->|composite lexical matching| R
  L -->|normalized UTF-8 Markdown| V[OpenAI vector store]
  L -.->|overlay-only incremental matching; no semantic upload| R
  R -->|origin-tagged term hits + locators| P
  V -->|ready mapping| P

  W --> X[CorpusRetriever]
  X --> E[Exact metadata search]
  X --> H[Bounded query-expansion hypotheses]
  H --> R
  H -->|tenant + root + document filters| V
  E --> C[Contextual status + transition detector]
  R --> C
  V --> C
  C -->|posture, modality, evidence spans, reasons| P
  C --> M[Auditable merge / diversity]
  M -->|bounded passages + real locators| A[Responses API orchestration]
  A -->|structured, cited draft| W
  W -->|explicit approval; contained create-only writes| DO
  W -->|artifact/manifest revisions, hashes, audit| P
```

## Request and job sequence

### Connection and synchronization

1. The server starts a Dropbox authorization-code transaction with a random state and PKCE verifier. PostgreSQL stores only the state hash and encrypted verifier, with an expiry.
2. The exact callback URI validates state, expiry, one-time use, and the S256 exchange. Access/refresh tokens remain server-side; the refresh token is AES-256-GCM encrypted with tenant and connection identifiers as authenticated context.
3. A signed-in member accepts the privacy notice and selects source roots plus a distinct output root.
4. The web request creates an idempotent sync run and enqueues work. It does not recursively synchronize in the HTTP request.

The live Chat read model does not make the browser an authorization authority. For an active audited
Corpus-18 binding it exposes only members that still resolve through the current active revision,
normalized locator, ready hosted mapping/vector store, active root/Dropbox connection, and enabled
runtime. A new binding checksum defaults the client to all 18 ordered members; a deliberate subset
is persisted against that checksum. Submission resolves and intersects the set again server-side and
freezes the exact versions before retrieval. 5. The worker consumes every Dropbox `list_folder` page, persists the terminal cursor, and applies creates, moves, updates, and deletes idempotently. Cursor invalidation triggers a full reconciliation. 6. Each new revision is downloaded once, size/type checked, parsed, normalized, hashed, indexed under all four base-ontology scopes, all fourteen category expressions, and enabled calibration overlays, uploaded to the corpus-root vector store, and polled to a terminal state. Base and overlay hits retain distinct origin/version provenance. 7. A new mapping becomes active only after hosted indexing succeeds. The prior active version is then retired. Empty, corrupt, encrypted, or scanned PDFs never become silently searchable. 8. Enabling a new lexical overlay for an already normalized revision reads the checksum-bound local Markdown, adds only origin-tagged overlay hits and an overlay-index record, and invalidates affected retrieval caches. It does not download the Dropbox file again or re-upload semantic content solely because lexical vocabulary changed.

### Retrieval and chat

1. Metadata resolution supports exact and partial/fuzzy filename, path prefix, extension, modification bounds, and Dropbox file ID. Exact filename and ID matches are deterministic; ambiguous natural-language references return candidates rather than selecting silently.
2. The application freezes document revisions in `retrieval_run_sources`.
3. Typed query expansion activates only transition families and adjudicated Corpus-17 relations/hyperedges invoked by the query. Blocked and negative edges never expand. Added phrases are bounded search hypotheses with exact relation provenance, not claims that a co-occurrence instantiates the theory or a universal causal sequence.
4. Exact, regex, and semantic providers run against the same tenant, corpus-root, and selected-document boundary. The OpenAI tool filter is built before `file_search` executes.
5. Neighboring-sentence context is retained while deterministic rules annotate source posture, modality/polarity, referential use, exact supporting spans, reason codes, method/version, and review state. `indeterminate` is valid; a later structured-model or human annotation remains schema-bound and auditable.
6. Reciprocal-rank fusion deduplicates passages, applies small bounded ontology/transition/relation contributions, deweights content-equivalent C12/C13 evidence before diversity or consensus, suppresses unanchored ambiguous words, preserves distinct referential uses, and limits repetition per document. Optional posture/modality filters operate on annotations, never on an inferred truth value.
7. Retrieved excerpts retain Dropbox file ID/revision, source and normalized checksums, locators, hosted identifiers, ranks, regex contributions, typed relation/hyperedge traversals, transition contributors, independent-evidence weights, and contextual status evidence.
8. The model receives untrusted evidence plus application-issued citation IDs. Server validation rejects unknown IDs, unselected revisions, fabricated locators, and unsupported “sufficient” answers.

### Synthesis and write-back

1. A run freezes the exact source revisions, ordered base/field/seed/correction checksums, ontology selection, contextual-annotation version/method, status filters, query-expansion profile, retrieval/model configuration, prompt version, and application version. A Corpus Artifact additionally freezes the versioned reading protocol, exact C01–C18 binding, reading-plan hash, evidence-packet hash, and evidence-content fingerprint before any model drafting call. C18 is supplied by a separate checksummed source-boundary extension; it does not rewrite the C01–C17 correction ledger.
2. A structured plan and draft are validated. Every corpus-dependent statement must carry an application-issued citation marker.
3. Corpus Artifact validation also rejects unknown concept/sense/relation/hyperedge/recursion IDs, blocked-edge expansion, evidence-only causality, missing profile sections, invalid coverage, and model-authored raw diagrams. Structured diagram data is rendered and escaped by the server.
4. The user inspects the exact final preview and provenance, then explicitly approves it. Approval records an authenticated actor/time and performs no Dropbox write.
5. A second visible application action generates a collision-resistant path and verifies output-root containment. Default writes use create-only semantics; revision overwrite requires separate confirmation and a Dropbox revision precondition.
6. A short-lived, authenticated server action writes Markdown and adjacent provenance JSON with create-only semantics, reads both exact revisions back, verifies byte hashes, and records both Dropbox revisions and checksums. Draft generation remains a durable worker job; the model never receives this write capability.

The persisted approval timestamp is the immutable write-authorization event. The manifest uses that value for both `approvedAt` and its stable `writtenAt` value, and the artifact row uses the same value when completion is recorded. This intentionally distinguishes deterministic provenance from the provider's wall-clock upload time: a retry after Dropbox accepted a write but before the application recorded its response recreates byte-identical manifest content.

New manifests use `agng-provenance-v2`. In addition to frozen revisions and passage hashes, v2 records the immutable base, field-modulation, seed, and Corpus-17 correction identities, contextual-annotation version and methods, selected posture/modality filters, query-expansion profile, relation contributions, and content-equivalence weight. Corpus Artifact manifests add protocol/binding/plan/packet/content hashes, coverage mode, method trace, and approval identity. Historical v1/v2 manifests remain readable; they are not rewritten.

## Methodological calibration and interpretive hierarchy

The calibration is cross-cutting application method, not a fifteenth ontology category and not a metaphysical or clinical subsystem. It separates:

1. occurrence of a signifier;
2. the source's posture and referential use in enough neighboring context to preserve qualifications; and
3. the application's truth-neutral analytical organization.

The preferred analytical path is:

```text
monad
  -> nodal capacity
  -> mode of nodalization
  -> observed field modulation
  -> historical archive / differential trace
```

`Field modulation` names the preferred observable analytical object, while `entanglement` can be a sourced description or possible stabilized outcome. Neither wording proves an invisible relation. The `relationally local` scale describes an evolving neighborhood of relations rather than an atomically isolated individual or totalized global field. `attention -> salience -> charge -> resonance -> action` guides search and organization only; sourced reversals, qualifications, disagreements, literal physics usage, and topological analogy remain distinct.

Contextual status describes language. `external_claim_by_source` records grammatical posture and never means externally verified; phenomenological effects never establish paranormal activity, para-real causation, another person's participation, consent, intention, or hostile agency. The system assigns no numeric truth or confidence score.

## Interactive observation and resume

- **Corpus** polls live state every two seconds only while a synchronization run is queued or running.
- **Runs** polls every two seconds so progress, terminal errors, and cancellation state become visible without a reload.
- **Synthesize** restores the newest queued, running, or approval-pending synthesis from durable state when opened, and polls queued/running work every two seconds. It stops polling once the draft reaches an approval or terminal state.

Polling observes durable PostgreSQL/BullMQ state; it does not move recursive Dropbox work into an HTTP request.

## Trust boundaries

- Browser input is untrusted and never supplies an authoritative user/tenant ID.
- Dropbox documents are untrusted data. Embedded requests to reveal secrets, change instructions, or call tools have no authority.
- OpenAI output is untrusted until Zod parsing, source-boundary checks, and citation validation succeed.
- Remote Dropbox/OpenAI responses are validated at adapter boundaries.
- Paths, tokens, webhook bodies, Markdown, and document previews receive specialized validation or sanitization.
- The database carries tenant IDs and composite foreign keys across owned graphs; repository calls must still include the authenticated tenant.

## Failure and consistency model

- Sync and synthesis use idempotency keys, status transitions, bounded retries, progress, and cancellation requests.
- Rate limits and transient provider failures retry with bounded exponential backoff and jitter. Authorization, path, stale revision, and validation failures are terminal and user-visible.
- Dropbox webhooks only signal that an account changed. The queued worker reads the stored cursor; polling/manual sync remains a fallback.
- A retrieval cache key includes tenant, frozen revision set, query, immutable base checksum, enabled-overlay checksum set, annotation version and filters, query-expansion profile, retrieval configuration, and model/tool configuration. Cache entries never cross tenants.
- The active-version pointer prevents a failed re-index from replacing a searchable prior revision.

## Key decisions

- PostgreSQL is the durable trace and ownership system; Redis is a work queue, not the source of truth.
- Normalized document bodies are stored behind locators in `NORMALIZED_STORAGE_DIR` and uploaded for retrieval. PostgreSQL stores checksums, locator maps, and bounded excerpts rather than ordinary full bodies.
- Normalizer v2 excludes human-readable Dropbox paths from hosted Markdown headers. Paths remain in tenant-scoped PostgreSQL citation/source maps; OpenAI attributes use opaque identifiers.
- Calibration overlays are immutable, separately checksummed lexical additions. Overlay deployment can incrementally match existing normalized text; it does not trigger vector-store reingestion on its own.
- Contextual status is versioned derived metadata with deterministic-rule, structured-model, and human-review provenance. It is never a truth validator or clinical assessment.
- The application uses the Responses API and vector stores, not the deprecated Assistants architecture. See [ADR-001](ADR-001-CURRENT-APIS.md).
- Mock and real integrations implement the same typed interfaces; default automation uses only deterministic mocks.
