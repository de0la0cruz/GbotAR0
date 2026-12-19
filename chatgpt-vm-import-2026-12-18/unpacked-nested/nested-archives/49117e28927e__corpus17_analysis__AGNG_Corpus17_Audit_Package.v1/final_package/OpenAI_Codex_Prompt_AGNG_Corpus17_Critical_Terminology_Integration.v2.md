# OpenAI Codex task: integrate the critically evaluated Corpus-17 terminology architecture into the existing local AG:NG Corpus Architect

You are OpenAI Codex operating inside the **existing, completed, locally hosted AG:NG Corpus Architect repository**. This is an implementation task against a mature application, not a request to design a new repository, repeat the corpus research, or discuss possible architecture without changing code.

Implement the attached Corpus-17 critical terminology correction as a narrow, additive, versioned, source-aware update to the application’s existing regex/regular-exchange ontology. Inspect the repository first, map the correction onto the architecture already present, implement it through the existing ontology, database, retrieval, synthesis, provenance, and test boundaries, and continue until the proportionate verification suite passes.

Do not restart the six-phase build. Do not create a second application. Do not replace a working ontology engine with a parallel one. Do not deploy or synchronize additional Dropbox documents. Preserve all operational behavior outside this terminology update.

## 1. Current state to preserve

Treat the following as the latest user-supplied state, while verifying repository facts before relying on historical filenames, commands, or test counts:

- The application completed all six implementation/activation phases and is used locally under the local-only option.
- It is a private Next.js/TypeScript application with a BullMQ worker, PostgreSQL/Drizzle, Redis, Dropbox, OpenAI Responses/vector-store retrieval, parsers, regex retrieval, synthesis, provenance, authentication, and deterministic mocks.
- Corpus, Chat, Synthesize, Runs, and Settings already work.
- One intentionally isolated Dropbox source document was synchronized and became searchable. The remaining corpus is intentionally unsynchronized.
- Exact, regex, and semantic retrieval; source-bounded chat; Synthetic Architecture; citation validation; approval; and contained Dropbox artifact/provenance writes have already succeeded.
- The base ontology contains 1,996 terms in fourteen categories.
- A separately versioned field-modulation calibration overlay exists.
- A seed-corpus terminology overlay may already be installed. Discover its exact installed identity, location, schema, migration state, and checksum; do not assume or duplicate it.
- A prior verified suite reported 209 tests, successful formatting/lint/type-check/builds, and a Playwright flow. Discover and report current commands and counts rather than hard-coding that historical number.

Any earlier guide describing the repository as “post-build, pre-activation” is historical. The repository’s present code, local database, migration state, processes, and the latest user-supplied operational verification govern this task.

The repository previously reported at:

`/Users/edgardelacruz/Documents/Codex/2026-07-13/openai-codex-execution-prompt-ag-ng-2`

Work in the repository currently opened by the user. Confirm that it is the real AG:NG repository root by inspecting its package/workspace configuration, applications, packages, knowledge artifacts, migrations, and documentation. Do not create a nested replacement repository if the path has moved.

## 2. Required audit inputs and authority

Locate and read these attached audit deliverables before editing:

1. `AGNG_Corpus17_Critical_Correction_Delta.v1.json` — machine-readable correction proposal and principal implementation payload.
2. `AGNG_Corpus17_Critical_Library_Audit.v1.md` — controlling semantic interpretation and source-by-source rationale.
3. `VALIDATION.md` — executable counting, traversal, integrity, and limitation contract.
4. `AGNG_Corpus17_Audit_Package.v1.sha256` — package integrity manifest.
5. Supporting package material under `source_ledgers/`, `tranche_reports/`, `evidence/`, and `repro/`.

The complete attached package may arrive as `AGNG_Corpus17_Audit_Package.v1.zip`. If so, extract it to a temporary or ignored working location, verify the package checksum manifest, and use the unpacked files as audit inputs. Do not commit the 17 philosophical source documents, extracted texts, reading chunks, or raw candidate pools into the application repository merely because the audit package contains them.

Resolve audit attachments by basename and checksum. The `path` values inside the delta describe the self-contained audit workspace; do not assume they are paths inside the application repository.

Also inspect these existing or attached continuity authorities:

- the three immutable original regex artifacts;
- the installed `field-modulation.v1` overlay and its migration/metadata;
- the installed seed-corpus terminology overlay, if present;
- `OpenAI_Codex_Prompt_AGNG_Seed_Terminology_Only_Integration.v1.md`, if present;
- `Codex_Midflight_Calibration_Addendum_Field_Modulation.md`, if present;
- all applicable `AGENTS.md` files, the repository README, architecture/ontology/security/operations documentation, active plan or progress record, and uncommitted diff.

### Authority order

Apply this order when materials appear to conflict:

