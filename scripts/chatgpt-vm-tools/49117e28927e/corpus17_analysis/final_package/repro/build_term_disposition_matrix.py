#!/usr/bin/env python3
"""Build one auditable record for every surface in the composed regex library."""

from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, defaultdict, deque
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json").read_text(encoding="utf-8"))
OVERLAY = json.loads((ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json").read_text(encoding="utf-8"))
MANIFEST = json.loads((ROOT / "corpus17_analysis" / "corpus17_manifest.json").read_text(encoding="utf-8"))
ARROWS = json.loads((ROOT / "corpus17_analysis" / "corpus17_explicit_relation_graph.json").read_text(encoding="utf-8"))
RHIZOME = json.loads((ROOT / "corpus17_analysis" / "corpus17_rhizomic_crosslinks.json").read_text(encoding="utf-8"))
OUT = ROOT / "corpus17_analysis" / "corpus17_term_disposition_matrix.json"

CALIBRATION_TERMS = [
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


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    return re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}").casefold()


def norm_text(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    return re.sub(r"\s+", " ", value).casefold()


records: dict[str, dict] = {}


def ensure(surface: str) -> dict:
    key = norm(surface)
    if not key:
        raise ValueError(f"empty normalized surface: {surface!r}")
    return records.setdefault(
        key,
        {
            "normalized": key,
            "surfaces": set(),
            "layers": set(),
            "base_categories": set(),
            "base_alias_families": set(),
            "seed_term_ids": set(),
            "seed_canonicalities": set(),
            "seed_promotion_dispositions": set(),
            "seed_concept_roles": set(),
            "seed_domain_facets": set(),
            "seed_source_named_statuses": set(),
            "seed_match_rankings": set(),
        },
    )


for category, terms in BASE["categories"].items():
    for term in terms:
        item = ensure(term)
        item["surfaces"].add(term)
        item["layers"].add("base_curated_category")
        item["base_categories"].add(category)
for term in BASE["explicitly_defined_terms"]:
    item = ensure(term)
    item["surfaces"].add(term)
    item["layers"].add("base_explicitly_defined")
for term in BASE["corpus_named_phrases_and_headings"]:
    item = ensure(term)
    item["surfaces"].add(term)
    item["layers"].add("base_source_named")
for family, aliases in BASE["canonical_alias_map"].items():
    for term in aliases:
        item = ensure(term)
        item["surfaces"].add(term)
        item["layers"].add("base_alias_surface")
        item["base_alias_families"].add(family)
for term in CALIBRATION_TERMS:
    item = ensure(term)
    item["surfaces"].add(term)
    item["layers"].add("field_modulation_calibration")
for term in OVERLAY["authoritative_terms"]:
    for surface in term["surface_variants"]:
        item = ensure(surface)
        item["surfaces"].add(surface)
        item["layers"].add("seed_authoritative")
        item["seed_term_ids"].add(term["id"])
        item["seed_canonicalities"].add(term["canonicality"])
        item["seed_promotion_dispositions"].add(term["promotion_disposition"])
        item["seed_concept_roles"].update(term["concept_role_candidates"])
        item["seed_domain_facets"].update(term["domain_facets"])
        item["seed_match_rankings"].add(term["match_policy"]["ranking"])
for term in OVERLAY["source_named_surfaces"]:
    item = ensure(term["surface"])
    item["surfaces"].add(term["surface"])
    item["layers"].add("seed_source_named")
    item["seed_source_named_statuses"].add(term["search_status"])
    item["seed_match_rankings"].add(term["match_policy"]["ranking"])


# A compact Aho-Corasick automaton gives every surface a whole-corpus
# occurrence disposition without flattening the regex into a single winner.
patterns = sorted(records)
goto: list[dict[str, int]] = [{}]
fail: list[int] = [0]
output: list[list[int]] = [[]]
for pattern_index, pattern in enumerate(patterns):
    state = 0
    for char in pattern:
        if char not in goto[state]:
            goto[state][char] = len(goto)
            goto.append({})
            fail.append(0)
            output.append([])
        state = goto[state][char]
    output[state].append(pattern_index)
queue = deque()
for state in goto[0].values():
    queue.append(state)
while queue:
    current = queue.popleft()
    for char, target in goto[current].items():
        queue.append(target)
        fallback = fail[current]
        while fallback and char not in goto[fallback]:
            fallback = fail[fallback]
        fail[target] = goto[fallback].get(char, 0)
        output[target].extend(output[fail[target]])


def boundary_ok(text: str, start: int, end: int, pattern: str) -> bool:
    if pattern[0].isalnum() and start > 0 and (text[start - 1].isalnum() or text[start - 1] == "_"):
        return False
    if pattern[-1].isalnum() and end < len(text) and (text[end].isalnum() or text[end] == "_"):
        return False
    return True


occurrences: dict[str, Counter] = {pattern: Counter() for pattern in patterns}
for source in MANIFEST["sources"]:
    text = norm_text((ROOT / source["analysis_path"]).read_text(encoding="utf-8", errors="replace"))
    state = 0
    for end_index, char in enumerate(text, start=1):
        while state and char not in goto[state]:
            state = fail[state]
        state = goto[state].get(char, 0)
        for pattern_index in output[state]:
            pattern = patterns[pattern_index]
            start_index = end_index - len(pattern)
            if boundary_ok(text, start_index, end_index, pattern):
                occurrences[pattern][source["corpus_id"]] += 1


relation_degree: Counter = Counter()
for edge in OVERLAY["relation_graph"]:
    relation_degree[norm(edge["source"])] += 1
    relation_degree[norm(edge["target"])] += 1
for edge in ARROWS["edges"]:
    relation_degree[edge["source_normalized"]] += 1
    relation_degree[edge["target_normalized"]] += 1
for statement in RHIZOME["records"]:
    for relation in statement["parsed_relations"]:
        if relation["kind"] == "rhizomic_hyperedge":
            relation_degree[norm(relation["hub"])] += len(relation["members"])
            for member in relation["members"]:
                relation_degree[norm(member)] += 1
        else:
            relation_degree[norm(relation["source"])] += 1
            relation_degree[norm(relation["target"])] += 1


generic_tokens = {
    "field", "context", "source", "charge", "mode", "trace", "good", "fourth", "fifth", "real", "virtual",
    "action", "appearance", "energy", "noise", "technology", "value", "office", "time", "relation", "archive",
}

matrix = []
for key, item in records.items():
    layers = set(item["layers"])
    counts = occurrences[key]
    source_ids = sorted(counts)
    if layers == {"seed_source_named"}:
        disposition = "recall_only_source_named"
    elif layers == {"base_alias_surface"}:
        disposition = "generated_or_attested_alias_surface"
    elif layers == {"field_modulation_calibration"}:
        disposition = "calibration_overlay_concept"
    elif "seed_authoritative" in layers and any(value.startswith("promote") or value.startswith("merge") for value in item["seed_promotion_dispositions"]):
        disposition = "authoritative_or_merged_seed_concept"
    elif "base_curated_category" in layers:
        disposition = "base_curated_concept"
    elif "base_explicitly_defined" in layers:
        disposition = "base_defined_concept"
    else:
        disposition = "layered_retrieval_surface"
    matrix.append(
        {
            "normalized": key,
            # Case-folding alone leaves capitalization-only variants tied; a
            # raw-string tie-breaker makes the serialized audit byte-stable
            # across Python hash seeds and independent reruns.
            "surfaces": sorted(item["surfaces"], key=lambda value: (value.casefold(), value)),
            "layers": sorted(layers),
            "disposition": disposition,
            "base_categories": sorted(item["base_categories"]),
            "base_alias_families": sorted(item["base_alias_families"]),
            "seed_term_ids": sorted(item["seed_term_ids"]),
            "seed_canonicalities": sorted(item["seed_canonicalities"]),
            "seed_promotion_dispositions": sorted(item["seed_promotion_dispositions"]),
            "seed_concept_roles": sorted(item["seed_concept_roles"]),
            "seed_domain_facets": sorted(item["seed_domain_facets"]),
            "seed_source_named_statuses": sorted(item["seed_source_named_statuses"]),
            "seed_match_rankings": sorted(item["seed_match_rankings"]),
            "corpus_occurrences_by_document": dict(sorted(counts.items())),
            "corpus_occurrences_total": sum(counts.values()),
            "unique_text_occurrences_excluding_exact_duplicate_C13": sum(value for source_id, value in counts.items() if source_id != "C13"),
            "attested_document_ids": source_ids,
            "attested_document_count": len(source_ids),
            "relation_degree_from_explicit_graphs": relation_degree[key],
            "single_token_generic_requires_context": key in generic_tokens,
            "review_flags": sorted(
                flag
                for flag, active in {
                    "cross_layer_surface": len(layers) > 1,
                    "not_lexically_attested_in_17_sources": not counts,
                    "generic_context_required": key in generic_tokens,
                    "multiple_seed_authoritative_records": len(item["seed_term_ids"]) > 1,
                    "historical_alias_family_requires_precedence_review": bool(item["base_alias_families"] & {
                        "Differential Phenomenological Topologicratics", "Topologicratics", "introjection / outrojection",
                        "protected context", "Transcendent Encryption Theory", "para-real register",
                    }),
                }.items()
                if active
            ),
        }
    )

matrix.sort(key=lambda item: (item["disposition"], item["normalized"]))
payload = {
    "schema_version": "1.0.0",
    "description": "One disposition record for every exact-normalized surface in the base, field-calibration specification, and seed overlay.",
    "records": matrix,
    "counts": {
        "surface_records": len(matrix),
        "disposition_breakdown": dict(sorted(Counter(item["disposition"] for item in matrix).items())),
        "review_flag_breakdown": dict(sorted(Counter(flag for item in matrix for flag in item["review_flags"]).items())),
        "not_attested_in_17_sources": sum(not item["attested_document_ids"] for item in matrix),
        "with_explicit_relation_degree": sum(item["relation_degree_from_explicit_graphs"] > 0 for item in matrix),
    },
    "interpretive_note": "Absence of a relation edge is not itself a defect; many local phrases should remain leaves. The matrix makes omissions reviewable rather than forcing universal connectivity.",
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(OUT)
print(json.dumps(payload["counts"], indent=2))
