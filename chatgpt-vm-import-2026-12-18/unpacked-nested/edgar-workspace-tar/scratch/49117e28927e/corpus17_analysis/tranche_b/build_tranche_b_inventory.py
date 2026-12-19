#!/usr/bin/env python3
"""Exhaustive machine traversal and conservative terminology inventory for C05-C09.

This script reads every byte, line, and token in the five tranche-B analysis texts.
It is intentionally recall-heavy.  Its candidates are evidence for semantic review,
not automatic ontology promotions.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "corpus17_analysis" / "tranche_b"
MANIFEST = ROOT / "corpus17_analysis" / "corpus17_manifest.json"
BASE = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
OVERLAY = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
CHUNK_MANIFEST = ROOT / "corpus17_analysis/reading_tranches/reading_tranche_manifest.json"
SEMANTIC_ADJUDICATION = ROOT / "corpus17_analysis/tranche_b/tranche_b_semantic_adjudication.json"

DOCS = {
    "C05": ROOT / "corpus17_analysis/extracted/NotGod_v3_seed.txt",
    "C06": ROOT / "corpus17_analysis/extracted/NotGod_v4_seed.txt",
    "C07": ROOT / "corpus17_analysis/extracted/NotGod_v6_seed.txt",
    "C08": ROOT / "corpus17_analysis/extracted/NotGod_v7_seed.txt",
    "C09": ROOT / "corpus17_analysis/extracted/NotGod_v8_seed.txt",
}

TOKEN_RE = re.compile(r"[^\W_]+(?:[’'][^\W_]+)*(?:[-‐‑–—][^\W_]+)*", re.UNICODE)
NUMBERED_ENTRY_RE = re.compile(r"^\s*(\d{1,4})\.\s*(.*\S)\s*$")
ROMAN_HEADING_RE = re.compile(r"^\s*(?:[IVXLCDM]+|[A-Z])\.\s+(.+?)\s*$")
DEFINITION_SIGNAL_RE = re.compile(
    r"\b(?:is|are|means?|names?|refers? to|is defined as|designates?|describes?|"
    r"functions? as|becomes?|consists? of|occurs? when|marks?|indicates?|"
    r"the act of|the state of|the degree to which|the capacity to|the movement by which)\b",
    re.I,
)
NEGATION_RE = re.compile(
    r"\b(?:not|never|no |neither|nor|cannot|can't|does not|do not|must not|without|"
    r"rather than|isn't|aren't|should not|not identical|not equivalent|not evidence|"
    r"doesn't prove|does not prove)\b",
    re.I,
)
RELATION_RE = re.compile(
    r"\b(?:depends? on|derives? from|produces?|generates?|modulates?|governs?|"
    r"preserves?|replaces?|substitutes?|mediates?|orients?|returns? to|transforms?|"
    r"stabilizes?|destabilizes?|precedes?|follows?|requires?|constrains?|"
    r"distinguish(?:es)?|collapses?|protects?|withdraws?|admits?|demotes?)\b",
    re.I,
)
POSTURE_RE = {
    "hypothetical_subjunctive": re.compile(r"\b(?:might|may|could|perhaps|suppos(?:e|ing)|if|as if|hypothetical|subjunctive)\b", re.I),
    "phenomenological_report": re.compile(r"\b(?:I feel|I experience|appears? to me|seems? to me|felt|lived experience|phenomenological)\b", re.I),
    "metaphorical_analogical": re.compile(r"\b(?:metaphor|metaphorical|analog(?:y|ical)|as though|bricolage|figurative|poetic)\b", re.I),
    "negated_disclaimed": re.compile(r"\b(?:not evidence|no evidence|not literal|not factual|does not prove|cannot establish|not a diagnosis|not ontological)\b", re.I),
    "source_attributed": re.compile(r"\b(?:according to|the source|quoted|citation|author|external claim|clinical)\b", re.I),
}

# Function words remain in the token audit but are not coined-term candidates.
STOPWORDS = set("""
a about above after again against all am an and any are as at be because been before being
below between both but by can could did do does doing down during each few for from further
had has have having he her here hers herself him himself his how i if in into is it its itself
just me more most my myself no nor not now of off on once only or other our ours ourselves out
over own same she should so some such than that the their theirs them themselves then there
these they this those through to too under until up very was we were what when where which while
who whom why will with would you your yours yourself yourselves one two three four five six seven
eight nine ten also already always even ever much many may might must cannot could should would
insofar extent degree other words therefore however example well really actually something
anything everything nothing thing things way ways make makes made get gets got like say says
said know knows knew think thinks thought see sees seen want wants wanted use uses used
""".split())


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).casefold()
    s = s.replace("’", "'")
    s = re.sub(r"[-‐‑–—_/|:]+", " ", s)
    s = re.sub(r"[^\w'•]+", " ", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()


def tokens(s: str) -> list[str]:
    return [norm(m.group(0)) for m in TOKEN_RE.finditer(s) if norm(m.group(0))]


def token_pairs(s: str) -> list[tuple[str, str]]:
    out = []
    for match in TOKEN_RE.finditer(s):
        surface = match.group(0)
        normalized = norm(surface)
        if normalized:
            out.append((normalized, surface))
    return out


def all_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for x in obj:
            yield from all_strings(x)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str):
                yield k
            yield from all_strings(v)


def term_surface_maps(base: dict, overlay: dict):
    base_surfaces: dict[str, set[str]] = defaultdict(set)
    for cat, vals in base["categories"].items():
        for val in vals:
            base_surfaces[norm(val)].add(cat)
    for field in ("explicitly_defined_terms", "corpus_named_phrases_and_headings"):
        for val in base[field]:
            base_surfaces[norm(val)].add(field)
    for canonical, vals in base.get("canonical_alias_map", {}).items():
        base_surfaces[norm(canonical)].add("canonical_alias_map")
        for val in vals:
            base_surfaces[norm(val)].add("canonical_alias_map")

    overlay_surfaces: dict[str, set[str]] = defaultdict(set)
    canonical_by_norm: dict[str, set[str]] = defaultdict(set)
    for rec in overlay["authoritative_terms"]:
        canonical = rec["canonical_term"]
        for val in [canonical, *rec.get("surface_variants", [])]:
            overlay_surfaces[norm(val)].add(canonical)
            canonical_by_norm[norm(val)].add(canonical)
    for rec in overlay["source_named_surfaces"]:
        overlay_surfaces[norm(rec["surface"])].add("source_named:" + rec["surface"])
    return base_surfaces, overlay_surfaces, canonical_by_norm


def title_like(line: str) -> bool:
    s = re.sub(r"^[#*\-\s]+", "", line).strip().rstrip(":")
    ws = s.split()
    if not 1 <= len(ws) <= 14 or len(s) > 140:
        return False
    if s.endswith((".", "?", "!", ";")):
        return False
    alpha = [w for w in ws if any(c.isalpha() for c in w)]
    if not alpha:
        return False
    cap = sum(w[:1].isupper() or w.lower() in {"as", "of", "the", "and", "or", "to", "in", "not", "without", "versus", "vs."} for w in alpha)
    distinctive = any(("-" in w or "–" in w or "—" in w or w.lower().startswith(("para", "meta", "non", "anti", "co"))) for w in alpha)
    return cap / len(alpha) >= 0.72 or distinctive


def build_phrase_index(surface_map: dict[str, set[str]]):
    by_len: dict[int, dict[tuple[str, ...], str]] = defaultdict(dict)
    for surface in surface_map:
        ts = tuple(surface.split())
        if not ts:
            continue
        by_len[len(ts)][ts] = surface
    return {n: values for n, values in sorted(by_len.items())}


def hits_in_tokens(ts: list[str], phrase_index):
    found = set()
    total = len(ts)
    for n, lookup in phrase_index.items():
        if n > total:
            break
        for i in range(total - n + 1):
            surface = lookup.get(tuple(ts[i:i + n]))
            if surface is not None:
                found.add(surface)
    return found


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text())
    chunk_manifest = json.loads(CHUNK_MANIFEST.read_text())
    base = json.loads(BASE.read_text())
    overlay = json.loads(OVERLAY.read_text())
    source_meta = {x["corpus_id"]: x for x in manifest["sources"]}
    base_map, overlay_map, canonical_by_norm = term_surface_maps(base, overlay)
    union_map = defaultdict(set)
    for k, v in base_map.items():
        union_map[k].update("base:" + x for x in v)
    for k, v in overlay_map.items():
        union_map[k].update("overlay:" + x for x in v)
    phrase_index = build_phrase_index(union_map)

    documents = []
    lexemes: dict[str, dict] = {}
    term_hits: dict[str, dict] = {}
    definition_candidates = []
    structural_units = []
    negation_units = []
    relation_units = []
    posture_units = []
    coined_candidates: dict[str, dict] = {}
    all_occurrences = 0

    for cid, path in DOCS.items():
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        lines = text.splitlines()
        doc_tokens = 0
        nonempty = 0
        numbered_entries = 0
        glossary_mode = False

        for line_no, line in enumerate(lines, 1):
            stripped = line.strip()
            if not stripped:
                continue
            nonempty += 1
            pairs = token_pairs(stripped)
            line_ts = [t for t, _ in pairs]
            line_hits = hits_in_tokens(line_ts, phrase_index)
            doc_tokens += len(line_ts)
            all_occurrences += len(line_ts)

            for t, observed_surface in pairs:
                rec = lexemes.setdefault(t, {"normalized": t, "count": 0, "documents": set(), "first_locator": f"{cid}:L{line_no}", "surface_examples": []})
                rec["count"] += 1
                rec["documents"].add(cid)
                if len(rec["surface_examples"]) < 5 and observed_surface not in rec["surface_examples"]:
                    rec["surface_examples"].append(observed_surface)

            for surface in line_hits:
                rec = term_hits.setdefault(surface, {
                    "normalized_surface": surface,
                    "base_memberships": sorted(base_map.get(surface, set())),
                    "overlay_memberships": sorted(overlay_map.get(surface, set())),
                    "hit_count": 0,
                    "documents": set(),
                    "locators": [],
                })
                rec["hit_count"] += 1
                rec["documents"].add(cid)
                if len(rec["locators"]) < 40:
                    rec["locators"].append(f"{cid}:L{line_no}")

            if "glossary" in stripped.casefold() or "taxonomy" in stripped.casefold() or "field manual" in stripped.casefold():
                glossary_mode = True

            entry = NUMBERED_ENTRY_RE.match(stripped)
            roman = ROMAN_HEADING_RE.match(stripped)
            if entry:
                numbered_entries += 1
                structural_units.append({"source": cid, "line": line_no, "kind": "numbered_entry", "label": entry.group(1), "text": entry.group(2)[:500]})
            elif roman or title_like(stripped):
                # Avoid cataloguing every poetic fragment as structure unless short and distinctive.
                if len(line_ts) <= 18:
                    structural_units.append({"source": cid, "line": line_no, "kind": "section_or_term_heading", "text": stripped[:500]})

            nxt = lines[line_no].strip() if line_no < len(lines) else ""
            # Explicit definitional sentence in one paragraph.
            if DEFINITION_SIGNAL_RE.search(stripped) and len(line_ts) >= 4:
                definition_candidates.append({
                    "source": cid, "line": line_no, "kind": "definition_sentence",
                    "text": stripped[:2000], "covered_surfaces": sorted(line_hits),
                })
            # Glossary label followed by prose definition.
            if title_like(stripped) and nxt and len(tokens(nxt)) >= 4 and (glossary_mode or line_no > 15):
                definition_candidates.append({
                    "source": cid, "line": line_no, "kind": "label_plus_next_line",
                    "term_surface": stripped.rstrip(":"), "definition": nxt[:2000],
                    "normalized": norm(stripped.rstrip(":")),
                    "coverage": {
                        "base": sorted(base_map.get(norm(stripped.rstrip(":")), set())),
                        "overlay": sorted(overlay_map.get(norm(stripped.rstrip(":")), set())),
                    },
                })

            if NEGATION_RE.search(stripped):
                negation_units.append({"source": cid, "line": line_no, "text": stripped[:2000]})
            if RELATION_RE.search(stripped):
                relation_units.append({"source": cid, "line": line_no, "text": stripped[:2000]})
            postures = [name for name, rx in POSTURE_RE.items() if rx.search(stripped)]
            if postures:
                posture_units.append({"source": cid, "line": line_no, "postures": postures, "text": stripped[:1500]})

            # Every distinctive hyphenated/para/meta/non compound is reviewed as a candidate.
            for m in TOKEN_RE.finditer(stripped):
                surface = m.group(0)
                n = norm(surface)
                if ("-" not in surface and "–" not in surface and "—" not in surface and not n.startswith(("para", "meta", "non", "anti", "co"))):
                    continue
                if len(n) < 4 or n in STOPWORDS:
                    continue
                rec = coined_candidates.setdefault(n, {
                    "normalized": n, "surfaces": set(), "count": 0, "documents": set(),
                    "locators": [], "base_coverage": sorted(base_map.get(n, set())),
                    "overlay_coverage": sorted(overlay_map.get(n, set())),
                })
                rec["surfaces"].add(surface)
                rec["count"] += 1
                rec["documents"].add(cid)
                if len(rec["locators"]) < 30:
                    rec["locators"].append(f"{cid}:L{line_no}")

        meta = source_meta[cid]
        documents.append({
            "corpus_id": cid,
            "filename": meta["filename"],
            "analysis_path": str(path.relative_to(ROOT)),
            "manifest_word_count": meta["word_count"],
            "machine_token_count": doc_tokens,
            "manifest_line_count": meta["line_count"],
            "splitlines_count": len(lines),
            "nonempty_line_count": nonempty,
            "numbered_entry_count": numbered_entries,
            "analysis_sha256_expected": meta["analysis_sha256"],
            "analysis_sha256_observed": sha256_bytes(raw),
            "hash_verified": sha256_bytes(raw) == meta["analysis_sha256"],
            "bytes_traversed": len(raw),
        })

    # Assign a transparent machine-audit status to every unique lexeme.
    for t, rec in lexemes.items():
        rec["documents"] = sorted(rec["documents"])
        if t in base_map:
            status = "covered_in_base_surface"
        elif t in overlay_map:
            status = "covered_in_seed_overlay_surface"
        elif t in STOPWORDS or len(t) <= 2:
            status = "ordinary_function_or_short_token"
        elif re.fullmatch(r"\d+", t):
            status = "numeric_token"
        elif t in coined_candidates:
            status = "distinctive_compound_requires_semantic_review"
        else:
            status = "ordinary_or_contextual_lexeme_not_independently_promoted"
        rec["machine_audit_status"] = status

    for rec in term_hits.values():
        rec["documents"] = sorted(rec["documents"])
    for rec in coined_candidates.values():
        rec["surfaces"] = sorted(rec["surfaces"])
        rec["documents"] = sorted(rec["documents"])

    payload = {
        "schema_version": "1.0.0",
        "tranche": "B",
        "scope": ["C05", "C06", "C07", "C08", "C09"],
        "methodological_notice": {
            "exhaustive_machine_traversal": "Every byte, line, regex token, base/overlay surface span, definitional signal, negation signal, relation signal, posture signal, and distinctive compound in C05-C09 was traversed deterministically.",
            "semantic_close_reading": "Human-model close reading is represented by the companion report's cited selections, de-collapses, developmental reconciliations, and adjudicated gap list. Machine inclusion alone does not establish philosophical importance.",
            "non_claim": "The lexeme audit prevents silent lexical omission; it does not claim that every ordinary word is an autonomous technical term or that automated classification exhausts contextual meaning.",
        },
        "coverage": {
            "documents": documents,
            "manifest_word_total": sum(d["manifest_word_count"] for d in documents),
            "machine_token_total": all_occurrences,
            "line_total": sum(d["manifest_line_count"] for d in documents),
            "byte_total": sum(d["bytes_traversed"] for d in documents),
            "all_hashes_verified": all(d["hash_verified"] for d in documents),
            "unique_normalized_lexemes": len(lexemes),
            "matched_base_or_overlay_surfaces": len(term_hits),
            "definition_signal_units": len(definition_candidates),
            "negation_units": len(negation_units),
            "relation_units": len(relation_units),
            "posture_units": len(posture_units),
            "distinctive_compound_candidates": len(coined_candidates),
        },
        "reading_chunks": [],
        "structural_units": structural_units,
        "definition_candidates": definition_candidates,
        "matched_ontology_surfaces": sorted(term_hits.values(), key=lambda x: (-x["hit_count"], x["normalized_surface"])),
        "distinctive_compound_candidates": sorted(coined_candidates.values(), key=lambda x: (-x["count"], x["normalized"])),
        "negation_units": negation_units,
        "relation_units": relation_units,
        "posture_units": posture_units,
        "lexeme_audit": sorted(lexemes.values(), key=lambda x: (-x["count"], x["normalized"])),
    }
    previous_end = {}
    for chunk in [x for x in chunk_manifest["chunks"] if x["tranche"] == "B"]:
        chunk_path = ROOT / chunk["path"]
        raw = chunk_path.read_bytes()
        expected_start = previous_end.get(chunk["corpus_id"], 0) + 1
        rec = dict(chunk)
        rec.update({
            "observed_sha256": sha256_bytes(raw),
            "hash_verified": sha256_bytes(raw) == chunk["sha256"],
            "contiguous_with_previous": chunk["start_line"] == expected_start,
            "bytes_traversed": len(raw),
        })
        previous_end[chunk["corpus_id"]] = chunk["end_line"]
        payload["reading_chunks"].append(rec)
    payload["coverage"]["reading_chunk_count"] = len(payload["reading_chunks"])
    payload["coverage"]["reading_chunk_word_total"] = sum(x["word_count"] for x in payload["reading_chunks"])
    payload["coverage"]["all_reading_chunk_hashes_verified"] = all(x["hash_verified"] for x in payload["reading_chunks"])
    payload["coverage"]["all_reading_chunks_contiguous"] = all(x["contiguous_with_previous"] for x in payload["reading_chunks"])
    if SEMANTIC_ADJUDICATION.exists():
        payload["semantic_adjudication"] = json.loads(SEMANTIC_ADJUDICATION.read_text())
    out = OUT / "tranche_b_machine_inventory.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(out), "coverage": payload["coverage"]}, indent=2))


if __name__ == "__main__":
    main()