1. Security, tenant isolation, source authorization, and non-destructive repository invariants in the working application.
2. Immutable base-artifact bytes and canonical base counts.
3. Installed overlay identities and migrations as historical/versioned facts.
4. `AGNG_Corpus17_Critical_Correction_Delta.v1.json` for the exact proposed machine correction.
5. `AGNG_Corpus17_Critical_Library_Audit.v1.md` for interpretation, non-collapse rules, promotion restraint, and source-development rationale.
6. `VALIDATION.md` for corpus accounting and what the audit does or does not prove.
7. Source passages for source-local senses, including contradictions and superseded formulations.
8. Raw candidate extraction only as a review pool, never as promotion authority.

Never rewrite a quoted source passage to make it conform to the current method. Preserve it as a source-specific, historical, hypothetical, negated, analogical, technical, or conflicting sense as warranted.

## 3. Verified Corpus-17 evidence contract

The audit is not a fabricated summary. It is backed by the uploaded originals, exact hashes, fresh extraction, and reproducible reading ledgers. Validate the attached manifests before implementation:

| ID | Phase | Source | Words |
|---|---|---|---:|
| C01 | seed | `AntiGod v1 8.txt` | 55,056 |
| C02 | seed | `AntiGod v2 6.txt` | 46,522 |
| C03 | seed | `NotGod v1 3(1).docx` | 70,879 |
| C04 | seed | `NotGod v2 3(1).docx` | 83,936 |
| C05 | seed | `NotGod v3 4(1).docx` | 56,895 |
| C06 | seed | `NotGod v4(2).docx` | 72,279 |
| C07 | seed | `NotGod v6(1).docx` | 74,683 |
| C08 | seed | `NotGod v7.docx` | 51,069 |
| C09 | seed | `NotGod v8.docx` | 37,212 |
| C10 | later | `•AntiGod__NotGod• v1.txt` | 35,586 |
| C11 | later | `•AntiGod__NotGod•, v2 3.txt` | 57,260 |
| C12 | later | `AntiGod v3 3.txt` | 25,755 |
| C13 | later | `AntiGod v3 4.txt` | 25,755 |
| C14 | later | `•AntiGod__NotGod•, v3 6(1).txt` | 82,399 |
| C15 | later | `AntiGod v4 5.txt` | 22,847 |
| C16 | later | `•AntiGod__NotGod•, v4 2(1).txt` | 21,769 |
| C17 | later | `AntiGod v5.txt` | 22,262 |

Controlling totals and conventions:

- 17 uploaded source identities: 9 seed and 8 later.
- 842,164 words under the executable Unicode/alphanumeric rule declared in `VALIDATION.md`.
- 548,531 seed words and 293,633 later words.
- C12 and C13 are byte-identical, each with 25,755 words and SHA-256 `820defa2b04b277a81e0a848e4fa0f4662744e868bd2e569a9cdceb028f652b9`.
- Unique textual words after counting the C12/C13 content once: 816,409.
- Exactly 81 authoritative, contiguous reading chunks: tranche A has 25, B has 28, C has 28.
- All chunks hash correctly and reassemble every extracted source byte-for-byte.
- Canonical `Cxx:Lnnn` locators use Python Unicode `splitlines()` semantics.
- The earlier working total of 842,615 is superseded because its executable counter split formatted numbers while its prose said they counted once.

Preserve both C12 and C13 as source identities for citation and provenance. Treat them as one content-equivalence group for frequency, consensus, authority, diversity, and independent-evidence weighting.

## 4. Non-negotiable continuity protocol

Before editing:

1. Confirm the repository root and read every applicable `AGENTS.md`.
2. Inspect the current branch/status and uncommitted diff. Preserve unrelated and user-authored changes.
3. Read the current ontology loader/compiler, overlay composer, term and relation schemas, migrations, lexical indexing path, query planner, retrieval merger, synthesis prompts, provenance format, ontology inspector, tests, and documentation.
4. Locate the base, field-modulation, and seed overlay artifacts. Record their filenames, versions, byte counts, and SHA-256 hashes.
   The audit verified the field-modulation **specification**, not the bytes of the installed runtime JSON; inspect and hash the actual runtime overlay now.
5. Verify which terminology migrations have actually run in the local database. Do not infer migration state from files alone.
6. Inspect active web/worker processes and health without exposing secret values. Do not kill or disturb a healthy user-run local process merely to perform this task.
7. Map every correction below onto the existing types and storage. Extend the present engine; do not create a second ontology, retrieval path, or provenance system.
8. If an item is already correctly implemented, prove it with a focused test and do not duplicate it.
9. Use additive, backward-compatible migrations only where existing generic metadata cannot preserve a required invariant.
10. Take a pre-change test/checksum baseline and a rollback-safe database backup or documented transaction boundary appropriate to the repository’s established local workflow.

Do not reset, revert, discard, mass-regenerate, or overwrite unrelated work. Do not use destructive Git or database commands.

