#!/usr/bin/env python3
"""Exhaustive machine traversal and terminology inventory for corpus C10-C17.

This script reads every Unicode character and every line of each unique source.
It does not claim that pattern extraction is equivalent to semantic close reading;
its outputs are the coverage/audit substrate for subsequent interpretive passes.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXTRACTED = ROOT / "corpus17_analysis" / "extracted"
OUT = ROOT / "corpus17_analysis" / "tranche_c"
BASE_PATH = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
OVERLAY_PATH = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
READING_MANIFEST_PATH = (
    ROOT / "corpus17_analysis" / "reading_tranches" / "reading_tranche_manifest.json"
)
CORPUS_MANIFEST_PATH = ROOT / "corpus17_analysis" / "corpus17_manifest.json"

EXTRACTED_NAMES = {
    "C10": "AGNG_v1_later.txt",
    "C11": "AGNG_v2_later.txt",
    "C12": "AntiGod_v3a_later.txt",
    "C13": "AntiGod_v3b_later.txt",
    "C14": "AGNG_v3_later.txt",
    "C15": "AntiGod_v4_later.txt",
    "C16": "AGNG_v4_later.txt",
    "C17": "AntiGod_v5_later.txt",
}
CORPUS_MANIFEST = json.loads(CORPUS_MANIFEST_PATH.read_text(encoding="utf-8"))
MANIFEST_BY_ID = {item["corpus_id"]: item for item in CORPUS_MANIFEST["sources"]}
SOURCES = [
    (
        corpus_id,
        extracted_name,
        MANIFEST_BY_ID[corpus_id]["filename"],
        MANIFEST_BY_ID[corpus_id]["word_count"],
    )
    for corpus_id, extracted_name in EXTRACTED_NAMES.items()
]

WORD_RE = re.compile(r"[\w]+(?:[’'\-][\w]+)*", re.UNICODE)
SPACE_RE = re.compile(r"\s+")

DEF_CUES = re.compile(
    r"(?i)(?:\bdefinition\s*:|\bformula\s*:|\bprinciple\s*:|\blaw\s*:|"
    r"\bmeans\b|\brefers to\b|\bis defined as\b|\bdesignates\b|\bdenotes\b|"
    r"\bis the\b|\bare the\b|\bconsists of\b|\bbelongs to\b|\bgoverning correction\b)"
)
NEGATION_CUES = re.compile(
    r"(?i)(?:\bis not\b|\bare not\b|\bdoes not\b|\bdo not\b|\bmust not\b|"
    r"\bmay not\b|\bcannot\b|\bnever\b|\bnot identical\b|\bnot the same\b|"
    r"\bdistinguish(?:es|ed|ing)?\b|\bdistinction\b|\bdifference between\b|"
    r"\bdo not collapse\b|\bmust remain distinct\b|\bdo not confuse\b)"
)
POSTURE_CUES = re.compile(
    r"(?i)(?:\bmetaphor(?:ical|ically)?\b|\banalog(?:y|ical|ically)\b|"
    r"\bformal(?:ly)?\b|\bsynthetic\b|\bpoetic(?:ally)?\b|\bphenomenolog(?:y|ical|ically)\b|"
    r"\bclinical\b|\bhypothetical(?:ly)?\b|\bsubjunctive\b|\bpara-real\b|"
    r"\bfactual(?:ly)?\b|\breal register\b|\bzero operational authority\b)"
)
EDGE_CUES = re.compile(
    r"(?i)(?:\bproduces\b|\bgenerates\b|\bbecomes\b|\bmodulates\b|\bgoverns\b|"
    r"\bprotects\b|\bpreserves\b|\bconstrains\b|\brequires\b|\bdepends on\b|"
    r"\breturns to\b|\bleads to\b|\bresults in\b|\benters\b|\btransforms?\b|"
    r"\brecurs(?:ion|ive|ively)?\b|\brhizom(?:e|ic|b(?:ic)?)\b|[→↔⇄])"
)
LABEL_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:(?:\d+(?:\.\d+)*|[IVXLCDM]+|[A-Z])(?:[.)])?\s+)?"
    r"([A-ZÀ-Þ][^.!?]{0,100}?)\s*(?::|—|–)\s+(.+)$"
)
NUMBER_ONLY_RE = re.compile(r"^\s*(?:\d+(?:\.\d+)*|[IVXLCDM]+)[.)]?\s*$")
SHORT_HEADING_CUES = re.compile(
    r"(?i)\b(?:glossary|architecture|protocol|principle|formula|law|correction|"
    r"ontology|epistemology|phenomenology|topology|topologicratics|register|"
    r"cycle|segment|section|interlude|axis|triad|dyad|distinction|guardrail|"
    r"conclusion|recursion|rhizome|hygiene|custody|archive|eventhood|"
    r"monad|node|mode|mood|token|relation|structure|modulation|criticality)\b"
)


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold()
    value = value.replace("‑", "-").replace("–", "-").replace("—", "-")
    value = re.sub(r"[^\w\s:/|+\-]", " ", value)
    return SPACE_RE.sub(" ", value).strip()


def base_surfaces(base: dict) -> set[str]:
    values: set[str] = set()
    for key in ("explicitly_defined_terms", "corpus_named_phrases_and_headings"):
        values.update(normalize(x) for x in base.get(key, []))
    for terms in base.get("categories", {}).values():
        values.update(normalize(x) for x in terms)
    for canonical, aliases in base.get("canonical_alias_map", {}).items():
        values.add(normalize(canonical))
        if isinstance(aliases, list):
            values.update(normalize(x) for x in aliases)
        elif isinstance(aliases, dict):
            for value in aliases.values():
                if isinstance(value, list):
                    values.update(normalize(x) for x in value)
                elif isinstance(value, str):
                    values.add(normalize(value))
        elif isinstance(aliases, str):
            values.add(normalize(aliases))
    return {x for x in values if x}


def overlay_surfaces(overlay: dict) -> set[str]:
    values: set[str] = set()
    for rec in overlay.get("authoritative_terms", []):
        values.add(normalize(rec.get("canonical_term", "")))
        values.update(normalize(x) for x in rec.get("surface_variants", []))
    for rec in overlay.get("source_named_surfaces", []):
        values.add(normalize(rec.get("surface", "")))
    return {x for x in values if x}


def candidate_heading(line: str, previous_number_only: bool) -> bool:
    s = line.strip()
    if not s or len(s) > 180:
        return False
    if previous_number_only:
        return True
    if SHORT_HEADING_CUES.search(s):
        return True
    if s.startswith(("Step ", "Part ", "Cycle ", "Segment ", "Appendix ")):
        return True
    if re.match(r"^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI|XVII|XVIII|XIX|XX)[.)]\s+", s):
        return True
    words = WORD_RE.findall(s)
    if 2 <= len(words) <= 14:
        cap = sum(1 for w in words if w[:1].isupper())
        return cap / len(words) >= 0.72 and not s.endswith((".", "?", "!"))
    return False


def lhs_candidate(line: str) -> str | None:
    m = LABEL_RE.match(line)
    if m:
        lhs = SPACE_RE.sub(" ", m.group(1)).strip(" -*_‘’\"'|/\\")
        if 1 <= len(WORD_RE.findall(lhs)) <= 16:
            return lhs
    m = re.match(
        r"^\s*(?:The\s+)?([A-ZÀ-Þ][A-Za-zÀ-ž0-9_:/|+’'\- ]{1,100}?)\s+"
        r"(?:is|means|refers to|designates|denotes|belongs to|governs|protects)\b",
        line,
    )
    if m:
        lhs = SPACE_RE.sub(" ", m.group(1)).strip()
        if 1 <= len(WORD_RE.findall(lhs)) <= 12:
            return lhs
    return None


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    base = json.loads(BASE_PATH.read_text(encoding="utf-8"))
    overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
    reading_manifest = json.loads(READING_MANIFEST_PATH.read_text(encoding="utf-8"))
    base_set = base_surfaces(base)
    overlay_set = overlay_surfaces(overlay)

    inventory: dict = {
        "schema_version": "1.0.0",
        "scope": "C10-C17 later-edition tranche",
        "method": {
            "machine_coverage": "Every Unicode character and line of each source was traversed; C12/C13 were both identity-checked and one unique text was semantically inventoried.",
            "semantic_limit": "Cue extraction is exhaustive as a traversal, but not equivalent to unaided close reading; interpretive adjudication is recorded separately in the report.",
        },
        "sources": [],
        "duplicate_groups": [],
        "reading_tranche_verification": {},
        "coverage_totals": {},
        "candidate_terms": [],
        "cue_records": [],
    }
    unique_sha_seen: dict[str, str] = {}
    all_candidates: dict[str, dict] = {}
    cue_records: list[dict] = []
    total_manifest_words = 0
    total_unique_manifest_words = 0
    total_lines = 0
    total_unique_lines = 0
    total_chars = 0
    total_unique_chars = 0
    duplicates: defaultdict[str, list[str]] = defaultdict(list)

    tranche_chunks = [x for x in reading_manifest["chunks"] if x["tranche"] == "C"]
    chunks_by_source: defaultdict[str, list[dict]] = defaultdict(list)
    chunk_hash_failures: list[str] = []
    for chunk in tranche_chunks:
        chunks_by_source[chunk["corpus_id"]].append(chunk)
        chunk_path = ROOT / chunk["path"]
        actual_sha = hashlib.sha256(chunk_path.read_bytes()).hexdigest()
        if actual_sha != chunk["sha256"]:
            chunk_hash_failures.append(chunk["path"])

    tranche_source_checks: list[dict] = []
    for cid, _filename, _original, manifest_words in SOURCES:
        chunks = sorted(chunks_by_source[cid], key=lambda x: x["chunk"])
        contiguous = bool(chunks) and chunks[0]["start_line"] == 1
        for left, right in zip(chunks, chunks[1:]):
            contiguous = contiguous and right["start_line"] == left["end_line"] + 1
        tranche_source_checks.append(
            {
                "corpus_id": cid,
                "chunk_count": len(chunks),
                "start_line": chunks[0]["start_line"] if chunks else None,
                "end_line": chunks[-1]["end_line"] if chunks else None,
                "word_count": sum(x["word_count"] for x in chunks),
                "expected_word_count": manifest_words,
                "contiguous": contiguous,
                "word_count_matches": sum(x["word_count"] for x in chunks) == manifest_words,
            }
        )
    inventory["reading_tranche_verification"] = {
        "manifest_path": str(READING_MANIFEST_PATH.relative_to(ROOT)),
        "chunk_count": len(tranche_chunks),
        "word_count": sum(x["word_count"] for x in tranche_chunks),
        "chunk_hash_failures": chunk_hash_failures,
        "all_chunk_hashes_match": not chunk_hash_failures,
        "source_checks": tranche_source_checks,
    }

    for cid, filename, original, manifest_words in SOURCES:
        path = EXTRACTED / filename
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")
        sha = hashlib.sha256(raw).hexdigest()
        # Canonical locators use Python/Unicode splitlines(), matching the
        # reproducible reading-tranche manifest and its chunk files. This treats
        # U+2028 as a line boundary as well as LF.
        lines = text.splitlines()
        is_duplicate = sha in unique_sha_seen
        duplicate_of = unique_sha_seen.get(sha)
        if not is_duplicate:
            unique_sha_seen[sha] = cid
        duplicates[sha].append(cid)

        source_rec = {
            "corpus_id": cid,
            "original_filename": original,
            "analysis_filename": filename,
            "sha256": sha,
            "manifest_word_count": manifest_words,
            "unicode_word_count_runtime": len(WORD_RE.findall(text)),
            "line_count_splitlines": len(lines),
            "character_count": len(text),
            "byte_count": len(raw),
            "duplicate_of": duplicate_of,
            "conceptual_novelty_counted": not is_duplicate,
            "nonempty_lines": sum(bool(x.strip()) for x in lines),
            "definition_cue_lines": 0,
            "negation_or_decollapse_lines": 0,
            "posture_or_referent_lines": 0,
            "relation_or_recursion_lines": 0,
            "heading_candidates": 0,
            "lhs_term_candidates": 0,
        }
        total_manifest_words += manifest_words
        total_lines += len(lines)
        total_chars += len(text)
        if not is_duplicate:
            total_unique_manifest_words += manifest_words
            total_unique_lines += len(lines)
            total_unique_chars += len(text)

        # Both duplicate identities receive coverage metadata. Semantic cue records
        # are emitted once for the first member to avoid false novelty/frequency.
        if not is_duplicate:
            previous_number_only = False
            for line_no, line in enumerate(lines, 1):
                stripped = line.strip()
                tags: list[str] = []
                if DEF_CUES.search(line):
                    tags.append("definition")
                    source_rec["definition_cue_lines"] += 1
                if NEGATION_CUES.search(line):
                    tags.append("negation_decollapse")
                    source_rec["negation_or_decollapse_lines"] += 1
                if POSTURE_CUES.search(line):
                    tags.append("posture_referent")
                    source_rec["posture_or_referent_lines"] += 1
                if EDGE_CUES.search(line):
                    tags.append("relation_recursion")
                    source_rec["relation_or_recursion_lines"] += 1
                heading = candidate_heading(line, previous_number_only)
                if heading:
                    tags.append("heading")
                    source_rec["heading_candidates"] += 1
                lhs = lhs_candidate(line)
                if lhs:
                    tags.append("lhs_term")
                    source_rec["lhs_term_candidates"] += 1

                if tags:
                    rec = {
                        "source": cid,
                        "line": line_no,
                        "tags": tags,
                        "text": stripped,
                    }
                    if lhs:
                        rec["lhs_candidate"] = lhs
                    cue_records.append(rec)

                for surface, signal in ((lhs, "lhs_definition"), (stripped if heading else None, "heading")):
                    if not surface:
                        continue
                    surface = surface.strip()
                    if len(surface) > 180 or len(WORD_RE.findall(surface)) > 18:
                        continue
                    norm = normalize(surface)
                    if not norm or len(norm) < 2:
                        continue
                    cand = all_candidates.setdefault(
                        norm,
                        {
                            "normalized": norm,
                            "surfaces": Counter(),
                            "signals": Counter(),
                            "provenance": [],
                        },
                    )
                    cand["surfaces"][surface] += 1
                    cand["signals"][signal] += 1
                    cand["provenance"].append({"source": cid, "line": line_no, "signal": signal})
                previous_number_only = bool(NUMBER_ONLY_RE.match(stripped))

        inventory["sources"].append(source_rec)

    inventory["duplicate_groups"] = [ids for ids in duplicates.values() if len(ids) > 1]
    inventory["coverage_totals"] = {
        "source_records": len(SOURCES),
        "unique_texts": len(unique_sha_seen),
        "manifest_words_all_source_identities": total_manifest_words,
        "manifest_words_unique_texts": total_unique_manifest_words,
        "lines_all_source_identities": total_lines,
        "lines_unique_texts": total_unique_lines,
        "characters_all_source_identities": total_chars,
        "characters_unique_texts": total_unique_chars,
        "cue_records_unique_texts": len(cue_records),
    }

    candidates = []
    for norm, cand in sorted(all_candidates.items()):
        surface, freq = cand["surfaces"].most_common(1)[0]
        rec = {
            "normalized": norm,
            "representative_surface": surface,
            "surface_variants": [x for x, _ in cand["surfaces"].most_common()],
            "frequency_in_heading_or_lhs_signals": sum(cand["surfaces"].values()),
            "signals": dict(cand["signals"]),
            "in_original_base": norm in base_set,
            "in_seed_overlay": norm in overlay_set,
            "coverage_disposition": (
                "base_and_seed_overlay"
                if norm in base_set and norm in overlay_set
                else "original_base"
                if norm in base_set
                else "seed_overlay"
                if norm in overlay_set
                else "candidate_gap_requires_semantic_adjudication"
            ),
            "provenance": cand["provenance"],
        }
        candidates.append(rec)
    inventory["candidate_terms"] = candidates
    inventory["cue_records"] = cue_records
    inventory["coverage_totals"]["candidate_terms"] = len(candidates)
    inventory["coverage_totals"]["candidate_gaps"] = sum(
        x["coverage_disposition"] == "candidate_gap_requires_semantic_adjudication" for x in candidates
    )

    (OUT / "tranche_c_machine_inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Human-scannable locators used during the close-reading passes.
    with (OUT / "tranche_c_cue_records.tsv").open("w", encoding="utf-8", newline="") as f:
        f.write("source\tline\ttags\tlhs_candidate\ttext\n")
        for rec in cue_records:
            text_value = rec["text"].replace("\t", " ").replace("\r", " ").replace("\n", " ")
            f.write(
                f"{rec['source']}\t{rec['line']}\t{','.join(rec['tags'])}\t"
                f"{rec.get('lhs_candidate','')}\t{text_value}\n"
            )
    with (OUT / "tranche_c_candidate_terms.tsv").open("w", encoding="utf-8", newline="") as f:
        f.write("normalized\trepresentative\tfrequency\tdisposition\tprovenance\n")
        for rec in candidates:
            prov = ";".join(f"{p['source']}:{p['line']}" for p in rec["provenance"][:12])
            f.write(
                f"{rec['normalized']}\t{rec['representative_surface']}\t"
                f"{rec['frequency_in_heading_or_lhs_signals']}\t{rec['coverage_disposition']}\t{prov}\n"
            )


if __name__ == "__main__":
    main()
