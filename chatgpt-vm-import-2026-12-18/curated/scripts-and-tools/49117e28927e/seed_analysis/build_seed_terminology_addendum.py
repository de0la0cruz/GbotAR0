#!/usr/bin/env python3
"""Build a non-destructive terminology overlay from the nine seed documents.

The product is deliberately layered: explicitly designated glossary entries
carry definitions; source headings provide recall without automatic ontology;
and methodological corrections govern interpretation without rewriting sources.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
UPLOAD = ROOT / "upload"
SEED = ROOT / "seed_extracted"
ANALYSIS = ROOT / "seed_analysis"
AUTH = json.loads((ANALYSIS / "authoritative_seed_glossaries.json").read_text(encoding="utf-8"))
CANDIDATES = json.loads((ANALYSIS / "seed_term_candidates.json").read_text(encoding="utf-8"))
BASE = json.loads((ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json").read_text(encoding="utf-8"))
OUT = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
TERMS_OUT = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum_Terms.v1.txt"


SOURCE_MAP = [
    ("AntiGod v1 8.txt", "AntiGod_v1.txt"),
    ("AntiGod v2 6.txt", "AntiGod_v2.txt"),
    ("NotGod v1 3(1).docx", "NotGod_v1.md"),
    ("NotGod v2 3(1).docx", "NotGod_v2.md"),
    ("NotGod v3 4(1).docx", "NotGod_v3.md"),
    ("NotGod v4(2).docx", "NotGod_v4.md"),
    ("NotGod v6(1).docx", "NotGod_v6.md"),
    ("NotGod v7.docx", "NotGod_v7.md"),
    ("NotGod v8.docx", "NotGod_v8.md"),
]


BASE_CATEGORIES = list(BASE["categories"].keys())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    return re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}").casefold()


def slug(value: str) -> str:
    result = re.sub(r"[^a-z0-9]+", "_", norm(value))
    return result.strip("_")[:120] or "term"


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\w’'-]+\b", text, flags=re.UNICODE))


candidate_lookup = {item["normalized"]: item for item in CANDIDATES["candidates"]}


SECTION_MAP = {
    "I. Archē System Terms": (["system_names_and_operators", "discipline_and_method"], ["ethical"]),
    "II. Ontology of the Living Context": (["monad_node_mode_mood_token"], ["being"]),
    "III. Facticity, Virtuality, Reality": (["register_architecture", "epistemology_evidence_and_guardrails"], ["reality"]),
    "IV. Register Architecture": (["register_architecture"], ["register"]),
    "V. Tribunal Architecture": (["epistemology_evidence_and_guardrails"], ["tribunal"]),
    "VI. Context and Field Law": (["phenomenology_attention_and_situation", "ethics_good_conscience_and_conduct"], ["context"]),
    "VII. Attention, Intention, Center, Periphery": (["phenomenology_attention_and_situation"], ["attention"]),
    "VIII. Charge, Valence, Heat, Shade": (["resonance_affect_and_energy"], ["charge"]),
    "IX. Para-Real, Paranosis, Paranoia": (["register_architecture", "epistemology_evidence_and_guardrails"], ["para"]),
    "X. Projection, Introjection, Outrojection": (["projection_introjection_outrojection"], ["para"]),
    "XI. Entanglement, Relation, and Centrality": (["topology_relation_and_change", "anthropology_social_form_and_entanglement", "epistemology_evidence_and_guardrails"], ["charge", "para"]),
    "XII. Sign, Symbol, Trace, Token, Mark": (["archive_trace_information_and_artifact"], ["sign"]),
    "XIII. Sourceology and Transmission": (["archive_trace_information_and_artifact", "topology_relation_and_change"], ["sign", "mediation"]),
    "XIV. Topology, Gesture, Parallax": (["topology_relation_and_change", "hygiene_and_operational_protocol"], ["action"]),
    "XV. Erotic and Pornotheological Terms": (["ethics_good_conscience_and_conduct", "phenomenology_attention_and_situation"], ["ethical", "charge", "context"]),
    "XVI. Music, Artist, Parasociality, Artifact": (["archive_trace_information_and_artifact", "anthropology_social_form_and_entanglement"], ["mediation"]),
    "XVII. Digital, Media, Archive, Technology": (["archive_trace_information_and_artifact", "anthropology_social_form_and_entanglement"], ["mediation"]),
    "XVIII. Language, Writing, Confabulation": (["archive_trace_information_and_artifact", "discipline_and_method"], ["mediation", "sign"]),
    "XIX. Time, Deed, Trajectory, Stopping": (["hygiene_and_operational_protocol", "topology_relation_and_change"], ["action"]),
    "XX. Clinical Integration: CBT, DBT, Autism": (["hygiene_and_operational_protocol", "epistemology_evidence_and_guardrails"], ["action", "tribunal"]),
    "XXI. Custody, Treasure, Office, Society": (["ethics_good_conscience_and_conduct", "anthropology_social_form_and_entanglement"], ["ethical"]),
    "XXII. Recognition, Value, Power-Law": (["ethics_good_conscience_and_conduct", "anthropology_social_form_and_entanglement"], ["ethical"]),
    "XXIII. Exchange, Transaction, Good Faith": (["anthropology_social_form_and_entanglement", "archive_trace_information_and_artifact", "ethics_good_conscience_and_conduct"], ["ethical", "sign"]),
    "XXIV. Theology: Fourth, Fifth, God, NotGod": (["system_names_and_operators", "register_architecture", "ethics_good_conscience_and_conduct"], ["ethical", "para"]),
    "XXV. Social Ethics and Boundaries": (["ethics_good_conscience_and_conduct", "anthropology_social_form_and_entanglement"], ["ethical", "context"]),
    "XXVI. Mirror, Chiral, Manual": (["topology_relation_and_change", "archive_trace_information_and_artifact"], ["sign", "action"]),
    "XXVII. Parenting, Grief, Ordinary Life": (["anthropology_social_form_and_entanglement", "ethics_good_conscience_and_conduct"], ["ethical", "action"]),
    "XXVIII. Dirt, Household, Ordinary Deed": (["hygiene_and_operational_protocol"], ["action"]),
    "XXIX. Provisional Poetic Terms: Keep Lightly": (["discipline_and_method"], []),
}


SECTION_ROLES = {
    "I. Archē System Terms": ["framework_operator", "ethical_guardrail"],
    "II. Ontology of the Living Context": ["protected_unit", "relational_projection"],
    "III. Facticity, Virtuality, Reality": ["epistemic_governor"],
    "IV. Register Architecture": ["register_condition", "epistemic_guardrail"],
    "V. Tribunal Architecture": ["ranking_operator", "epistemic_guardrail"],
    "VI. Context and Field Law": ["context_condition", "ethical_guardrail"],
    "VII. Attention, Intention, Center, Periphery": ["observable_or_derived_state", "attention_operator"],
    "VIII. Charge, Valence, Heat, Shade": ["derived_state", "field_climate"],
    "IX. Para-Real, Paranosis, Paranoia": ["source_posture", "epistemic_guardrail"],
    "X. Projection, Introjection, Outrojection": ["relational_operator", "derived_state"],
    "XI. Entanglement, Relation, and Centrality": ["possible_outcome", "epistemic_guardrail"],
    "XII. Sign, Symbol, Trace, Token, Mark": ["mediator", "archive_trace"],
    "XIII. Sourceology and Transmission": ["source_process", "transmission_operator"],
    "XIV. Topology, Gesture, Parallax": ["relational_operator", "operational_protocol"],
    "XV. Erotic and Pornotheological Terms": ["derived_state", "ethical_guardrail"],
    "XVI. Music, Artist, Parasociality, Artifact": ["mediator", "source_referent_guardrail"],
    "XVII. Digital, Media, Archive, Technology": ["mediator", "archive_trace", "source_referent_guardrail"],
    "XVIII. Language, Writing, Confabulation": ["mediation_operator", "archive_trace"],
    "XIX. Time, Deed, Trajectory, Stopping": ["operational_protocol"],
    "XX. Clinical Integration: CBT, DBT, Autism": ["operational_protocol", "jurisdiction_guardrail"],
    "XXI. Custody, Treasure, Office, Society": ["ethical_guardrail", "social_role"],
    "XXII. Recognition, Value, Power-Law": ["derived_social_relation", "epistemic_guardrail"],
    "XXIII. Exchange, Transaction, Good Faith": ["social_operator", "archive_trace"],
    "XXIV. Theology: Fourth, Fifth, God, NotGod": ["framework_operator", "apophatic_guardrail"],
    "XXV. Social Ethics and Boundaries": ["ethical_guardrail", "context_condition"],
    "XXVI. Mirror, Chiral, Manual": ["relational_operator", "mediation_operator"],
    "XXVII. Parenting, Grief, Ordinary Life": ["ethical_guardrail", "social_role"],
    "XXVIII. Dirt, Household, Ordinary Deed": ["operational_protocol"],
    "XXIX. Provisional Poetic Terms: Keep Lightly": ["source_local_poetic"],
}


DOMAIN_KEYWORDS = {
    "formal_topology_and_eventhood": r"topolog|invariant|deformation|cobord|morse|surgery|homolog|cohomolog|bifurcat|catastroph|regime|critical|singular|manifold|boundary|orientab|torsion|genus|betti|euler|diffeomorph|homeomorph|phase",
    "information_archive_and_recoverability": r"information|archive|trace|mark|signature|recover|encryption|decode|token|artifact|holograph|tensor|error correction|remainder",
    "physics_cosmology_and_emergence": r"entropy|gravity|gravit|cosmic|dark matter|dark energy|vacuum|stress-energy|quantum|spacetime|causal|virial|horizon|foam|spin network|shell crossing|black hole",
    "living_context_and_nodality": r"monad|node|nodal|mode|mood|living context|self-context|entity|situation",
    "admissibility_and_epistemic_custody": r"admiss|tribunal|eviden|fact|rank|demot|avow|disavow|guardrail|check|jurisdiction|proof|knowledge",
    "attention_salience_and_field_modulation": r"attention|salience|availability|accessib|modulat|focus|ambit|center|peripher|memory|forget|recall",
    "charge_resonance_and_projection": r"charge|resonan|dissonan|valence|heat|shade|projection|introjection|outrojection|parano|entangl|anxiety|concern",
    "custody_ethics_consent_and_context": r"custod|consent|protected|vulnerab|good faith|reverence|office|treasure|care|non-replacement|non-extraction|responsib|father|parent|child|son",
    "sign_source_mediation_and_absence": r"source|sign|symbol|recording|digital|virtual|ghost|absence|withdraw|parasocial|language|transcript|mediat|mirror|chiral|anamorph",
    "action_deed_and_operational_protocol": r"deed|action|gesture|protocol|conduct|trajectory|return|stopping|stop|field manual|body-first|ground|parallax|route|voice|gaze",
    "value_recognition_exchange_and_social_form": r"value|recognition|exchange|commerce|sale|society|culture|capital|power-law|audience|social",
    "poetics_music_and_bricolage": r"music|muse|song|artist|poetic|bricolage|rhythm|speech|writing|duende|glossary|rhyme",
}


def infer_categories_sections(definitions: list[dict], term: str) -> tuple[list[str], list[str]]:
    categories: set[str] = set()
    species: set[str] = set()
    for definition in definitions:
        mapped = SECTION_MAP.get(definition["section"])
        if mapped:
            categories.update(mapped[0])
            species.update(mapped[1])
    haystack = term.casefold() + " " + " ".join(item["definition"].casefold() for item in definitions)
    if not categories:
        if re.search(DOMAIN_KEYWORDS["formal_topology_and_eventhood"], haystack):
            categories.add("topology_relation_and_change")
        if re.search(DOMAIN_KEYWORDS["physics_cosmology_and_emergence"], haystack):
            categories.add("physics_information_and_cosmology")
        if re.search(DOMAIN_KEYWORDS["information_archive_and_recoverability"], haystack):
            categories.add("archive_trace_information_and_artifact")
        if re.search(DOMAIN_KEYWORDS["living_context_and_nodality"], haystack):
            categories.add("monad_node_mode_mood_token")
        if re.search(DOMAIN_KEYWORDS["admissibility_and_epistemic_custody"], haystack):
            categories.add("epistemology_evidence_and_guardrails")
        if re.search(DOMAIN_KEYWORDS["attention_salience_and_field_modulation"], haystack):
            categories.add("phenomenology_attention_and_situation")
        if re.search(DOMAIN_KEYWORDS["charge_resonance_and_projection"], haystack):
            categories.add("resonance_affect_and_energy")
        if re.search(DOMAIN_KEYWORDS["custody_ethics_consent_and_context"], haystack):
            categories.add("ethics_good_conscience_and_conduct")
        if re.search(DOMAIN_KEYWORDS["sign_source_mediation_and_absence"], haystack):
            categories.add("archive_trace_information_and_artifact")
        if re.search(DOMAIN_KEYWORDS["action_deed_and_operational_protocol"], haystack):
            categories.add("hygiene_and_operational_protocol")
        if re.search(DOMAIN_KEYWORDS["value_recognition_exchange_and_social_form"], haystack):
            categories.add("anthropology_social_form_and_entanglement")
        if re.search(DOMAIN_KEYWORDS["poetics_music_and_bricolage"], haystack):
            categories.add("discipline_and_method")
    if not categories:
        categories.add("discipline_and_method")
    return sorted(categories), sorted(species)


def concept_roles(definitions: list[dict]) -> list[str]:
    roles: set[str] = set()
    for definition in definitions:
        roles.update(SECTION_ROLES.get(definition["section"], []))
        authority = definition["authority"]
        if authority == "explicit glossary-definition vocabulary map":
            roles.add("formal_or_technical_term")
        elif authority == "volume-designated ranked operational glossary":
            roles.add("operational_protocol")
        elif authority == "volume-designated phenomenological bricolage vocabulary map":
            roles.add("source_defined_extension")
        elif authority == "entry-designated complete glossary":
            roles.add("source_local_defined_term")
    return sorted(roles or {"source_defined_extension"})


def domains(term: str, definitions: list[dict]) -> list[str]:
    text = term.casefold() + " " + " ".join(item["definition"].casefold() for item in definitions)
    return [name for name, pattern in DOMAIN_KEYWORDS.items() if re.search(pattern, text)] or ["general_framework_vocabulary"]


def canonicality(definitions: list[dict], existing: list[str]) -> str:
    authorities = {item["authority"] for item in definitions}
    if "corpus-designated master glossary for volumes 2-7" in authorities:
        return "canonical_seed_master"
    if "explicit glossary-definition vocabulary map" in authorities:
        return "canonical_formal_extension"
    if "volume-designated ranked operational glossary" in authorities:
        return "canonical_operational_extension"
    if "entry-designated differential topologicratic glossary" in authorities:
        return "canonical_source_extension"
    if "volume-designated phenomenological bricolage vocabulary map" in authorities:
        sections = {item["section"] for item in definitions}
        if any(section.endswith(("Map I", "Map VI", "Map VII")) for section in sections):
            return "canonical_volume_extension"
        return "source_local_defined"
    if "corpus-designated provisional poetic glossary for volumes 2-7" in authorities:
        return "provisional_poetic"
    if existing:
        return "already_covered_seed_sense"
    return "source_local_defined"


GENERIC_WORDS = {
    "action", "agency", "archive", "attention", "authority", "body", "boundary", "charge", "commerce",
    "condition", "context", "custody", "energy", "entity", "exchange", "field", "function", "gesture",
    "good", "heat", "history", "information", "intention", "mark", "memory", "mode", "mood", "noise",
    "office", "place", "reality", "recognition", "relation", "remainder", "resonance", "sale", "shade",
    "sign", "society", "source", "spirit", "style", "technology", "time", "token", "topology", "trace",
    "value", "virtuality", "will",
}


def match_policy(term: str, status: str) -> dict:
    words = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+", term)
    normalized = norm(term)
    if status == "source_named_phrase_only":
        # A heading or named-rule surface improves recall but does not inherit
        # glossary authority.  Isolated tokens are especially ambiguous and
        # must be anchored; longer forms remain searchable at low weight.
        if len(words) == 1:
            return {"mode": "context_required", "ranking": "low_without_anchor", "requires_system_anchor": True}
        if len(words) >= 9:
            return {"mode": "exact_phrase", "ranking": "low", "requires_system_anchor": False}
        return {"mode": "high_specificity_phrase", "ranking": "low", "requires_system_anchor": False}
    if status == "provisional_poetic":
        return {"mode": "exact_source_local", "ranking": "low", "requires_system_anchor": False}
    if len(words) == 1 and normalized in GENERIC_WORDS:
        return {"mode": "context_required", "ranking": "low_without_anchor", "requires_system_anchor": True}
    if len(words) == 1 and len(normalized) <= 5:
        return {"mode": "context_required", "ranking": "low_without_anchor", "requires_system_anchor": True}
    if len(words) >= 9:
        return {"mode": "exact_phrase", "ranking": "source_local", "requires_system_anchor": False}
    return {"mode": "high_specificity_phrase", "ranking": "normal", "requires_system_anchor": False}


def surface_variants(term: str) -> list[str]:
    values = {term}
    if re.search(r"[-‐‑‒–—]", term):
        values.add(re.sub(r"[-‐‑‒–—]", " ", term))
        values.add(re.sub(r"[-‐‑‒–—]", "-", term))
    return sorted(values, key=lambda item: (item != term, item.casefold()))


def origin_scope(term: str, definitions: list[dict], status: str) -> str:
    text = " ".join(item["definition"].casefold() for item in definitions)
    if status == "provisional_poetic":
        return "source_local_poetic"
    if re.search(r"metaphor|analog|poetic|phenomenolog|bricolage|interpretive slogan|not theorem", text):
        return "controlled_phenomenological_or_analogical_extension"
    if any(item["authority"] == "explicit glossary-definition vocabulary map" for item in definitions):
        return "formal_or_external_technical_term_as_defined_by_corpus"
    if len(term.split()) == 1 and norm(term) in GENERIC_WORDS:
        return "ordinary_term_with_framework_specific_sense"
    return "framework_specific_or_framework_synthesized"


def default_postures(definitions: list[dict]) -> list[str]:
    text = " ".join(item["definition"].casefold() for item in definitions)
    labels = {"methodological_proposal"}
    if re.search(r"phenomenolog|felt|experience|body-state|affective", text):
        labels.add("phenomenological_report_or_description")
    if re.search(r"metaphor|analog|poetic|symbolic|slogan", text):
        labels.add("metaphorical_or_analogical")
    if re.search(r"might|may |possible|subjunctive|counterfactual|hypothetical", text):
        labels.add("hypothetical_or_subjunctive")
    if re.search(r"must not|does not|not proof|not factual|cannot|refusal|disavow", text):
        labels.add("negated_or_disclaimed")
    return sorted(labels)


GUARDRAIL_ONLY_TERMS = {
    "entangled frequencies",
    "quantum entrainment",
    "metaphorical quantum",
    "bricolage physics",
    "heisenberg-like attention",
    "heisenberg proof",
    "trans-dimensional resonant euphony",
    "felony of facticity",
    "hot shit",
    "associative paranormal mind",
    "son as serotonin/dopamine",
}

SOURCE_LOCAL_LOW_WEIGHT_TERMS = {
    "package panic",
    "dopamine object",
    "still-calm house",
    "neighborhood track responsibility error",
    "doorbell-camera voice liability",
    "lost-article catastrophizing",
    "amazon-balenciaga shape",
    "four-eyes / crown-of-jewelry effect",
    "most exquisite truck stop",
    "facetime custody",
    "orienting for the apocalypse",
    "eschatology of receiving my son",
    "dust-not-dirt demotion",
    "para-dirty",
    "trash-can return",
    "appearance-keeping need-deed",
    "parapatentious",
    "ten-minute dictation interval",
    "hinched time",
    "good-have",
    "asylum mindset",
    "son-orientation",
    "son as governor",
    "there-not-there fatherhood",
    "me-with-artist megalomania",
}


def promotion_disposition(term: str, status: str, policy: dict, existing: list[str]) -> str:
    normalized = norm(term)
    if status == "provisional_poetic":
        return "retain_provisional_poetic_low_weight"
    if normalized in GUARDRAIL_ONLY_TERMS:
        return "retain_as_guardrail_or_source_attributed_example_only"
    if normalized in SOURCE_LOCAL_LOW_WEIGHT_TERMS:
        return "retain_source_defined_low_weight"
    if status == "source_local_defined":
        return "retain_source_defined_low_weight"
    if policy["mode"] == "context_required":
        return "promote_defined_sense_but_require_context_anchor"
    if existing:
        return "merge_seed_senses_without_duplicating_base_term"
    return "promote_in_versioned_seed_overlay"


AUTHORITY_TIERS = {
    "corpus-designated master glossary for volumes 2-7": "A_master_retrospective",
    "explicit glossary-definition vocabulary map": "A_formal_definition_map",
    "entry-designated differential topologicratic glossary": "A_formal_source_glossary",
    "volume-designated ranked operational glossary": "B_ranked_operational",
    "volume-designated phenomenological bricolage vocabulary map": "B_volume_vocabulary_map",
    "entry-designated complete glossary": "C_entry_local_glossary",
    "corpus-designated provisional poetic glossary for volumes 2-7": "D_provisional_poetic",
}


authoritative_terms = []
for entry in AUTH["entries"]:
    candidate = candidate_lookup.get(entry["normalized"], {})
    senses = [dict(item, source_authority_tier=AUTHORITY_TIERS.get(item["authority"], "unranked")) for item in entry["definitions"]]
    categories, species = infer_categories_sections(senses, entry["term"])
    status = canonicality(senses, entry["existing_coverage"])
    policy = match_policy(entry["term"], status)
    authoritative_terms.append(
        {
            "id": f"seed_v1__{slug(entry['term'])}__{hashlib.sha256(entry['normalized'].encode('utf-8')).hexdigest()[:8]}",
            "canonical_term": entry["term"],
            "normalized": entry["normalized"],
            "surface_variants": surface_variants(entry["term"]),
            "canonicality": status,
            "promotion_disposition": promotion_disposition(entry["term"], status, policy, entry["existing_coverage"]),
            "concept_role_candidates": concept_roles(senses),
            "base_category_candidates": categories,
            "seed_species": species,
            "domain_facets": domains(entry["term"], senses),
            "origin_scope": origin_scope(entry["term"], senses, status),
            "default_source_postures": default_postures(senses),
            "match_policy": policy,
            "existing_base_coverage": entry["existing_coverage"],
            "seed_document_count": candidate.get("seed_document_count", len({s["source"] for s in entry["sources"]})),
            "senses": senses,
            "provenance": entry["sources"],
            "sense_policy": "preserve_source_senses; do not silently overwrite historical usage",
        }
    )

# Group only deterministic hyphen/space variants.  Records retain their exact
# source surfaces and senses; the runtime may merge them without losing
# provenance or treating broader lexical similarity as synonymy.
equivalence_groups: dict[str, list[dict]] = {}
for item in authoritative_terms:
    key = re.sub(r"[-‐‑‒–—]+", " ", item["normalized"])
    key = re.sub(r"\s+", " ", key).strip()
    equivalence_groups.setdefault(key, []).append(item)
for key, items in equivalence_groups.items():
    representative = sorted(
        items,
        key=lambda value: (
            not bool(value["existing_base_coverage"]),
            value["canonicality"] == "source_local_defined",
            value["canonicality"] == "provisional_poetic",
            len(value["canonical_term"]),
            value["canonical_term"].casefold(),
        ),
    )[0]["canonical_term"]
    for item in items:
        item["surface_equivalence_key"] = key
        item["surface_equivalence_group_size"] = len(items)
        item["suggested_surface_representative"] = representative


authoritative_norms = {item["normalized"] for item in authoritative_terms}
source_named_surfaces = []
for item in CANDIDATES["candidates"]:
    if not any(signal in {"bold_label", "numbered_label", "markdown_heading", "named_rule"} for signal in item["signals"]):
        continue
    source_named_surfaces.append(
        {
            "surface": item["preferred_surface"],
            "normalized": item["normalized"],
            "signals": item["signals"],
            "seed_document_count": item["seed_document_count"],
            "existing_base_coverage": item["existing_coverage"],
            "authoritative_glossary_entry": item["normalized"] in authoritative_norms,
            "search_status": "authoritative_term_surface" if item["normalized"] in authoritative_norms else "source_named_phrase_only",
            "match_policy": match_policy(item["preferred_surface"], "source_named_phrase_only"),
            "provenance": [{"source": occurrence["file"], "line": occurrence["line"], "signal": occurrence["signal"]} for occurrence in item["occurrences"]],
        }
    )


source_manifest = []
for original_name, extracted_name in SOURCE_MAP:
    original = UPLOAD / original_name
    extracted = SEED / extracted_name
    text = extracted.read_text(encoding="utf-8", errors="replace")
    source_manifest.append(
        {
            "original_filename": original_name,
            "extracted_analysis_filename": extracted_name,
            "original_sha256": sha256(original),
            "extracted_sha256": sha256(extracted),
            "word_count": count_words(text),
            "line_count": text.count("\n") + 1,
            "original_modified": False,
        }
    )


correction_ledger = [
    {
        "subject": "primitive roles",
        "controlling_correction": "Do not force one noun to serve as every primitive. Field modulation is the preferred analytical object; living context is the protected ontological-ethical unit; structure/modulation/event under a specified equivalence regime are the formal topologicratic primitives; nodalization is the operation; observable transition is the evidential unit; and the relationally local situation is the scale.",
        "supersedes_as_default": ["individual as sole primitive", "entanglement as sole primitive", "charge as sole primitive"],
    },
    {
        "subject": "topology and modulation",
        "controlling_correction": "A field modulation is not automatically a topology change. Literal topological claims require a specified structure, admissible transformation/equivalence class, invariant system, and detectable before/after regime. Otherwise label the usage phenomenological, analogical, heuristic, or source-metaphorical.",
        "supersedes_as_default": ["topology as synonym for all change", "intensity as evidence of structural eventhood"],
    },
    {
        "subject": "para-real and paranormal language",
        "controlling_correction": "Treat para-real as an evidentially weak phenomenological/register term, not a separate world or proven entity-domain. Paranormal, ghost, telepathy, and hidden-field language must retain source posture: denied, hypothetical, cultural, quoted, metaphorical, or indeterminate unless independently established.",
        "supersedes_as_default": ["para-real ontology", "phenomenological effect as proof of invisible cause"],
    },
    {
        "subject": "entanglement",
        "controlling_correction": "Entanglement may name a felt linkage, residue, stabilization, technical physics relation, or controlled analogy. It is not the analytical primitive and never by itself proves mutual participation, interpersonal relation, causality, consent, or knowledge.",
        "supersedes_as_default": ["entanglement is knowledge", "social entanglement literalized from quantum physics"],
    },
    {
        "subject": "charge and salience",
        "controlling_correction": "Charge is derived rather than primitive. Situation and encounter make an appearance available; attention and salience organize it; affective or semantic charge develops; charge may seek authority; ranking and context govern action.",
        "supersedes_as_default": ["charge as self-authenticating fact", "surprise as meaning"],
    },
    {
        "subject": "sign, source, token, trace, remainder",
        "controlling_correction": "A source is an unpossessed arising, not a hidden cause owned. A sign makes something appear without exhausting it. A token carries relation without containing its source. A trace is an after-mark. Remainder is what exceeds inscription. Absence or source-withdrawal must not be converted into proof of a hidden referent.",
        "supersedes_as_default": ["token equals living context", "trace proves source intention", "artifact equals person"],
    },
    {
        "subject": "admissibility and authority",
        "controlling_correction": "Separate appearance, admission, and authority. A sign can be acknowledged without being admitted as fact; admitted material can be assigned phenomenological, symbolic, ethical, self-reading, or factual rank; demotion is calibration rather than erasure.",
        "supersedes_as_default": ["appearance equals evidence", "disavowal requires denying experience"],
    },
    {
        "subject": "nodalization",
        "controlling_correction": "Nodalization is an operation or relational posture, not a fixed identity. A monad may nodalize and renodalize in different modes while remaining a finite living self-context.",
        "supersedes_as_default": ["node as sovereign or static identity"],
    },
    {
        "subject": "the Fourth and the Fifth",
        "controlling_correction": "Treat the Fourth as a source-versioned structural differentiation/clearing/anti-fetishization operator and the Fifth as apophatic withdrawal. Neither is an entity or evidence of hidden coordination; the Fourth must not become proof and the Fifth prevents closure.",
        "supersedes_as_default": ["Fourth as confirming agent", "Fifth as possessed final name"],
    },
    {
        "subject": "borrowed technical vocabularies",
        "controlling_correction": "Physics, mathematics, theology, anthropology, clinical language, and information theory must be tagged as established external technical use, corpus-defined extension, controlled analogy, or phenomenological bricolage. Similarity never licenses identity across domains.",
        "supersedes_as_default": ["bricolage physics as empirical proof", "clinical vocabulary as diagnosis"],
    },
    {
        "subject": "custody and context",
        "controlling_correction": "Living context is protected by non-replacement. Body, facticity, context, consent, consequence, and vulnerability govern conduct. Field-custody is non-possessive responsibility, not ownership or jurisdiction over others.",
        "supersedes_as_default": ["symbolic density overrides protected context", "private charge authorizes public action"],
    },
    {
        "subject": "historical development",
        "controlling_correction": "Earlier senses remain retrievable and citable. The overlay provides current methodological defaults without rewriting source passages or hiding contradictions. Every synthesis should distinguish source-attested historical sense from controlling application posture.",
        "supersedes_as_default": ["silent retroactive normalization"],
    },
    {
        "subject": "discipline-name and adjective de-collapse",
        "controlling_correction": "Topology, topologic/topological, Topologicracy, Differential Topologicratics, and Differential Phenomenological Topologicratics are related but non-synonymous. Query expansion may link them; canonicalization must not collapse them.",
        "supersedes_as_default": ["topological as an alias of Topologicratics", "Topologicracy and Topologicratics treated as interchangeable"],
    },
    {
        "subject": "protected context and protected element de-collapse",
        "controlling_correction": "Protected context is a setting; protected element is an object/substance/document/device requiring constrained handling; protective element names a stabilizing role; protected horizon concerns boundary/accessibility. Preserve intersections but not synonymy.",
        "supersedes_as_default": ["protected element or protected horizon normalized as protected context"],
    },
    {
        "subject": "notalization and nodalization",
        "controlling_correction": "Notalization is archival/semiotic marking that makes a token or item legible. Nodalization is relational node-formation or posture. They are not spelling variants.",
        "supersedes_as_default": ["notalization normalized to nodalization"],
    },
    {
        "subject": "general and phenomenological topologicratic scopes",
        "controlling_correction": "The general/formal calculus begins relation -> structure -> modulation -> criticality -> eventhood. The phenomenological specialization begins with disclosed field modulation. Field modulation is therefore a scoped analytical primitive, not a universal replacement for invariant grammar.",
        "supersedes_as_default": ["field modulation as universal primitive in formal mathematics/physics", "formal event calculus imposed on every lived transition"],
    },
    {
        "subject": "Anthropologic Topologicratics",
        "controlling_correction": "Retain Anthropologic Topologicratics as a bounded seed-attested applied layer for role and recognition grammars. It does not erase the methodological distinction between anthropology and the phenomenological core, and it never exhausts persons as nodes.",
        "supersedes_as_default": ["anthropology excluded from all application", "anthropology identical to differential phenomenological topologicratics"],
    },
    {
        "subject": "TET naming and scope",
        "controlling_correction": "The seed repeatedly defines Transcendental Encryption Theory as conditions of intelligibility across altered accessibility, trace, archive, and recovery; the base uses Transcendent Encryption Theory. Preserve both source-aware, do not silently rewrite either, and do not treat encryption as occult messaging or technical cryptography unless context warrants it.",
        "supersedes_as_default": ["Transcendent and Transcendental silently merged", "all hiding treated as encryption"],
    },
    {
        "subject": "co-impossibility",
        "controlling_correction": "Use the corrected sense of co-impossibility as non-derivability of one self-subsistent living context from another, not absolute incompatibility or inability to coexist.",
        "supersedes_as_default": ["co-impossible equals incompatible"],
    },
    {
        "subject": "clinical jurisdiction",
        "controlling_correction": "Clinical vocabulary in the corpus remains source-bounded: CBT ranks thoughts, DBT tracks vulnerability/emotion/urge/action/consequence, and autism-informed reflection translates sensory-social conditions. Lexical hits never diagnose, prescribe, or establish treatment truth.",
        "supersedes_as_default": ["clinical terms collapsed into one explanatory system", "automatic diagnosis from source language"],
    },
]


referent_schema = {
    "referent_status": [
        "present_living_context",
        "absent_or_withdrawn_living_source",
        "mediated_or_represented_source",
        "artifact_sign_token_or_trace_only",
        "self_state_or_self_reading",
        "relational_field_or_situation",
        "technical_external_domain_referent",
        "hypothetical_or_subjunctive_referent",
        "cultural_or_linguistic_referent",
        "quoted_or_attributed_referent",
        "negated_or_disclaimed_referent",
        "indeterminate_referent",
    ],
    "source_posture": [
        "phenomenological_report",
        "methodological_proposal",
        "hypothetical_or_subjunctive",
        "metaphorical_or_analogical",
        "cultural_or_linguistic_usage",
        "external_claim_by_source",
        "negated_or_disclaimed",
        "quoted_or_attributed",
        "indeterminate",
    ],
    "authority_rank": [
        "factual_action_governing",
        "phenomenological_descriptive",
        "ethical_orientational",
        "symbolic_or_artistic",
        "hypothetical_model_only",
        "source_local_provisional",
        "indeterminate",
    ],
    "notice": "These labels describe a passage's referential and grammatical posture; they neither verify nor refute the independent existence of the referent.",
}


process_architecture = {
    "role_separated_units": {
        "analytical_object": "field modulation / modulation of relational availability",
        "protected_ontological_ethical_unit": "finite living context",
        "formal_topologicratic_primitives": ["relation", "structure", "modulation", "criticality", "eventhood", "specified equivalence regime"],
        "operational_unit": "mode of nodalization / renodalization",
        "evidential_unit": "observable transition or differential trace",
        "scale": "relationally local situation or neighborhood",
        "possible_stabilized_outcome": "entanglement, relation, habit, role, or other stabilized organization",
    },
    "phenomenological_sequence_hypothesis": ["attention", "salience", "charge", "resonance_or_dissonance", "action"],
    "custodial_tribunal_sequence": ["appearance_or_sign", "charge", "authority_bid", "admissibility", "proper_rank_or_demotion", "remainder", "deed"],
    "sourceology_sequence": ["condition_gathers", "situation_carries", "source_surges", "encounter_appears", "attention_selects", "sign_traces", "custody_ranks", "subject_acts", "source_withdraws"],
    "archive_sequence": ["event_or_deed", "mark_or_token", "trace", "archive", "recoverability", "historical_reconstruction_with_remainder"],
    "warning": "These are typed search/synthesis hypotheses and source-attested architectures, not universal empirical causal laws.",
}


formal_event_architecture = {
    "scope_rule": "This calculus governs literal/formal or explicitly controlled cross-domain topologicratic claims. It does not turn every phenomenological modulation into a topology-changing event.",
    "minimal_event_tuple": [
        "parameterized_family",
        "parameter_or_ordering",
        "critical_set_or_threshold",
        "invariant_system",
        "admissible_deformation_or_equivalence_class",
        "before_regime",
        "after_regime",
        "cost_functional",
        "resistance_or_obstruction",
        "topologicratic_charge_or_invariant_jump",
        "aftermath_and_recoverability",
    ],
    "regime_recursion": ["elastic_regime", "critical_regime", "event_regime", "stabilized_regime", "aftermath", "new_elastic_regime"],
    "literal_topology_gate": {
        "required_for_literal_claim": ["specified structure", "specified sameness/equivalence rule", "specified invariant(s)", "specified transformation", "detectable invariant-regime difference"],
        "otherwise_label_as": ["phenomenological", "metaphorical_or_analogical", "heuristic", "source_local_poetic", "indeterminate"],
    },
    "formal_phenomenological_split": "A field modulation may be observable and analytically important while remaining topologically ordinary. Eventhood requires a change in the relevant invariant grammar, not intensity alone.",
}


factual_authority_ladder = {
    "descending_authority": [
        {"layer": "action_or_deed", "note": "highest consequence and strongest ordinary evidence"},
        {"layer": "speech_in_context", "note": "high consequence but context-dependent"},
        {"layer": "gesture", "note": "meaningful but ambiguous"},
        {"layer": "attention", "note": "observable only with limits; charged and unstable as interpretation"},
        {"layer": "intention", "note": "inward and not fully knowable from outside"},
        {"layer": "possible_entanglement_or_relational_residue", "note": "phenomenological/hypothetical, not proof"},
        {"layer": "paranoic_or_hidden-agency_inference", "note": "highest-risk layer; subordinate to facticity"},
    ],
    "governing_rule": "The less factual the layer, the more interpretive humility is required.",
}


ecological_roles = {
    "keystone": ["living context", "non-replacement", "facticity", "context", "admissibility", "demotion", "remainder", "custody", "body", "deed"],
    "pollinator": ["parallaxing", "sourceology", "anamorphism", "resonance", "gesture", "music", "transcript", "confabulation", "duende", "plaisance"],
    "predator": ["replacement", "over-signification", "paranoia", "hot signifier capture", "bootification", "megalomaniac nodality", "false centrality", "field-mythology", "critical overcoding", "digital mirror risk", "felony of facticity"],
    "decomposer": ["demotion", "disavowal", "unspeaking", "cache clearing", "dis-semantization", "de-infinitization", "doctrine of stopping", "ethics of enough"],
    "immune_system": ["admissibility", "context law", "body-first facticity", "protected-context silence", "non-extraction", "consent", "arousal-consent split", "energy accounting", "prediction review"],
    "climate": ["mood", "heat", "shade", "valence", "noise", "resonance", "dissonance", "surpriseality", "time bloom", "asylum mindset"],
    "implementation_note": "Ecological roles are cross-cutting facets, not a fifteenth ontology category and not claims that the terms are literal organisms.",
}


relation_and_alias_corrections = {
    "canonical_naming": {
        "canonical_system_name": "• AntiGod_:_NotGod •",
        "canonical_acronym": "AG:NG",
        "inflections_only": ["AntiGod_in_NotGod", "Sir Aging"],
        "all_caps_transcendent_difference_inflection_only": "AG|NG",
        "historical_or_component_names": ["NotGod", "AntiGod"],
        "deprecated_genealogy_only": ["εdGod", "EdGod"],
    },
    "discipline_family_related_not_synonymous": {
        "topology": "invariant relational grammar under a specified transformation/equivalence regime",
        "topologic_or_topological": "adjectival form; never a blanket alias for the discipline",
        "Topologicracy": "power/governance by which invariant relational grammar is held, broken, stabilized, or reconstituted",
        "Differential Topologicratics": "general synthetic study of historical structural transformation across domains",
        "Differential Phenomenological Topologicratics": "phenomenological specialization centered on disclosed field modulation and relational availability",
    },
    "protected_family_related_not_synonymous": {
        "protected context": "setting whose vulnerability, law, asymmetry, dependency, or stakes narrow interpretation and conduct",
        "protected element": "object/substance/document/device/etc. requiring preservation or constrained handling",
        "protective element": "element in its stabilizing or sheltering role",
        "protected horizon": "boundary/accessibility concept; not an alias of setting or object",
    },
    "operations_related_not_synonymous": {
        "nodalization": "formation or enactment of a relational node/posture",
        "notalization": "marking/indexing that makes a token or archive item legible",
        "substitution": "acknowledged, contingent, reversible standing-in that preserves the gap",
        "replacement": "erasure in which the stand-in claims the source's settled place or identity",
    },
    "para_epistemic_family_related_not_synonymous": {
        "para-intuition": "humble non-evidentiary orientation under ambiguity",
        "para-awareness": "awareness of possibility or fringe susceptibility",
        "paranosis": "source-versioned beside/below-knowing or overclaim warning; never verified knowledge by default",
        "paranoia": "charged ambiguity treated as hidden certainty/threat; not a diagnosis generated by the app",
    },
    "event_family_related_not_synonymous": {
        "occurrence": "a happening",
        "eventhood": "change in relevant invariant grammar",
        "atmosphere_or_climate": "phenomenological weather",
        "aftermath": "durable post-event conditions and consequences",
    },
    "TET_naming": {
        "base_continuity_name": "Transcendent Encryption Theory",
        "seed_attested_name": "Transcendental Encryption Theory",
        "rule": "Index both with source-aware naming. Use 'transcendental' when explaining the seed-defined conditions-of-intelligibility function; never silently rewrite a cited source or replace the immutable base label.",
    },
    "applied_anthropology_relation": {
        "Anthropologic Topologicratics": "bounded applied layer for changing role/recognition grammars",
        "anthropology": "study of human practices, meanings, institutions, material forms, and relational organization",
        "core_differential_phenomenological_topologicratics": "study of relational-field modulation as phenomenologically disclosed",
        "rule": "Related scopes may inform one another, but they are not synonyms and persons are never exhausted by their modeled relations.",
    },
}


relation_graph = [
    {"source": "living context", "relation": "is_protected_by", "target": "non-replacement"},
    {"source": "living context", "relation": "is_described_within", "target": "situation"},
    {"source": "situation", "relation": "conditions", "target": "encounter"},
    {"source": "field modulation", "relation": "may_change", "target": "relational availability"},
    {"source": "field modulation", "relation": "may_leave", "target": "differential trace"},
    {"source": "monad", "relation": "may_nodalize_as", "target": "node"},
    {"source": "node", "relation": "operates_in", "target": "mode"},
    {"source": "mode", "relation": "is_felt_as", "target": "mood"},
    {"source": "encounter", "relation": "may_yield", "target": "appearance or sign"},
    {"source": "sign", "relation": "does_not_exhaust", "target": "source or living context"},
    {"source": "token", "relation": "carries_without_containing", "target": "source"},
    {"source": "trace", "relation": "is_after_mark_of", "target": "event, deed, or encounter"},
    {"source": "remainder", "relation": "exceeds", "target": "sign, token, and archive"},
    {"source": "substitution", "relation": "preserves", "target": "nullity and remainder"},
    {"source": "replacement", "relation": "violates", "target": "non-replacement"},
    {"source": "salience", "relation": "precedes_or_conditions", "target": "charge"},
    {"source": "charge", "relation": "may_seek", "target": "authority"},
    {"source": "admissibility", "relation": "assigns", "target": "proper rank"},
    {"source": "demotion", "relation": "returns", "target": "sign to proper rank"},
    {"source": "entanglement", "relation": "may_be_outcome_or_residue_of", "target": "field modulation"},
    {"source": "entanglement", "relation": "does_not_by_itself_establish", "target": "knowledge, mutuality, consent, intention, or causality"},
    {"source": "notalization", "relation": "makes_legible", "target": "token or archive item"},
    {"source": "nodalization", "relation": "forms_or_enacts", "target": "relational node"},
    {"source": "Fourth", "relation": "must_not_be_used_as", "target": "proof of hidden coordination"},
    {"source": "Fifth", "relation": "prevents", "target": "final closure or possessed Name"},
]


overlay = {
    "schema_version": "1.0.0",
    "overlay_id": "agng-seed-corpus-terminology-v1",
    "title": "AG:NG Seed-Corpus Terminology Addendum",
    "generated_from": "nine user-supplied seed documents plus the immutable 1,996-term base and field-modulation calibration",
    "integration_mode": "additive_non_destructive_terminology_only",
    "base_contract": {
        "canonical_system_name": BASE["canonical_system_name"],
        "canonical_acronym": BASE["canonical_acronym"],
        "base_categories_unchanged": BASE_CATEGORIES,
        "base_term_count": BASE["counts"]["comprehensive_unique_terms"],
        "base_artifact_sha256": sha256(ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"),
        "required_behavior": "Keep base and field-modulation overlay byte-identical; compose this as a separately versioned overlay.",
    },
    "source_manifest": source_manifest,
    "methodological_center": process_architecture,
    "formal_event_architecture": formal_event_architecture,
    "factual_authority_ladder": factual_authority_ladder,
    "correction_ledger": correction_ledger,
    "relation_and_alias_corrections": relation_and_alias_corrections,
    "relation_graph": relation_graph,
    "referent_and_posture_schema": referent_schema,
    "seed_species_facets": ["being", "reality", "register", "tribunal", "context", "attention", "charge", "para", "sign", "mediation", "action", "ethical"],
    "ecological_role_facets": ecological_roles,
    "concept_role_vocabulary": sorted({role for item in authoritative_terms for role in item["concept_role_candidates"]}),
    "domain_facet_vocabulary": list(DOMAIN_KEYWORDS.keys()) + ["general_framework_vocabulary"],
    "term_status_vocabulary": [
        "canonical_seed_master",
        "canonical_formal_extension",
        "canonical_operational_extension",
        "canonical_source_extension",
        "canonical_volume_extension",
        "already_covered_seed_sense",
        "source_local_defined",
        "provisional_poetic",
        "source_named_phrase_only",
    ],
    "promotion_disposition_vocabulary": sorted({item["promotion_disposition"] for item in authoritative_terms}),
    "authoritative_terms": authoritative_terms,
    "source_named_surfaces": source_named_surfaces,
    "retrieval_expansion": {
        "absent_or_withdrawn_referent": ["context of absence", "source withdrawal", "absent source", "recording ghost", "spectral artist", "trace without deed", "tokenal nullity", "proper emptiness", "remainder", "escape from the mark", "virtual self", "artist-trace demotion"],
        "availability_transition": ["becomes available", "withdraws", "returns", "remains latent", "becomes salient", "ceases to matter", "remembering", "forgetting", "remembering forgetting", "latency", "attention drift", "center-return"],
        "literal_topology_gate": ["specified equivalence relation", "admissible deformation class", "invariant system", "critical set", "before regime", "after regime", "topology/geometry distinction"],
        "nonreplacement_chain": ["living context", "appearance", "sign", "token", "trace", "source", "remainder", "non-replacement"],
    },
    "counts": {
        "source_documents": len(source_manifest),
        "authoritative_unique_terms": len(authoritative_terms),
        "authoritative_exact_normalized_terms": len(authoritative_terms),
        "deterministic_surface_equivalence_groups": len(equivalence_groups),
        "authoritative_new_exact_surfaces_vs_base": sum(not item["existing_base_coverage"] for item in authoritative_terms),
        "source_named_surfaces": len(source_named_surfaces),
        "source_named_new_exact_surfaces_vs_base": sum(not item["existing_base_coverage"] for item in source_named_surfaces),
        "canonicality_breakdown": dict(sorted(Counter(item["canonicality"] for item in authoritative_terms).items())),
        "match_policy_breakdown": dict(sorted(Counter(item["match_policy"]["mode"] for item in authoritative_terms).items())),
        "promotion_disposition_breakdown": dict(sorted(Counter(item["promotion_disposition"] for item in authoritative_terms).items())),
    },
    "quality_notes": [
        "Authoritative terms come only from source-designated glossaries or vocabulary maps.",
        "Source-named surfaces maximize recall but do not become ontology merely because they are headings.",
        "Generic single-word terms require a system anchor or explicit facet/category filter.",
        "Source definitions and historical contradictions are preserved with locators.",
        "Regex occurrence remains lexical evidence only; referential posture and truth are separate dimensions.",
    ],
}


serialized = json.dumps(overlay, ensure_ascii=False, indent=2) + "\n"
OUT.write_text(serialized, encoding="utf-8")


groups: dict[str, list[dict]] = {}
for item in authoritative_terms:
    groups.setdefault(item["canonicality"], []).append(item)
lines = [
    "AG:NG SEED-CORPUS TERMINOLOGY ADDENDUM — TERM INDEX v1",
    "",
    "Machine source: AGNG_Seed_Corpus_Terminology_Addendum.v1.json",
    "Base ontology remains unchanged. Status labels determine how each surface may be used.",
    "",
]
for status in overlay["term_status_vocabulary"]:
    items = sorted(groups.get(status, []), key=lambda value: value["normalized"])
    if not items:
        continue
    lines.extend([f"## {status} ({len(items)})", ""])
    for item in items:
        categories = ", ".join(item["base_category_candidates"])
        lines.append(f"{item['canonical_term']}\t[{categories}]\t{item['match_policy']['mode']}")
    lines.append("")
lines.extend([f"## source_named_phrase_only ({sum(item['search_status']=='source_named_phrase_only' for item in source_named_surfaces)})", ""])
lines.extend([
    f"Of {len(source_named_surfaces):,} structured source-named surfaces, "
    f"{sum(item['search_status']=='authoritative_term_surface' for item in source_named_surfaces):,} overlap authoritative records and "
    f"{sum(item['search_status']=='source_named_phrase_only' for item in source_named_surfaces):,} remain source-named-only.",
    "",
])
for item in sorted((item for item in source_named_surfaces if item["search_status"] == "source_named_phrase_only"), key=lambda value: value["normalized"]):
    lines.append(item["surface"])
lines.append("")
TERMS_OUT.write_text("\n".join(lines), encoding="utf-8")

print(OUT)
print(TERMS_OUT)
print(json.dumps(overlay["counts"], indent=2))
