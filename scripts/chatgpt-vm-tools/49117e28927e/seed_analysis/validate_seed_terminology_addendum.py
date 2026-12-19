#!/usr/bin/env python3
"""Validate the generated seed terminology overlay and its continuity contract."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
data = json.loads(PATH.read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


counts = data["counts"]
require(counts["source_documents"] == 9, "source document count")
require(counts["authoritative_exact_normalized_terms"] == 1131, "authoritative exact-normalized count")
require(counts["deterministic_surface_equivalence_groups"] == 1129, "surface-equivalence group count")
require(counts["authoritative_new_exact_surfaces_vs_base"] == 890, "authoritative delta count")
require(counts["source_named_surfaces"] == 2215, "source-named surface count")
require(counts["source_named_new_exact_surfaces_vs_base"] == 1933, "source-named delta count")

base_path = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
require(data["base_contract"]["base_artifact_sha256"] == sha256(base_path), "immutable base checksum mismatch")
base = json.loads(base_path.read_text(encoding="utf-8"))
base_categories = set(base["categories"])
require(set(data["base_contract"]["base_categories_unchanged"]) == base_categories, "base category contract")
require(len(base_categories) == 14, "base must retain fourteen categories")

upload = ROOT / "upload"
for source in data["source_manifest"]:
    path = upload / source["original_filename"]
    require(path.exists(), f"missing source: {path.name}")
    require(source["original_sha256"] == sha256(path), f"source checksum mismatch: {path.name}")
    require(source["original_modified"] is False, f"source modification flag: {path.name}")

terms = data["authoritative_terms"]
require(len(terms) == counts["authoritative_exact_normalized_terms"], "authoritative list/count mismatch")
ids = [item["id"] for item in terms]
require(len(ids) == len(set(ids)), "duplicate authoritative IDs")
normalized = [item["normalized"] for item in terms]
require(len(normalized) == len(set(normalized)), "duplicate exact-normalized records")

equivalence_keys = {item["surface_equivalence_key"] for item in terms}
require(len(equivalence_keys) == counts["deterministic_surface_equivalence_groups"], "equivalence group mismatch")

allowed_status = set(data["term_status_vocabulary"])
allowed_dispositions = set(data["promotion_disposition_vocabulary"])
for item in terms:
    require(item["canonicality"] in allowed_status, f"unknown canonicality: {item['canonical_term']}")
    require(item["promotion_disposition"] in allowed_dispositions, f"unknown promotion disposition: {item['canonical_term']}")
    require(item["base_category_candidates"], f"missing category: {item['canonical_term']}")
    require(set(item["base_category_candidates"]) <= base_categories, f"new category on {item['canonical_term']}")
    require(item["concept_role_candidates"], f"missing concept role: {item['canonical_term']}")
    require(item["senses"] and item["provenance"], f"missing sense/provenance: {item['canonical_term']}")
    require(item["match_policy"]["mode"] in {"context_required", "exact_phrase", "exact_source_local", "high_specificity_phrase"}, f"bad match mode: {item['canonical_term']}")
    for sense in item["senses"]:
        require(sense.get("source_authority_tier"), f"missing source authority: {item['canonical_term']}")
        require(sense.get("source") and isinstance(sense.get("line"), int), f"bad source locator: {item['canonical_term']}")
    for surface in item["surface_variants"]:
        pattern = re.compile(re.escape(surface), re.IGNORECASE | re.UNICODE)
        require(pattern.search(surface) is not None, f"escaped literal failed: {surface}")

generic = {"field", "context", "source", "charge", "mode", "trace", "good", "fourth", "fifth"}
for item in terms:
    if item["normalized"] in generic:
        require(item["match_policy"]["mode"] == "context_required", f"generic term not gated: {item['canonical_term']}")

required_terms = {
    "living context",
    "admissibility",
    "appearance / admission / authority",
    "tokenal nullity",
    "source withdrawal",
    "phenomenological bricolage",
    "factual non-linkage",
    "topologicratic event",
    "invariant relational grammar",
    "body-first facticity",
    "entanglement is not knowledge",
    "topology/geometry distinction",
}
# A required concept may be either an authoritative glossary record or a
# deliberately lower-authority source-named phrase.  The latter distinction is
# important for terms such as ``Topologicratic Event``: it is extensively
# defined and source-named, but the deterministic glossary extractor correctly
# does not pretend that every numbered source heading belonged to a designated
# glossary.  Coverage is required; authority inflation is forbidden.
indexed_normalized = set(normalized) | {item["normalized"] for item in data["source_named_surfaces"]}
require(required_terms <= indexed_normalized, f"required terms missing: {sorted(required_terms - indexed_normalized)}")

relation_text = json.dumps(data["relation_and_alias_corrections"], ensure_ascii=False).casefold()
for distinction in ["notalization", "nodalization", "protected horizon", "transcendental encryption theory", "anthropologic topologicratics", "εdgod"]:
    require(distinction in relation_text, f"missing relation/alias correction: {distinction}")

require(data["formal_event_architecture"]["literal_topology_gate"]["required_for_literal_claim"], "literal topology gate")
require(len(data["factual_authority_ladder"]["descending_authority"]) == 7, "factual authority ladder")
require(set(data["ecological_role_facets"]) >= {"keystone", "pollinator", "predator", "decomposer", "immune_system", "climate", "implementation_note"}, "ecological role facets")

source_named = data["source_named_surfaces"]
require(len(source_named) == counts["source_named_surfaces"], "source-named list/count mismatch")
require(all(item["provenance"] for item in source_named), "source-named provenance")
source_named_only = [item for item in source_named if item["search_status"] == "source_named_phrase_only"]
require(all(item["match_policy"]["ranking"] in {"low", "low_without_anchor"} for item in source_named_only), "source-named-only ranking must remain low")
for item in source_named_only:
    tokens = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+", item["surface"])
    if len(tokens) == 1:
        require(item["match_policy"]["mode"] == "context_required", f"unanchored source-named token: {item['surface']}")
        require(item["match_policy"]["requires_system_anchor"] is True, f"source-named token missing anchor: {item['surface']}")

formal_primitives = data["methodological_center"]["role_separated_units"]["formal_topologicratic_primitives"]
require(formal_primitives == ["relation", "structure", "modulation", "criticality", "eventhood", "specified equivalence regime"], "formal primitive sequence drift")

print("seed terminology overlay validation passed")
print(json.dumps(counts, indent=2))
