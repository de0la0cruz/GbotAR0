# Corpus-17 fresh-pass semantic completeness validation

## Scope and verdict

This pass cross-checks:

- the tranche-A report and machine inventory for C01–C04;
- the tranche-B report and semantic adjudication for C05–C09;
- the tranche-C report and semantic inventory for C10–C17;
- the 4,591-record corpus term-disposition matrix;
- the explicit-arrow graph (166 source chains, 348 unique extracted edges, 12 reciprocal/recursive pairs);
- the C02 explicit Rhizomic-cross-link graph (143 source statements, 163 parsed relations, 17 unparsed clauses).

The three tranche audits collectively identify the correct methodological center and almost all required term promotions. No fifteenth base category, replacement ontology, or bulk promotion is warranted. The remaining completeness risk is **relational under-typing**: several central architectures are present in the sources or candidate graphs but would be distorted if the unified synthesis imported only the tranche headline lists or treated every arrow as one generic transition.

The following additions are therefore essential. They are primarily sense, relation, non-collapse, rank, and provenance corrections—not a demand for a large new noun list.

## Essential additions or clarifications

### 1. The graph must distinguish relation semantics

The explicit-arrow extractor currently assigns almost every arrow the generic type `precedes_or_transforms_to`. That is not source-faithful. Across the corpus, arrows mean at least:

- formal regime transition;
- operational sequence;
- architectonic/register correspondence;
- risk progression;
- corrective response or demotion;
- threshold crossing;
- recursive return;
- analogical translation;
- developmental sense change;
- reciprocal tension.

Examples make the danger concrete:

- `Aspect → Regard → Respect` is a register-mediated architectonic alignment, not a causal pipeline (C10:1121–1151).
- `Node → Monad` is a corrective return from relational expression to the non-exhausted living unit, not production of a monad (C12:1439; duplicated in C13).
- `Para-Real → Fact` is facticity return/demotion, not the conversion of an occult entity into a fact (C12:1418; duplicated in C13).
- `Custody → Over-Monitoring` is an overcommitment risk, not custody's normative outcome (C12:1530; duplicated in C13).
- `Sign → Charge → ... → Replacement` is a failure pathway, not a universal causal law (C08:4446).

Required edge fields therefore include `edge_semantics`, term and sense IDs, direction, polarity, scope, source posture, passage voice, source locator, authority, confidence, cycle membership, and optional preconditions. Retain the raw source chain beside the adjudicated edges.

The Rhizomic graph needs an additional guardrail. All 143 explicit cross-link statements come from C02; it is a source-explicit C02 graph, not 143 independent cross-corpus confirmations. Its 35 `becomes` records are cross-domain translations, never aliases, shared ontology, or automatic causality. Its 128 hyperedges are analogical neighborhoods. Every promoted cross-domain edge needs a metaphor passport: source domain, target domain, invariant cargo, scale, admissible deformation, regularity condition, and failure point.

Document-navigation links such as “connects to Part X” must be typed `document_cross_reference`, not philosophical relations. Parser artifacts and whole-clause endpoints must be rejected rather than materialized.

### 2. Core formal-event surfaces are under-ranked

The current overlay correctly contains a formal-event architecture, but several terms in its own minimal event tuple remain only low-ranked `source_named_phrase_only` surfaces; `Aftermath` is architecture-only rather than an exact standalone record:

- Parameterized Family
- Critical Set
- Invariant System
- Admissible Deformation Class
- Cost Functional
- Topologicratic Charge
- Topologicratic Derivative
- Elastic Regime
- Critical Regime
- Event Regime
- Stabilized Regime
- Aftermath
- Hysteresis

They need not become new metaphysical primitives, but they should be typed and normal-ranked as core **formal-method components** when the literal-topology gate is active. C02 explicitly makes the parameterized family the bridge between continuous modulation and punctuated eventhood (C02:984–1008) and the invariant system the discipline's epistemic organ (C02:1034–1052).

Two controls are essential:

- parameter choice is not neutral; bad parameterization can fabricate or hide eventhood;
- an invariant system is neither innocent nor total; change is always relative to the selected invariant system and admissible transformation class.

