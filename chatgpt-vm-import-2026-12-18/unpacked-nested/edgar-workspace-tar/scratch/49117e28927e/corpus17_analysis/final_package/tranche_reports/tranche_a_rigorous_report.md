# Tranche A — Critical Audit of the Original and Seed-Updated AG:NG Regular-Exchange Library

## Verdict

The original 1,996-term library and the 1,131-term seed overlay are substantially faithful to the explicitly structured glossaries in C01–C04. They are not yet fully correspondent to the four documents as a relational philosophy.

The remaining problem is not principally another long list of nouns. It is that lexical coverage is much stronger than sense, relation, negation, recursion, and voice-provenance coverage.

Three findings control this audit:

1. Do **not** replace the base, create a fifteenth category, or flatten the historical sources into a new master definition.
2. Add a versioned, source-located **sense-and-relation layer**. Tranche A alone contains 880 relation/recursion-bearing passages and 576 negation/de-collapse passages, whereas the current overlay has 25 relation edges and 20 high-level corrections.
3. Base-term presence must not be treated as semantic completion. `Fatherhood`, for example, is present in the base but has 26 distinct definitional contexts across C01–C03 that are not carried by the current seed overlay.

The application should therefore preserve its present 14-category ontology while adding orthogonal metadata and edge stores. That change is exponential rather than incremental because it changes retrieval from “find terms near each other” to “retrieve the source-attested way in which one sense conditions, qualifies, negates, develops into, or recursively generates another.”

## Coverage and integrity

The complete extracted text of the assigned tranche was traversed, not sampled.

| ID | Source | Manifest words | Unicode logical lines | Bytes | Analysis SHA-256 |
|---|---|---:|---:|---:|---|
| C01 | `AntiGod v1 8.txt` | 55,056 | 6,215 | 392,974 | `854d33d785ce23d985599aa9978e0d3a138837eb248a87f3d7a5c92985961b6f` |
| C02 | `AntiGod v2 6.txt` | 46,522 | 4,464 | 314,432 | `6b767ce3883da17333eedd927558b0c409920e4953db86bb62947fc0de86ce73` |
| C03 | `NotGod v1 3(1).docx` | 70,879 | 1,837 | 420,359 | `221ffde5958a8f276dd189ac5e284d96415803f44d00631ff5520a9cf4ee651d` |
| C04 | `NotGod v2 3(1).docx` | 83,936 | 1,220 | 488,359 | `d1227709c76fac3430eb80f5f43f7fcdfe0d3e751cc74f3e51cb372335448e8f` |
| **Total** | **Four documents** | **256,393** | **13,736** | **1,616,124** | — |

The reproducible reading manifest divides these sources into 25 contiguous chunks totaling 256,393 words. Every chunk exists, all 25 chunk hashes verify, and concatenating them reconstructs each analysis source byte-for-byte. The traversal also accounts for 1,600,556 decoded characters, 256,393 tokens under the corpus word rule, and 23,302 distinct normalized tokens.

### What “complete reading” means here

Two different operations must not be collapsed:

- **Exhaustive machine traversal:** every byte, character, Unicode logical source line, token, sentence-like span, structured heading, definitional construction, negation, and relation-bearing construction was traversed. The machine inventory retains a 23,302-token ledger, 2,153 terminology records, 534 structural markers, 576 negative/de-collapse passages, and 880 relation/recursion passages.
- **Semantic close reading:** source-bearing passages, explicit and implicit definitions, developmental conflicts, epistemic guardrails, relation chains, and high-value absent or mis-modeled terms were reread in context and adjudicated. This is recorded in 22 curated findings.

It would be false to say that an automated occurrence scan is itself an independent philosophical interpretation of every ordinary word. The defensible claim is stronger in the relevant sense: no lexical token was silently dropped, every extracted domain-term candidate received a role and disposition, and every proposed update below rests on contextual source reading rather than frequency alone.

Source citations use stable `Cxx:Lnnn` coordinates under Python Unicode `splitlines()` semantics. The source and reading-chunk manifests use the same logical-line convention and therefore reconcile at every endpoint. Character offsets remain available where a logical line is exceptionally long.

## Audit passes