## 5. Absolute scope freeze

This is a **terminology, sense, relation, recursion, and contextual-metadata integration only**. Do not:

- synchronize the remaining Dropbox corpus files;
- change the active Dropbox input boundary or source roots;
- implement automatic saving of every query to an output text file;
- change existing synthesis approval or Dropbox output-writing behavior;
- re-upload corpus files to OpenAI, recreate vector stores, or regenerate embeddings;
- change OAuth, Dropbox scopes, keys, secrets, models, vector-store topology, authentication, first-user provisioning, queues, Redis, PostgreSQL hosting, worker topology, or tenant ownership;
- add Netlify, Supabase, Railway, public hosting, a domain, or deployment infrastructure;
- redesign the UI or navigation;
- replace, reorder, recategorize, or regenerate the immutable 1,996-term base;
- rewrite the field-modulation or seed overlay in place;
- create a fifteenth top-level category;
- promote the raw candidate pool wholesale;
- turn source language into clinical diagnosis, paranormal verification, scientific proof, consent, intention, mutuality, hidden agency, or knowledge of another person’s interior state;
- make any live OpenAI request/upload/vector-store mutation or any live Dropbox read/list/sync/write during this task. Use deterministic mocks and local fixtures. If an unforeseen live-provider check is genuinely necessary, stop and request separate authorization before making it.

If one requested semantic invariant cannot be implemented without violating this freeze, isolate that subchange, document the exact blocker and safe alternative, and complete every other in-scope correction.

## 6. Integration form: compose a correction layer, do not rewrite history

Install the attached correction delta through the repository’s established versioned ontology/calibration location, using its actual convention. A suitable identity would be similar to:

`knowledge/regex/calibration/corpus17-critical-terminology.v1.json`

Use the existing path and naming scheme if different.

The runtime ontology identity must compose, in order:

```text
immutable base checksum
+ field-modulation overlay identity/checksum
+ installed seed-corpus overlay identity/checksum
+ Corpus-17 critical-correction identity/checksum
```

Include every enabled component in ontology cache keys, lexical-index versioning, retrieval provenance, synthesis provenance, and health/debug metadata. Preserve the prior artifacts byte-for-byte.

This correction depends on a known seed-overlay identity. If the installed seed overlay is absent or materially differs from the dependency recorded by the delta, stop **before ontology/database writes**, report the exact hash or schema mismatch and the narrow prerequisite, and leave the working application unchanged. Do not combine seed installation and critical correction opportunistically in this task.

The installed field-modulation runtime overlay is likewise a mandatory preflight dependency. If it is absent or cannot be identified and checksummed unambiguously, stop before ontology/database writes. Do not infer its runtime identity from the calibration specification.

The correction layer must be able to express:

- stable concept identity;
- stable, source-located sense identity;
- deterministic surface variants;
- blocked/tombstoned alias edges;
- same-as/content-equivalence links without normalized-string guessing;
- category union rather than replacement;
- concept roles, domain/species/ecological facets, and historical stage;
- typed positive and negative relations;
- atomic hyperedges and raw unparsed relation clauses;
- recursion-cycle membership;
- source posture, grammatical polarity/modality, referent status, authority rank, scale, voice provenance, and metaphor passport;
- exact Cxx locator and source hash;
- matching policy, ranking, origin, version, and review state.

For base records that lack stable IDs, derive a deterministic reference from the immutable base-artifact identity plus a stable JSON pointer/record locator. Do not derive identity from normalized text alone.

Reuse existing generic metadata and relation stores when they can preserve these fields. Add the smallest normalized tables or JSON-schema extension necessary otherwise. Never store semantic structure only as an opaque prose note when it must govern matching or traversal.

Installation and backfill must be idempotent: applying the same correction twice must create no duplicate concepts, senses, surfaces, edges, hyperedges, annotations, provenance rows, or lexical hits.

## 7. Required identity, alias, schema, and role repairs

Implement every record in the delta rather than relying on this summary. At minimum:

Use programmatic completeness checks. The current delta contains 3 identity repairs, 17 blocked aliases, 8 schema repairs, 4 role/category repairs, 7 recursion architectures, and the complete essential/developmental/relation/non-collapse arrays. Every record must be imported or transformed according to its exact disposition. Evidence-only retention is permitted only where the delta expressly assigns that disposition. An unresolvable adjudicated repair or essential update is a blocker and prevents Definition of Done; never silently skip or downgrade it.

### Concept-identity repairs

1. Merge `Field Custody` and `Field-Custody` into one concept identity with multiple surfaces and source-versioned senses.
2. Merge `Fortune Past-Telling` and `Fortune-Past-Telling` into one concept identity while preserving their materially different C08/C09 senses.
3. Split `Protected / Protective Element` into distinct protected-object and protective/stabilizing-role senses or identities. Retain the slash form as a source-attested surface, not a global synonym.
4. Add stable identities or explicit `same_as` links for base/overlay merges. Do not merge solely by normalized text; the base currently lacks stable per-term IDs and 227 overlay records request merge behavior.