Add `conditional preservation`: protected context, protected element, and protected role may share stability-under-conditions while remaining non-identical. Protection is not eternity (C02:792–793).

### 3. Preserve the five architectonic axes and the monad sequence

The later architectonic is not complete without these source-qualified relations:

1. `Aspect → Regard → Respect`
2. `Dignity → Conscience → Honor`
3. `Duty → Virtue → Responsibility`
4. `Wish → Desire → Need`
5. `Rumination → Discernment → Deliberation`
6. `Monad → Node → Mode → Mood → Token`

The first five are distinct but recursively coordinated register axes in C10 and C17. They must not be flattened into synonyms or one deterministic staircase. C17 also supplies cross-axis correspondences:

- aspect / dignity / duty / para-real-spiritual orientation;
- regard / conscience / virtue / mixed discernment;
- respect / honor / responsibility / real-factual bearing.

These should be typed as `architectonic_correspondence` or `register_mediation`, not `precedes_or_transforms_to` (C17:2766–2770).

Add the paired guardrail `dignity never excuses irresponsibility; responsibility never annihilates dignity` (C10 and C17). This prevents both spiritual entitlement and shame-based reduction.

### 4. Preserve C08's ten ecological axes and five failure pathways

C08's ecological field manual contains ten explicitly reciprocal analytic tensions:

1. Life ↔ Sign
2. Body ↔ Para-Real
3. Charge ↔ Rank
4. Context ↔ Gesture
5. Desire ↔ Consent
6. Trace ↔ Archive
7. Centrality ↔ Responsibility
8. Speech ↔ Silence
9. Source ↔ Withdrawal
10. Good ↔ Remainder

These are not aliases and not literal bidirectional causes. They are queryable diagnostic axes. Their source-specific prompts and jurisdiction controls should remain attached (C08:4103–4445).

Five source-local failure/correction pathways should likewise remain as composite chains rather than be dissolved into noun co-occurrence:

- sign/charge/hot-signifier/field-mythology/false-authority/replacement;
- music/asymmetrical-voice-entry/recording-ghost/megalomania/false-intimacy/artist-trace-demotion;
- arousal/feature-fixation/figure-not-person/use-a-body-risk/arousal-consent-split/sublimating-custody;
- ambiguity/para-attention/projection/paranostic-inflation/paranoia/felony-of-facticity/demotion;
- trace/archive/digital-nodal-self/metric/false-value/living-self-replacement/post-to-trace-demotion.

These chains are essential **relation coverage**, but their intermediate labels are not all new global primitives.

Two exact relation-node surfaces are absent as independent records and merit conservative indexing:

- `de-objectification`: a source-local operation between recognition and reverence in the repeated Sublimating Custody chain (C07:916, 2420; C08:581, 3593, 4498);
- `Paranostic Inflation`: a source-local risk state between projection and paranoia (C08:4508; C09:102).

### 5. Add a scale and object-of-study lattice

The following terms are related but must not collapse:

- finite living context / monad: protected ontological-ethical unit;
- node: situational relational expression of the monad, never its exhaustion;
- situation / neighborhood: relationally local scale;
- context: the operative conditions that rank interpretation and conduct;
- environment / setting: what surrounds or conditions the self, not what the self is and not automatically about the self;
- field: generic relational or experiential domain requiring an anchor;
- field modulation / modulation of relational availability: calibrated phenomenological analytical object;
- entanglement: possible stabilized outcome or residue, not primitive object or evidence of mutuality.

This lattice synthesizes C05–C09's primitive-role reconciliation, C11's environment law, C15's attention stack, and C16's calibrated field note. It should govern generic `field` and `context` matches, which otherwise over-expand.

### 6. Add a relation-threshold and mediation lattice

The unified model should represent at least:

- encounter opens possibility but does not establish claim;
- co-presence, exposure, resonance, or felt relation does not establish relationship;
- relationship requires some source-qualified combination of mutuality, durability, consent, facticity, recognition, or consequence;
- entanglement is not relationship or other-knowledge;
- vicarious relationship may be lived through a proxy and bear real consequence while remaining mediated;
- substitution preserves the source-gap and may carry load;
- replacement erases the gap and falsely claims or displaces the source;
- parallaxical mediation, proxy access, and vicarious access do not confer possession;
- epistemic non-possession does not imply that all relations are unreal.