1. **Integrity pass:** verified source and analysis hashes, word totals, line totals, chunk continuity, and all 25 chunk hashes.
2. **Structural pass:** mapped glossaries, vocabulary maps, formal tiers, syllabus parts, postfaces, narrative notebooks, and internally quoted or model-produced passages.
3. **Terminology pass:** extracted numbered glossary entries, explicit definition labels, compact headings, copular definitions, system-anchored compounds, spelling/hyphen variants, and source-local neologisms.
4. **Role pass:** assigned each candidate one or more roles: primitive/relational unit, operator/process, derived state/effect, formal/borrowed term, phenomenological observable/access term, ethical/custodial term, referent/posture marker, guardrail, system name, or source-local candidate.
5. **Relational pass:** collected directional relations, recursive returns, cross-links, prerequisites, stabilizations, transitions, transmissions, and governance relations.
6. **Negative pass:** collected non-identity, non-reduction, non-proof, non-jurisdiction, and anti-collapse propositions.
7. **Comparative pass:** compared normalized surfaces against the original database and current seed overlay, without assuming that a matching surface means a matching sense.
8. **Developmental pass:** compared early exploratory usage against later formalization without silently rewriting either.
9. **Posture pass:** separated phenomenological report, hypothesis, metaphor, technical borrowing, source-local proposal, explicit denial, quotation/attribution, and factual/action-governing material.

## Source-by-source structural reading

### C01 — `AntiGod v1 8.txt`

C01 begins with a 173-entry, source-designated complete glossary. It moves through system operators, music and muse-pressure, speech and automatic writing, anti-idolatry, intentional constitution, time and recurrence, persona/artifact distinctions, bodily heat and cooling, public/protected context, facticity return, para-real demotion, and consolidated guardrails (`C01:L7-L858`).

It then installs a formal vocabulary map: invariant relational grammar, permitted deformation, topology-change event, critical modulation, ordinary modulation, structural transformation, topology with history, regimes, bifurcation, cobordism, surgery, persistence, information, and hospital-grounded reality reconstruction (`C01:L866-L1465`).

The middle develops the glossary architecture and its dependency order: system names; primitive ontology; event calculus; invariants; charge, power, cost, resistance and efficiency; regime vocabulary; mathematical engines; entropy; cosmology; recoverability; holography; quantum emergence; semantic/social translation; fatherhood; crisis; and guardrails (`C01:L1483-L2340`).

The later tiers supply source definitions and formulas for the general calculus, TET, social and semantic applications, viriality, fatherhood, meta-archive, and controlled crisis analogies (`C01:L2439-L3733`). A further fatherhood/virial-social monograph elaborates responsibility, recognition, role-kernel, place, mark, remainder, information quotient, and the para-real guardrail (`C01:L4703-L5679`).

The most important C01 contribution is not any isolated formal term. It is the explicit dependency structure and the repeated insistence that analogy, intensity, and para-real experience do not license technical or factual identity.

### C02 — `AntiGod v2 6.txt`

C02 opens in lived transcription with conditions, protected elements, medication and biochemical integrity, register announcement, para-intuition/paranosis, transcription noise, acoustic boundaries, heat, public regard, erotic charge, self-custody, and the occlusion/conclusion rule (`C02:L7`; explicit glossary at `C02:L22-L347`).

The thirteen-part syllabus then regularizes the system:

- field-custody and the real/para-real/mixed registers (`C02:L380-L505`);
- relational primacy, invariant grammar, modulation, eventhood, and the foundational chain (`C02:L507-L640`);
- literal topology and the permitted formal engines (`C02:L642-L907`);
- formal event calculus and its regime cycle (`C02:L955-L1430`);
- mark, place, occurrence, remainder, role-kernel, and archive (`C02:L1448-L1652`);
- entropy, information, recoverability, trace, meta-archive, TET, boundary, and horizon (`C02:L1750-L2015`);
- gravity, cosmology, quantum topology, social/semantic recognition, fatherhood, protected context, crisis, and the capstone recursion (`C02:L2034-L3931`).

The postface sequence disavows totalization and returns the system to conduct and finite contexts (`C02:L4033-L4461`).

C02 is the tranche’s clearest controlling formalization. It supports the current literal-topology gate and the role-separated methodological center. It also supplies far more typed cross-links and negative propositions than the present 25-edge relation graph records.

### C03 — `NotGod v1 3(1).docx`

C03 is not one continuous treatise. It is a heterogeneous notebook: compressed aphorisms, social and political observations, literary bricolage, long atmospheric compositions, quoted or model-produced analyses, art and AI reflections, validation/invalidation analysis, fatherhood reflection, and late experiments in topology, information, resonance, context, encryption, and phenomenological presence.