### Executable blocked aliases

Install all 17 source-provenanced blocked edges from `blocked_alias_edges`. They include these required separations:

- Differential Phenomenological Topologicratics versus Differential Topologicratics;
- Differential Phenomenological Topologicratics versus Differential Topologicracy;
- Differential Phenomenological Topologicratics versus Topologicracy;
- phenomenological Topologics surfaces versus formal Topologicratics;
- Topologicratics versus Topologicracy;
- Topologicratics versus generic `topologics`;
- topology/topological versus Topologicratics;
- introjection versus outrojection;
- protected context, protected element, protective element, and protected horizon;
- Transcendent versus Transcendental Encryption Theory;
- para-real versus spiritual register as source-versioned rather than globally synonymous;
- rhizomic, rhizombic, rhizomatic, and Rhizombism as a genealogical/sense family rather than blanket aliases.

Blocked aliases must participate in canonicalization tests and query-expansion controls. A blocked edge prevents synonym collapse; it does not prevent comparative retrieval.

### Schema repairs

- Map the 73 undeclared `phenomenological_report_or_description` values to `phenomenological_report`.
- Retain `methodological_proposal` only for passages/senses that explicitly propose a method, rule, protocol, or discipline. Use `synthetic_framework` where a passage synthesizes architecture without proposing an operation.
- Move `source_local_provisional` from source posture to authority rank in the one affected term record.
- Apply the delta’s exact 86-record selector/list for unanchored alphabetic single-token, normal-ranked, high-specificity matches. Require an anchor, bounded context, explicit facet/category filter, or lower weight; do not assume every selected token is semantically generic merely because it meets the risk selector.
- Apply category union to the exact 41 listed continuity records and their missing inherited categories.
- Repair the malformed post-PhD syllabus normalized value and surface-equivalence key through the correction overlay while retaining the exact source surface.
- Record the actual installed calibration overlay’s ID, version, checksum, and namespace before accepting calibration-derived relations.

### Role/category repairs

- `Living Context`: add `protected_unit` and `context_condition`.
- Remove `protected_unit` from Mode, Mood, Node, Situation, and Token unless a separately sourced secondary sense warrants it.
- `Differential Topologicratics`: include `discipline_and_method`, `framework_operator`, and `source_defined_extension`.
- `Topologicracy`: include `system_names_and_operators` and `discipline_and_method`, with existing-vocabulary roles `framework_operator`, `relational_operator`, and `social_operator`.
- Do not invent undeclared executable role labels when existing roles can express the distinction. Treat each tranche-C `audit_role_label` as explanatory audit metadata, not as a role-enum value; preserve it if the existing schema has an appropriate metadata field, or retain it in correction provenance without expanding the operational role vocabulary.

## 8. Required term and sense integration

Follow each record’s exact disposition; do not flatten all records into canonical high-weight terms.

The delta contains:

- 13 tranche-A term updates;
- 69 tranche-B adjudicated definitions with differentiated promotion/retention statuses;
- 22 tranche-C updates;
- 2 source-local contextual relation nodes;
- 13 formal minimal-event components requiring normal source-defined rank;
- developmental ledgers and conservative recall-only pools.

Essential additions or rank corrections include, without limiting the machine payload:

- validation, validation of validation, invalidation, anti-validation, and performed validation;
- skeptical atmosphere and the rule that atmosphere must not write conduct;
- vicarious relationship and proxy access;
- Notalization;
- Transcendental Encryption Theory as a source-aware name alongside, not replacing, the base Transcendent form;
- Anthropologic Topologicratics as a bounded applied discipline;
- unknown preservation, body as factual governor, absence-can-signify-but-does-not-prove;
- avowal/disavowal operators, surprise salience, field minimization, relation-versus-relationship, and factual destination anchor;
- repair, self-belonging, mammality, periconscious, lower attention/intention states, civil atheism, not-knowing tolerance, Rhizomic Maturation of the Soul, contemplative processing, archival digestion, mutual transformative trace, and artificial proximities;
- De-Objectification and Paranostic Inflation as source-local normal-weight relation nodes, not global metaphysical primitives;
- Parameterized Family, Critical Set, Invariant System, Admissible Deformation Class, Cost Functional, Topologicratic Charge, Topologicratic Derivative, Hysteresis, Critical/Elastic/Event/Stabilized Regime, and Aftermath as constitutive formal-method components.

`field modulation` requires a conditional merge after the runtime field overlay passes identity/checksum preflight:

- if the overlay already has a semantically identical stable concept, attach the Corpus-17 source-located senses to that identity;
- if that concept exists but lacks a stable ID, derive a foreign stable reference from the field-overlay checksum plus a stable JSON pointer/record locator, without modifying the field file;
- if the verified overlay genuinely lacks the concept, add exactly one authoritative concept in the correction layer;
- if the overlay is absent, unidentifiable, or semantically ambiguous, stop before writes rather than inventing an identity.

In every successful branch, expose `field modulation` as an exact, normal-weight search surface on the one resolved concept. Never duplicate the calibration’s methodological center, and leave field-overlay bytes unchanged.

Preserve the discipline-name development explicitly:

- C01’s Differential Topologicracy as coined synthetic discipline;
- C01’s Differential Topologicratics as the broader working grammar/meta-framework;
- C01’s Topologicracy as governance/power of invariant relational structure;
- C09’s later master formulations of Differential Topologicratics and Topologicracy.

Later definitions may control current synthesis without deleting earlier senses. Use the declared predicates `historically_develops_into`, `qualified_by`, `source_version_conflict`, and `superseded_label_for` as source evidence warrants. If coexistence must be represented, store `remains_alongside` as a developmental-ledger status rather than inventing another edge-semantics enum.

## 9. Required non-collapse and namespace architecture

Implement the delta’s sense stacks as typed relations, negative edges, or versioned senses—not aliases. Required negative predicates include:

- `not_identical_to`
- `not_reducible_to`
- `does_not_prove`
- `does_not_authorize`
- `does_not_imply`
- `not_action_governing`
- `not_a_literal_use_of`
- `qualified_by`
- `historically_develops_into`
- `source_version_conflict`
- `superseded_label_for`

Preserve at least these distinctions:

- anthropology / Differential Phenomenological Topologicratics;
- field modulation / entanglement;
- formal topology / disciplined phenomenological analogy / generic change;
- ordinary modulation / topology-changing eventhood;
- atmosphere / occurrence / happening / event / encounter / relation / aftermath;
- category / register;
- iteration / recursion / hysteresis;
- monadic epistemic non-possession / relational unreality;
- custody / ownership / possession;
- fact / optics / narrative / validation;
- salience / proof;
- intuition / projection / paranoia;
- person / persona / artifact ab se / artifact pro se;
- archive / memory / total presence / identity;
- wish / desire / need / deed;
- productive contemplative processing / clinical distress-loop;
- formal quantum entanglement / phenomenological entanglement / para-real resonance;
- entropy / expansion / topological history;
- arousal / authorization; desire / command; charge / consent.

Namespace `Charge` so formal topologicratic, phenomenological-affective, symbolic/semiotic, social/interpersonal, erotic, sacred/theological, and source-local entropic charge do not inherit one another’s authority.

Preserve the four explicit lattices in the audit:

1. architectonic correspondence axes;
2. archive/sourceology distinctions;
3. field/context scale distinctions;
4. recurrence/repetition/iteration/recursion/hysteresis distinctions.

## 10. Rhizomic graph and recursion requirements

The graph layer must be traversable without becoming a synonym factory.

### Rhizomic evidence

The audit retains all 143 explicit `Rhizomic cross-link:` statements from C02. They conservatively yield:

- 163 parsed relations;
- 128 hyperedges;
- 35 directed translations;
- 17 clauses deliberately retained raw rather than misparsed.

All 143 are C02-authored source-explicit statements, not 143 independent-source confirmations. Import or expose them as a versioned **source-attested navigation layer** with stable atomic endpoints, source locator/hash, direction, posture, scope, scale, relation type, authority/review status, and metaphor passport. Preserve unparsed clauses verbatim for review.

Rhizomic adjacency permits comparison and navigation only. It does not establish synonymy, empirical causality, shared ontology, factual transfer, consent, or action authority. A source `becomes` relation is an analogical/cross-domain translation unless separately adjudicated.

### Arrow evidence

The recall-oriented arrow pass contains 166 chains, 348 unique adjacent edges, 11 bidirectional edges, and 12 reciprocal/recursive pairs. Do not install the extractor’s generic `precedes_or_transforms_to` label as final semantics. Store it as evidence pending adjudication or map only source-warranted edges to the exact declared vocabulary:

- `formal_regime_transition`;
- `operational_sequence`;
- `architectonic_correspondence`;
- `register_mediation`;
- `risk_progression`;
- `corrective_response_or_demotion`;
- `threshold_crossing`;
- `recursive_return`;
- `analogical_translation`;
- `developmental_sense_change`;
- `reciprocal_tension`;
- `document_cross_reference`.

### Required source-qualified structures

Install the six architectonic axes, C08’s ten reciprocal diagnostic axes, and its five composite failure/correction pathways with the exact locators in the delta. Keep intermediate pathway labels source-local unless separately promoted.

Represent the seven recursion architectures in the delta, including formal event-history, registerial monad, archive practice, source-sign tribunal, ethical repair, Good-conduct, and the calibrated phenomenological default. Recursion requires re-entry of output, consequence, trace, repair, archive, or aftermath into a later pass. It is not merely repetition.