This is the needed cross-tranche synthesis of C04's vicarious relation, C05's parallaxical substitution, C06/C08's non-replacement rule, C07's relation/relationship threshold, and C15's artifact/source separation.

### 7. Add an archive/source/absent-referent lattice

Several already-indexed terms require explicit non-collapse and recursive relations:

- source / living source;
- mediated or derivative source;
- withdrawal;
- absence;
- occlusion;
- missing information;
- unknown;
- nullity-token;
- latency;
- mark;
- trace;
- token;
- artifact;
- remainder;
- memory;
- archive;
- meta-archive;
- aftermath;
- history;
- recoverability.

Controlling distinctions:

- source is not a captured origin;
- withdrawal or occlusion does not prove nonexistence;
- absence may signify but does not establish a referent, cause, relation, or event;
- a nullity-token is absence functioning as a charged sign, not proof of the absent source;
- missing information is an epistemic deficit relative to a reconstruction task, not license to fill the gap;
- a mark is the recoverable address of an occurrence, not the occurrence or event itself;
- trace is residue under recoverability, not total presence;
- token/artifact can transmit without containing the living source;
- remainder is protected surplus or persistence beyond the sign, not a synonym for absence;
- memory is living/embodied return, not identical to archive;
- archive organizes traces but is neither omniscience, total presence, identity, nor the person;
- meta-archive preserves reconstruction conditions, not a total encoding or God;
- history is persistence and regime change under transformation, not mere chronology.

This lattice is essential for absent-referent retrieval and for the calibration's “changing topology of availability.” It should connect availability, attention, salience, latency, memory-access, and recoverability without treating them as one measure.

### 8. De-collapse recurrence, iteration, recursion, repetition, return, and hysteresis

- recurrence: reappearance or patterned return; it does not by itself imply feedback;
- iteration: repetition of an operation/rule, potentially with new input;
- recursion: result, trace, archive, or aftermath re-enters as a condition of the next operation, situation, or regime;
- repetition: recurrence of a deed/pattern, which may reproduce harm without structural novelty;
- return: operational re-entry to body, facticity, task, person, consequence, or next situation;
- hysteresis: structural path-dependence; reversal conditions differ from transition conditions.

Hysteresis is not reluctance, and recursion is not mere repeated wording. The source's full formal and phenomenological cycles require both.

### 9. Add a monadic self-relation lattice

The following should be related, not aliased:

- self-subsistence: the monad is not derived from other monads from its internal standpoint;
- self-belonging: relation can enter and alter the monad without reducing or dispossessing it;
- irreplaceability: ethical uniqueness of a finite living context;
- local centrality / non-center center: each context is locally central without being globally sovereign;
- self-custody: responsibility for one's continuation, conduct, and field participation;
- co-impossibility: non-derivability from the internal standpoint, not absolute incompatibility;
- co-possibility: coexistence or shared substrate without forced harmony.

This reconciles C05's constitutional monadology with C10's self-belonging and the later living-context ethics.

### 10. Preserve the Good as non-possessed orientation and factual test

The corpus's Good-theory needs relations in addition to the existing terms:

- the Good is not possessed, the system, the monograph, a mood, resonance, consonance, or dissonance;
- aspect is capacity/orientation toward the Good, not possession or completion;
- resonance may manifest correspondence, consonance may sustain ordinary fit, and dissonance may mark friction under deferral in the dominant C10/C11 architecture;
- none of those affective states proves the Good;
- the Good lets the remainder remain and is tested/shown by factual return, conscience, deed, consequence, repair, and what remains protected;
- Anti-Good is guarded moral-temporal deferral, not a euphemism that can excuse harm.

The general enactment non-collapse should also be explicit: poem is not repair; prayer is not carried responsibility; guilt-feeling is not apology; plan is not execution; vow is not fidelity unless lived; field manual is not virtue unless enacted. Symbolic or textual articulation can orient but cannot replace deed.

