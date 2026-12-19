#!/usr/bin/env python3
"""Extract explicit arrow/nonidentity relations from every corpus line."""

from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "corpus17_analysis" / "corpus17_manifest.json").read_text(encoding="utf-8"))
OUT = ROOT / "corpus17_analysis" / "corpus17_explicit_relation_graph.json"

ARROW = re.compile(r"\s*(↔|→|⇒|⟶|->|=>|≠|:=)\s*")
WORD = re.compile(r"[^\W_]+(?:[’'\-][^\W_]+)*|\d+(?:[.,]\d+)*", re.UNICODE)


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"[\\|/*_`“”‘’\"'•]+", " ", value)
    return re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}").casefold()


def clean_node(value: str) -> str:
    value = re.sub(r"^.{0,80}?\b(?:sequence|formula|structure|chain|pathway|law|triad|architecture)\s*:\s*", "", value, flags=re.I)
    value = re.sub(r"^\s*(?:\d+(?:\.\d+)*[.)]?|[IVXLCDM]+[.)])\s+", "", value)
    return re.sub(r"\s+", " ", value).strip(" \t—–-:;,.()[]{}")


def plausible_node(value: str) -> bool:
    return bool(value and 1 <= len(WORD.findall(value)) <= 24 and len(value) <= 260 and re.search(r"[A-Za-zÀ-ÖØ-öø-ÿ]", value))


relation_name = {
    "→": "precedes_or_transforms_to",
    "⇒": "implies_or_yields",
    "⟶": "precedes_or_transforms_to",
    "->": "precedes_or_transforms_to",
    "=>": "implies_or_yields",
    "↔": "reciprocal_or_bidirectional_relation",
    "≠": "not_identical_to",
    ":=": "source_defined_as",
}

merged: dict[tuple[str, str, str], dict] = {}
chains: list[dict] = []

for source in MANIFEST["sources"]:
    path = ROOT / source["analysis_path"]
    for line_no, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        if not ARROW.search(raw):
            continue
        # Preserve complete evidence, but bound pathological dictation lines.
        if len(raw) > 5000:
            continue
        pieces = ARROW.split(raw)
        nodes = [clean_node(pieces[index]) for index in range(0, len(pieces), 2)]
        operators = [pieces[index] for index in range(1, len(pieces), 2)]
        if len(nodes) < 2 or len(operators) != len(nodes) - 1 or not all(plausible_node(node) for node in nodes):
            continue
        chain = {
            "corpus_id": source["corpus_id"],
            "source": source["filename"],
            "line": line_no,
            "nodes": nodes,
            "operators": operators,
            "text": raw.strip()[:5000],
        }
        chains.append(chain)
        for index, operator in enumerate(operators):
            source_node = nodes[index]
            target_node = nodes[index + 1]
            relation = relation_name[operator]
            key = (norm(source_node), relation, norm(target_node))
            record = merged.setdefault(
                key,
                {
                    "source": source_node,
                    "source_normalized": norm(source_node),
                    "relation": relation,
                    "target": target_node,
                    "target_normalized": norm(target_node),
                    "operators": set(),
                    "provenance": [],
                },
            )
            record["operators"].add(operator)
            if len(record["provenance"]) < 30:
                record["provenance"].append({"corpus_id": source["corpus_id"], "source": source["filename"], "line": line_no})

edges = []
for record in merged.values():
    record["operators"] = sorted(record["operators"])
    record["document_ids"] = sorted({item["corpus_id"] for item in record["provenance"]})
    record["document_count"] = len(record["document_ids"])
    record["occurrence_count_capped"] = len(record["provenance"])
    edges.append(record)
edges.sort(key=lambda item: (-item["document_count"], item["source_normalized"], item["relation"], item["target_normalized"]))

adjacency: dict[str, set[str]] = defaultdict(set)
for edge in edges:
    adjacency[edge["source_normalized"]].add(edge["target_normalized"])
    if edge["relation"] == "reciprocal_or_bidirectional_relation":
        adjacency[edge["target_normalized"]].add(edge["source_normalized"])
two_way_pairs = []
for source_node, targets in adjacency.items():
    for target_node in targets:
        if source_node < target_node and source_node in adjacency.get(target_node, set()):
            two_way_pairs.append([source_node, target_node])

payload = {
    "schema_version": "1.0.0",
    "description": "Source-explicit arrow relations; operators retain source posture and do not automatically assert empirical causality or synonymy.",
    "source_documents": len(MANIFEST["sources"]),
    "chains": chains,
    "edges": edges,
    "reciprocal_or_recursive_pairs": sorted(two_way_pairs),
    "counts": {
        "chains": len(chains),
        "unique_edges": len(edges),
        "relation_breakdown": dict(sorted(Counter(item["relation"] for item in edges).items())),
        "reciprocal_or_recursive_pairs": len(two_way_pairs),
    },
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(OUT)
print(json.dumps(payload["counts"], indent=2))