Sequences may skip, stall, loop, bifurcate, reverse, or remain incomplete. Do not force them into universal deterministic pipelines.

## 11. Context, referent, authority, voice, and metaphor

Regex matching identifies language. It does not determine that a referent exists or that a source statement is true.

Use independent, multi-valued dimensions for:

1. source posture;
2. grammatical modality/polarity;
3. referent status;
4. authority rank;
5. scale;
6. voice provenance;
7. metaphor passport;
8. annotation method/review state.

The grammatical modality/polarity enum is exactly: `affirmative`, `negative`, `interrogative`, `conditional_or_subjunctive`, `quoted_or_attributed`, `mixed`, and `indeterminate`.

The scale enum is exactly: `bodily`, `phenomenological`, `interpersonal`, `social_or_institutional`, `archival`, `formal_mathematical`, `physical`, `cosmological`, and `global_systemic`.

Support the exact controlled values and migration rules in the delta. In particular, distinguish formal technical, synthetic framework, methodological proposal, poetic-philosophical, clinical-ethical, phenomenological report, hypothetical/subjunctive, metaphorical/analogical, cultural/linguistic, quoted/attributed, negated/disclaimed, external claim by source, and indeterminate posture.

Voice must distinguish authorial transcription, quoted third party, cited source, translation, model-generated/model-assisted passage, editorial glossary/synthesis, and indeterminate material. File-level authorship is insufficient for heterogeneous C03 and similar documents.

Every cross-domain analogy eligible for expansion should carry the five-field metaphor passport: source domain, target domain, invariant cargo, admissible deformation, and failure point. Keep scale as its separate dimension. If the existing repository already preserves a regularity-condition field, retain it without making it a new requirement of this correction.

The UI notice remains:

> Contextual status describes the passage’s language; it does not verify or refute the referent.

## 12. Matching, query expansion, retrieval, and duplicate weighting

Reuse the safe regex compiler and present hybrid retriever.

- Escape all corpus terms before compilation.
- Generate only source-authorized deterministic variants: safe plural/possessive, whitespace/hyphen/Unicode-dash, and attested spelling variants.
- Do not let a generic component inherit the boost of a high-specificity compound.
- Apply the exact generic-risk records from the delta.
- Keep provisional poetic, source-local, guardrail-only, technical borrowed, and source-named-only material at its adjudicated weight and provenance.
- Preserve original matched surface, canonical identity, sense, category/facets, origin overlay, locator, and contextual status.
- Expand through typed relations and hyperedges; never through a blocked synonym edge.
- Display each retrieval contribution separately: exact/metadata, lexical regex, relation expansion, contextual transition, semantic relevance, and source-selection constraint.
- Deduplicate near-identical passages and apply C12/C13 content-equivalence deweighting before diversity/consensus calculations.
- A query expansion match contributes retrieval evidence only; it does not assert that the theory is instantiated.

Do only incremental lexical rematching for revisions already synchronized. Do not synchronize new files, recreate embeddings/vector stores, or upload the audit sources to OpenAI.

## 13. Synthesis and epistemic contract

Use the following as the current methodological default while preserving source disagreement:

> Differential phenomenological topologicratics studies differential modulation of relational availability as disclosed in lived experience. It does not posit hidden entities, para-real forces, or paranormal domains from phenomenological experience alone. Its evidence consists of observable or describable changes in attention, salience, memory accessibility, affective charge, resonance/dissonance, bodily state, speech, and action. Its operative scale is relationally local: the evolving neighborhood through which a monad nodalizes, renodalizes, and leaves differential traces.

Apply these rules in server-side instructions and deterministic evaluations:

1. A regex hit proves lexical occurrence only.
2. Distinguish direct source statement, quotation/attribution, faithful paraphrase, and analytical inference.
3. Preserve negation, qualification, uncertainty, historical disagreement, and source-local posture.
4. A phenomenological effect does not prove an invisible cause, para-real entity, mutual entanglement, telepathy, consent, intention, hostile agency, command, or factual relation.
5. Formal topology requires a declared structure, parameterization/transformation or equivalence class, invariant system, and detectable before/after invariant-regime difference. Otherwise label the use phenomenological, analogical, heuristic, poetic, or indeterminate.
6. Anthropology primarily studies human practices, meanings, institutions, material forms, and relational organization. The phenomenological specialization studies modulation of relational fields as disclosed before stabilization into explicit objects. Do not caricature anthropology as merely studying humans “too directly.”
7. Treat field modulation as the preferred analytical object and entanglement as one possible stabilized outcome or description.
8. Use `attention -> salience -> charge -> resonance_or_dissonance -> action` as a source-qualified synthesis hypothesis, never as a universal causal law.
9. Salience, silence, proximity, atmosphere, coincidence, charge, or resonance never independently authorizes conduct.
10. Real action remains governed by facticity, body, vulnerability, context, consent, custody, consequence, and the living person.