### 11. Preserve the evidence/availability ladder without universalizing one sequence

Essential distinctions include:

- susceptibility permits being affected; vulnerability is susceptibility under stakes;
- awareness registers; attention selects; salience raises priority/loudness; charge adds affective pressure;
- sub-attention and sub-intention are below thematic selection/choice;
- para-attention may guide tact but is non-evidentiary;
- para-intention may disclose first-person orientation but not another's consent;
- speech and action raise evidence rank because they enter the shared field;
- intuition recognizes archive-dependent pattern; projection assigns meaning/address; paranoia over-ranks ambiguity beyond evidence;
- availability to attention, accessibility within a structure, and recoverability from an archive are different.

The calibration's default `attention → salience → phenomenological charge → resonance/dissonance → action` is a methodological hypothesis, not a timeless law. Preserve source circuits with their own order when interpreting those passages.

### 12. Provenance and duplication controls are constitutive, not clerical

The unified patch must retain:

- Cxx source identity, hash, and canonical line/character locator;
- passage-level voice provenance independently from truth posture;
- source stage and sense version;
- authority, referent status, scale, and metaphor passport;
- exact-duplicate status.

C12 and C13 are exact duplicates and cannot count as two conceptual confirmations. Repeated maxims, quotations, editorial restatements, and model-assisted text likewise require recurrence counts without false independent attestation.

## Essential but contextual—not new global primitives

The following require source-qualified relation or sense coverage but should not be made universal primitives:

- C05 triangle/third-node mediation and mirrorality/chirality;
- C06 value/exchange/orientation sequences and night/audio/nullity micro-protocols;
- C07/C08 Sublimating Custody and paranostic risk paths;
- C08 ecological axes and failure ecologies;
- C14 archive recursion and the seven-stage Rhizomic Maturation protocol;
- C15 metaphor passport, protected-context inverse-freedom rule, and risk families;
- C16 Pythagorean-method operators such as licensed aggregation and recovered unknown;
- C17 manual correspondences and bidirectional para-real/mixed/real recursion.

## Recall-only or low-authority material

Do not promote the following merely because they are distinctive or connected:

1. The eight source-attributed quantum-information/physics clusters adjudicated in tranche B. They remain technical external-domain recall and cannot support interpersonal, paranormal, or consent claims.
2. Most C02 Rhizomic technical hubs—gravity, stress-energy, AdS/CFT, spin foams, causal sets, dark matter, holography, and similar terms—outside an explicitly technical or analogical query. Their cross-domain relations are source-proposed structural translations, not established scientific identities.
3. Source-local poetic coinages such as `resonantialibility`, `energo-genicity`, `vitalic good`, and other low-weight language experiments.
4. C03/C04 language experiments, AI-interocular vocabulary, and derivative/source-intelligence terms unless specifically queried.
5. `différance`, supplement, and other external philosophical names as source-attributed recall. Preserve the local guardrails—trace is not presence, différance is not permission, and writing is not person—without promoting an external doctrine as the framework's primitive ontology.
6. Generic headings, outline scaffolding, questions, examples, scenery, malformed graph endpoints, and document-navigation links.
7. The 1,442 term-matrix records already classified as `recall_only_source_named`, absent a separate human promotion decision. Relation degree alone is not authority.
8. The 310 library surfaces not lexically attested in the 17 sources. Retain their inherited library status, but never present them as confirmed by this corpus.

## Final completeness judgment

With the additions above, the planned unified synthesis can remain additive and terminology-only while becoming materially more faithful. The decisive improvements are:

- promote the formal event tuple from low-ranked source labels to typed formal-method components;
- preserve the architectonic axes, ecological axes, and composite risk/correction chains;
- add the scale, relation, source/archive, absent-referent, recursion, monadic-self, Good, and evidence/availability lattices;
- type arrows and cross-domain links instead of importing generic transitions;
- maintain voice, posture, sense-version, authority, and duplicate provenance.

Everything else should remain searchable at its adjudicated contextual or recall-only weight. That is the non-whimsical boundary: add what changes inference and prevents collapse; do not inflate every named phrase into ontology.
