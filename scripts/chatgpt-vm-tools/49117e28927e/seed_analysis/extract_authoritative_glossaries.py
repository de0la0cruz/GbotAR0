#!/usr/bin/env python3
"""Extract explicitly structured seed glossaries with definitions and provenance.

This parser intentionally targets only the corpus' strongest self-designated
glossary structures.  It does not infer canonicity from ordinary prose.
"""

from __future__ import annotations

import html
import json
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "seed_extracted"
DB_PATH = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
OUT_PATH = ROOT / "seed_analysis" / "authoritative_seed_glossaries.json"


def visible(value: str) -> str:
    value = re.sub(r"<span[^>]*>", "", value)
    value = value.replace("</span>", "")
    value = re.sub(r"<[^>]+>", "", value)
    value = html.unescape(value)
    value = value.replace("\\.", ".")
    return re.sub(r"\s+", " ", value).strip()


def normalized(value: str) -> str:
    value = unicodedata.normalize("NFKC", visible(value))
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    return re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}").casefold()


database = json.loads(DB_PATH.read_text(encoding="utf-8"))
coverage: dict[str, list[str]] = {}


def mark(term: str, layer: str) -> None:
    coverage.setdefault(normalized(term), []).append(layer)


for category, terms in database["categories"].items():
    for term in terms:
        mark(term, f"category:{category}")
for term in database.get("explicitly_defined_terms", []):
    mark(term, "explicitly_defined")
for term in database.get("corpus_named_phrases_and_headings", []):
    mark(term, "named_phrase")
for canonical, aliases in database.get("canonical_alias_map", {}).items():
    mark(canonical, "alias_canonical")
    for alias in aliases:
        mark(alias, f"alias_of:{canonical}")


def line_number(source: str, offset: int) -> int:
    return source.count("\n", 0, offset) + 1


entries: list[dict] = []


def add(*, term: str, definition: str, source: str, line: int, section: str, authority: str) -> None:
    term = visible(term)
    definition = visible(definition)
    if not term or not definition:
        return
    entries.append(
        {
            "term": term,
            "definition": definition,
            "source": source,
            "line": line,
            "section": visible(section),
            "authority": authority,
            "existing_coverage": sorted(set(coverage.get(normalized(term), []))),
        }
    )


# The corpus explicitly calls this its architecture for volumes 2-7.  Its
# paragraph rhythm is section heading, then repeated term/definition pairs.
v7_path = SEED / "NotGod_v7.md"
v7 = v7_path.read_text(encoding="utf-8")
v7_start = v7.index("NotGod Rhizombic Glossary Architecture (vols. 2–7)")
v7_end = v7.index("Final Rhizomic Compression", v7_start)
v7_block = v7[v7_start:v7_end]
raw_paras = [(m.group(0).strip(), v7_start + m.start()) for m in re.finditer(r"[^\n](?:.*(?:\n(?!\s*\n).*)*)", v7_block)]
paras = [(visible(text), offset) for text, offset in raw_paras if visible(text)]
section = ""
index = 3  # title, formula, law
while index < len(paras):
    text, offset = paras[index]
    if re.match(r"^[IVXLCDM]+\\?\.\s+", text):
        section = text
        index += 1
        continue
    # The master glossary explicitly marks its last section as provisional and
    # writes each poetic surface and gloss on one line rather than as a pair.
    if section.startswith("XXIX.") and " — " in text:
        term, definition = text.split(" — ", 1)
        add(
            term=term,
            definition=definition,
            source=v7_path.name,
            line=line_number(v7, offset),
            section=section,
            authority="corpus-designated provisional poetic glossary for volumes 2-7",
        )
        index += 1
        continue
    if index + 1 >= len(paras):
        break
    definition, _ = paras[index + 1]
    if re.match(r"^[IVXLCDM]+\\?\.\s+", definition):
        index += 1
        continue
    add(
        term=text,
        definition=definition,
        source=v7_path.name,
        line=line_number(v7, offset),
        section=section,
        authority="corpus-designated master glossary for volumes 2-7",
    )
    index += 2


def numbered_glossary(path: Path, start_marker: str, end_marker: str, authority: str) -> None:
    source = path.read_text(encoding="utf-8")
    start = source.index(start_marker)
    end = source.index(end_marker, start)
    block = source[start:end]
    matches = list(re.finditer(r"(?m)^\s*(\d{1,4})\.\s+([^\n]{2,160})\s*$", block))
    section = ""
    section_matches = list(re.finditer(r"(?m)^([IVXLCDM]+\.\s+[^\n]+)$", block))
    for idx, match in enumerate(matches):
        absolute = start + match.start()
        following_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(block)
        after = block[match.end():following_end]
        paragraphs = [visible(p) for p in re.split(r"\n\s*\n", after) if visible(p)]
        definition = paragraphs[0] if paragraphs else ""
        for section_match in section_matches:
            if section_match.start() < match.start():
                section = visible(section_match.group(1))
            else:
                break
        add(
            term=match.group(2),
            definition=definition,
            source=path.name,
            line=line_number(source, absolute),
            section=section,
            authority=authority,
        )


# Self-designated entry glossaries, useful as canonical or source-local terms
# depending on cross-document recurrence.
numbered_glossary(
    SEED / "AntiGod_v1.txt",
    "Complete Glossary from the Entry",
    "NotGod Phenomenological Bricolage Vocabulary Map VIII",
    "entry-designated complete glossary",
)


