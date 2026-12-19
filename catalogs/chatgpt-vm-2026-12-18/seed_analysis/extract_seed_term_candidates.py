#!/usr/bin/env python3
"""Extract high-signal candidate terminology from the nine seed-corpus texts.

This is a recall-oriented analysis helper. Its output is not an ontology and
must be curated before use.
"""

from __future__ import annotations

import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "seed_extracted"
DB_PATH = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
OUT_PATH = ROOT / "seed_analysis" / "seed_term_candidates.json"

FILES = sorted(SEED.glob("*"))


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.replace("‐", "-").replace("‑", "-").replace("‒", "-").replace("–", "-").replace("—", "-")
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    value = re.sub(r"\s+", " ", value).strip(" .:;,-–—()[]{}")
    return value.casefold()


def clean(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = value.replace("\\.", ".")
    value = re.sub(r"^#{1,6}\s+", "", value)
    value = re.sub(r"^\s*(?:\d{1,4}[.)]|[IVXLCDM]{1,8}[.)])\s+", "", value)
    value = re.sub(r"^\*\*(.+?)\*\*\s*$", r"\1", value)
    value = re.sub(r"^\*(.+?)\*\s*$", r"\1", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value.strip(" .:;,-–—")


def plausible(term: str) -> bool:
    if not (2 <= len(term) <= 120):
        return False
    if len(term.split()) > 14:
        return False
    if re.fullmatch(r"\d+", term):
        return False
    if term.endswith(("?", "!")):
        return False
    if term.count(",") > 3:
        return False
    if not re.search(r"[A-Za-zÀ-ÖØ-öø-ÿΑ-Ωα-ω]", term):
        return False
    return True


db = json.loads(DB_PATH.read_text(encoding="utf-8"))
existing_surfaces: dict[str, set[str]] = defaultdict(set)

for category, terms in db["categories"].items():
    for term in terms:
        existing_surfaces[normalize(term)].add(f"category:{category}")
for term in db.get("explicitly_defined_terms", []):
    existing_surfaces[normalize(term)].add("explicitly_defined")
for term in db.get("corpus_named_phrases_and_headings", []):
    existing_surfaces[normalize(term)].add("named_phrase")
for canonical, variants in db.get("canonical_alias_map", {}).items():
    existing_surfaces[normalize(canonical)].add("alias_canonical")
    for variant in variants:
        existing_surfaces[normalize(variant)].add(f"alias_of:{canonical}")

candidates: dict[str, dict] = {}


def add(term: str, file: Path, line_no: int, signal: str, next_line: str = "") -> None:
    term = clean(term)
    if not plausible(term):
        return
    key = normalize(term)
    if not key:
        return
    record = candidates.setdefault(
        key,
        {
            "preferred_surface": term,
            "surfaces": set(),
            "signals": set(),
            "occurrences": [],
            "existing_coverage": sorted(existing_surfaces.get(key, set())),
        },
    )
    record["surfaces"].add(term)
    record["signals"].add(signal)
    if len(record["occurrences"]) < 12:
        record["occurrences"].append(
            {
                "file": file.name,
                "line": line_no,
                "signal": signal,
                "definition_lead": clean(next_line)[:500],
            }
        )


for file in FILES:
    lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
    for index, raw in enumerate(lines):
        stripped = raw.strip()
        if not stripped:
            continue
        next_nonempty = ""
        for following in lines[index + 1 : index + 6]:
            if following.strip():
                next_nonempty = following.strip()
                break

        # Markdown heading or bold-only glossary label.
        if re.match(r"^#{1,6}\s+", stripped):
            add(stripped, file, index + 1, "markdown_heading", next_nonempty)
        if re.fullmatch(r"\*\*[^*]{2,120}\*\*", stripped):
            add(stripped, file, index + 1, "bold_label", next_nonempty)

        # Plain numbered glossary entries, common in AntiGod seed text.
        match = re.match(r"^\s*(\d{1,4})[.)]\s+(.{2,120}?)\s*$", stripped)
        if match:
            add(match.group(2), file, index + 1, "numbered_label", next_nonempty)

        # Explicit definition declarations.
        match = re.match(
            r"^(?:The\s+)?([A-Z][A-Za-z0-9À-ÖØ-öø-ÿΑ-Ωα-ω_:/|+’' -]{1,100}?)\s+(?:is|means|names|refers to|designates|describes|marks)\s+(.+)$",
            clean(stripped),
        )
        if match:
            add(match.group(1), file, index + 1, "definition_sentence", match.group(2))

        # Formula/law/rule labels before a colon.
        match = re.match(r"^([A-Z][A-Za-z0-9À-ÖØ-öø-ÿΑ-Ωα-ω_:/|+’' -]{2,100}(?:Law|Rule|Formula|Principle|Protocol|Topology|Register|Relation|Split|Triad|Doublet))\s*:\s*(.+)$", clean(stripped))
        if match:
            add(match.group(1), file, index + 1, "named_rule", match.group(2))

serializable = []
for key, record in candidates.items():
    record["normalized"] = key
    record["surfaces"] = sorted(record["surfaces"], key=lambda item: (-len(item), item.casefold()))
    record["signals"] = sorted(record["signals"])
    record["seed_document_count"] = len({item["file"] for item in record["occurrences"]})
    record["status_hint"] = "already_covered" if record["existing_coverage"] else "candidate_new_or_correction"
    serializable.append(record)

serializable.sort(
    key=lambda item: (
        item["status_hint"] != "candidate_new_or_correction",
        -item["seed_document_count"],
        -len(item["signals"]),
        item["normalized"],
    )
)

OUT_PATH.write_text(
    json.dumps(
        {
            "description": "Recall-oriented seed terminology candidates; requires human curation.",
            "seed_files": [file.name for file in FILES],
            "candidate_count": len(serializable),
            "uncovered_candidate_count": sum(not item["existing_coverage"] for item in serializable),
            "candidates": serializable,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)

print(OUT_PATH)
print(f"candidates={len(serializable)}")
print(f"uncovered={sum(not item['existing_coverage'] for item in serializable)}")
