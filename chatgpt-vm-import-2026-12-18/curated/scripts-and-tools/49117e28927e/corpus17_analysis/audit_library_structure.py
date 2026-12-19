#!/usr/bin/env python3
"""Audit the original regex database and seed overlay as one composed library."""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE_PATH = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
OVERLAY_PATH = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
CALIBRATION_PATH = ROOT / "Codex_Midflight_Calibration_Addendum_Field_Modulation.md"
MANIFEST_PATH = ROOT / "corpus17_analysis" / "corpus17_manifest.json"
OUT = ROOT / "corpus17_analysis" / "library_structural_audit.json"

BASE = json.loads(BASE_PATH.read_text(encoding="utf-8"))
OVERLAY = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    return re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}").casefold()


base_layers: dict[str, set[str]] = defaultdict(set)
base_surfaces: dict[str, set[str]] = defaultdict(set)


def add_base(value: str, layer: str) -> None:
    key = norm(value)
    if key:
        base_layers[key].add(layer)
        base_surfaces[key].add(value)


for category, terms in BASE["categories"].items():
    for term in terms:
        add_base(term, f"category:{category}")
for term in BASE["explicitly_defined_terms"]:
    add_base(term, "explicitly_defined")
for term in BASE["corpus_named_phrases_and_headings"]:
    add_base(term, "source_named")
for canonical, aliases in BASE["canonical_alias_map"].items():
    # Alias-map keys may contain administrative qualifiers such as
    # "[inflection]" and are not necessarily compiled lexical surfaces.  The
    # actual canonical spellings are already present in the alias values or
    # curated categories.
    for alias in aliases:
        add_base(alias, f"alias_member:{canonical}")

auth = {item["normalized"]: item for item in OVERLAY["authoritative_terms"]}
named = {item["normalized"]: item for item in OVERLAY["source_named_surfaces"]}
calibration_expected_terms = {
    norm(value)
    for value in [
        "field modulation",
        "relational availability",
        "modulation of relational availability",
        "topology of availability",
        "changing topology of availability",
        "relationally local",
        "relational neighborhood",
        "mode of nodalization",
        "renodalization",
        "differential trace",
        "structural incompletion",
        "accessibility transition",
    ]
}
combined = set(base_layers) | set(auth) | set(named) | calibration_expected_terms

category_membership: dict[str, list[str]] = defaultdict(list)
for category, terms in BASE["categories"].items():
    for term in terms:
        category_membership[norm(term)].append(category)

source_hashes = {item["filename"]: item["source_sha256"] for item in MANIFEST["sources"]}
base_source_checks = []
for item in BASE["sources"]:
    base_source_checks.append(
        {
            "filename": item["file"],
            "expected_sha256": item["sha256"],
            "manifest_sha256": source_hashes.get(item["file"]),
            "matches": item["sha256"] == source_hashes.get(item["file"]),
        }
    )
seed_source_checks = []
for item in OVERLAY["source_manifest"]:
    seed_source_checks.append(
        {
            "filename": item["original_filename"],
            "expected_sha256": item["original_sha256"],
            "manifest_sha256": source_hashes.get(item["original_filename"]),
            "matches": item["original_sha256"] == source_hashes.get(item["original_filename"]),
        }
    )

alias_risks = {
    "Differential Phenomenological Topologicratics": "family grouping collapses general, phenomenological, topologics, topologicratics, and topologicracy scopes unless overlay precedence blocks canonicalization",
    "Topologicratics": "includes Topologicracy, topological, and topologics as aliases even though the overlay explicitly de-collapses them",
    "introjection / outrojection": "opposite-direction operations are grouped as one alias family",
    "protected context": "includes protected element and protected horizon despite the overlay's explicit non-synonym rule",
    "Transcendent Encryption Theory": "includes the seed-attested Transcendental form despite distinct source-aware scope",
    "para-real register": "includes spiritual register; historical linkage should be sense-versioned rather than universally canonicalized",
}

relation_nodes = []
for edge_index, edge in enumerate(OVERLAY["relation_graph"]):
    for side in ("source", "target"):
        value = edge[side]
        relation_nodes.append(
            {
                "edge_index": edge_index,
                "side": side,
                "value": value,
                "normalized": norm(value),
                "known_exact_in_base_or_seed_overlay": norm(value) in combined,
                "contains_compound_conjunction_or_list": bool(re.search(r",|\band\b|\bor\b", value, re.I)),
            }
        )