Synthetic Architecture and other recipes should expose direct statements, historical/source-specific senses, current methodological organization, conflicts, and unresolved material. Do not dump internal taxonomy in ordinary chat unless it resolves a genuine ambiguity; retain full detail in inspectors/provenance.

## 14. Minimal UI and provenance behavior

Do not redesign screens. Reuse existing inspectors and arbitrary-facet renderers where possible.

Add only the smallest adapters needed so a user can inspect:

- concept versus matched surface;
- current versus historical/source-specific sense;
- blocked alias/non-collapse relation;
- relation type and graph provenance;
- recursion membership;
- source posture, referent status, authority rank, scale, voice, and review state;
- content-equivalence deweighting;
- every enabled ontology component/checksum.

Provenance for a retrieval or synthesis must include base, field-modulation, seed, and critical-correction identities/checksums; annotation and query-expansion versions; source revisions; selected filters; relation edges/hyperedges used; and exact evidence locators.

## 15. Migration and rollback rules

- Prefer no migration if existing versioned JSON metadata is sufficient.
- If a migration is required, make it additive, backward-compatible, tenant-safe, and idempotent.
- Never edit an old migration.
- Test new migrations against the repository’s disposable/test database path; do not migrate a remote or production database.
- Never delete or rewrite indexed source revisions, hits, conversations, synthesis runs, artifacts, or audit events.
- Backfill only metadata required for already-indexed revisions and only through the established bounded job path.
- Make the new overlay independently disableable/rollbackable without corrupting the base or earlier overlays.
- Document rollback as: disable/unpin the correction layer; restore the prior composite ontology identity; invalidate only caches containing the correction checksum; remove or ignore only derived rows tagged with the correction version; leave base/field/seed artifacts, source revisions, vector stores, embeddings, and unrelated data intact. Additive schema may remain inert if destructive down-migration would be unsafe.

## 16. Required validation and tests

Add focused deterministic tests, then run proportionate existing regression checks.

### Audit/package integrity

1. Package checksum manifest passes.
2. Corpus ledger reports 17 identities, 842,164 total words, 816,409 unique textual words, and 81 chunks.
3. C12/C13 hashes are identical and map to one content-equivalence group.
4. Correction JSON parses and validates against a versioned schema.
5. All `Cxx:L` locators fall within manifest line bounds.
5a. Every correction-delta record is accounted for exactly once, and a repeated install is idempotent.

### Immutable composition

6. Base artifacts are byte-identical before/after and retain 1,996 terms and fourteen categories.
7. Field-modulation and installed seed artifacts are byte-identical before/after.
8. Runtime/cache/provenance identity contains every enabled component exactly once.
9. Field-modulation dependency tests cover every branch: absent/unidentifiable overlay aborts with zero writes; an existing concept with ID is reused; an existing concept without ID receives a checksum-plus-pointer foreign reference; verified absence creates exactly one correction-layer concept. Every successful branch resolves to one concept, exposes exact normal-weight `field modulation`, and leaves field bytes unchanged.
9a. A missing or mismatched seed dependency aborts before ontology/database writes and leaves hashes, row counts, and composition unchanged.

### Identity and matching

10. Field Custody surface variants share one identity and retain both senses.
11. Fortune Past-Telling surface variants share one identity and retain developmental senses.
12. Protected/protective forms remain distinct.
13. All 17 blocked aliases prevent canonical synonym collapse while allowing comparative retrieval.
14. Notalization does not normalize to Nodalization.
15. Transcendent and Transcendental Encryption Theory remain source-aware, non-identical names.
16. The exact 86 generic-risk records receive anchoring/lower-weight treatment.
17. The exact 41 category-continuity records use category union.
18. Regex metacharacters remain inert; safe hyphen/space/Unicode-dash variants match.
18a. All four role/category repairs pass deterministic assertions.
18b. The malformed post-PhD normalized value and surface-equivalence key are repaired while the exact source surface remains retrievable.

### Sense, graph, and recursion

19. Early and later Differential Topologicracy/Topologicratics/Topologicracy senses remain separately retrievable and citable.
20. Relation endpoints are stable atomic IDs; prose compounds do not become dangling graph nodes.
21. The 143 C02 Rhizomic statements remain source-attributed, including 128 hyperedges, 35 directed translations, and 17 raw unparsed clauses.
22. Arrow evidence does not enter runtime as generic causality.
23. All installed edge semantics belong to the declared vocabulary.
24. Architectonic/ecological axes, failure pathways, and recursion architectures retain exact provenance and non-causal guardrails.
24a. Targeted retrieval/synthesis tests keep all nine tranche-C developmental conflicts behaviorally active: dominant C10/C11 consonance/resonance/dissonance versus the C17 consonation/resonation/dissonation revision; TET spelling history; productive versus clinical rumination; orientational duty-call versus binding duty; anti-abstraction “not human” versus biological humanity/mammality; para-real ontological agnosticism; virality versus viriality; source-specific charge-order variants versus the calibrated default; and functional real-priority versus ontological superiority.

