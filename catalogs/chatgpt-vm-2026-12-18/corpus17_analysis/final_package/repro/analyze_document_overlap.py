#!/usr/bin/env python3
"""Measure exact and near-duplicate overlap among the 17 source identities."""

from __future__ import annotations

import hashlib
import itertools
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "corpus17_analysis" / "corpus17_manifest.json").read_text(encoding="utf-8"))
OUT = ROOT / "corpus17_analysis" / "corpus17_document_overlap.json"
WORD = re.compile(r"[^\W_]+(?:[’'\-][^\W_]+)*|\d+(?:[.,]\d+)*", re.UNICODE)
SHINGLE = 7


def digest(value: str) -> bytes:
    return hashlib.blake2s(value.encode("utf-8"), digest_size=8).digest()


sets: dict[str, set[bytes]] = {}
for source in MANIFEST["sources"]:
    tokens = [item.casefold() for item in WORD.findall((ROOT / source["analysis_path"]).read_text(encoding="utf-8", errors="replace"))]
    sets[source["corpus_id"]] = {digest(" ".join(tokens[index : index + SHINGLE])) for index in range(max(0, len(tokens) - SHINGLE + 1))}

pairs = []
for left, right in itertools.combinations(sorted(sets), 2):
    a, b = sets[left], sets[right]
    intersection = len(a & b)
    union = len(a | b)
    jaccard = intersection / union if union else 0.0
    containment = intersection / min(len(a), len(b)) if a and b else 0.0
    if jaccard >= 0.01 or containment >= 0.03:
        pairs.append(
            {
                "left": left,
                "right": right,
                "shared_unique_7_token_shingles": intersection,
                "jaccard": round(jaccard, 6),
                "smaller_document_containment": round(containment, 6),
                "exact_normalized_duplicate": jaccard == 1.0,
            }
        )
pairs.sort(key=lambda item: (-item["jaccard"], -item["smaller_document_containment"], item["left"], item["right"]))

payload = {
    "schema_version": "1.0.0",
    "method": "sets of normalized seven-token shingles; overlap identifies repeated language, not conceptual identity",
    "pairs_meeting_reporting_threshold": pairs,
    "exact_duplicate_pairs": [item for item in pairs if item["exact_normalized_duplicate"]],
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(OUT)
print(json.dumps(pairs[:12], indent=2))
