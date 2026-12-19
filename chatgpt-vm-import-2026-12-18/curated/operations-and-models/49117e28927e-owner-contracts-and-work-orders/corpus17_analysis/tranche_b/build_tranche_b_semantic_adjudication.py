#!/usr/bin/env python3
"""Write the close-reading adjudication layer for tranche B (C05-C09)."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "corpus17_analysis/tranche_b/tranche_b_semantic_adjudication.json"


def term(term, locator, status, roles, postures, note, definition=None):
    item = {
        "term": term,
        "locator": locator,
        "recommended_status": status,
        "roles": roles,
        "source_postures": postures,
        "adjudication": note,
    }
    if definition:
        item["definition_or_sense"] = definition
    return item


def main():
    missing_defined_terms = [
        # C06: explicit ranked/social and late entry-designated glossary additions.
        term("Marriage", "C06:L706-L709", "promote_source_defined_contextual", ["derived_social_relation", "social_operator"], ["methodological_proposal"], "Explicit ranked-glossary term omitted by both layers; do not reduce it to love or make it a universal institution.", "A public artifact that tokenizes and stabilizes good faith before beloved, family, society, future, and law."),
        term("Night Topology", "C06:L2601-L2602", "promote_source_defined_low_weight", ["context_condition", "field_climate"], ["phenomenological_report", "metaphorical_or_analogical"], "Topology is analogical here; do not treat night as a literal mathematical space.", "A quiet night-field in which sound, visibility, privacy, and interpretation change."),
        term("Sticky Entanglement", "C06:L2603-L2604", "promote_source_defined_low_weight", ["derived_state", "possible_outcome"], ["phenomenological_report", "negated_or_disclaimed"], "A residue state, never proof of reciprocal relation.", "Para-conscious residue that does not release cleanly and recruits further signs."),
        term("Entropic Charge", "C06:L2590-L2593; C06:L2605-L2606", "promote_source_defined_contextual", ["derived_state", "field_climate"], ["phenomenological_report", "metaphorical_or_analogical"], "Keep distinct from thermodynamic entropy.", "Uncertainty under affective pressure when too many local variables are unknown."),
        term("Unknown Preservation", "C06:L2607-L2608", "promote_operational_guardrail", ["epistemic_guardrail", "operational_protocol"], ["methodological_proposal"], "High-value epistemic control.", "Allow unknowns to remain unknown until fact supplies them."),
        term("Pay Regard and Pass", "C06:L2609-L2610", "promote_operational_protocol", ["ethical_guardrail", "operational_protocol"], ["methodological_proposal"], "A micro-protocol, not a claim about the observed other.", "Acknowledge enough to respect, then continue without attachment or claim."),
        term("Audio Realm", "C06:L2597-L2599; C06:L2611-L2612", "promote_source_defined_contextual", ["context_condition", "mediator"], ["phenomenological_report", "methodological_proposal"], "A hybrid experiential field; no hidden interpersonal linkage.", "The overlap of recorded sound, headphones, body, memory, and present environment."),
        term("Audio-Entry", "C06:L2613-L2614", "promote_source_defined_low_weight", ["operational_protocol", "mediation_operator"], ["methodological_proposal"], "Domain-specific operational extension.", "Entering an audio realm while retaining enough grounding that sound does not overtake facticity."),
        term("Use Audio When It Grounds; Stop Audio When It Heats", "C06:L2598; C06:L2615-L2616", "promote_operational_guardrail", ["operational_protocol", "epistemic_guardrail"], ["methodological_proposal"], "Store as a rule phrase; exact-phrase matching only.", "Continue audio when it supports grounding; stop when it intensifies an already charged field."),
        term("Celestial Over-Signification", "C06:L2594-L2596; C06:L2617-L2618", "promote_risk_state", ["derived_state", "epistemic_guardrail"], ["phenomenological_report", "negated_or_disclaimed"], "Do not infer personal messages from celestial objects.", "Moralizing or overcoding moon, stars, planes, sky, or night as personal signs."),
        term("Night-Field Humility", "C06:L2619-L2620", "promote_operational_protocol", ["ethical_guardrail", "operational_protocol"], ["methodological_proposal"], "Contextual night protocol.", "Lower voice, interpretation, movement, and signification at night."),
        term("Body as Factual Governor", "C06:L2599; C06:L2621-L2622", "promote_core_guardrail_alias", ["epistemic_governor", "ethical_guardrail"], ["methodological_proposal"], "Merge with Body-First Facticity/Factual Governor while preserving this exact formulation.", "Fatigue, pain, hunger, cold, exhaustion, and sleep need outrank further metaphysical elaboration."),
        term("Theory Yields to Rest", "C06:L2599; C06:L2623-L2624", "promote_operational_guardrail", ["operational_protocol", "ethical_guardrail"], ["methodological_proposal"], "Stopping rule grounded in bodily custody.", "When the body is exhausted, philosophy continues correctly by stopping."),
        term("Wish Well and Release", "C06:L2594-L2596; C06:L2625-L2626", "promote_operational_protocol", ["ethical_guardrail", "operational_protocol"], ["methodological_proposal"], "Non-possessive passing protocol.", "Wish well without claiming, then release the encountered object or context."),
        term("Hot Red", "C06:L2791-L2792", "promote_source_defined_low_weight", ["derived_state", "field_climate"], ["phenomenological_report"], "Color-specific subtype; do not universalize.", "A visual-affective hot-attractor subtype involving vitality, danger, desire, shame, or excitement."),
        term("Nullity-Token under Charge", "C06:L2793-L2794", "promote_source_defined_contextual", ["derived_state", "archive_trace"], ["phenomenological_report", "methodological_proposal"], "Connect to nullity and salience; not evidence of an absent source.", "An absence that signifies too intensely because a missing object creates a hole the mind wants to fill."),
        term("Empty-Thumb Signification", "C06:L2795-L2796", "retain_source_local_example", ["source_local_defined_term"], ["phenomenological_report", "source_local_provisional"], "An exact example of nullity-token under charge, not a general primitive.", "A missing thumb ring over-associated with vacancy, need, exposure, direction, or hitchhiking."),
        term("Dissociation-as-New-Association", "C06:L2797-L2798", "promote_source_defined_low_weight", ["derived_state", "relational_operator"], ["phenomenological_report", "metaphorical_or_analogical"], "Do not treat as a clinical diagnosis or universal theory of dissociation.", "A shift away from one charged field by attaching elsewhere rather than entering pure absence."),
        term("One Field at a Time", "C06:L2799-L2800", "promote_operational_protocol", ["operational_protocol", "epistemic_guardrail"], ["methodological_proposal"], "Exact rule phrase.", "Do not process multiple charged practical and symbolic fields simultaneously."),
        term("Factical Kinship Anchor", "C06:L2785-L2789; C06:L2801-L2802", "promote_source_defined_contextual", ["epistemic_governor", "social_role"], ["methodological_proposal", "phenomenological_report"], "Actual support outranks symbolic vacancy; do not generalize a specific family relation to all cases.", "A real support person whose presence returns a charged field to ordinary care."),
        term("Audio-Attractor", "C06:L2803-L2804", "promote_source_defined_low_weight", ["attention_operator", "mediator"], ["phenomenological_report"], "Audio-specific hot-attractor subtype.", "A song, voice, lyric, rhythm, or headphone field concentrating attention and either grounding or heating it."),
        term("Hot Red Needs Cooling, Not Obedience", "C06:L2805-L2806", "promote_operational_guardrail", ["epistemic_guardrail", "operational_protocol"], ["methodological_proposal", "negated_or_disclaimed"], "Charge never becomes command.", "Regulate intense visual-affective charge rather than obeying it as command or revelation."),
        term("Absence Can Signify, but Absence Does Not Prove", "C06:L2807-L2808", "promote_core_guardrail", ["epistemic_guardrail", "archive_trace"], ["methodological_proposal", "negated_or_disclaimed"], "High-value nullity/trace control missing from both layers.", "Absence may enter signification but cannot by itself establish a referent, cause, relation, or event."),

        # C07: explicit field-manual definitions omitted or left only as untyped headings.
        term("Avowed-Disavowed Para-Reality", "C07:L86-L87", "promote_source_defined_contextual", ["source_posture", "epistemic_guardrail"], ["phenomenological_report", "negated_or_disclaimed"], "Admit experience while refusing its proof-claim."),
        term("Unavowed Context", "C07:L108-L109", "promote_source_defined_low_weight", ["context_condition", "attention_operator"], ["phenomenological_report", "hypothetical_or_subjunctive"], "Must not reify the unattended field as a hidden entity."),
        term("Avowal / Disavowal Sequence", "C07:L110-L111", "promote_operational_protocol", ["ranking_operator", "epistemic_guardrail"], ["methodological_proposal"], "Record as an operator sequence, not a static object."),
        term("Disequilibration", "C07:L112-L113", "promote_source_defined_contextual", ["observable_or_derived_state", "field_climate"], ["phenomenological_report"], "A felt mismatch; generic term requires system anchor and is not diagnosis."),
        term("Calibration-Alert", "C07:L114-L115", "promote_operational_guardrail", ["attention_operator", "epistemic_guardrail"], ["phenomenological_report", "methodological_proposal"], "Calls for checking rather than story-making; not clinical labeling."),
        term("Proportionate Modulation", "C07:L116-L117", "promote_operational_protocol", ["relational_operator", "ethical_guardrail"], ["methodological_proposal"], "Response should fit factual need and context."),
        term("Topological Avowal", "C07:L132-L139", "promote_operational_protocol", ["relational_operator", "source_posture"], ["methodological_proposal", "metaphorical_or_analogical"], "Acknowledge possible relation only through proportionate posture; topology is phenomenological here."),
        term("Topological Disavowal", "C07:L134-L141", "promote_operational_protocol", ["relational_operator", "epistemic_guardrail"], ["methodological_proposal", "metaphorical_or_analogical", "negated_or_disclaimed"], "Release possible relation so it does not become proof, command, bond, or story."),
        term("Avow Lightly; Disavow Firmly", "C07:L136-L143", "promote_core_guardrail", ["epistemic_guardrail", "operational_protocol"], ["methodological_proposal"], "Exact high-value rule phrase."),
        term("Field Overtake", "C07:L144-L145", "promote_risk_state", ["derived_state", "epistemic_guardrail"], ["phenomenological_report"], "Charge or interpretation dominates beyond factual warrant."),
        term("Need-Deed Trajectory", "C07:L148-L150; C07:L212; C07:L236-L237", "promote_core_protocol", ["operational_protocol", "epistemic_governor"], ["methodological_proposal"], "A recurrent anchor and major missing term; connect need to action and consequence."),
        term("Surprise Salience", "C07:L151-L152; C07:L166-L167", "promote_core_derived_state", ["attention_operator", "observable_or_derived_state"], ["phenomenological_report", "methodological_proposal"], "Surprise raises salience; it does not supply meaning."),
        term("Surprise Is Salience, Not Meaning", "C07:L151-L152; C07:L178-L179", "promote_source_named_to_core_guardrail", ["epistemic_guardrail", "attention_operator"], ["methodological_proposal", "negated_or_disclaimed"], "Currently only source-named; its explicit definition warrants authoritative guardrail status."),
        term("Occam's Custody", "C07:L158-L161; C07:L170-L171", "promote_source_named_to_defined", ["epistemic_guardrail", "operational_protocol"], ["methodological_proposal"], "Keep the field minimally factual; do not multiply entanglements."),
        term("Custodial Belonging", "C07:L159-L161; C07:L172-L173", "promote_source_named_to_defined", ["derived_social_relation", "ethical_guardrail"], ["methodological_proposal"], "Belonging by answerability, not property or possession."),
        term("Social Appearance of Transcription", "C07:L156-L157; C07:L174-L175", "promote_source_named_to_defined", ["context_condition", "ethical_guardrail"], ["methodological_proposal"], "Technical non-recording does not erase the public appearance of extraction."),
        term("Field Minimization", "C07:L180-L181", "promote_source_named_to_defined", ["operational_protocol", "epistemic_guardrail"], ["methodological_proposal"], "Narrow para-real attention to the smallest factual field needed for action."),
        term("Non-Identifying Witness", "C07:L182-L183", "promote_source_named_to_defined", ["ethical_guardrail", "operational_protocol"], ["methodological_proposal"], "Witness without naming, extracting, classifying, or signifying others."),
        term("Path Alteration as Custody", "C07:L184-L185", "promote_source_named_to_defined", ["operational_protocol", "ethical_guardrail"], ["methodological_proposal"], "Route, pace, volume, or posture may change without dramatized relational claim."),
        term("Attachment Projection", "C07:L163-L165; C07:L186-L187", "promote_source_named_to_defined", ["relational_projection", "epistemic_guardrail"], ["phenomenological_report", "methodological_proposal"], "Fear or grief projected onto a field is not other-knowledge."),
        term("Never Already", "C07:L194-L204", "promote_source_named_to_defined_low_weight", ["apophatic_guardrail", "source_posture"], ["methodological_proposal", "metaphorical_or_analogical"], "Developmental correction to 'always already'; prevents possession of the Fifth."),
        term("Tracing", "C07:L198; C07:L205-L206", "promote_source_named_to_defined_contextual", ["archive_trace", "mediation_operator"], ["methodological_proposal"], "A sign may point beyond itself without becoming proof."),
        term("Name", "C07:L198; C07:L207-L208", "retain_source_defined_context_required", ["apophatic_guardrail", "source_referent_guardrail"], ["methodological_proposal", "metaphorical_or_analogical"], "Generic word; retrieve only with Fifth/One/tracing anchors."),
        term("Verb", "C07:L198; C07:L209-L210", "retain_source_defined_context_required", ["source_process", "apophatic_guardrail"], ["methodological_proposal", "metaphorical_or_analogical"], "Generic word; theological-poetic operator, not factual entity."),
        term("Residence-Resonance", "C07:L213; C07:L222-L223", "promote_source_defined_low_weight", ["context_condition", "relational_projection"], ["phenomenological_report", "methodological_proposal"], "Distinguish factual dwelling from learned calibration."),
        term("Not Every Walk Is a Trek", "C07:L224-L225", "promote_operational_guardrail", ["epistemic_guardrail", "operational_protocol"], ["methodological_proposal"], "Anti-totalization rule phrase."),
        term("Minimal Field Custody", "C07:L226-L227", "promote_operational_protocol", ["ethical_guardrail", "operational_protocol"], ["methodological_proposal"], "Limit custody to the smallest ethically necessary field."),
        term("Imaginarily Real", "C07:L215-L217; C07:L228-L229", "promote_source_defined_contextual", ["register_condition", "phenomenological_report"], ["phenomenological_report", "negated_or_disclaimed"], "Experientially vivid but not externally evidential."),
        term("Chiral Heart", "C07:L219; C07:L230-L231", "retain_source_defined_low_weight", ["derived_state", "source_local_poetic"], ["phenomenological_report", "metaphorical_or_analogical"], "Bodily care outranks symbolic interpretation; not medical explanation."),
        term("Sober Paranormal", "C07:L232-L233", "retain_source_defined_low_weight", ["register_condition", "epistemic_guardrail"], ["phenomenological_report", "negated_or_disclaimed"], "Source wording; normalize meaning to facticity-governed para-real experience, never verified paranormality."),
        term("Weather-Clearing", "C07:L234-L235", "retain_source_defined_low_weight", ["context_condition", "framework_operator"], ["phenomenological_report", "metaphorical_or_analogical"], "A factual interruption may function as a Fourth-clearing without hidden agency."),
        term("Philosophy amidst Life", "C07:L238-L239", "promote_methodological_phrase", ["framework_operator", "operational_protocol"], ["methodological_proposal"], "Thinking remains embedded in ordinary consequence rather than abstracting away the living context."),
        term("Para-Real Crutch", "C07:L240-L242; C07:L256-L257", "promote_risk_state", ["derived_state", "epistemic_guardrail"], ["phenomenological_report", "negated_or_disclaimed"], "A felt support becomes risky when treated as evidence."),
        term("Significance-Bearer", "C07:L242; C07:L258-L259", "promote_source_defined_contextual", ["mediator", "derived_state"], ["phenomenological_report"], "The carrier's symbolic load may exceed its factual role."),
        term("Relation versus Relationship", "C07:L243; C07:L260-L261", "promote_core_decollapse", ["epistemic_guardrail", "derived_social_relation"], ["methodological_proposal"], "Relation may be transient/felt; relationship requires mutuality, durability, consent, facticity, or consequence."),
        term("Avow / Disavow Chain", "C07:L244-L245; C07:L262-L263", "promote_operational_protocol", ["ranking_operator", "epistemic_guardrail"], ["methodological_proposal"], "The oscillation must terminate in facticity and task."),
        term("Above Bar", "C07:L252-L254; C07:L264-L265", "retain_context_required", ["ranking_operator", "ethical_guardrail"], ["methodological_proposal"], "Generic phrase requiring protected-context/admissibility anchors."),
        term("Below Bar", "C07:L252-L254; C07:L266-L267", "retain_context_required", ["ranking_operator", "ethical_guardrail"], ["methodological_proposal"], "Generic phrase requiring protected-context/admissibility anchors."),
        term("Protected-Context Bar", "C07:L252-L255; C07:L268-L269", "promote_operational_guardrail", ["context_condition", "ethical_guardrail"], ["methodological_proposal"], "Higher threshold around vulnerable or socially bounded contexts."),
        term("Music-Field Custody", "C07:L255; C07:L270-L271", "promote_source_defined_low_weight", ["operational_protocol", "mediation_operator"], ["methodological_proposal"], "Regulates music, public space, voice, mood, and attention."),
        term("Nonchalance", "C07:L272-L273", "retain_context_required", ["derived_state", "ethical_guardrail"], ["methodological_proposal"], "Framework sense is calibrated non-grasping, not indifference."),
        term("Para-Real Liability", "C07:L274-L275", "promote_risk_state", ["derived_state", "ethical_guardrail"], ["phenomenological_report", "methodological_proposal"], "Risk of overexposing self or others through an unranked charged field."),
        term("Misaligned Attention", "C07:L276-L277", "promote_source_defined_contextual", ["attention_operator", "derived_state"], ["phenomenological_report"], "Factual attention and symbolic attachment occupy different loci."),
        term("Subjunctive Relation", "C07:L278-L279", "promote_core_decollapse", ["derived_social_relation", "source_posture"], ["hypothetical_or_subjunctive", "negated_or_disclaimed"], "A might-relation may orient tact but cannot define interpersonal reality."),
        term("Field Synchrony", "C07:L280-L281", "promote_source_defined_contextual", ["derived_state", "field_climate"], ["phenomenological_report", "negated_or_disclaimed"], "Useful as self-reading, not evidence about others."),
        term("Factual Destination Anchor", "C07:L282-L284", "promote_operational_protocol", ["epistemic_governor", "operational_protocol"], ["methodological_proposal"], "A concrete destination or task limits para-real drift."),
    ]

    source_attributed_recall = [
        term("Entanglement Entropy", "C05:L472-L475", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Keep separate from phenomenological entanglement; no cross-domain inference without an explicit bridge."),
        term("Non-Local Information", "C05:L475-L477", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Quantum-information usage only in this passage."),
        term("Subsystem Density Matrix", "C05:L478", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Technical physics term; source attribution required."),
        term("Von Neumann Entropy", "C05:L479-L483", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Technical physics term; do not inherit phenomenological charge semantics."),
        term("Pure versus Mixed States", "C05:L480-L484", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Technical contrast, not a psychological or ethical contrast."),
        term("Area Law", "C05:L485-L486", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Physics-specific; never match generic area/law separately."),
        term("Holographic Principle / Ryu-Takayanagi Formula", "C05:L485-L487", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Physics-specific source claim; not proof of para-real or social linkage."),
        term("Quantum Phase Transition / Order Parameter / Topological Phase", "C05:L488", "source_attributed_technical_recall", ["formal_or_technical_term"], ["external_claim_by_source"], "Keep technical referents distinct from ordinary transition, order, and phase."),
    ]

    relation_additions = [
        {"source": "mirrorality", "relation": "preserves_form_while_reversing", "target": "orientation", "locators": ["C05:L2195-L2201", "C05:L2227"], "guardrail": "analogical unless a literal mirror/reflection is under discussion"},
        {"source": "mirrorality", "relation": "may_disclose", "target": "chirality", "locators": ["C05:L2201-L2203"], "guardrail": "do not claim universal causality across registers"},
        {"source": "chirality", "relation": "blocks", "target": "replacement", "locators": ["C05:L2215-L2217"], "guardrail": "ethical analogy, not a theorem"},
        {"source": "hand", "relation": "is_privileged_token_of", "target": "orientation becoming action", "locators": ["C05:L2205-L2207"], "guardrail": "manual-phenomenological relation"},
        {"source": "surprise", "relation": "may_raise", "target": "salience", "locators": ["C07:L151-L152", "C07:L166-L179"], "guardrail": "does not establish meaning, message, or hidden agency"},
        {"source": "avowal", "relation": "acknowledges", "target": "phenomenological appearance", "locators": ["C07:L132-L143"], "guardrail": "does not admit factual proof"},
        {"source": "topological disavowal", "relation": "releases", "target": "possible relation", "locators": ["C07:L134-L143"], "guardrail": "prevents bond/story/command inflation"},
        {"source": "relation", "relation": "does_not_become", "target": "relationship", "locators": ["C07:L243", "C07:L260-L263"], "guardrail": "without mutuality, durability, consent, facticity, or consequence"},
        {"source": "entropic charge", "relation": "may_become", "target": "sticky entanglement", "locators": ["C06:L2590-L2593", "C06:L2603-L2608"], "guardrail": "phenomenological field-practice analogy only"},
        {"source": "nullity-token under charge", "relation": "is_governed_by", "target": "absence can signify but does not prove", "locators": ["C06:L2793-L2808"], "guardrail": "factical anchors outrank symbolic vacancy"},
        {"source": "body as factual governor", "relation": "may_require", "target": "theory yields to rest", "locators": ["C06:L2599", "C06:L2621-L2624"], "guardrail": "body/medical care not replaced by symbolism"},
        {"source": "living context", "relation": "moves_through", "target": "situation", "locators": ["C08:L3157", "C08:L3998-L4013"], "guardrail": "living context is protected unit; situation is relational scale"},
        {"source": "sign", "relation": "carries", "target": "charge seeking authority", "locators": ["C08:L3157", "C08:L4014-L4019"], "guardrail": "appearance is not admission; admission is not authority"},
        {"source": "deed", "relation": "resumes", "target": "next living situation", "locators": ["C08:L3157", "C08:L4020-L4025"], "guardrail": "closes one pass without claiming final closure"},
    ]

    corrections = [
        {
            "subject": "Field-Custody / Field Custody duplicate records",
            "current_problem": "Two authoritative records share surface_equivalence_key 'field custody' but retain separate IDs and senses.",
            "evidence": ["C08:L3162-L3163", "C09:L1808-L1809"],
            "required_correction": "Merge into one concept record with both surface forms and both senses; retain source chronology. Do not lose distinct category memberships.",
        },
        {
            "subject": "Fortune-Past-Telling / Fortune Past-Telling duplicate records",
            "current_problem": "Two authoritative records share one equivalence key but remain separate concepts.",
            "evidence": ["C09:L1358-L1360", "C08 master glossary source preserved in overlay"],
            "required_correction": "Merge lexical variants into one record with two developmental senses.",
        },
        {
            "subject": "earlier glossary sense provenance",
            "current_problem": "Master-retrospective terms generally retain only the C08 consolidated sense, even where C05-C07 explicitly define earlier senses.",
            "evidence": ["C05:L1824-L2103", "C06:L221-L859", "C06:L1707-L1856", "C07:L80-L284", "C08:L3156-L4010"],
            "required_correction": "Attach prior explicit definitions as versioned senses to existing concept IDs; never create duplicate canonical terms merely to preserve history.",
        },
        {
            "subject": "Differential Topologicratics category and role",
            "current_problem": "The record lacks discipline_and_method as a candidate and is typed only as a generic source-defined extension.",
            "evidence": ["C09:L2546-L2549"],
            "required_correction": "Primary category discipline_and_method; role discipline_name/framework_operator; topology, physics, information, semantics, and social form become domain facets.",
        },
        {
            "subject": "Topologicracy category and role",
            "current_problem": "The record is filed only under topology_relation_and_change although the source calls it governance by relational structure and a system name.",
            "evidence": ["C09:L2550-L2552"],
            "required_correction": "Add system_names_and_operators and discipline_and_method; role system_operator/governance_concept; do not alias it silently to topology or Differential Topologicratics.",
        },
        {
            "subject": "Protected / Protective Element conflation",
            "current_problem": "The authoritative record combines protected and protective while the correction ledger properly distinguishes object status from stabilizing role.",
            "evidence": ["Overlay correction ledger; cross-corpus issue"],
            "required_correction": "Split into linked concept senses/records: protected element (object under constraint) and protective element (stabilizing role). Keep the slash phrase as a source surface only.",
        },
        {
            "subject": "formal versus phenomenological topology",
            "current_problem": "Generic topology/topological surfaces can over-promote experiential modulation into literal invariant change.",
            "evidence": ["C05:L2219", "C09:L2547-L2578", "C09:L2643-L2665"],
            "required_correction": "Literal eventhood requires specified structure, equivalence rule, invariant, transformation, and regime difference; otherwise tag phenomenological/analogical/heuristic.",
        },
        {
            "subject": "borrowed quantum vocabulary",
            "current_problem": "Quantum/entanglement terms span technical and phenomenological registers and can be retrieved together without posture filtering.",
            "evidence": ["C05:L471-L488", "C09:L1707-L1708", "C09:L1828-L1831", "C09:L1862-L1867", "C09:L2658-L2660"],
            "required_correction": "Require referent/posture filters: technical_external_domain versus phenomenological_bricolage; never infer factual interpersonal linkage, consent, command, or causality.",
        },
        {
            "subject": "primitive-role typing",
            "current_problem": "The methodological center states typed units, but the concept-role vocabulary and many individual records do not encode them.",
            "evidence": ["C08:L3168-L3202", "C08:L3998-L4025", "C09:L2547-L2578"],
            "required_correction": "Add explicit roles: protected_ontological_unit, analytical_object, formal_primitive, operational_unit, evidential_unit, relational_scale, possible_outcome, discipline_name.",
        },
        {
            "subject": "Cxx locator layer",
            "current_problem": "Overlay provenance uses prior extracted filenames/line numbers, which cannot directly cite the verified 17-source corpus manifest.",
            "evidence": ["all C05-C09 source locators in this adjudication"],
            "required_correction": "Add stable corpus_id plus current extracted line range alongside legacy locators and source SHA-256; preserve legacy locators for backward compatibility.",
        },
    ]

    developmental_senses = [
        {
            "concept": "primitive object",
            "senses": [
                {"sense": "monad / living context as protected ontological unit", "locators": ["C05:L1824-L1849", "C06:L221-L278"]},
                {"sense": "situation as relationally local manifold", "locators": ["C06:L245-L253", "C08:L3191-L3198"]},
                {"sense": "field modulation as analytical object", "locators": ["C09:L2562-L2564"], "calibration": "preferred analytical—not ontological—primitive"},
            ],
            "resolution": "Preserve role separation rather than selecting one noun for all functions.",
        },
        {
            "concept": "the Fourth",
            "senses": [
                {"sense": "condition of intelligible differentiation/category of categories", "locators": ["C05:L571-L612", "C05:L1852-L1854", "C06:L287-L291"]},
                {"sense": "relation-stager/setter-up", "locators": ["C08:L2666-L2679"]},
                {"sense": "contingent clearing interrupting over-signification", "locators": ["C07:L188-L204", "C08:L4023-L4024"]},
            ],
            "resolution": "Version the senses; the Fourth is never proof of hidden coordination, a detected entity, or God.",
        },
        {
            "concept": "the Fifth",
            "senses": [{"sense": "apophatic limit/withdrawal preventing closure", "locators": ["C07:L189-L210", "C08:L4024"]}],
            "resolution": "Operator/limit, not an object, person, event, or evidence-bearing entity.",
        },
        {
            "concept": "entanglement",
            "senses": [
                {"sense": "technical quantum correlation/entropy vocabulary", "locators": ["C05:L471-L488"]},
                {"sense": "felt relation, residue, or possible exposure", "locators": ["C07:L661-L669", "C08:L3430-L3431"]},
                {"sense": "possible stabilized outcome of modulation", "locators": ["C08:L3157-L3158"], "calibration": "outcome, not primitive"},
            ],
            "resolution": "Never cross-infer technical, phenomenological, and interpersonal senses. Other-knowledge requires fact.",
        },
        {
            "concept": "substitution / replacement",
            "senses": [
                {"sense": "parallaxical substitute as load-bearing mediation", "locators": ["C05:L888-L934"]},
                {"sense": "substitution preserves source/gap; replacement erases them", "locators": ["C06:L1707-L1725", "C08:L1399-L1407"]},
            ],
            "resolution": "Keep distinct operators. Historical wording that calls a substitute a replacement must be marked superseded, not silently normalized.",
        },
        {
            "concept": "topology / topological",
            "senses": [
                {"sense": "relational/phenomenological modulation", "locators": ["C05:L934", "C06:L1726-L1740", "C07:L138-L141"]},
                {"sense": "literal invariant relational structure and change", "locators": ["C09:L2553-L2578", "C09:L2664-L2719"]},
            ],
            "resolution": "Require a scope tag and equivalence regime; intensity or adjustment alone does not entail literal topological eventhood.",
        },
    ]

    payload = {
        "schema_version": "1.0.0",
        "tranche": "B",
        "scope": ["C05", "C06", "C07", "C08", "C09"],
        "method": "Close-reading adjudication layered on the exhaustive machine traversal. Every listed locator uses the current corpus17 Cxx line system.",
        "role_architecture": {
            "protected_ontological_ethical_unit": "finite living context",
            "relational_scale": "situation / relational neighborhood",
            "analytical_object": "field modulation / modulation of relational availability",
            "formal_primitives": ["relation", "structure", "modulation", "criticality", "eventhood", "specified equivalence regime"],
            "operational_unit": "nodalization / renodalization in a mode",
            "evidential_unit": "observable transition / differential trace",
            "possible_outcome": "entanglement or another stabilized relation/residue",
            "governance": "facticity, context, custody, consent, consequence, and body outrank para-real interpretation",
        },
        "missing_or_underrepresented_defined_terms": missing_defined_terms,
        "source_attributed_technical_recall": source_attributed_recall,
        "relation_graph_additions": relation_additions,
        "corrections_to_base_or_seed_overlay": corrections,
        "developmental_sense_reconciliations": developmental_senses,
        "category_facet_judgment": {
            "new_top_level_category_required": False,
            "reason": "C08 explicitly organizes the system as twelve interlinked species and six ecological roles; these are cross-cutting facets and roles, while C09 supplies domain maps. Neither warrants a fifteenth subject category.",
            "species_locator": "C08:L3998-L4010",
            "ecological_roles_locator": "C08:L4735-L4901",
            "needed_metadata_not_categories": ["concept role", "source posture", "referent status", "sense version", "ecological role", "species facet", "domain facet", "Cxx provenance", "equivalence regime"],
        },
        "clinical_and_paranormal_guardrails": [
            {"rule": "Para-real is a phenomenological register, not verified paranormal ontology.", "locators": ["C07:L215-L240", "C09:L1744-L1749"]},
            {"rule": "Entanglement is admissible as self-reading and inadmissible as other-knowledge without fact.", "locators": ["C07:L661-L669"]},
            {"rule": "CBT, DBT, and autism-informed reflection have separate source-defined jurisdictions; no app output may diagnose a person.", "locators": ["C08:L4043-L4050", "C09:L1325-L1327"]},
            {"rule": "Arousal is body-state, not authorization; desire is not command; consent governs.", "locators": ["C08:L4234-L4259"]},
            {"rule": "Quantum language cannot license consciousness, intention, narrative, para-real, or interpersonal claims.", "locators": ["C09:L1707-L1708", "C09:L2658-L2660"]},
        ],
        "counts": {
            "missing_or_underrepresented_defined_terms": len(missing_defined_terms),
            "source_attributed_technical_terms": len(source_attributed_recall),
            "relation_graph_additions": len(relation_additions),
            "corrections": len(corrections),
            "developmental_reconciliations": len(developmental_senses),
        },
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(OUT), "counts": payload["counts"]}, indent=2))


if __name__ == "__main__":
    main()