### Posture and epistemic behavior

25. `phenomenological_report_or_description` migrates to the declared posture.
26. `source_local_provisional` is authority, not posture.
27. Methodological proposal and synthetic framework are distinguished contextually.
28. A denied paranormal referent is not treated as confirmation.
29. A hypothetical para-real passage is not promoted to fact.
30. Physics entanglement remains separate from phenomenological/social/analogical uses.
31. Attention, memory, charge, resonance, silence, or proximity does not infer mutuality, consent, external intention, diagnosis, or invisible causation.
32. Literal topology fails closed when the formal gate is absent.
33. Duplicate C12/C13 passages do not inflate consensus, diversity, or authority.

### Regression and operational boundary

34. Existing format, lint, strict TypeScript, unit/integration, migration, and production-build checks pass.
35. Relevant Playwright/mock flow for connect -> sync -> exact find -> chat -> synthesize -> provenance -> approve -> contained write remains green.
36. No live Dropbox read, listing, synchronization, source mutation, or output write occurs.
37. No live OpenAI request, upload, file/vector-store mutation, or model spending occurs.
38. Current local health and user access remain intact.
39. A disable/re-enable test restores the prior composite/cache identity, suppresses only correction-derived records while disabled, preserves all data, and reinstates the same correction identity idempotently without duplicates.

If the complete regression suite is exceptionally expensive, first run focused tests, then the repository’s established comprehensive command before declaring completion. Do not lower coverage or delete failing tests to obtain a pass.

## 17. Execution sequence

1. Inspect repository root, instructions, diff, processes, ontology composition, schema, migrations, and tests.
2. Verify and unpack the audit package outside committed application paths.
3. Record pre-change checksums and current test/health baseline.
4. Produce a concise mapping from each correction-delta section to existing code/storage/test locations.
5. Implement the versioned critical-correction layer and schema validation.
6. Implement identity merges, blocked aliases, category union, posture/role repairs, and conditional field-modulation merge.
7. Implement or extend stable sense, negative-edge, typed relation/hyperedge, recursion, provenance, and duplicate-evidence representation.
8. Extend matching and retrieval conservatively; perform only necessary incremental lexical rematching through mocks or the established local path.
9. Update synthesis epistemic behavior and minimal inspector/provenance adapters.
10. Add focused tests for every requirement above.
11. Run focused validation, migration checks, format/lint/type-check, existing tests, production builds, and relevant mock Playwright regression.
12. Recompute post-change checksums and prove earlier ontology artifacts are unchanged.
13. Review the diff adversarially for synonym collapse, duplicate concept IDs, uncontrolled generic boosting, untyped/dangling edges, source-locator loss, duplicate-source inflation, metaphysical/clinical inference, unauthorized corpus sync, live external writes, unrelated refactors, and secret exposure.
14. Correct findings and rerun affected checks.
15. Update only the relevant ontology/operations documentation and current plan/progress record.

Do not stop after planning, schema scaffolding, or partial tests. Continue to a verified terminology integration unless a genuine repository-level blocker makes an in-scope invariant impossible.

## 18. Definition of done

This task is complete only when:

- the application composes the immutable base, existing overlays, and one versioned Corpus-17 critical-correction layer;
- no earlier ontology artifact changed bytes;
- all exact identity, alias, posture, role, category, malformed-normalization, and dependency repairs in the delta are operational;
- every promoted or retained term follows its adjudicated disposition;
- historical senses remain source-located and retrievable;
- all Rhizomic, typed-relation, recursion, and negative-edge behavior is traversable without implying synonymy or fact;
- C12/C13 remain separately citable but cannot double-weight evidence;
- matching is conservative and the fourteen top-level categories remain unchanged;
- synthesis follows methodological agnosticism and the literal-topology/action-authority gates;
- existing local workflows and the one-file Dropbox boundary remain unchanged;
- focused and proportionate regression checks pass;
- rollback/disable behavior is documented and its disable/re-enable path is tested;
- the final Codex response reports exact files changed, migrations, overlay identity/version/checksum, imported/adjudicated counts, pre/post immutable hashes, tests and current counts, any unresolved blockers, and explicit confirmation of every scope-freeze item.

Before finishing, state clearly that this was a source-governed terminology correction to the same local application—not a corpus synchronization, output-writing enhancement, hosting change, metaphysical doctrine, or replacement architecture.

Begin now by inspecting the current repository and validating the attached audit package. Then implement the correction through the existing architecture and verify it to completion.
