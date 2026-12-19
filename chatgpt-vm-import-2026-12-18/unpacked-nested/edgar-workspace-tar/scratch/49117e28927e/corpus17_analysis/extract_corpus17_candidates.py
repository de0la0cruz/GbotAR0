#!/usr/bin/env python3
"""Recall-oriented terminology and relation-signal extraction for all 17 texts.

This traverses every line of every normalized source. Its output is evidence
for human curation, not an instruction to promote every heading into ontology.
"""

from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "corpus17_analysis" / "corpus17_manifest.json").read_text(encoding="utf-8"))
BASE = json.loads((ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json").read_text(encoding="utf-8"))
OVERLAY = json.loads((ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json").read_text(encoding="utf-8"))
OUT = ROOT / "corpus17_analysis" / "corpus17_term_candidates.json"
RELATIONS_OUT = ROOT / "corpus17_analysis" / "corpus17_relation_signals.json"


SYSTEM_STEMS = re.compile(
    r"(?i)anti[-_ ]?god|notgod|ag:ng|topolog|topologicrat|phenomenolog|rhizom|register|para[- ]?real|paranosi|"
    r"monad|nodal|notal|tokenal|sourceolog|remainder|admissib|entangl|custod|non[- ]?replacement|"
    r"factic|modulat|eventhood|criticality|archive|trace|salience|charge|resonan|projection|introjection|"
    r"outrojection|fourth|fifth|transcenden|encryption|protected context|good conscience|pronotheolog"
)
COINED_STEM = re.compile(
    r"(?i)\b(?:para|meta|rhizom|topologicrat|registerial|monadic|nodal|notal|tokenal|sourceolog|"
    r"pornotheolog|pronotheolog|anamorph|parasubvers|parafact|paranosi|anti[-_ ]?god|notgod|"
    r"virial|demot|dis[- ]?semant|de[- ]?infinit|outroject)[\w’'\-/|:]*\b"
)


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[\\|/*_`“”‘’\"'•]+", " ", value)
    value = re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}")
    return value.casefold()


def clean(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = re.sub(r"^\s*(?:\\?\|/|/\\?\||•|[-—–]+)\s*", "", value)
    value = re.sub(r"\s*(?:\\?\|/|/\\?\|)\s*$", "", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value.strip(" *`_—–-.:;")


def word_count(value: str) -> int:
    return len(re.findall(r"[^\W_]+(?:[’'\-][^\W_]+)*|\d+(?:[.,]\d+)*", value, re.UNICODE))


def plausible(value: str, max_words: int = 18) -> bool:
    if not 2 <= len(value) <= 180 or not 1 <= word_count(value) <= max_words:
        return False
    if not re.search(r"[A-Za-zÀ-ÖØ-öø-ÿΑ-Ωα-ω]", value):
        return False
    if value.count(",") > 4 or value.endswith(("?", "!")):
        return False
    return True


coverage: dict[str, set[str]] = defaultdict(set)


def mark(value: str, layer: str) -> None:
    key = normalize(value)
    if key:
        coverage[key].add(layer)


for category, terms in BASE["categories"].items():
    for term in terms:
        mark(term, f"base_category:{category}")
for term in BASE.get("explicitly_defined_terms", []):
    mark(term, "base_explicit_definition")
for term in BASE.get("corpus_named_phrases_and_headings", []):
    mark(term, "base_named_phrase")
for canonical, aliases in BASE.get("canonical_alias_map", {}).items():
    mark(canonical, "base_alias_canonical")
    for alias in aliases:
        mark(alias, f"base_alias_of:{canonical}")
for item in OVERLAY["authoritative_terms"]:
    mark(item["canonical_term"], f"seed_authoritative:{item['canonicality']}")
    for surface in item["surface_variants"]:
        mark(surface, f"seed_authoritative_surface:{item['id']}")
for item in OVERLAY["source_named_surfaces"]:
    mark(item["surface"], f"seed_source_named:{item['search_status']}")


candidates: dict[str, dict] = {}
relation_signals: list[dict] = []


def add_candidate(term: str, *, corpus_id: str, filename: str, line: int, signal: str, context: str, definition: str = "") -> None:
    term = clean(term)
    if not plausible(term):
        return
    key = normalize(term)
    if not key:
        return
    record = candidates.setdefault(
        key,
        {
            "normalized": key,
            "preferred_surface": term,
            "surfaces": set(),
            "signals": set(),
            "occurrences": [],
            "existing_coverage": sorted(coverage.get(key, set())),
        },
    )
    record["surfaces"].add(term)
    record["signals"].add(signal)
    if len(record["occurrences"]) < 40:
        record["occurrences"].append(
            {
                "corpus_id": corpus_id,
                "source": filename,
                "line": line,
                "signal": signal,
                "context": clean(context)[:900],
                "definition_lead": clean(definition)[:900],
            }
        )


def next_nonempty(lines: list[str], start: int, limit: int = 6) -> tuple[int, str]:
    for index in range(start, min(len(lines), start + limit)):
        if lines[index].strip():
            return index, lines[index].strip()
    return start, ""


def previous_nonempty(lines: list[str], start: int, limit: int = 6) -> tuple[int, str]:
    for index in range(start, max(-1, start - limit), -1):
        if lines[index].strip():
            return index, lines[index].strip()
    return start, ""


META_FIELD = re.compile(
    r"^(?:Definition|Formula|Function|Register|Role|Topologicratic Role|Operational Role|Operational Use|"
    r"Guardrail|Correction|Pitfall|Danger|Use|Meaning|Example|Note|Rank|Status|Type|Scope|Evidence|Contextual Use)\s*:",
    re.I,
)


def nearest_preceding_label(lines: list[str], start: int, limit: int = 12) -> tuple[int, str]:
    """Find the term label preceding a run of Register/Definition/etc fields."""
    for index in range(start, max(-1, start - limit), -1):
        value = lines[index].strip()
        if not value:
            continue
        if META_FIELD.match(clean(value)):
            continue
        value = re.sub(r"^\s*(?:\d{1,4}|[IVXLCDM]{1,10})[.)]\s+", "", value)
        return index, value
    return start, ""


for source in MANIFEST["sources"]:
    corpus_id = source["corpus_id"]
    filename = source["filename"]
    path = ROOT / source["analysis_path"]
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    for index, raw in enumerate(lines):
        stripped = raw.strip()
        if not stripped:
            continue
        current = clean(stripped)
        prev_index, prev = previous_nonempty(lines, index - 1)
        next_index, nxt = next_nonempty(lines, index + 1)
        context = " ".join(part for part in (prev, stripped, nxt) if part)

        # Inline numbered or Roman-numeral title/glossary entry.
        match = re.match(r"^\s*(?:\d{1,4}|[IVXLCDM]{1,10})[.)]\s+(.{2,180}?)\s*$", stripped)
        if match:
            add_candidate(match.group(1), corpus_id=corpus_id, filename=filename, line=index + 1, signal="numbered_or_roman_label", context=context, definition=nxt)

        # A bare sequence number followed by a short title/term.
        if re.fullmatch(r"\s*\d{1,4}[.)]?\s*", stripped) and plausible(clean(nxt), 16) and not clean(nxt).endswith(("?", "!", ".")):
            after_index, after_next = next_nonempty(lines, next_index + 1)
            next_words = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ][\w’'\-/]*", clean(nxt))
            next_title_ratio = sum(word[:1].isupper() for word in next_words) / max(1, len(next_words))
            if SYSTEM_STEMS.search(nxt) or next_title_ratio >= 0.6 or META_FIELD.match(clean(after_next)):
                add_candidate(nxt, corpus_id=corpus_id, filename=filename, line=next_index + 1, signal="post_number_label", context=" ".join((context, after_next)))

        # Explicit Definition:/Formula:/Register: blocks attach to the closest
        # preceding compact label, not to the generic field name itself.
        field = re.match(r"^(Definition|Formula|Function|Register|Role|Guardrail|Correction|Pitfall|Use|Meaning)\s*:\s*(.+)$", current, re.I)
        label_index, prev_term = nearest_preceding_label(lines, index - 1)
        if field and plausible(clean(prev_term), 16):
            add_candidate(prev_term, corpus_id=corpus_id, filename=filename, line=label_index + 1, signal=f"preceding_{field.group(1).casefold()}_field", context=context, definition=field.group(2))

        # Labeled definition or law before a colon.
        colon = re.match(r"^(.{2,140}?)\s*:\s+(.+)$", current)
        if colon and plausible(colon.group(1), 14) and (colon.group(1)[0].isupper() or SYSTEM_STEMS.search(colon.group(1))):
            if colon.group(1).casefold() not in {"definition", "formula", "function", "register", "role", "guardrail", "correction", "pitfall", "use", "meaning", "example", "note"}:
                add_candidate(colon.group(1), corpus_id=corpus_id, filename=filename, line=index + 1, signal="labeled_colon", context=context, definition=colon.group(2))

        # Direct definitional predication; conservative subject length.
        definition_match = re.match(
            r"^(?:The\s+)?(.{2,110}?)\s+(is|means|names|refers to|designates|describes|marks|denotes|signifies|governs)\s+(.+)$",
            current,
            re.I,
        )
        if definition_match and plausible(definition_match.group(1), 9):
            subject = definition_match.group(1)
            subject_words = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ][\w’'\-/]*", subject)
            subject_title_ratio = sum(word[:1].isupper() for word in subject_words) / max(1, len(subject_words))
            stop_subject = re.match(r"(?i)^(?:a|an|and|but|because|if|in other words|it|one|something|that|the question|there|this|what|where|which)\b", subject)
            if SYSTEM_STEMS.search(subject) or (subject_title_ratio >= 0.6 and not stop_subject):
                add_candidate(subject, corpus_id=corpus_id, filename=filename, line=index + 1, signal="definition_predication", context=context, definition=definition_match.group(3))

        # Equational or dash glosses.
        equation = re.match(r"^(.{2,110}?)\s*(?::=|=>|=|—)\s*(.+)$", current)
        if equation and plausible(equation.group(1), 12) and (SYSTEM_STEMS.search(equation.group(1)) or equation.group(1)[:1].isupper()):
            add_candidate(equation.group(1), corpus_id=corpus_id, filename=filename, line=index + 1, signal="equational_or_dash_gloss", context=context, definition=equation.group(2))

        # Compact source headings: bounded by a blank line and either title
        # morphology or system-specific vocabulary.
        blank_before = index == 0 or not lines[index - 1].strip()
        blank_after = index + 1 >= len(lines) or not lines[index + 1].strip()
        title_words = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ][\w’'\-/]*", current)
        title_ratio = sum(word[:1].isupper() for word in title_words) / max(1, len(title_words))
        if blank_before and blank_after and plausible(current, 16) and not current.endswith((".", "?", "!", ",")):
            if SYSTEM_STEMS.search(current) or title_ratio >= 0.55:
                add_candidate(current, corpus_id=corpus_id, filename=filename, line=index + 1, signal="bounded_heading", context=context, definition=nxt)

        # Every coined lexeme is indexed even when it appears only inside prose.
        for coined in COINED_STEM.findall(current):
            if plausible(coined, 4):
                add_candidate(coined, corpus_id=corpus_id, filename=filename, line=index + 1, signal="coined_lexeme", context=context)

        # Sentences that state a distinction, correction, non-identity, causal
        # limit, recursion, or sequence are retained verbatim for relation audit.
        if re.search(
            r"(?i)\b(?:not|never|cannot|must not|does not|isn't|is not|distinct|different|rather than|"
            r"mistake|correction|supersed|replac|substitut|without|only if|unless|returns?|recurs?|"
            r"recursive|sequence|precedes|follows|leads to|results? in|causes?|conditions?|governs?)\b|→|=>|:=",
            current,
        ):
            relation_signals.append(
                {
                    "corpus_id": corpus_id,
                    "source": filename,
                    "line": index + 1,
                    "text": current[:2400],
                    "signal_types": sorted(
                        label
                        for label, pattern in {
                            "negation_or_nonidentity": r"(?i)\b(?:not|never|cannot|must not|does not|isn't|is not|distinct|different|rather than)\b",
                            "correction_or_development": r"(?i)\b(?:mistake|correction|supersed|corrected|formerly|earlier|later)\b",
                            "replacement_or_substitution": r"(?i)\b(?:replac|substitut)\w*\b",
                            "condition_or_limit": r"(?i)\b(?:without|only if|unless|condition|govern)\w*\b",
                            "recursion_or_return": r"(?i)\b(?:return|recurs|recursive|again)\w*\b",
                            "sequence_or_causality": r"(?i)\b(?:sequence|precedes|follows|leads to|results? in|causes?)\b|→|=>|:=",
                        }.items()
                        if re.search(pattern, current)
                    ),
                }
            )


signal_authority = {
    "preceding_definition_field": 6,
    "preceding_formula_field": 6,
    "numbered_or_roman_label": 5,
    "post_number_label": 5,
    "definition_predication": 4,
    "labeled_colon": 4,
    "equational_or_dash_gloss": 4,
    "bounded_heading": 2,
    "coined_lexeme": 1,
}

records = []
for record in candidates.values():
    record["surfaces"] = sorted(record["surfaces"], key=lambda value: (-len(value), value.casefold()))
    record["signals"] = sorted(record["signals"])
    record["document_ids"] = sorted({item["corpus_id"] for item in record["occurrences"]})
    record["document_count"] = len(record["document_ids"])
    record["max_signal_authority"] = max(signal_authority.get(signal, 1) for signal in record["signals"])
    record["coverage_status"] = "covered_exact" if record["existing_coverage"] else "uncovered_exact_candidate"
    records.append(record)

records.sort(
    key=lambda item: (
        item["coverage_status"] != "uncovered_exact_candidate",
        -item["max_signal_authority"],
        -item["document_count"],
        item["normalized"],
    )
)

OUT.write_text(
    json.dumps(
        {
            "description": "Whole-corpus recall candidates; every source line traversed; human promotion review required.",
            "source_documents": len(MANIFEST["sources"]),
            "source_word_count": MANIFEST["totals"]["word_count"],
            "candidate_count": len(records),
            "uncovered_exact_candidate_count": sum(not item["existing_coverage"] for item in records),
            "signal_breakdown": dict(sorted(Counter(signal for item in records for signal in item["signals"]).items())),
            "candidates": records,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)

RELATIONS_OUT.write_text(
    json.dumps(
        {
            "description": "Complete line-level relation/correction/recursion signal index; contextual evidence, not pre-parsed truth.",
            "signal_count": len(relation_signals),
            "signal_type_breakdown": dict(sorted(Counter(label for item in relation_signals for label in item["signal_types"]).items())),
            "signals": relation_signals,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)

print(OUT)
print(RELATIONS_OUT)
print(json.dumps({"candidates": len(records), "uncovered": sum(not item["existing_coverage"] for item in records), "relation_signals": len(relation_signals)}, indent=2))
