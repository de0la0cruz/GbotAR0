#!/usr/bin/env python3
"""Preserve the corpus' explicit rhizomic cross-links as provenance hyperedges."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "corpus17_analysis" / "corpus17_manifest.json").read_text(encoding="utf-8"))
OUT = ROOT / "corpus17_analysis" / "corpus17_rhizomic_crosslinks.json"
PREFIX = re.compile(r"(?i)^\s*Rhizom(?:ic|bic)\s+cross[- ]?link\s*:\s*")
PREDICATE = re.compile(r"(?i)^(.{1,180}?)\s+(connects?|links?|becomes?|binds?)\s+(.+)$")


def clean(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip(" .:;,-—–")


def split_members(value: str) -> list[str]:
    value = re.sub(r"(?i)^all prior parts\s*:\s*", "", clean(value))
    value = re.sub(r"(?i)^parts?\s+[IVXLCDM0-9–—-]+\s*", "", value)
    parts = re.split(r"\s*,\s*|\s+and\s+|\s+to\s+the\s+whole\s+system\s*$", value)
    return [clean(part) for part in parts if clean(part)]


records = []
for source in MANIFEST["sources"]:
    path = ROOT / source["analysis_path"]
    for line_no, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        if not PREFIX.search(raw):
            continue
        body = PREFIX.sub("", raw, count=1)
        clauses = [clean(clause) for clause in re.split(r"\s*;\s*", body) if clean(clause)]
        parsed = []
        unparsed = []
        for clause in clauses:
            # The sentence after a period often explains the analogy rather
            # than adding members; retain it in raw evidence but parse the
            # compact first proposition.
            proposition = clause.split(". ", 1)[0]
            match = PREDICATE.match(proposition)
            if not match:
                unparsed.append(clause)
                continue
            hub, predicate, target_text = map(clean, match.groups())
            predicate_key = predicate.casefold()
            if predicate_key.startswith(("connect", "link", "bind")):
                parsed.append(
                    {
                        "kind": "rhizomic_hyperedge",
                        "hub": hub,
                        "predicate": predicate,
                        "members": split_members(target_text),
                    }
                )
            else:
                parsed.append(
                    {
                        "kind": "directed_cross_domain_translation",
                        "source": hub,
                        "predicate": predicate,
                        "target": clean(target_text),
                    }
                )
        records.append(
            {
                "corpus_id": source["corpus_id"],
                "source": source["filename"],
                "line": line_no,
                "raw": raw.strip(),
                "parsed_relations": parsed,
                "unparsed_clauses": unparsed,
            }
        )

payload = {
    "schema_version": "1.0.0",
    "description": "Explicit source-attested rhizomic cross-links. Hyperedge membership supports retrieval expansion but does not assert synonymy, empirical causality, or literal identity across domains.",
    "records": records,
    "counts": {
        "source_crosslink_statements": len(records),
        "parsed_relations": sum(len(item["parsed_relations"]) for item in records),
        "unparsed_clauses": sum(len(item["unparsed_clauses"]) for item in records),
        "hyperedges": sum(rel["kind"] == "rhizomic_hyperedge" for item in records for rel in item["parsed_relations"]),
        "directed_translations": sum(rel["kind"] == "directed_cross_domain_translation" for item in records for rel in item["parsed_relations"]),
    },
    "guardrail": "Cross-domain adjacency licenses comparison and navigation only. It never licenses synonym collapse, fact transfer, or proof by analogy.",
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(OUT)
print(json.dumps(payload["counts"], indent=2))
