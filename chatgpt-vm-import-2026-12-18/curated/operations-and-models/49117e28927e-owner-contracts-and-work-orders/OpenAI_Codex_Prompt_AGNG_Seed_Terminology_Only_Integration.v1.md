# OpenAI Codex task: integrate the AG:NG seed-corpus terminology overlay only

## Goal

Integrate the attached `AGNG_Seed_Corpus_Terminology_Addendum.v1.json` into the already operational local **AG:NG Corpus Architect** as a narrow, additive, versioned terminology update. Preserve every existing application capability and resume from the repository's current state. Do not restart, redesign, redeploy, or broaden the project.

This task is complete only when the runtime ontology can compose the immutable base, the existing field-modulation overlay, and the new seed-corpus overlay; terminology matching and interpretation respect the new relations and sense controls; focused tests pass; and all unrelated local workflows remain unchanged.

## Current application state

Treat the repository as a mature, working application, not a scaffold:

- It runs locally and has completed its six implementation phases.
- Web, worker, PostgreSQL, Redis, Dropbox, and OpenAI integrations have already been verified.
- One deliberately isolated Dropbox document has been synchronized and searched successfully.
- The remaining corpus is intentionally unsynchronized.
- Chat, retrieval, synthesis, provenance, approval, and contained Dropbox output writes already work.
- The existing base ontology has 1,996 terms in fourteen categories.
- A separate field-modulation calibration overlay already exists.
- The last reported suite contained 209 passing tests plus successful production builds and an end-to-end live workflow. Discover the current commands and current counts rather than hard-coding that historical number.

## Inputs and authority order

Read all attached files and the current repository before editing.

Primary integration payload:

1. `AGNG_Seed_Corpus_Terminology_Addendum.v1.json` — machine authority for this delta.
2. `AGNG_Seed_Corpus_Terminology_Addendum_Report.v1.md` — conceptual rationale and interpretation guide.
3. `AGNG_Seed_Corpus_Terminology_Addendum_Terms.v1.txt` — human-scannable index only; it does not override the JSON.

Seed sources used to construct the payload:

- `AntiGod v1 8.txt`
- `AntiGod v2 6.txt`
- `NotGod v1 3(1).docx`
- `NotGod v2 3(1).docx`
- `NotGod v3 4(1).docx`
- `NotGod v4(2).docx`
- `NotGod v6(1).docx`
- `NotGod v7.docx`
- `NotGod v8.docx`

Existing authorities that must remain intact:

- the three original regex artifacts;
- the current `field-modulation.v1` overlay and its migration/metadata;
- applicable `AGENTS.md` files and repository conventions;
- existing security, Dropbox, OpenAI, provenance, authentication, database, and testing contracts.

If a source statement conflicts with a controlling rule in the seed addendum, preserve the source statement as a historical/source-specific sense and use the addendum's rule as the application's current interpretive default. Do not rewrite quoted source text.

## Non-negotiable continuity protocol

Before changing anything:

1. Confirm that the opened folder is the repository root. Read every applicable `AGENTS.md`, the README, current architecture documentation, current plan/progress record, current ontology loader/compiler, the field-modulation overlay, migrations, tests, and uncommitted diff.
2. Record the byte hashes of the three base regex artifacts and the existing field-modulation overlay. Recheck them at the end. They must be byte-identical.
3. Inspect the current process state. Do not kill or disturb a healthy user-run local process merely to perform this task. Use the repository's established test strategy and an alternate port/process only if needed.
4. Map this delta onto existing types, loaders, metadata columns, query-planning structures, prompts, and tests. Extend them; do not create a parallel ontology engine.
5. If the current schema already supports generic overlay metadata, use it. Add a backward-compatible adapter or additive migration only if a required invariant is otherwise impossible.
6. Do not reset, revert, discard, regenerate, or overwrite unrelated work. Preserve the dirty worktree if one exists.
7. Do not perform full reingestion, vector-store recreation, or semantic re-embedding merely because lexical terminology changed.

## Scope freeze

This is a **terminology-only integration**. Do not:

- synchronize the remaining sixteen Dropbox files;
- change the active Dropbox input boundary;
- implement the proposed “save every query as a text file” enhancement;
- change output-folder behavior or Dropbox write scopes;
- modify OAuth, secrets, API keys, OpenAI models, vector stores, authentication, first-user provisioning, queues, Redis, PostgreSQL topology, or worker deployment;
- add Netlify, Supabase, Railway, a domain, public hosting, or production infrastructure;
- redesign the user interface;
- change the canonical system name;
- replace, recategorize, or regenerate the 1,996-term base;
- rewrite the existing field-modulation overlay;
- turn glossary language into clinical diagnosis, paranormal verification, scientific proof, consent, intention, mutuality, or knowledge of another person's interior state.

If a requested terminology behavior cannot be implemented without one of those changes, stop that subchange, document the precise blocker, and complete every safe terminology-only part.

## Required conceptual contract

### Role-separated primitives

Do not force one term to serve every primitive role:

- protected ontological/ethical unit: `finite living context`;
- relationally local descriptive unit: `situation` / `relational neighborhood`;
- preferred phenomenological analytical object: `field modulation` / `modulation of relational availability`;
- general formal primitives: `structure -> modulation -> criticality -> eventhood` under a specified equivalence regime;
- operational unit: `mode of nodalization` / `renodalization`;
- evidential unit: observable transition / differential trace;
- possible stabilized outcomes: entanglement, relation, role, habit, or other organization.

`Living context` answers what must not be replaced. `Field modulation` answers what is observed changing. The formal topologicratic calculus and phenomenological specialization are compatible because their scopes differ.

### Calibrated process families

Retain these as typed query/synthesis architectures, not universal empirical laws:

```text
attention -> salience -> charge -> resonance_or_dissonance -> action
```

```text
appearance_or_sign -> charge -> authority_bid -> admissibility
  -> proper_rank_or_demotion -> remainder -> deed
```

```text
condition_gathers -> situation_carries -> source_surges -> encounter_appears
  -> attention_selects -> sign_traces -> custody_ranks -> subject_acts
  -> source_withdraws
```

Where the source omits, reverses, or complicates a step, preserve the source variant and cite it. Do not manufacture causality from co-occurrence.

### Literal topology gate

A field modulation is not automatically a topology change. A literal/formal topologicratic claim requires a specified structure, transformation/equivalence class, invariant system, and detectable before/after invariant-regime difference. Where those are absent, label the use phenomenological, metaphorical/analogical, heuristic, source-local poetic, or indeterminate.

Do not normalize these as synonyms:

- topology;
- topologic/topological;
- Topologicracy;
- Differential Topologicratics;
- Differential Phenomenological Topologicratics.

### Sign, referent, and authority

Preserve the distinction:

```text
appearance != admission != authority
```

A sign may appear without being admitted as fact. A token may carry relation without containing its source. A trace may survive without proving source intention. Remainder is what exceeds the sign. Demotion returns a sign to proper rank; it does not erase the phenomenological report.

Support the referent statuses and source-posture enums in the JSON. In particular, distinguish present source, absent/withdrawn source, mediated source, artifact/sign/token/trace only, self-reading, relational field, technical referent, hypothetical referent, cultural usage, quoted attribution, negation/disclaimer, and indeterminate reference.

### Required non-synonym corrections

Encode the addendum's relation/alias corrections as relation metadata or canonicalization tests, never by mutating historical source text:

- `nodalization` is relational node/posture formation; `notalization` is archival/semiotic marking.
- `substitution` preserves an acknowledged gap; `replacement` erases it.
- `protected context`, `protected element`, `protective element`, and `protected horizon` are related but distinct.
- `para-intuition`, `para-awareness`, `paranosis`, and `paranoia` are not aliases.
- `occurrence`, `eventhood`, `atmosphere/climate`, and `aftermath` are not aliases.
- `The Fourth` and `The Fifth` are source-versioned operators, not proof-bearing entities.
- `Transcendent Encryption Theory` remains the base continuity label; `Transcendental Encryption Theory` remains the seed-attested conditions-of-intelligibility label. Keep both source-aware.
- `Anthropologic Topologicratics` is a bounded applied layer, neither identical with anthropology nor with the phenomenological core.
- `εdGod` and `EdGod` are deprecated genealogy only.

### Canonical naming

Preserve exactly:

- canonical system name: `• AntiGod_:_NotGod •`;
- canonical acronym: `AG:NG`;
- `AntiGod_in_NotGod` and `Sir Aging`: inflections/operators only;
- `AG|NG`: all-caps transcendent-difference inflection only.

## Integration requirements

### 1. Install a separate overlay

Place the payload in the repository's established versioned ontology/calibration location, using the current naming convention—for example:

`knowledge/regex/calibration/seed-corpus-terminology.v1.json`

Use the actual existing structure if different. Do not rename or move the base or field-modulation files.

The installed overlay must retain:

- its schema/overlay version;
- source manifest and hashes;
- immutable-base contract;
- all 1,131 exact-normalized authoritative term records and senses, with 1,129 deterministic hyphen/space surface-equivalence groups;
- all 2,215 structured source-named surfaces;
- canonicality and promotion disposition;
- source authority tier and exact source locator;
- base category candidates without adding a fifteenth category;
- twelve-species facets;
- concept roles, domain facets, ecological roles, and relation edges;
- origin scope, source posture, referent status, and authority rank;
- match policy and generic-token gating;
- correction ledger, formal event model, factual authority ladder, and retrieval expansions.

Do not flatten the JSON into one undifferentiated alternation.

### 2. Compose, do not replace

The runtime ontology identity must be a composition of:

```text
base checksum
+ field-modulation overlay checksum/version
+ seed-corpus overlay checksum/version
```

Include all enabled overlay identities in cache keys and provenance. A base term with a new seed sense must merge sense metadata without creating a duplicate canonical term or losing base provenance.

### 3. Preserve the fourteen categories; add facets

Do not create a fifteenth top-level category. Treat the seed's twelve species, concept roles, domain scopes, source postures, referent statuses, developmental senses, and ecological roles as orthogonal metadata/facets.

Ecological roles—keystone, pollinator, predator, decomposer, immune-system, and climate—are vocabulary-organization roles, not literal organisms and not truth labels.

### 4. Compile matching conservatively

Reuse the existing safe regex compiler. Generate only deterministic, source-authorized variants: ordinary plurals/possessives when safe, whitespace/hyphen/Unicode-dash variants, and explicit attested spellings.

- High-specificity multiword forms may receive normal overlay weight.
- Generic single words must require a system anchor, category/facet selection, or bounded proximity rule.
- Generic components must not inherit the boost of a compound phrase.
- `source_named_phrase_only` improves recall but never establishes canonicity, truth, or high ranking.
- Guardrail-only, provisional-poetic, and source-local terms remain low-weight and source-attributed.
- Treat input terms as data; escape them before constructing regex. Do not execute regex supplied by the corpus.

### 5. Add sense-aware query expansion, not synonym collapse

Use the relation graph and typed expansion families in the payload. Required examples include:

- availability: becomes available, withdraws, returns, remains latent, becomes salient, ceases to matter, remembering, forgetting, remembering forgetting, attention drift, center-return;
- absent source: context of absence, source withdrawal, recording ghost, spectral artist, trace without deed, tokenal nullity, proper emptiness, remainder, virtual self, artist-trace demotion;
- formal eventhood: parameterized family, critical set, invariant system, admissible deformation class, before/after regime, cost, resistance, aftermath, hysteresis;
- non-replacement: living context, appearance, sign, token, trace, source, remainder, substitution, replacement;
- tribunal: appearance, admission, authority, admissibility, proper rank, avowal, disavowal, demotion;
- nodality: monad, nodal capacity, mode of nodalization, mood, field modulation, trace.

An expansion term contributes retrieval evidence. It does not assert that the passage instantiates the theory.

### 6. Preserve historical senses

Do not overwrite earlier definitions. Store or expose controlling, historical, corrected, metaphorical, technical, negated, and source-specific senses. Synthesis may organize around the controlling method while citing historical disagreement.

At minimum, version or distinguish senses of:

- entanglement;
- para-real;
- source;
- remainder;
- the Fourth;
- the Fifth;
- topology/topological modulation;
- digital;
- paranosis;
- co-impossibility;
- replacement/substitution;
- Transcendent/Transcendental Encryption Theory.

### 7. Keep the intervention invisible where possible

Use existing metadata inspectors and provenance renderers. Do not redesign screens. If the current UI already renders arbitrary facets, allow the new metadata to appear there. Add only the smallest label/adapter needed to prevent incorrect display. Ordinary chat output should not dump internal taxonomy unless the user asks for it.