Its apparent disorder is methodologically important. It shows why passage-level voice and posture metadata are necessary. File-level provenance cannot distinguish authorial transcription from quoted material, translation, model-generated analysis, or later editorial synthesis (`C03:L7`, `C03:L881-L883`, `C03:L935`).

Its most consequential contributions are presently underrepresented:

- source-intelligence versus derivative-intelligence (`C03:L87`);
- AI as an interocular with expanded context-horizon and decentered perspectival bandwidth (`C03:L1057`);
- fatherhood as a relational modality rather than a reducible identity, role, biology, or bare fact (`C03:L1094`);
- validation, validation-of-validation, invalidation, anti-validation, and the fact/optics/narrative triad (`C03:L1208`, `C03:L1224`);
- atmosphere as non-event and as a mode of holding event-memory without reifying occurrence (`C03:L1589-L1614`);
- resonance as plural, partial refraction from an originating sound/event (`C03:L1685`);
- the phenomenological lived present as a non-possessed structured experience (`C03:L1695-L1698`);
- context as something that can be transmitted, delocalized, or historically modulated without being identical to its bearer (`C03:L1773-L1774`).

### C04 — `NotGod v2 3(1).docx`

C04 is another extensive notebook/transcription, but it contains several compact, explicitly propositioned architectures.

Its early and middle passages experiment with temporal hinges, topologics, morphology/place/form, points as virtual possibility, topology as a dynamic relational network, grammar as geometry, generative recursion, and the difference between atmosphere, event, and consequence (`C04:L621-L707`). These uses precede the later invariant-grammar restriction and must be retained as historical proto-topologic or phenomenological-metaphorical senses.

The custody monograph is one of the tranche’s most complete ethical structures (`C04:L731-L828`). It defines custody against possession, treasure as value under vulnerability, office against identity/ownership, restrained access, non-use, proportionate sacrifice, legitimate fruits, optical legibility, counterfeit custodianship, the distribution of offices, priority among custodies, and custody as a context nested within social contexts. The current term overlay contains many nouns but not enough of these constitutive edges.

C04 also explicitly distinguishes register from category (`C04:L1003-L1008`), plays with noun/adverb/verb modulation and rhizombic networks (`C04:L1011-L1055`), defines vicarious relationship and proxy access (`C04:L1070-L1080`), and distinguishes analog from digital mediation while listing minimum conditions for a digital life-form (`C04:L1092-L1106`).

## Evaluation of the original library

### What the original library does well

- It provides broad, usable recall across 1,996 terms and 14 categories.
- It includes high-value exact phrases, system names, guardrails, domain vocabularies, and named corpus constructions.
- It already recognizes essential families: system operators, discipline/method, topology/change, register architecture, monad/node/mode, archive/trace, epistemology, ethics, social relation, physics/cosmology, and phenomenology.
- It gives the regex engine a stable and conservative base that should not be destroyed.

### Original-library limitations exposed by C01–C04

1. **Flat strings do not carry senses.** A surface can occur in multiple stages and scopes without a record of which definition is active.
2. **Categories conflate retrieval organization with philosophical ontology.** C04 explicitly says a category and a register are not the same kind of thing (`C04:L1003-L1008`).
3. **Some aliases are too strong.** The base aliases `rhizombic`, `rhizomic`, and `rhizomatic`, even though the sources give them different genealogical, functional, stylistic, and ironic uses (`C03:L935`; `C04:L1032-L1038`).
4. **Base presence masks seed absence.** A base term such as `fatherhood` looks covered although its historical source senses are not represented.
5. **Term lists cannot encode recursive architecture.** The system is explicitly dependency-ordered and cyclic, not merely categorical.

## Evaluation of the updated seed overlay

### What the overlay gets right

- It preserves the base rather than rewriting it.
- It adds source-located senses, authority tiers, promotion dispositions, match modes, roles, domain facets, and historical posture.
- It correctly separates the protected living context, relationally local situation, phenomenological field modulation, formal event calculus, nodalization, observable transition, and possible entanglement outcome.
- It correctly treats field modulation as analytically primary only in the phenomenological specialization, not as a replacement for formal invariant grammar.
- It provides a strong literal-topology gate: specified structure, equivalence/admissible deformation, invariant system, transformation, and detectable before/after difference.
- It correctly makes para-real material phenomenological, hypothetical, symbolic, or indeterminate rather than action-governing fact.
- It correctly de-collapses protected context, protected element, protective element, and protected horizon; notalization and nodalization; Topology and Topologicratics; and Transcendent versus Transcendental Encryption Theory.

