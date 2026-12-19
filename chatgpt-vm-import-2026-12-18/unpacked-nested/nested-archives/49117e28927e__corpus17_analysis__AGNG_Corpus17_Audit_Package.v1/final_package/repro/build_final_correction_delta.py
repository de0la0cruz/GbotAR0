#!/usr/bin/env python3
"""Compose the source-located, non-destructive Corpus-17 correction delta."""

from __future__ import annotations

import hashlib
import json
import re
from copy import deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "corpus17_analysis"
PACKAGE_MODE = (ROOT / "repro").is_dir() and (ROOT / "source_ledgers").is_dir()
OUT = (
    ROOT / "AGNG_Corpus17_Critical_Correction_Delta.v1.json"
    if PACKAGE_MODE
    else ANALYSIS / "final_package" / "AGNG_Corpus17_Critical_Correction_Delta.v1.json"
)


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifact(path: Path) -> dict:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": sha(path),
        "bytes": path.stat().st_size,
    }


def main() -> None:
    manifest_path = ANALYSIS / "corpus17_manifest.json"
    chunks_path = ANALYSIS / "reading_tranches" / "reading_tranche_manifest.json"
    base_path = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
    seed_path = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
    calibration_path = ROOT / "Codex_Midflight_Calibration_Addendum_Field_Modulation.md"
    structure_path = ANALYSIS / "library_structural_audit.json"
    matrix_path = ANALYSIS / "corpus17_term_disposition_matrix.json"
    arrows_path = ANALYSIS / "corpus17_explicit_relation_graph.json"
    rhizome_path = ANALYSIS / "corpus17_rhizomic_crosslinks.json"
    overlap_path = ANALYSIS / "corpus17_document_overlap.json"
    a_path = ANALYSIS / "tranche_a" / "tranche_a_machine_inventory.json"
    b_path = ANALYSIS / "tranche_b" / "tranche_b_semantic_adjudication.json"
    c_path = ANALYSIS / "tranche_c" / "tranche_c_semantic_inventory.json"

    manifest = load(manifest_path)
    chunks = load(chunks_path)
    base = load(base_path)
    seed = load(seed_path)
    structure = load(structure_path)
    matrix = load(matrix_path)
    arrows = load(arrows_path)
    rhizome = load(rhizome_path)
    overlap = load(overlap_path)
    tranche_a = load(a_path)
    tranche_b = load(b_path)
    tranche_c = load(c_path)

    tranche_b_terms = deepcopy(tranche_b["missing_or_underrepresented_defined_terms"])
    tranche_c_terms = deepcopy(tranche_c["essential_term_updates"])

    declared_concept_roles = set(seed["concept_role_vocabulary"])

    # Keep interpretive role descriptions without allowing them to leak into
    # the operational role enum.  These mappings compose the richer audit
    # labels with the installed seed vocabulary rather than flattening either.
    tranche_c_operational_roles = {
        "field modulation": ["observable_or_derived_state", "framework_operator", "source_defined_extension"],
        "repair": ["operational_protocol", "source_process", "archive_trace"],
        "self-belonging": ["epistemic_guardrail", "source_defined_extension"],
        "mammality": ["context_condition", "ethical_guardrail", "source_defined_extension"],
        "periconscious": ["observable_or_derived_state", "attention_operator"],
        "sub-attention": ["attention_operator", "source_process"],
        "sub-intention": ["attention_operator", "source_process"],
        "para-sub-attention": ["attention_operator", "epistemic_guardrail"],
        "para-sub-intention": ["attention_operator", "epistemic_guardrail"],
        "field-pressure": ["observable_or_derived_state", "epistemic_guardrail"],
        "civil atheism": ["source_posture", "jurisdiction_guardrail", "ethical_guardrail"],
        "not-knowing tolerance": ["epistemic_guardrail", "operational_protocol"],
        "rhizomic maturation of the soul": ["operational_protocol", "ethical_guardrail"],
        "contemplative processing": ["operational_protocol", "source_process", "archive_trace"],
        "archival digestion": ["operational_protocol", "source_process", "archive_trace"],
        "mutual transformative trace": ["archive_trace", "possible_outcome"],
        "maze-generating capacity": ["framework_operator", "source_defined_extension"],
        "monadical cosmos": ["formal_or_technical_term", "source_defined_extension"],
        "vitalic good": ["source_local_defined_term", "ethical_guardrail"],
        "artificial proximities": ["derived_state", "epistemic_guardrail"],
        "resonantialibility": ["source_local_poetic", "source_defined_extension"],
        "energo-genicity": ["source_local_poetic", "source_defined_extension"],
    }

    # Source-local provisionality is an authority rank, not a passage posture.
    # Preserve methodological_proposal only where the source actually proposes
    # an operation, rule, or method; it is declared in the posture vocabulary
    # below rather than silently mapped to a different dimension.
    for record in tranche_b_terms:
        postures = record.get("source_postures", [])
        if "source_local_provisional" in postures:
            record["source_postures"] = [
                posture for posture in postures if posture != "source_local_provisional"
            ]
            record.setdefault("authority_ranks", []).append("source_local_provisional")
        # A phenomenological report is a passage posture, not a concept role.
        # Preserve it on the proper axis if a tranche audit placed it in both.
        if "phenomenological_report" in record.get("roles", []):
            record["roles"] = [
                role for role in record["roles"] if role != "phenomenological_report"
            ]
            if "phenomenological_report" not in record.setdefault("source_postures", []):
                record["source_postures"].append("phenomenological_report")

    for record in tranche_c_terms:
        term_key = record.get("term", "").casefold()
        audit_role_label = record.pop("role", None)
        if audit_role_label:
            record["audit_role_label"] = audit_role_label
        assert term_key in tranche_c_operational_roles, f"Missing role mapping for {term_key!r}"
        record["roles"] = tranche_c_operational_roles[term_key]
        assert set(record["roles"]) <= declared_concept_roles
        if record.get("term", "").casefold() == "field modulation":
            record["disposition"] = "verify_installed_calibration_then_merge_or_promote_if_absent"
            record["integration_condition"] = (
                "If the installed field-modulation overlay already has a stable authoritative "
                "concept identity, merge these source-located senses into it; otherwise promote "
                "one authoritative concept. Never create a duplicate concept identity."
            )

    generic_token_risk_records = [
        {
            "id": term["id"],
            "canonical_term": term["canonical_term"],
        }
        for term in seed["authoritative_terms"]
        if re.fullmatch(r"[A-Za-zÀ-ÖØ-öø-ÿ]+", term["canonical_term"])
        and term["match_policy"]["mode"] == "high_specificity_phrase"
        and term["match_policy"]["ranking"] == "normal"
        and term["match_policy"]["requires_system_anchor"] is False
    ]
    assert len(generic_token_risk_records) == 86
    generic_token_ids_hash = hashlib.sha256(
        ("\n".join(item["id"] for item in generic_token_risk_records) + "\n").encode("utf-8")
    ).hexdigest()

    category_continuity_records = []
    for term in seed["authoritative_terms"]:
        inherited = {
            coverage.split(":", 1)[1]
            for coverage in term.get("existing_base_coverage", [])
            if coverage.startswith("category:")
        }
        proposed = set(term.get("base_category_candidates", []))
        missing_categories = sorted(inherited - proposed)
        if missing_categories:
            category_continuity_records.append(
                {
                    "id": term["id"],
                    "canonical_term": term["canonical_term"],
                    "missing_categories": missing_categories,
                }
            )
    assert len(category_continuity_records) == 41
    category_continuity_ids_hash = hashlib.sha256(
        ("\n".join(item["id"] for item in category_continuity_records) + "\n").encode("utf-8")
    ).hexdigest()

    source_records = [
        {
            "corpus_id": item["corpus_id"],
            "phase": item["phase"],
            "filename": item["filename"],
            "source_format": item["source_format"],
            "word_count": item["word_count"],
            "unicode_logical_line_count": item["line_count"],
            "source_sha256": item["source_sha256"],
            "analysis_sha256": item["analysis_sha256"],
        }
        for item in manifest["sources"]
    ]
    duplicate_words = next(item["word_count"] for item in source_records if item["corpus_id"] == "C13")

    tranche_a_terms = [
        {
            "term": "Validation",
            "disposition": "promote_source_defined_epistemic_social_concept",
            "locators": ["C03:L1208", "C03:L1224"],
            "guardrail": "Validation does not establish fact and must itself be corroborated before it grounds judgment.",
        },
        {
            "term": "Validation of Validation",
            "disposition": "promote_source_defined_epistemic_operation",
            "locators": ["C03:L1208", "C03:L1224"],
        },
        {
            "term": "Invalidation",
            "disposition": "promote_source_defined_social_epistemic_operation",
            "locators": ["C03:L1224"],
        },
        {
            "term": "Anti-Validation",
            "disposition": "promote_source_defined_risk_state",
            "locators": ["C03:L1224"],
        },
        {
            "term": "Performed Validation",
            "disposition": "promote_source_defined_contextual",
            "locators": ["C03:L1224"],
        },
        {
            "term": "Skeptical Atmosphere",
            "disposition": "promote_source_defined_contextual_low_weight",
            "locators": ["C03:L1224"],
            "guardrail": "Atmosphere is not proof and must not write conduct.",
        },
        {
            "term": "Discretion Instead of Paranoia",
            "disposition": "promote_operational_guardrail",
            "locators": ["C03:L1224"],
        },
        {
            "term": "Atmosphere Must Not Write Conduct",
            "disposition": "promote_core_action_authority_guardrail",
            "locators": ["C03:L1224"],
        },
        {
            "term": "Vicarious Relationship",
            "disposition": "promote_source_named_to_defined_contextual",
            "locators": ["C04:L1074-L1078"],
            "guardrail": "Proxy or virtual access has real stakes but never constitutes possession of another context.",
        },
        {
            "term": "Proxy Access",
            "disposition": "promote_source_defined_mediation_relation",
            "locators": ["C04:L1070-L1080"],
        },
        {
            "term": "Notalization",
            "disposition": "promote_authoritative_operation_distinct_from_nodalization",
            "locators": ["C02:L3799-L3809"],
        },
        {
            "term": "Transcendental Encryption Theory",
            "disposition": "promote_authoritative_source_aware_name",
            "locators": ["C02:L1907-L1909", "C12:L1617"],
            "guardrail": "Link to but never silently rewrite the base's Transcendent Encryption Theory source name.",
        },
        {
            "term": "Anthropologic Topologicratics",
            "disposition": "promote_authoritative_applied_discipline",
            "locators": ["C02:L2734-L2752"],
            "guardrail": "Applied relational-role scope; not a synonym for anthropology or the phenomenological specialization.",
        },
    ]

    formal_components = [
        "Parameterized Family",
        "Critical Set",
        "Invariant System",
        "Admissible Deformation Class",
        "Cost Functional",
        "Topologicratic Charge",
        "Topologicratic Derivative",
        "Hysteresis",
        "Critical Regime",
        "Elastic Regime",
        "Event Regime",
        "Stabilized Regime",
        "Aftermath",
    ]

    essential_contextual_nodes = [
        {
            "term": "De-Objectification",
            "disposition": "promote_source_local_operation_normal_weight",
            "locators": ["C07:L916", "C07:L2420", "C08:L581", "C08:L3593", "C08:L4498"],
            "guardrail": "Operation within Sublimating Custody, not a global metaphysical primitive.",
        },
        {
            "term": "Paranostic Inflation",
            "disposition": "promote_source_local_risk_state_normal_weight",
            "locators": ["C08:L4508", "C09:L102"],
            "guardrail": "Projection-to-paranoia risk state; never a diagnosis generated by the application.",
        },
    ]

    blocked_alias_edges = [
        {"left": "Differential Phenomenological Topologicratics", "right": "Differential Topologicratics", "policy": "phenomenological_specialization_vs_formal_meta_framework", "locators": ["C01:L2452-L2465", "C09:L2547-L2560", "C16:L740"]},
        {"left": "Differential Phenomenological Topologicratics", "right": "Differential Topologicracy", "policy": "phenomenological_specialization_vs_formal_discipline", "locators": ["C01:L2452-L2465", "C16:L740"]},
        {"left": "Differential Phenomenological Topologicratics", "right": "Topologicracy", "policy": "specialization_vs_governance_not_synonyms", "locators": ["C01:L2461-L2465", "C09:L2547-L2560", "C16:L740"]},
        {"left": "Differential Phenomenological Topologics", "right": "Topologicratics", "policy": "phenomenological_specialization_surface_vs_formal_meta_framework", "locators": ["C01:L2457-L2460", "C16:L740"]},
        {"left": "Topologicratics", "right": "Topologicracy", "policy": "methodological_practice_vs_governance_not_synonyms", "locators": ["C01:L2457-L2465", "C09:L2547-L2560"]},
        {"left": "Topologicratics", "right": "topologics", "policy": "formal_meta_framework_vs_generic_or_phenomenological_surface", "locators": ["C01:L2452-L2465", "C09:L2547-L2560", "C16:L740"]},
        {"left": "Topology", "right": "Topologicratics", "policy": "object_or_formal_grammar_vs_discipline_not_synonyms", "locators": ["C01:L2452-L2465", "C09:L2547-L2560"]},
        {"left": "topological", "right": "Topologicratics", "policy": "adjective_never_blanket_alias", "locators": ["C01:L2452-L2465", "C09:L2547-L2560"]},
        {"left": "Introjection", "right": "Outrojection", "policy": "opposed_directional_operations", "locators": ["C14:L506-L509", "C14:L557-L650", "C14:L1158-L1163"]},
        {"left": "Protected Context", "right": "Protected Element", "policy": "setting_vs_object", "locators": ["C02:L337-L343", "C02:L435-L451", "C02:L3233-L3253"]},
        {"left": "Protected Context", "right": "Protective Element", "policy": "setting_vs_stabilizing_role", "locators": ["C02:L337-L343", "C02:L435-L451", "C02:L3233-L3253"]},
        {"left": "Protected Context", "right": "Protected Horizon", "policy": "setting_vs_access_boundary", "locators": ["C02:L435-L451", "C15:L1051"]},
        {"left": "Protected Element", "right": "Protective Element", "policy": "object_status_vs_stabilizing_role", "locators": ["C02:L337-L343", "C02:L445-L451", "C02:L3247-L3253"]},
        {"left": "Transcendent Encryption Theory", "right": "Transcendental Encryption Theory", "policy": "historical_source_names_require_source_aware_versioning", "locators": ["C01:L2369-L2370", "C02:L1907-L1909", "C08:L2998", "C16:L76"]},
        {"left": "Para-Real Register", "right": "Spiritual Register", "policy": "source_versioned_relation_only", "locators": ["C10:L230-L260", "C17:L3375-L3400"]},
        {"left": "rhizomic", "right": "rhizombic", "policy": "sense_versioned_family_no_blanket_synonymy", "locators": ["C09:L88-L91", "C17:L2-L7"]},
        {"left": "rhizomatic", "right": "Rhizombism", "policy": "genealogical_or_ironic_relation_only", "locators": ["C01:L3407", "C17:L2-L7"]},
    ]

    identity_repairs = [
        {
            "surfaces": ["Field Custody", "Field-Custody"],
            "action": "merge_one_concept_identity_keep_multiple_surfaces_and_versioned_senses",
            "evidence": ["C08:L3162-L3165", "C09:L1808-L1809"],
        },
        {
            "surfaces": ["Fortune Past-Telling", "Fortune-Past-Telling"],
            "action": "merge_one_concept_identity_keep_multiple_surfaces_and_versioned_senses",
            "evidence": ["C08:L451-L452", "C08:L3771-L3772", "C09:L1358-L1360"],
        },
        {
            "surfaces": ["Protected / Protective Element", "Protected Element", "Protective Element"],
            "action": "split_non_synonymous_object_and_role_keep_slash_surface_as_source_attestation",
            "evidence": ["C02:L337-L343", "C02:L445-L451", "C02:L3247-L3253"],
        },
    ]

    architecture_axes = [
        {"sequence": ["Aspect", "Regard", "Respect"], "edge_semantics": "architectonic_correspondence", "semantic_qualifier": "register_mediation", "locators": ["C10:L1121-L1151"]},
        {"sequence": ["Dignity", "Conscience", "Honor"], "edge_semantics": "architectonic_correspondence", "semantic_qualifier": "register_mediation", "locators": ["C10:L1215-L1245"]},
        {"sequence": ["Duty", "Virtue", "Responsibility"], "edge_semantics": "architectonic_correspondence", "semantic_qualifier": "ethical_threshold", "locators": ["C10:L1292-L1328"]},
        {"sequence": ["Wish", "Desire", "Need"], "edge_semantics": "threshold_crossing", "semantic_qualifier": "increasing_action_authority_without_identity", "locators": ["C10:L1364-L1434"]},
        {"sequence": ["Rumination", "Discernment", "Deliberation"], "edge_semantics": "operational_sequence", "semantic_qualifier": "registerial_processing", "locators": ["C10:L1438-L1484"]},
        {"sequence": ["Monad", "Node", "Mode", "Mood", "Token"], "edge_semantics": "architectonic_correspondence", "semantic_qualifier": "ontological_operational_correspondence", "locators": ["C10:L70-L84"]},
    ]

    ecological_axes = [
        ["Life", "Sign"],
        ["Body", "Para-Real"],
        ["Charge", "Rank"],
        ["Context", "Gesture"],
        ["Desire", "Consent"],
        ["Trace", "Archive"],
        ["Centrality", "Responsibility"],
        ["Speech", "Silence"],
        ["Source", "Withdrawal"],
        ["Good", "Remainder"],
    ]

    failure_pathways = [
        ["sign", "charge", "hot signifier", "field mythology", "false authority", "replacement"],
        ["music", "asymmetrical voice-entry", "recording ghost", "megalomania", "false intimacy", "artist-trace demotion"],
        ["arousal", "feature fixation", "figure-not-person", "use-a-body risk", "arousal-consent split", "sublimating custody"],
        ["ambiguity", "para-attention", "projection", "paranostic inflation", "paranoia", "felony of facticity", "demotion"],
        ["trace", "archive", "digital nodal self", "metric", "false value", "living-self replacement", "post-to-trace demotion"],
    ]
    failure_pathway_locators = [
        ["C08:L4446-L4463"],
        ["C08:L4464-L4482"],
        ["C08:L4483-L4507"],
        ["C08:L4508-L4523"],
        ["C08:L4524-L4541"],
    ]

    recursion_architectures = [
        {
            "id": "formal_event_history",
            "sequence": ["relation", "structure", "admissible modulation", "criticality", "eventhood", "changed invariant regime", "trace or remainder", "archive", "recoverability", "stabilized aftermath", "next condition or regime"],
            "locators": ["C01:L2339-L2340", "C02:L590-L606", "C02:L1379-L1394", "C02:L1670-L1690", "C02:L3646-L3900"],
        },
        {
            "id": "registerial_monad",
            "sequence": ["susceptibility", "awareness", "attention", "mode or mood", "conscience", "deed", "trace", "archive", "future susceptibility"],
            "locators": ["C10:L70-L84", "C17:L272-L300"],
        },
        {
            "id": "archive_practice",
            "sequence": ["susceptibility", "provocation", "intuition", "conscience", "deliberation", "deed", "consequence", "memory", "character", "renewed intuition"],
            "locators": ["C14:L1823"],
        },
        {
            "id": "source_sign_tribunal",
            "sequence": ["source", "encounter", "sign", "charge", "authority bid", "admissibility", "rank or demotion", "remainder", "deed", "next living situation"],
            "locators": ["C08:L3157-L3177", "C08:L3998-L4025"],
        },
        {
            "id": "ethical_repair",
            "sequence": ["harm or dissonance", "conscience", "repair", "second trace beside first", "changed archive", "changed future susceptibility"],
            "locators": ["C10:L4795", "C10:L5027-L5099"],
        },
        {
            "id": "good_conduct",
            "sequence": ["Good orients", "conscience discerns", "deed tests", "trace teaches", "future orientation"],
            "locators": ["C17:L4768-L4770"],
        },
        {
            "id": "calibrated_phenomenological_default",
            "sequence": ["attention", "salience", "charge", "resonance or dissonance", "action"],
            "guardrail": "Default synthesis hypothesis, not a universal causal law; preserve source circuits that begin with sign or charge.",
            "locators": ["C15:L2373-L2565", "C15:L5279-L5337", "C16:L740"],
            "calibration_provenance": {
                **artifact(calibration_path),
                "section": "3. Establish the revised interpretive hierarchy without falsifying sources",
            },
        },
    ]

    noncollapse_additions = [
        {"terms": ["category", "register"], "rule": "Retrieval classification versus mode/posture of manifestation; one concept may bear multiple registers.", "locators": ["C04:L1003-L1008"]},
        {"terms": ["iteration", "recursion", "hysteresis"], "rule": "Iteration repeats; recursion re-enters output; hysteresis adds path dependence.", "locators": ["C04:L695", "C04:L707", "C04:L751", "C03:L1538", "C02:L1356-L1361", "C02:L1379-L1394"]},
        {"terms": ["monadic non-possession", "relational unreality"], "rule": "Limited access is epistemic non-possession, not proof that relations or others are unreal.", "locators": ["C04:L1070-L1080", "C02:L2705-L2720"]},
        {"terms": ["fact", "optics", "narrative"], "rule": "Fact requires corroboration; optics is public legibility; narrative carries and organizes experience.", "locators": ["C03:L1224"]},
        {"terms": ["custody", "ownership", "possession"], "rule": "Custody is constrained care/office, not ownership or possession.", "locators": ["C04:L731-L820"]},
        {"terms": ["recurrence", "repetition", "iteration", "recursion", "hysteresis"], "rule": "Retain distinct temporal-return and path-dependence operations.", "locators": ["C02:L1356-L1361", "C02:L1382-L1397", "C02:L4114-L4125", "C04:L695", "C04:L751", "C15:L4633-L4642"]},
        {"terms": ["living context", "situation or relational neighborhood", "field modulation", "environment or setting"], "rule": "Protected unit, relational scale, analytical object, and material/social surround are non-synonymous.", "locators": ["C08:L3157-L3177", "C08:L3168-L3169", "C08:L3191-L3192", "C09:L2562-L2563", "C16:L740"], "calibration_provenance": {**artifact(calibration_path), "section": "3. Establish the revised interpretive hierarchy without falsifying sources"}},
        {"terms": ["living source", "source withdrawal", "mediated source", "sign", "mark", "trace", "token", "artifact", "persona", "person"], "rule": "Sourceology/archive lattice; no portable residue exhausts or replaces the living source.", "locators": ["C08:L2487-L2491", "C08:L3157-L3177", "C08:L3189-L3190"]},
        {"terms": ["self-subsistence", "self-belonging", "irreplaceability", "local centrality", "non-center center", "self-custody", "co-impossibility", "co-possibility"], "rule": "Monadic self-relation lattice; singularity and relational alteration coexist without derivation, dispossession, or global sovereignty.", "locators": ["C08:L2476-L2515", "C10:L70-L102", "C15:L4657-L4675"]},
        {"terms": ["Good", "aspect", "resonance", "consonance", "dissonance", "deed", "repair", "remainder"], "rule": "The Good is non-possessed orientation tested through factual return and conduct; affective or textual states do not prove or replace it.", "locators": ["C10:L962-L1125", "C10:L4751-L4819", "C10:L5069-L5099", "C10:L5685-L5701", "C17:L4710-L4770"]},
        {"terms": ["poem", "prayer", "guilt feeling", "plan", "vow", "field manual", "repair", "responsibility", "apology", "execution", "fidelity", "virtue"], "rule": "Symbolic articulation may orient but does not replace enactment.", "locators": ["C10:L1674-L1684", "C10:L4763-L4799", "C10:L4951-L4961", "C10:L5069-L5099", "C14:L1586-L1589", "C17:L2997-L3013", "C17:L4328-L4338", "C17:L4734-L4770"]},
        {"terms": ["susceptibility", "vulnerability", "awareness", "attention", "salience", "charge", "sub-attention", "sub-intention", "para-attention", "para-intention", "speech", "action"], "rule": "Evidence/availability ladder; higher felt intensity is not higher factual authority, while public speech/action enter the shared field.", "locators": ["C15:L2361-L2565", "C15:L5279-L5337"], "calibration_provenance": {**artifact(calibration_path), "section": "3. Establish the revised interpretive hierarchy without falsifying sources"}},
    ]

    edge_semantics_vocabulary = [
        "formal_regime_transition",
        "operational_sequence",
        "architectonic_correspondence",
        "register_mediation",
        "risk_progression",
        "corrective_response_or_demotion",
        "threshold_crossing",
        "recursive_return",
        "analogical_translation",
        "developmental_sense_change",
        "reciprocal_tension",
        "document_cross_reference",
    ]

    schema_repairs = [
        {"issue": "undeclared_source_posture", "count": 73, "from": "phenomenological_report_or_description", "to": "phenomenological_report"},
        {"issue": "methodological_proposal_assigned_indiscriminately", "count": 1131, "action": "retain_only_for_explicit_method_rule_or_protocol_passages_else_infer_synthetic_framework_or_other_posture_at_passage_and_sense_level"},
        {"issue": "source_local_provisional_misused_as_posture", "count": 1, "action": "remove_from_source_postures_and_store_as_authority_rank"},
        {"issue": "unanchored_generic_single_word_high_specificity", "count": 86, "action": "require_anchor_or_lower_weight", "selector": "authoritative_terms where canonical_term is one alphabetic token, match_policy.mode == high_specificity_phrase, ranking == normal, and requires_system_anchor == false", "selected_ids_sha256": generic_token_ids_hash, "affected_records": generic_token_risk_records},
        {"issue": "category_continuity_mismatch", "count": 41, "action": "compose_base_and_overlay_categories_by_union", "selector": "authoritative_terms where a category:* value in existing_base_coverage is absent from base_category_candidates", "selected_ids_sha256": category_continuity_ids_hash, "affected_records": category_continuity_records},
        {"issue": "base_has_no_stable_term_ids", "affected_merge_requests": 227, "action": "create_composite_identity_or_explicit_same_as"},
        {"issue": "calibration_dependency_not_checksummed", "action": "record_calibration_overlay_id_version_sha256_and_namespace_foreign_nodes"},
        {"issue": "malformed_normalized_surface", "value": "🧧differential topologicratics (post-phd research syllabus", "to": "🧧differential topologicratics (post-phd research syllabus)", "also_repair": ["surface_equivalence_key"], "action": "repair_normalized_value_and_equivalence_key_preserve_exact_source_surface"},
    ]

    role_repairs = [
        {"concept": "Living Context", "add_roles": ["protected_unit", "context_condition"], "locators": ["C08:L3168-L3169"]},
        {"concepts": ["Mode", "Mood", "Node", "Situation", "Token"], "remove_role": "protected_unit", "unless": "a separately sourced secondary sense warrants it", "locators": ["C08:L3183-L3192", "C10:L70-L84"]},
        {"concept": "Differential Topologicratics", "add_categories": ["discipline_and_method"], "add_roles": ["framework_operator", "source_defined_extension"], "locators": ["C01:L2457-L2460", "C09:L2547-L2549"]},
        {"concept": "Topologicracy", "add_categories": ["system_names_and_operators", "discipline_and_method"], "add_roles": ["framework_operator", "relational_operator", "social_operator"], "locators": ["C01:L2461-L2465", "C09:L2550-L2552"]},
    ]

    discipline_developmental_senses = [
        {
            "concept": "Differential Topologicracy",
            "stage": "early_formal_seed",
            "sense": "Coined synthetic discipline studying the power, threshold, mechanism, cost, and consequence by which modulation becomes topology-changing eventhood.",
            "locators": ["C01:L2452-L2455"],
        },
        {
            "concept": "Differential Topologicratics",
            "stage": "early_formal_seed",
            "sense": "Broader methodological practice and working grammar generated by Differential Topologicracy; a systematic meta-framework rather than one established science.",
            "locators": ["C01:L2457-L2460"],
        },
        {
            "concept": "Topologicracy",
            "stage": "early_formal_seed",
            "sense": "Governance of a field by invariant relational structure; power by which topology is maintained, resisted, broken, or transformed.",
            "locators": ["C01:L2461-L2465"],
        },
        {
            "concept": "Differential Topologicratics",
            "stage": "later_master_formulation",
            "sense": "Synthetic discipline studying histories of relational transformation across topology, physics, information, semantics, and social form.",
            "locators": ["C09:L2547-L2553"],
        },
        {
            "concept": "Topologicracy",
            "stage": "later_master_formulation",
            "sense": "Governance by relational structure: how place, boundary, passage, and invariant relation organize a field.",
            "locators": ["C09:L2550-L2555"],
        },
    ]

    data = {
        "schema_version": "1.0.0",
        "audit_id": "agng_corpus17_critical_correction_delta_v1",
        "title": "AG:NG Corpus-17 Critical Terminology, Sense, Relation, and Recursion Delta",
        "integration_status": "proposed_additive_audit_delta_not_installed",
        "integration_mode": "preserve_immutable_base_add_versioned_source_aware_layers",
        "application_mutated": False,
        "corpus_contract": {
            "source_identities": len(source_records),
            "seed_sources": sum(item["phase"] == "seed" for item in source_records),
            "later_sources": sum(item["phase"] == "later" for item in source_records),
            "word_count_all_identities": manifest["totals"]["word_count"],
            "word_count_unique_text": manifest["totals"]["word_count"] - duplicate_words,
            "word_definition": manifest["totals"]["word_definition"],
            "canonical_line_convention": "Unicode logical lines using Python splitlines; Cxx:L locators use this convention",
            "duplicate_content_groups": manifest["totals"]["exact_normalized_duplicate_groups"],
            "reading_chunks": chunks["totals"]["chunks"],
            "chunk_words": chunks["totals"]["word_count"],
            "all_sources_reassemble_byte_exactly": chunks["totals"]["all_sources_reassemble_byte_exactly"],
            "sources": source_records,
        },
        "library_contract": {
            "original_base": {
                "artifact": artifact(base_path),
                "counts": base["counts"],
                "preserve_immutable": True,
            },
            "field_modulation_calibration_spec": {
                "artifact": artifact(calibration_path),
                "expected_high_specificity_terms": 12,
                "installed_runtime_json_available_for_byte_audit": False,
            },
            "seed_overlay": {
                "artifact": artifact(seed_path),
                "counts": seed["counts"],
                "preserve_then_patch_additively": True,
            },
            "composed_surface_audit": {
                "artifact": artifact(matrix_path),
                "counts": matrix["counts"],
                "normalized_union_count": structure["recomputed_surface_counts"]["composed_exact_normalized_union"],
            },
            "top_level_category_action": "retain_existing_fourteen_categories_no_fifteenth_category",
        },
        "verdict": {
            "lexical_recall": "strong",
            "semantic_correspondence": "requires_source_lived_senses_relations_negations_recursion_and_voice_provenance",
            "primary_defect": "structural_semantic_flatness_not_massive_missing_vocabulary",
        },
        "identity_repairs": identity_repairs,
        "blocked_alias_edges": blocked_alias_edges,
        "schema_repairs": schema_repairs,
        "role_and_category_repairs": role_repairs,
        "essential_term_updates": {
            "tranche_a": tranche_a_terms,
            "tranche_b": tranche_b_terms,
            "tranche_c": tranche_c_terms,
            "essential_contextual_relation_nodes": essential_contextual_nodes,
            "formal_minimal_event_components_to_normal_rank": formal_components,
        },
        "developmental_sense_ledger": {
            "discipline_and_governance_name_history": discipline_developmental_senses,
            "tranche_a_curated_findings": tranche_a["curated_semantic_findings"],
            "tranche_b_reconciliations": tranche_b["developmental_sense_reconciliations"],
            "tranche_c_conflicts": tranche_c["developmental_conflicts"],
        },
        "relation_updates": {
            "edge_semantics_vocabulary": edge_semantics_vocabulary,
            "architectonic_axes": architecture_axes,
            "c08_ecological_axes": [
                {"members": pair, "edge_semantics": "reciprocal_tension", "semantic_qualifier": "diagnostic_axis", "locators": ["C08:L4103-L4445"]}
                for pair in ecological_axes
            ],
            "c08_failure_pathways": [
                {"sequence": sequence, "edge_semantics": "risk_progression", "semantic_qualifier": "source_local_failure_and_correction_pathway", "locators": locators}
                for sequence, locators in zip(failure_pathways, failure_pathway_locators, strict=True)
            ],
            "tranche_b": tranche_b["relation_graph_additions"],
            "tranche_c": tranche_c["essential_relation_updates"],
            "noncollapse_additions": noncollapse_additions,
            "tranche_c_noncollapse_rules": tranche_c["noncollapse_rules"],
        },
        "recursion_architectures": recursion_architectures,
        "rhizomic_evidence": {
            "artifact": artifact(rhizome_path),
            "counts": rhizome["counts"],
            "guardrail": "All 143 statements are explicit in C02 and are not 143 independent corpus confirmations. Hyperedges license analogical neighborhood navigation; 'becomes' records are cross-domain translations, never synonymy, empirical causality, ontology transfer, consent, or factual proof.",
            "required_cross_domain_fields": ["source_domain", "target_domain", "invariant_cargo", "scale", "admissible_deformation", "regularity_condition", "failure_point"],
        },
        "explicit_arrow_evidence": {
            "artifact": artifact(arrows_path),
            "counts": arrows["counts"],
            "guardrail": "The extractor's generic edge label is evidence pooling only; adjudication must distinguish sequence, correspondence, risk, correction, translation, and recursive return.",
        },
        "document_overlap": {
            "artifact": artifact(overlap_path),
            "highest_pairs": overlap["pairs_meeting_reporting_threshold"][:10],
        },
        "posture_referent_voice_requirements": {
            "source_posture": ["formal_technical", "synthetic_framework", "methodological_proposal", "poetic_philosophical", "clinical_ethical", "phenomenological_report", "hypothetical_or_subjunctive", "metaphorical_or_analogical", "cultural_or_linguistic", "quoted_or_attributed", "negated_or_disclaimed", "external_claim_by_source", "indeterminate"],
            "posture_migration_rules": [
                {"from": "phenomenological_report_or_description", "to": "phenomenological_report"},
                {"from": "methodological_proposal", "to": "methodological_proposal", "condition": "retain only for passages or senses that explicitly propose a method, rule, protocol, or discipline"},
                {"from": "methodological_proposal", "to": "synthetic_framework", "condition": "use when the passage synthesizes the architecture without proposing an operation"},
                {"from": "source_local_provisional", "to_dimension": "authority_rank", "to": "source_local_provisional"},
            ],
            "referent_status": ["present_living_source", "absent_or_withdrawn_living_source", "mediated_source", "artifact_sign_token_or_trace", "self_state", "relational_field_or_situation", "technical_external_domain", "hypothetical_referent", "cultural_referent", "quoted_referent", "negated_referent", "indeterminate"],
            "authority_rank": ["factual_action_governing", "phenomenological_descriptive", "ethical_orientational", "symbolic_or_artistic", "hypothetical_model", "source_local_provisional", "indeterminate"],
            "voice_provenance": ["authorial_transcription", "quoted_third_party", "cited_external_source", "translation", "model_generated_or_assisted", "editorial_glossary_or_synthesis", "indeterminate"],
            "metaphor_passport": ["source_domain", "target_domain", "invariant_cargo", "admissible_deformation", "failure_point"],
            "core_rule": "A regex hit is lexical evidence only and never evidence that its referent exists.",
        },
        "recall_only_and_constrained": {
            "tranche_b_technical_recall": tranche_b["source_attributed_technical_recall"],
            "tranche_c_deprecated_or_constrained": tranche_c["deprecated_or_constrained_surfaces"],
            "generic_candidate_rule": "Do not promote parser candidates, document scaffolding, examples, or ordinary phrases without source-defined conceptual evidence.",
        },
        "supporting_artifacts": {
            "manifest": artifact(manifest_path),
            "reading_tranches": artifact(chunks_path),
            "structural_audit": artifact(structure_path),
            "term_disposition_matrix": artifact(matrix_path),
            "tranche_a_machine_inventory": artifact(a_path),
            "tranche_b_semantic_adjudication": artifact(b_path),
            "tranche_c_semantic_inventory": artifact(c_path),
        },
        "integration_guardrails": [
            "Do not rewrite or reorder the immutable base.",
            "Do not count C12 and C13 as independent evidence.",
            "Do not create a fifteenth top-level category.",
            "Do not infer ontology or factual authority from regex occurrence.",
            "Do not promote the raw candidate pool wholesale.",
            "Do not flatten historical contradictions or source-local terminology.",
            "Do not treat arrows or Rhizomic cross-links as generic causality or synonymy.",
            "Do not allow para-real, poetic, analogical, or clinical language to acquire action-governing authority without factual grounding.",
        ],
    }

    def collect_values(node: object, key: str) -> set[str]:
        values: set[str] = set()
        if isinstance(node, dict):
            for child_key, child in node.items():
                if child_key == key and isinstance(child, str):
                    values.add(child)
                values.update(collect_values(child, key))
        elif isinstance(node, list):
            for child in node:
                values.update(collect_values(child, key))
        return values

    used_edge_semantics = collect_values(data["relation_updates"], "edge_semantics")
    declared_edge_semantics = set(data["relation_updates"]["edge_semantics_vocabulary"])
    assert used_edge_semantics <= declared_edge_semantics, (
        "Undeclared edge semantics: " + ", ".join(sorted(used_edge_semantics - declared_edge_semantics))
    )

    declared_postures = set(data["posture_referent_voice_requirements"]["source_posture"])
    embedded_postures: set[str] = set()
    for record in data["essential_term_updates"]["tranche_b"]:
        embedded_postures.update(record.get("source_postures", []))
    for record in data["essential_term_updates"]["tranche_c"]:
        posture = record.get("source_posture")
        if posture:
            embedded_postures.add(posture)
    assert embedded_postures <= declared_postures, (
        "Undeclared source postures: " + ", ".join(sorted(embedded_postures - declared_postures))
    )

    embedded_roles: set[str] = set()
    for tranche_name in ("tranche_b", "tranche_c"):
        for record in data["essential_term_updates"][tranche_name]:
            embedded_roles.update(record.get("roles", []))
    for repair in data["role_and_category_repairs"]:
        embedded_roles.update(repair.get("add_roles", []))
        if repair.get("remove_role"):
            embedded_roles.add(repair["remove_role"])
    assert embedded_roles <= declared_concept_roles, (
        "Undeclared concept roles: "
        + ", ".join(sorted(embedded_roles - declared_concept_roles))
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(OUT)
    print(json.dumps({
        "source_identities": data["corpus_contract"]["source_identities"],
        "word_count": data["corpus_contract"]["word_count_all_identities"],
        "unique_word_count": data["corpus_contract"]["word_count_unique_text"],
        "tranche_a_term_updates": len(tranche_a_terms),
        "tranche_b_term_updates": len(data["essential_term_updates"]["tranche_b"]),
        "tranche_c_term_updates": len(data["essential_term_updates"]["tranche_c"]),
        "blocked_alias_edges": len(blocked_alias_edges),
    }, indent=2))


if __name__ == "__main__":
    main()