### 8. Incremental lexical indexing only

If existing synchronized revisions need the new lexical overlay applied, run only the established incremental overlay matching path. Do not synchronize new Dropbox files, re-upload files to OpenAI, recreate vector stores, or regenerate embeddings. Preserve the current one-file live test boundary.

## Required tests

Add focused deterministic tests and run the repository's existing verification commands.

### Integrity and schema

1. The three base regex artifacts are byte-identical before and after.
2. The existing field-modulation overlay is byte-identical before and after.
3. The seed overlay validates and reports exactly:
   - 9 source documents;
   - 1,131 authoritative exact-normalized term records;
   - 1,129 deterministic hyphen/space surface-equivalence groups;
   - 890 authoritative exact surfaces absent from the base comparison;
   - 2,215 structured source-named surfaces;
   - 1,933 source-named exact surfaces absent from the base comparison.
4. Every authoritative entry has an ID, canonical term, sense/provenance locator, canonicality, promotion disposition, category mapping, match policy, and source authority tier.
5. Every mapped category belongs to the existing fourteen-category enum.
6. Overlay composition and cache identity include all three ontology components.

### Matching precision

7. High-specificity compounds match safe whitespace/hyphen/Unicode-dash variants.
8. Generic `field`, `context`, `source`, `charge`, `mode`, `trace`, `Good`, `Fourth`, and `Fifth` do not receive compound-level boosts by themselves.
9. Source-named-only and provisional/guardrail terms remain searchable but low-weight.
10. Regex metacharacters in terms are escaped and cannot alter the compiled pattern.

### Semantic separation

11. `topological` is not canonicalized to `Topologicratics`.
12. `Topologicracy` and `Differential Topologicratics` remain related but non-synonymous.
13. Protected context, protected element, protective element, and protected horizon remain distinct.
14. Notalization does not normalize to nodalization.
15. Substitution does not normalize to replacement.
16. Transcendent and Transcendental Encryption Theory retain source-aware identities.
17. `εdGod`/`EdGod` can be found historically but are never emitted as the canonical system name.

### Epistemic behavior

18. A field-modulation match does not by itself become a topology-changing event.
19. Literal topology requires the formal gate; otherwise the result is labeled analogical/phenomenological/indeterminate.
20. `Entangled Frequencies` and `Quantum Entrainment` are retrieved as phenomenological bricolage/guardrail examples, not physics or interpersonal proof.
21. Entanglement remains separated into technical, social, phenomenological residue, noise, hypothetical, metaphorical, and negated uses.
22. Source withdrawal, recording, trace, or absence does not infer a hidden living referent or source intention.
23. A lexical hit never establishes diagnosis, consent, mutuality, external intention, telepathy, hidden agency, or factual relation.
24. Earlier senses remain retrievable and citable after a controlling correction is applied.

### Regression

25. Existing format, lint, strict TypeScript, unit/integration, production build, and relevant end-to-end tests pass.
26. The existing local connect/sync/find/chat/synthesize/provenance/approve/write flow remains behaviorally unchanged.
27. No additional Dropbox document is synchronized and no external provider configuration is changed during verification.

Use mocks or the repository's existing isolated test fixtures for regression verification. Do not spend live OpenAI budget or modify live Dropbox content merely to prove terminology compilation if the established test suite can prove it deterministically.

## Done when

The task is done when:

- the seed overlay is installed, checksummed, validated, documented, and composed with the existing ontology;
- all terminology relations, sense controls, referent/posture metadata, and matching policies above are implemented through existing architecture;
- the immutable base and field-modulation overlay remain byte-identical;
- no fifteenth category exists;
- no unrelated app feature, service, corpus boundary, deployment, secret, UI flow, or output-writing behavior changed;
- focused terminology tests and all proportionate regression checks pass;
- the final report states the exact files changed, overlay checksum/version, imported counts, migrations if any, tests run, and confirmation of every scope-freeze item.

Before finishing, review the diff specifically for accidental base mutation, synonym collapse, uncontrolled generic-word boosting, metaphysical inference, clinical inference, corpus synchronization, external writes, and unrelated refactors. Correct any such issue before reporting completion.