source_named_only = [item for item in OVERLAY["source_named_surfaces"] if item["search_status"] == "source_named_phrase_only"]
payload = {
    "schema_version": "1.0.0",
    "artifacts": {
        "base": {"path": BASE_PATH.name, "sha256": sha(BASE_PATH)},
        "field_modulation_calibration_specification": {"path": CALIBRATION_PATH.name, "sha256": sha(CALIBRATION_PATH), "note": "The specification is available here; the app repository's installed field-modulation JSON is not in this workspace and is therefore not byte-audited by this report."},
        "seed_overlay": {"path": OVERLAY_PATH.name, "sha256": sha(OVERLAY_PATH), "overlay_id": OVERLAY["overlay_id"]},
    },
    "source_integrity": {
        "base_sources": base_source_checks,
        "seed_sources": seed_source_checks,
        "all_match": all(item["matches"] for item in base_source_checks + seed_source_checks),
        "exact_duplicate_source_groups": MANIFEST["totals"]["exact_normalized_duplicate_groups"],
    },
    "recomputed_surface_counts": {
        "base_exact_normalized_surfaces_all_layers": len(base_layers),
        "seed_authoritative_exact_normalized": len(auth),
        "seed_source_named_exact_normalized": len(named),
        "base_seed_authoritative_overlap": len(set(base_layers) & set(auth)),
        "base_seed_source_named_overlap": len(set(base_layers) & set(named)),
        "authoritative_source_named_overlap": len(set(auth) & set(named)),
        "field_calibration_expected_terms": len(calibration_expected_terms),
        "composed_exact_normalized_union": len(combined),
    },
    "category_polyhierarchy": {
        "base_categories": len(BASE["categories"]),
        "terms_in_multiple_categories": [
            {"normalized": key, "categories": categories}
            for key, categories in sorted(category_membership.items())
            if len(categories) > 1
        ],
        "interpretation": "Cross-category membership is legitimate polyhierarchy when meanings agree; it is not automatically duplicate error.",
    },
    "alias_precedence_risks": [
        {"base_alias_key": key, "members": BASE["canonical_alias_map"][key], "risk": risk}
        for key, risk in alias_risks.items()
    ],
    "overlay_precision": {
        "authoritative_unique_ids": len({item["id"] for item in OVERLAY["authoritative_terms"]}),
        "authoritative_records": len(OVERLAY["authoritative_terms"]),
        "source_named_only_records": len(source_named_only),
        "source_named_only_ranking": dict(sorted(Counter(item["match_policy"]["ranking"] for item in source_named_only).items())),
        "source_named_only_nonlow_records": [
            item["surface"] for item in source_named_only if item["match_policy"]["ranking"] not in {"low", "low_without_anchor"}
        ],
        "isolated_source_named_without_anchor": [
            item["surface"]
            for item in source_named_only
            if len(re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+", item["surface"])) == 1
            and not item["match_policy"]["requires_system_anchor"]
        ],
    },
    "relation_graph_atomicity": {
        "edge_count": len(OVERLAY["relation_graph"]),
        "node_mentions": relation_nodes,
        "unknown_exact_node_mentions": [item for item in relation_nodes if not item["known_exact_in_base_or_seed_overlay"]],
        "compound_target_or_source_mentions": [item for item in relation_nodes if item["contains_compound_conjunction_or_list"]],
        "interpretation": "Compound prose targets are intelligible to humans but should be decomposed into atomic concept IDs for recursive graph traversal.",
    },
    "structural_findings": [
        "The original database provides broad lexical recall but no per-term stable IDs, per-sense provenance, developmental versioning, referent posture, or typed relation edges.",
        "The seed overlay supplies those dimensions for seed terms but does not retroactively normalize every base record into the same schema.",
        "The field-modulation specification contributes twelve expected high-specificity concepts; the installed runtime JSON must be checked separately in the application repository before claiming byte-level correspondence.",
        "The immutable base alias map contains several historical family groupings that the overlay explicitly rejects as synonymy; runtime composition therefore requires explicit overlay precedence or blocked alias edges.",
        "The seed relation graph contains useful typed predicates but several targets are prose lists rather than atomic nodes, limiting recursion and graph-safe expansion.",
        "The two AntiGod v3 uploads are byte-identical; they are two source identities but one unique body of conceptual evidence.",
    ],
}

OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(OUT)
print(json.dumps(payload["recomputed_surface_counts"], indent=2))
print(json.dumps({"alias_risks": len(payload["alias_precedence_risks"]), "unknown_relation_nodes": len(payload["relation_graph_atomicity"]["unknown_exact_node_mentions"]), "compound_relation_nodes": len(payload["relation_graph_atomicity"]["compound_target_or_source_mentions"])}, indent=2))