### What remains incomplete

The incompletion is structural rather than merely lexical.

| Layer | Current strength | Remaining defect |
|---|---|---|
| Terms | Strong | Implicit prose definitions and base-only seed senses can still be missed. |
| Senses | Substantial | Historical conflicts for base terms are not systematically merged. |
| Relations | 25 curated edges | Far too sparse for the corpus’s explicit rhizomic cross-links and recursive chains. |
| Corrections | 20 strong controls | Too coarse for hundreds of source-specific non-identity and non-proof claims. |
| Provenance | File, line, authority | Does not identify the voice inside heterogeneous documents. |
| Scope | Formal/phenomenological split is good | Generic terms such as `charge` still risk cross-scope collapse. |
| Recursion | Formal regime sequence is present | No general typed mechanism links aftermath/output back into the next condition or regime. |

## Essential updates

### 1. Add a sense-bearing, source-located relation overlay

Every edge should have:

- stable edge ID;
- source term ID and source sense ID;
- relation type;
- target term ID and target sense ID;
- direction;
- Cxx line locator and optional character/sentence offset;
- source posture and voice provenance;
- formal, phenomenological, ethical, social, or poetic scope;
- confidence and authority tier;
- whether it belongs to a recursive cycle;
- negative polarity where applicable.

The relation overlay should be additive. It must not materialize all 880 detected relation sentences as facts. Those passages are a review pool; only source-clear and philosophically consequential edges should be promoted.

The controlling formal recursion is:

`relation → structure → admissible modulation → criticality → eventhood → changed invariant regime → trace/remainder → archive → recoverability → stabilized aftermath → next condition/regime`

This is supported throughout C01’s glossary tiers and C02’s axiomatic, regime, remainder, information, and capstone sections (`C01:L2339-L2340`; `C02:L590-L606`; `C02:L1379-L1394`; `C02:L1670-L1690`; `C02:L3646-L3900`).

### 2. Add a negative/de-collapse graph

Negative propositions should not be stored as aliases or discarded as stop-word-heavy prose. Required relation types include:

- `not_identical_to`
- `not_reducible_to`
- `does_not_prove`
- `does_not_authorize`
- `not_action_governing`
- `not_a_literal_use_of`
- `qualified_by`
- `historically_develops_into`
- `source_version_conflict`

### 3. Merge source senses for base-only surfaces

The clearest example is Fatherhood:

- early relational modality of being-with an innocent, not reducible to identity, role, biology, or bare fact (`C03:L1094`);
- historically stabilized kinship topology (`C01:L3887`);
- layered and not reducible to DNA, gender, law, affect, or word-use (`C02:L3010-L3012`, `C02:L3176-L3184`);
- later role-topology with a responsibility-bearing paternal kernel (`C02:L4171-L4172`).

These senses should be connected developmentally. The early denial of “role” should not be deleted; the later role-kernel should not be weakened. The conflict records a shift from anti-reductive ontology to bounded operational analysis.

### 4. Complete the custody architecture

The overlay already has many custody terms. Add their relations:

- custody `not_identical_to` ownership or possession;
- treasure `is` vulnerable value;
- custodian `holds` office;
- office `exceeds_but_does_not_exhaust` individual;
- office `not_identical_to` identity;
- access and deferral `gate` use;
- non-use `not_identical_to` neglect;
- sacrifice `bounded_by` proportion and preservation;
- custodian `may_reap` fruits of office without consuming treasure;
- optical legibility `enables_risk_of` counterfeit custodianship;
- society `distributes` custodial offices;
- custody context `may_be_nested_within` broader context;
- custodial ontology `is_constitutive_or_emergent_not_exhaustive_essence`.

The fourth setter-up of the custodial triad should remain explicitly source-versioned and hypothetical (`C04:L776-L783`). It must not become a metaphysical entity.

### 5. Add the validation architecture

C03 supplies a complete epistemic-social cluster absent from the library (`C03:L1208`, `C03:L1224`):

- Validation
- Validation of Validation
- Invalidation
- Anti-Validation
- Performed Validation
- Fact / Optics / Narrative
- Skeptical Atmosphere
- Discretion Instead of Paranoia
- Atmosphere Must Not Write Conduct

The controlling relations are:

- validation `does_not_establish` fact;
- validation `requires` validation/corroboration before it becomes a ground;
- anti-validation `may_appear_as` validation;
- optics `concerns` public legibility, not factual proof;
- narrative `organizes` interpretation, not bare fact;
- uncertainty `calls_for` corroboration and discretion, not accusatory closure.