# Volume 8 adds a ranked operational glossary and seven self-designated
# Phenomenological Bricolage Vocabulary Maps after the volume 2-7 synthesis.
v8_path = SEED / "NotGod_v8.md"
v8 = v8_path.read_text(encoding="utf-8")

ranked_start = v8.index("Ranked Glossary from Entries 004–009")
ranked_end = v8.index("755\\.", ranked_start)
ranked = v8[ranked_start:ranked_end]
ranked_matches = list(re.finditer(r"(?m)^\s*(\d{1,3})\\?\.\s+([^\n]{2,160})\s*$", ranked))
for idx, match in enumerate(ranked_matches):
    following_end = ranked_matches[idx + 1].start() if idx + 1 < len(ranked_matches) else len(ranked)
    after = ranked[match.end():following_end]
    parts = [visible(p) for p in re.split(r"\n\s*\n", after) if visible(p)]
    definition = parts[0] if parts else ""
    add(
        term=match.group(2),
        definition=definition,
        source=v8_path.name,
        line=line_number(v8, ranked_start + match.start()),
        section="Ranked Glossary from Entries 004-009",
        authority="volume-designated ranked operational glossary",
    )


map_markers = [
    "NotGod Phenomenological Bricolage Vocabulary Map I",
    "NotGod Phenomenological Bricolage Vocabulary Map II",
    "NotGod Phenomenological Bricolage Vocabulary Map III",
    "NotGod Phenomenological Bricolage Vocabulary Map IV",
    "NotGod Phenomenological Bricolage Vocabulary Map V",
    "NotGod Phenomenological Bricolage Vocabulary Map VI",
    "NotGod Phenomenological Bricolage Vocabulary Map VII",
]
for map_index, marker in enumerate(map_markers):
    start = v8.index(marker)
    if map_index + 1 < len(map_markers):
        # A numbered corpus entry occurs before each subsequent map, so the
        # next map marker is the reliable upper bound.
        end = v8.index(map_markers[map_index + 1], start)
    else:
        end = len(v8)
    block = v8[start + len(marker):end]
    paragraphs = [(m.group(0).strip(), start + len(marker) + m.start()) for m in re.finditer(r"[^\n](?:.*(?:\n(?!\s*\n).*)*)", block)]
    for raw, offset in paragraphs:
        lines = [visible(line.strip().strip("*")) for line in raw.splitlines() if visible(line.strip().strip("*"))]
        if not lines:
            continue
        if lines[0] in {"Glossary", "Ranked Glossary"}:
            continue
        # Ignore entry-number markers and prose bridges between maps.  Actual
        # map entries are compact term/definition/(optional role) blocks.
        if re.fullmatch(r"\d{3}\\?\.", lines[0]) or not (2 <= len(lines) <= 4):
            continue
        term = lines[0]
        if len(term.split()) > 16 or len(term) > 160 or term.endswith((".", "?", "!", ":")):
            continue
        definition = " ".join(lines[1:])
        add(
            term=term,
            definition=definition,
            source=v8_path.name,
            line=line_number(v8, offset),
            section=marker,
            authority="volume-designated phenomenological bricolage vocabulary map",
        )
numbered_glossary(
    SEED / "AntiGod_v2.txt",
    "Differential Topologicratic Glossary Part II",
    "Para-Prolegomenon / Pro-Paralegomenon / Prolegomenon",
    "entry-designated differential topologicratic glossary",
)


# The formal AntiGod vocabulary map uses explicit 'Glossary definition' labels.
v1_path = SEED / "AntiGod_v1.txt"
v1 = v1_path.read_text(encoding="utf-8")
formal_start = v1.index("NotGod Phenomenological Bricolage Vocabulary Map VIII")
formal_end = v1.index("I. Master architecture of the glossary", formal_start)
formal = v1[formal_start:formal_end]
for match in re.finditer(r"(?m)^([^\n]{2,160})\n\nGlossary definition:\s*([^\n]+)", formal):
    add(
        term=match.group(1),
        definition=match.group(2),
        source=v1_path.name,
        line=line_number(v1, formal_start + match.start()),
        section="NotGod Phenomenological Bricolage Vocabulary Map VIII",
        authority="explicit glossary-definition vocabulary map",
    )


# Merge exact normalized duplicates but retain every definition/provenance.
merged: dict[str, dict] = {}
for entry in entries:
    key = normalized(entry["term"])
    record = merged.setdefault(
        key,
        {
            "term": entry["term"],
            "normalized": key,
            "definitions": [],
            "sources": [],
            "existing_coverage": sorted(set(entry["existing_coverage"])),
        },
    )
    definition_record = {
        "definition": entry["definition"],
        "source": entry["source"],
        "line": entry["line"],
        "section": entry["section"],
        "authority": entry["authority"],
    }
    if definition_record not in record["definitions"]:
        record["definitions"].append(definition_record)
    locator = {"source": entry["source"], "line": entry["line"]}
    if locator not in record["sources"]:
        record["sources"].append(locator)


records = sorted(merged.values(), key=lambda item: item["normalized"])
OUT_PATH.write_text(
    json.dumps(
        {
            "description": "Explicitly structured seed-corpus glossaries; authority varies by labeled source structure.",
            "entry_count": len(entries),
            "unique_term_count": len(records),
            "uncovered_unique_term_count": sum(not item["existing_coverage"] for item in records),
            "entries": records,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)

print(OUT_PATH)
print(f"entries={len(entries)}")
print(f"unique={len(records)}")
print(f"uncovered={sum(not item['existing_coverage'] for item in records)}")