### 6. De-collapse atmosphere, occurrence, eventhood, and aftermath

Atmosphere can be a mode of holding an event-memory or field modulation without itself being an event (`C03:L1589-L1614`). Occurrence is a markable happening at a place (`C02:L1563-L1571`). Formal eventhood requires invariant-regime change (`C02:L556-L568`, `C02:L1296-L1315`). Aftermath is the stabilized and hysteretic condition that follows (`C02:L1337-L1359`). These should be connected but never aliased.

### 7. De-collapse category and register

C04’s exploratory metaphysics says a category concerns formation/essence while a register concerns phenomenal or epiphenomenal modulation; a category may possess several registers (`C04:L1003-L1008`). The essential application is not the metaphysical assertion but the data-model distinction:

- regex category = retrieval organization;
- phenomenological register = mode/posture in which material appears or is spoken;
- one passage or term may participate in several registers;
- register does not determine ontology or authority.

### 8. Preserve early dynamic topology as a historical sense

C04 treats topology experimentally as pattern, dynamic relational structure, grammar, and metaphor-generating network (`C04:L641`, `C04:L665-L699`). C01-C02 later impose the stricter invariant-grammar gate. Store the former as `proto_topologic`, `phenomenological_metaphor`, or `source_exploratory`; use the latter as the controlling literal sense.

### 9. Namespace charge

At least three families must remain separate:

| Charge family | Sense | Control |
|---|---|---|
| Formal topologicratic charge | Invariant jump or changed topological quantity | Belongs to the formal event tuple. |
| Phenomenological/affective charge | Salience-organized intensity, attraction, fear, urgency, or semantic pressure | Derived after attention/salience; does not prove eventhood. |
| Symbolic/social/erotic/sacred charge | Context-specific meaning or affective loading | Not formal charge unless a specified invariant changes. |

The generic relation `salience precedes charge` should point only to the phenomenological sense, not formal topologicratic charge (`C02:L1072-L1084`; `C02:L3263-L3273`; `C01:L92-L98`).

### 10. De-collapse the rhizome family

Query expansion may connect these, but canonical identity should stop:

- `rhizome`: root concept/noun;
- `rhizomatic`: established or genealogically Deleuzian adjective;
- `rhizomic`: corpus functional adjective for lateral connection;
- `rhizombic`: signature stylization and system-writing mode;
- `Rhizombism`: ironic source-local counter-definition, “philosophy of zombies,” not a governing school (`C04:L1033`).

### 11. Reconcile monadic access and relational realism

C04 says an external monad is only virtually available from within another monad and defines vicarious access through a proxy (`C04:L1070-L1080`). C01-C02 say a relation can be real when it bears stabilized consequence, recognition, or responsibility (`C02:L2705-L2720`). The synthesis is epistemic non-possession:

`another living context is never exhaustively possessed in experience` does not imply `relations are unreal`.

### 12. Promote Vicarious Relationship as source-local defined

C04 explicitly defines it as a virtual relation lived through another person or proxy and gives it real possible consequences (`C04:L1074-L1078`). It is currently only a source-named surface. Promote it at low/medium weight and connect it to proxy agent, mediated access, substitution, meta-virtual relation, and real consequence.

### 13. De-collapse recursion and iteration

C04 distinguishes recursive generativity of new contexts from iterative repetition with new information (`C04:L707`). C02’s regime recursion supplies the formal form (`C02:L1379-L1394`):

- iteration = repeated operation within a grammar;
- recursion = result, trace, or aftermath re-enters as a condition of the next operation, context, or regime.

### 14. Add passage-level voice provenance

The following values are required:

- `authorial_transcription`
- `authorial_composition`
- `quoted_third_party`
- `cited_external_technical_material`
- `translation_or_parallel_restatement`
- `model_generated_or_assisted`
- `editorial_glossary_or_synthesis`
- `indeterminate`

Voice provenance must remain independent of truth posture. An authorial sentence can be hypothetical; a model-produced glossary can accurately summarize a source; a quotation can be denied. C03 makes the need unavoidable (`C03:L7`, `C03:L881-L883`, `C03:L935`).

## Low-weight additions

These should improve retrieval but should not become new primitives:

1. **Source-Intelligence / Derivative-Intelligence** (`C03:L87`). Connect through non-replacement: derivative capability does not contain the living source.
2. **Interocular**, **Context-Horizon**, and **Decentered Perspectival Bandwidth** (`C03:L1057`). These describe an AI/tool as a broadened mediating perspective, not omniscient authority.
3. **Phenomenological Lived Present** (`C03:L1695-L1698`). Keep as a source-local anti-possession proposition with phenomenological or indeterminate posture.
4. **Resonance Refraction** (`C03:L1685`). One originating sound/event can yield plural partial resonances; resonance is not mutuality or source identity.
5. **Intra-Nounular Modulation**, **Verbality**, **Dynamisis**, and **Technology as Adverb** (`C04:L1011-L1055`). Retain as low-weight language experiments, not formal linguistic doctrine.

## Existing structures to preserve unchanged

1. The 14 base categories.
2. The source files and existing immutable base artifact.
3. Para-real neutrality and zero operational authority (`C01:L1293-L1318`; `C02:L402-L433`).
4. Protected context / protected element / protective element / protected horizon de-collapse (`C02:L23-L49`, `C02:L91-L103`, `C02:L3233-L3261`).
5. Literal topology gate (`C01:L2443-L2497`; `C02:L538-L568`; `C02:L984-L1190`).
6. Topology / Topologicracy / Differential Topologicratics discipline-name de-collapse.
7. Transcendent / Transcendental Encryption Theory source-aware naming.
8. Notalization / nodalization separation.
9. Entanglement as possible outcome or residue rather than proof of mutuality, consent, intention, causality, or knowledge.
10. Artifact / person / persona / token separation.

## Duplication controls

The sources themselves are recursive and deliberately repeat formulas. The library should preserve recurrence without creating duplicate canonical records.

Use these rules:

- exact surface + same sense + same role: one term/sense record, many provenance locators;
- exact surface + different source-stage definition: one term, multiple versioned senses;
- spelling/hyphen variation without semantic difference: surface-equivalence group;
- related but non-identical concepts: relation edge, never alias;
- early exploratory use and later formal restriction: developmental edge plus posture, never silent rewrite;
- repeated maxim: recurrence count and source locators, not duplicate ontology;
- quoted/model-produced restatement: retain voice provenance so recurrence does not falsely imply independent attestation.

## Category and facet decision

No new base category is warranted by tranche A. The missing dimensions are orthogonal facets:

- `sense_version`
- `source_stage`
- `voice_provenance`
- `source_posture`
- `referent_status`
- `authority_rank`
- `formal_phenomenological_scope`
- `concept_role`
- `relation_type`
- `negative_polarity`
- `recursion_cycle`
- `edge_confidence`

This preserves category stability while allowing rhizomic and recursive retrieval.

## Machine inventory interpretation

The inventory contains:

- 2,153 normalized terminology records;
- 845 records with an explicit heading/definition authority signal;
- 584 implicit definitional candidates not exactly represented in the two libraries;
- 876 recall-only source-local compound candidates;
- 576 negative/de-collapse passages;
- 880 relation/recursion passages;
- 2,819 per-source exact library attestation records;
- 23,066 normalized token-ledger entries;
- 22 curated semantic findings: 16 essential updates, 3 low-weight additions, and 3 preserve-existing judgments.

The raw “potential gap” counts are deliberately recall-oriented. The one apparent explicit gap is the heading-question `Why “Stress-Energy” Instead of Just “Energy”?` (`C01:L4123`), which is a section prompt rather than a missing philosophical term. The 584 implicit candidates include both genuine missing senses and framed versions of already-known terms such as “a boundary” or “in Differential Topologicracy, entropy.” They must not be batch-promoted without canonical stripping and human review.

## Final tranche-A judgment

The original library supplies a sound lexical floor. The seed overlay supplies a substantially improved conceptual and epistemic frame. Neither should be replaced.

The decisive next update is a versioned **semantic relation and negative-relation overlay** that:

- merges seed senses even when the surface already exists in the base;
- attaches edges to sense IDs rather than unqualified strings;
- preserves source-stage conflict;
- makes recursive return explicit;
- de-collapses atmosphere/event, category/register, charge families, and the rhizome family;
- completes custody and validation as architectures rather than word lists;
- distinguishes epistemic non-possession from unreal relation;
- records passage-level voice provenance;
- leaves low-weight poetic and experimental terms searchable without letting them govern synthesis.

That update would make the regular exchange more faithful not by adding maximal vocabulary indiscriminately, but by letting the application retrieve the exact differentiated way the corpus says that terms belong together, fail to belong together, return through one another, and change meaning across the history of the project.
