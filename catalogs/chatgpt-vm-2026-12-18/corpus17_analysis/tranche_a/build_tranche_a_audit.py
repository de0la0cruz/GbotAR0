#!/usr/bin/env python3
"""Exhaustive text traversal and terminology inventory for corpus C01-C04.

This is deliberately recall-oriented.  It traverses every Unicode character,
newline-delimited source line, sentence-like span, and token in the tranche;
then separates self-designated glossary terms from inferred terminology.  It
does not claim that automated extraction is equivalent to semantic close
reading, so the companion report records the selections that were reviewed in
context.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "corpus17_analysis" / "tranche_a"
BASE_PATH = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
OVERLAY_PATH = ROOT / "AGNG_Seed_Corpus_Terminology_Addendum.v1.json"
MANIFEST_PATH = ROOT / "corpus17_analysis" / "corpus17_manifest.json"
READING_TRANCHE_MANIFEST = ROOT / "corpus17_analysis/reading_tranches/reading_tranche_manifest.json"

SOURCES = [
    ("C01", ROOT / "corpus17_analysis/extracted/AntiGod_v1_seed.txt"),
    ("C02", ROOT / "corpus17_analysis/extracted/AntiGod_v2_seed.txt"),
    ("C03", ROOT / "corpus17_analysis/extracted/NotGod_v1_seed.txt"),
    ("C04", ROOT / "corpus17_analysis/extracted/NotGod_v2_seed.txt"),
]

WORD_RE = re.compile(
    r"(?<![^\W_])\d+(?:[.,]\d+)+(?![^\W_])|[^\W_]+(?:[’'\-][^\W_]+)*",
    re.UNICODE,
)
NUMBERED_RE = re.compile(r"^\s*(\d{1,4})\.\s+(.{2,180}?)\s*$")
ROMAN_SECTION_RE = re.compile(r"^\s*([IVXLCDM]{1,10})\.\s+(.{2,180}?)\s*$")
PART_RE = re.compile(r"^\s*(Part|Segment|Tier|Batch|Appendix)\s+(.{1,180}?)\s*$", re.I)
SUBSECTION_RE = re.compile(r"^\s*(\d{1,2}\.\d{1,2})\s+(.{2,180}?)\s*$")
DEF_LABEL_RE = re.compile(r"^(?:Glossary definition|Definition|Formal definition|Operational definition)\s*:\s*(.+)$", re.I)

COPULA_PATTERNS = [
    re.compile(r"^(.{2,120}?)\s+(?:is|are)\s+(?:therefore\s+)?(.{3,420})$", re.I),
    re.compile(r"^(.{2,120}?)\s+(?:means|names|denotes|refers to|defines|designates)\s+(.{3,420})$", re.I),
    re.compile(r"^(?:By|The term)\s+(.{2,100}?),?\s+(?:I|we)\s+(?:mean|name|denote|designate)\s+(.{3,420})$", re.I),
]

STOP_LHS = {
    "i", "it", "this", "that", "there", "he", "she", "we", "they", "you", "what", "who",
    "something", "anything", "nothing", "everything", "one", "the thing", "the fact", "the point",
    "here", "now", "today", "tomorrow", "yesterday", "because", "and", "but", "so", "which",
}

SYSTEM_ANCHOR_RE = re.compile(
    r"(?:topolog|rhizom|para[- ]?real|notgod|antigod|sir aging|monad|nodal|field|register|"
    r"invariant|modulat|critical|eventhood|archive|trace|remainder|recoverab|encrypt|entangl|"
    r"protected|custod|salien|attention|memory|charge|resonan|factic|phenomenolog|post[- ]?the|"
    r"pronotheolog|virial|fatherhood|horizon|boundary|relation|structure|occurrence|aftermath)",
    re.I,
)

# These findings are the result of contextual review after the recall-oriented
# extraction pass.  They are deliberately few, source-located, and action-
# typed; the 2,153-record term inventory remains the exhaustive candidate bed.
CURATED_FINDINGS = [
    {
        "id": "A-F01",
        "action": "essential_update",
        "subject": "sense-bearing relation graph",
        "finding": "The updated library is lexically broad but its 25 unprovenanced string-to-string edges do not represent the source's rhizomic architecture. Tranche A alone contains 880 relation/recursion-bearing passages.",
        "locators": ["C02:L477-L489", "C02:L590-L606", "C02:L1192-L1205", "C02:L3872-L3900"],
        "required_model": "Add a versioned edge overlay keyed to term/sense IDs with relation type, direction, source locator, posture, scope, confidence, and recursive-cycle membership; do not convert every detected verb into an edge.",
    },
    {
        "id": "A-F02",
        "action": "essential_update",
        "subject": "negative and de-collapse graph",
        "finding": "Twenty high-level corrections do useful work, but they cannot carry the 576 tranche-A passages that explicitly deny identity, proof, reduction, synonymy, or jurisdiction.",
        "locators": ["C02:L612-L624", "C02:L820-L824", "C02:L1207-L1214", "C02:L3176-L3184"],
        "required_model": "Create typed `not_identical_to`, `does_not_prove`, `not_reducible_to`, `not_action_governing`, and `source_version_conflict` edges. Keep negative propositions out of ordinary alias expansion.",
    },
    {
        "id": "A-F03",
        "action": "essential_update",
        "subject": "surface coverage versus sense coverage",
        "finding": "An exact term already present in the base can still lack its seed-specific definitions and conflicts. Fatherhood is the clearest case: its surface is in the base, but 26 tranche-A definitional contexts are absent from the seed overlay.",
        "locators": ["C01:L3887", "C01:L4113", "C02:L2913", "C02:L3178-L3183", "C02:L4171-L4172", "C03:L1094"],
        "required_model": "Audit base-only surfaces for unmerged source senses. Base membership must not be treated as semantic completion.",
    },
    {
        "id": "A-F04",
        "action": "essential_update",
        "subject": "fatherhood developmental sense stack",
        "finding": "The early formulation treats fatherhood as a necessary relational modality of being-with an innocent and denies that it is ontologically an identity, role, biology, or bare fact. Later formulations call it a historically stabilized, layered role-topology with a minimal responsibility-bearing paternal kernel. These are developmental senses, not one flat definition.",
        "locators": ["C03:L1094", "C01:L3887", "C01:L4113", "C02:L2915-L3012", "C02:L4171-L4172"],
        "required_model": "Preserve early anti-reductive and later role-kernel senses with `develops_into`, `qualifies`, and `not_reducible_to` relations. Do not overwrite either source state.",
    },
    {
        "id": "A-F05",
        "action": "essential_update",
        "subject": "custody architecture",
        "finding": "The terms Custody, Treasure, Custodian, Office, Restricted Access, Non-Use, Counterfeit Custodianship, and Society as Network of Custodial Offices exist, but their constitutive relations are under-modeled.",
        "locators": ["C04:L731-L733", "C04:L747-L783", "C04:L803-L820"],
        "required_model": "Encode: custody != ownership; custodian holds office rather than treasure; office != identity; treasure is vulnerable value; access and deferral gate use; non-use != neglect; sacrifice is proportion-bounded; fruits of office != predation; optical legibility enables counterfeit custody; the triad may imply a source-versioned fourth setter-up; custody is constitutive/emergent rather than an exhaustive essence.",
    },
    {
        "id": "A-F06",
        "action": "essential_update",
        "subject": "validation architecture",
        "finding": "A sustained source-defined account of validation, validation-of-validation, invalidation, anti-validation, and performed validation is not represented in either library as terminology or relations.",
        "locators": ["C03:L1208", "C03:L1224"],
        "required_model": "Add low-to-medium-weight operational terms and edges: validation does not establish fact; validation must itself be checked; anti-validation can masquerade as validation; uncertainty requires corroboration and discretion; atmosphere must not write conduct.",
    },
    {
        "id": "A-F07",
        "action": "essential_update",
        "subject": "fact optics narrative triad",
        "finding": "The source explicitly separates fact, optics, and narrative and warns that validation can differ across those registers. This is more precise than a generic factual/symbolic split.",
        "locators": ["C03:L1224"],
        "required_model": "Add a non-exclusive analytical triad with separate evidence and authority behavior. Optics is public legibility, not evidence; narrative is interpretive organization, not fact; fact requires corroboration.",
    },
    {
        "id": "A-F08",
        "action": "essential_update",
        "subject": "atmosphere occurrence eventhood aftermath de-collapse",
        "finding": "The source insists that an atmosphere is not an event, can carry the memory of an event, and should be held as perspective rather than converted into occurrence. The formal syllabus separately defines occurrence, event regime, and aftermath.",
        "locators": ["C03:L1589-L1614", "C02:L1296-L1347", "C02:L1563-L1571"],
        "required_model": "Add typed distinctions among atmosphere/climate, occurrence, formal eventhood, and aftermath. Atmosphere may disclose modulation without proving an event.",
    },
    {
        "id": "A-F09",
        "action": "essential_update",
        "subject": "register versus category",
        "finding": "An explicit seed distinction says category concerns formation/essence while register concerns phenomenal or epiphenomenal modulation; a category may bear multiple registers.",
        "locators": ["C04:L1003-L1008"],
        "required_model": "Do not use regex category and phenomenological register as synonyms. Encode `category may_bear_many register`; treat the metaphysical language as source posture, not current ontology.",
    },
    {
        "id": "A-F10",
        "action": "essential_update",
        "subject": "early dynamic topology versus later invariant grammar",
        "finding": "C04 experimentally calls topology a dynamic, relational, metaphor-generating structure. C01-C02 later restrict literal topology to invariant relational grammar under a specified transformation regime and separate ordinary modulation from eventhood.",
        "locators": ["C04:L641", "C04:L665-L687", "C04:L699", "C02:L538-L568", "C02:L810-L855"],
        "required_model": "Preserve C04 as proto-topologic/phenomenological-metaphorical usage; make C01-C02 the controlling literal gate. Do not silently normalize the historical source wording.",
    },
    {
        "id": "A-F11",
        "action": "essential_update",
        "subject": "charge namespaces",
        "finding": "The corpus has at least three non-identical charge families: formal topologicratic charge/invariant jump, phenomenological affective or salience-derived charge, and symbolic/social/erotic/sacred charge. A generic `charge` edge invites collapse.",
        "locators": ["C02:L1072-L1084", "C02:L3263-L3273", "C01:L92-L98"],
        "required_model": "Namespace charge by sense. Only formal charge belongs in the event tuple; phenomenological charge follows attention/salience; symbolic charge is not formal charge without invariant change.",
    },
    {
        "id": "A-F12",
        "action": "essential_update",
        "subject": "rhizome family de-collapse",
        "finding": "The base aliases rhizombic, rhizomic, and rhizomatic. The sources use them with overlapping but non-identical genealogical and stylistic force, and define `Rhizombism` ironically as the philosophy of zombies.",
        "locators": ["C03:L935", "C04:L1032-L1038"],
        "required_model": "Retain query expansion but stop canonical identity collapse: `rhizome` root concept; `rhizomatic` established/genealogical adjective; `rhizomic` corpus functional adjective; `rhizombic` signature stylization; `Rhizombism` ironic source-local counter-definition.",
    },
    {
        "id": "A-F13",
        "action": "essential_update",
        "subject": "monadic access versus relational reality",
        "finding": "C04 describes what lies outside a monad as only virtually available to that monad, while C01-C02 develop relational realism in which relations become real through stabilized consequence, recognition, and responsibility.",
        "locators": ["C04:L1070-L1080", "C02:L2705-L2720", "C01:L4112-L4113"],
        "required_model": "Reconcile as epistemic non-possession rather than ontological isolation: another context is never fully possessed from within, yet a relation may be real and consequential.",
    },
    {
        "id": "A-F14",
        "action": "essential_update",
        "subject": "vicarious and proxy relations",
        "finding": "Vicarious Relationship receives an explicit prose definition as a virtual relation lived through another person or proxy, with potentially real stakes. It appears only as a source-named surface, not an authoritative source-local sense.",
        "locators": ["C04:L1074-L1078"],
        "required_model": "Promote as a source-local defined relation; connect proxy agent, virtual relation, meta-virtual access, substitution, and real consequence. Do not equate proxy access with possession of another context.",
    },
    {
        "id": "A-F15",
        "action": "essential_update",
        "subject": "recursion versus iteration",
        "finding": "The seed distinguishes recursive generativity of new contexts from iterative repetition of a rule with new information. The current library contains recursion vocabulary but no controlling de-collapse.",
        "locators": ["C04:L707", "C03:L1538", "C02:L1379-L1394"],
        "required_model": "Encode iteration as repetition within a grammar and recursion as output/aftermath re-entering as a condition of the next context or regime.",
    },
    {
        "id": "A-F16",
        "action": "essential_update",
        "subject": "voice and authorship posture inside a source file",
        "finding": "A document can contain authorial notes, transcription, quotations, translations, model-generated analysis, and editorial glossary synthesis. File-level provenance alone falsely gives every passage one voice and authority.",
        "locators": ["C03:L7", "C03:L881-L883", "C03:L935", "C04:L970-L971"],
        "required_model": "Add passage-level `voice_provenance`: authorial_transcription, quoted_third_party, cited_external, translation_or_parallel_restatement, model_generated_or_assisted, editorial_glossary, indeterminate. Keep it independent of truth posture.",
    },
    {
        "id": "A-F17",
        "action": "low_weight_addition",
        "subject": "source and derivative intelligence",
        "finding": "C03 contrasts source-intelligence with derivative-intelligence and frames AI as an interocular that broadens context-horizon and decentered perspectival bandwidth.",
        "locators": ["C03:L87", "C03:L1057"],
        "required_model": "Add source-local terms with non-replacement guardrails: derivative capability does not contain or replace the living source; broadened context does not grant authority or omniscience.",
    },
    {
        "id": "A-F18",
        "action": "low_weight_addition",
        "subject": "phenomenological lived present",
        "finding": "The source defines a phenomenological lived present as structured experience that does not belong to one. This is a valuable anti-possession formula but conflicts with ordinary and Husserlian terminology if universalized.",
        "locators": ["C03:L1695-L1698"],
        "required_model": "Retain as source-local phenomenological proposition with indeterminate/metaphorical posture; link to non-possession and field disclosure, not to shared-mind ontology.",
    },
    {
        "id": "A-F19",
        "action": "low_weight_addition",
        "subject": "resonance derivation",
        "finding": "C03 distinguishes a source sound/event from multiple refracted resonances and says derived resonances carry only partial aspects of the originating instance.",
        "locators": ["C03:L1685"],
        "required_model": "Add an optional edge pattern `source event -> sound -> refraction -> plural resonance -> partial trace`; guard against treating resonance as mutuality or source identity.",
    },
    {
        "id": "A-F20",
        "action": "preserve_existing",
        "subject": "para-real operational authority",
        "finding": "The updated library correctly makes para-real language phenomenological/hypothetical and non-action-governing. C01-C02 repeatedly require factual reconstruction and real-register priority.",
        "locators": ["C01:L1293-L1318", "C01:L1393-L1465", "C02:L402-L433"],
        "required_model": "No conceptual reversal. Preserve source-local intensity while retaining zero operational authority and real-world consequence checks.",
    },
    {
        "id": "A-F21",
        "action": "preserve_existing",
        "subject": "protected context and protected element",
        "finding": "The existing de-collapse is faithful: setting, constrained object/substance, stabilizing role, and protected horizon must not be aliases.",
        "locators": ["C02:L23-L49", "C02:L91-L103", "C02:L435-L455", "C02:L3233-L3261"],
        "required_model": "Preserve the distinction and retain real-register handling as action-governing.",
    },
    {
        "id": "A-F22",
        "action": "preserve_existing",
        "subject": "literal topology gate",
        "finding": "The overlay's requirement for structure, equivalence/admissible deformation, invariants, transformation, and detectable before/after difference accurately synthesizes C01-C02.",
        "locators": ["C01:L2443-L2497", "C02:L538-L568", "C02:L984-L1190"],
        "required_model": "Keep the gate. Add historical/metaphorical source senses around it rather than weakening it.",
    },
]

NEGATION_RE = re.compile(
    r"\b(?:is not|are not|does not|do not|cannot|can not|must not|may not|should not|"
    r"not synonymous|not reducible|not identical|not equivalent|never|no proof|zero operational authority|"
    r"distinguish(?:ed)? from|must be distinguished|do not collapse|without establishing)\b|≠",
    re.I,
)
EDGE_RE = re.compile(
    r"(?:→|<-|->|\b(?:becomes?|precedes?|requires?|conditions?|produces?|stabilizes?|preserves?|"
    r"survives?|rewrites?|connects? to|links? to|depends? on|constrains?|governs?|transforms? into|"
    r"gives rise to|results? in|yields?|carries?|alters?|modulates?|narrows?|opens?|closes?)\b)",
    re.I,
)


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.translate(str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-"}))
    value = re.sub(r"[*_`“”‘’\"']", "", value)
    value = re.sub(r"\s+", " ", value).strip(" .:;,-()[]{}•")
    return value.casefold()


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sentence_spans(line: str):
    """Yield sentence-like spans without changing source-line coordinates."""
    start = 0
    # Include semicolon-delimited formal clauses because many glossary chains
    # occur in one transcription paragraph.
    for match in re.finditer(r"(?<=[.!?;])\s+(?=[A-Z0-9*“\"'‘(])", line):
        end = match.start()
        if line[start:end].strip():
            yield start, end, line[start:end].strip()
        start = match.end()
    if line[start:].strip():
        yield start, len(line), line[start:].strip()


def base_surfaces(data: dict) -> dict[str, list[str]]:
    out: dict[str, list[str]] = defaultdict(list)
    for category, terms in data.get("categories", {}).items():
        for term in terms:
            out[normalize(term)].append(f"category:{category}")
    for field in ("explicitly_defined_terms", "corpus_named_phrases_and_headings"):
        for term in data.get(field, []):
            out[normalize(term)].append(field)
    for canonical, aliases in data.get("canonical_alias_map", {}).items():
        out[normalize(canonical)].append("canonical_alias")
        for alias in aliases:
            out[normalize(alias)].append(f"alias_of:{canonical}")
    return {k: sorted(set(v)) for k, v in out.items() if k}


def overlay_surfaces(data: dict) -> dict[str, list[str]]:
    out: dict[str, list[str]] = defaultdict(list)
    for rec in data.get("authoritative_terms", []):
        vals = [rec.get("canonical_term", ""), *rec.get("surface_variants", [])]
        for term in vals:
            if term:
                out[normalize(term)].append(f"authoritative:{rec.get('id', '')}")
    for rec in data.get("source_named_surfaces", []):
        surface = rec.get("surface", "")
        if surface:
            out[normalize(surface)].append("source_named_surface")
    return {k: sorted(set(v)) for k, v in out.items() if k}


def clean_term(term: str) -> str:
    term = re.sub(r"^[*•\-–—\s]+|[*•\-–—\s]+$", "", term)
    term = re.sub(r"\s+", " ", term).strip()
    return term


def plausible_term(term: str, *, inferred: bool = False) -> bool:
    term = clean_term(term)
    words = WORD_RE.findall(term)
    if not (1 <= len(words) <= (12 if inferred else 24)):
        return False
    norm = normalize(term)
    if not norm or norm in STOP_LHS or len(norm) < 3 or len(term) > 180:
        return False
    if re.match(r"^(?:the|a|an|this|that|these|those|my|your|our|his|her|their)\s+$", norm):
        return False
    if inferred and not SYSTEM_ANCHOR_RE.search(term):
        return False
    return True


def roles_for(term: str, contexts: list[str], authority: set[str]) -> list[str]:
    hay = " ".join([term, *contexts]).casefold()
    roles: set[str] = set()
    if any(a.startswith("explicit") or a == "glossary_definition_label" for a in authority):
        roles.add("explicit_defined_term")
    if re.search(r"\b(?:relation|structure|space|field|context|monad|point|place|boundary)\b", hay):
        roles.add("primitive_or_relational_unit")
    if re.search(r"modulat|nodaliz|renodaliz|encrypt|defer|differentiat|transform|transition|event|critical|operator|demot|cooling|narrowing|custody", hay):
        roles.add("operator_or_process")
    if re.search(r"charge|power|cost|resistance|efficien|trace|archive|remainder|aftermath|entangl|resonan|salien", hay):
        roles.add("derived_state_or_effect")
    if re.search(r"guardrail|not |no |zero operational|factic|evidence|proof|reality[- ]test|demotion|check|discipline|humility", hay):
        roles.add("guardrail_or_epistemic_control")
    if re.search(r"para[- ]?real|real register|mixed register|symbolic|subjunctive|poetic|metaphor|phenomenolog", hay):
        roles.add("referent_or_posture_marker")
    if re.search(r"father|child|care|custod|protected|responsib|ethic|conduct|public|consent", hay):
        roles.add("ethical_social_or_custodial")
    if re.search(r"topolog|homolog|cohomolog|morse|cobord|surgery|bifurcat|entropy|quantum|holograph|ads/cft|tensor|cosmolog|black hole|virial", hay):
        roles.add("formal_or_borrowed_domain")
    if re.search(r"attention|memory|forget|recall|affect|desire|experience|appearance|availability|awareness|intuition", hay):
        roles.add("phenomenological_observable_or_access")
    if re.search(r"notgod|antigod|sir aging|topologicracy|topologicratics|pronotheolog", hay):
        roles.add("system_name_or_operator")
    if not roles:
        roles.add("source_local_candidate")
    return sorted(roles)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest_by_id = {r["corpus_id"]: r for r in manifest["sources"]}
    base = json.loads(BASE_PATH.read_text(encoding="utf-8"))
    overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
    base_map = base_surfaces(base)
    overlay_map = overlay_surfaces(overlay)

    reading_chunks = []
    if READING_TRANCHE_MANIFEST.is_file():
        reading_manifest = json.loads(READING_TRANCHE_MANIFEST.read_text(encoding="utf-8"))
        for chunk in reading_manifest.get("chunks", []):
            if chunk.get("tranche") != "A":
                continue
            chunk_path = ROOT / chunk["path"]
            reading_chunks.append({
                **chunk,
                "exists": chunk_path.is_file(),
                "sha256_verified": chunk_path.is_file() and sha256(chunk_path.read_bytes()) == chunk["sha256"],
            })

    term_acc: dict[str, dict] = {}
    structural: list[dict] = []
    negations: list[dict] = []
    edges: list[dict] = []
    exact_coverage: list[dict] = []
    token_counts: Counter[str] = Counter()
    token_first: dict[str, dict] = {}
    file_coverage: list[dict] = []

    def add_term(term: str, cid: str, line: int, char_start: int, context: str, authority: str, definition: str = ""):
        term = clean_term(term)
        if not plausible_term(term, inferred=authority.startswith("inferred")):
            return
        key = normalize(term)
        rec = term_acc.setdefault(key, {
            "normalized": key,
            "preferred_surface": term,
            "surface_variants": [],
            "authorities": [],
            "definitions_or_contexts": [],
            "locators": [],
        })
        if term not in rec["surface_variants"]:
            rec["surface_variants"].append(term)
        if authority not in rec["authorities"]:
            rec["authorities"].append(authority)
        loc = {"source": cid, "line": line, "char_start": char_start}
        if loc not in rec["locators"]:
            rec["locators"].append(loc)
        item = {"source": cid, "line": line, "text": (definition or context)[:900], "authority": authority}
        if item not in rec["definitions_or_contexts"]:
            rec["definitions_or_contexts"].append(item)

    for cid, path in SOURCES:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        # Use newline only; Python splitlines() would treat embedded Unicode
        # separators as lines and destroy the manifest's stable coordinates.
        lines = text.split("\n")
        if text.endswith("\n"):
            lines = lines[:-1]
        record = manifest_by_id[cid]
        file_coverage.append({
            "source": cid,
            "filename": record["filename"],
            "analysis_path": record["analysis_path"],
            "manifest_word_count": record["word_count"],
            "newline_line_count": record["line_count"],
            "bytes": len(raw),
            "sha256": sha256(raw),
            "characters_traversed": len(text),
            "tokens_traversed": len(WORD_RE.findall(text)),
            "nonempty_lines_traversed": sum(bool(x.strip()) for x in lines),
        })

        # Token-level traversal provides an auditable floor: every token is
        # counted even if it is not elevated to domain terminology.
        for line_no, line in enumerate(lines, 1):
            for match in WORD_RE.finditer(line):
                tok = normalize(match.group(0))
                token_counts[tok] += 1
                token_first.setdefault(tok, {"source": cid, "line": line_no, "char_start": match.start()})

        # Structural and explicit glossary traversal.
        nonblank_indexes = [i for i, line in enumerate(lines) if line.strip()]
        pos_by_index = {idx: p for p, idx in enumerate(nonblank_indexes)}
        current_section = ""
        for idx, line in enumerate(lines):
            stripped = line.strip()
            if not stripped:
                continue
            m_num = NUMBERED_RE.match(stripped)
            m_roman = ROMAN_SECTION_RE.match(stripped)
            m_part = PART_RE.match(stripped)
            m_sub = SUBSECTION_RE.match(stripped)
            if m_roman or m_part or m_sub:
                if m_roman:
                    label, title, kind = m_roman.group(1), m_roman.group(2), "roman_section"
                elif m_part:
                    label, title, kind = m_part.group(1), m_part.group(2), "part_or_segment"
                else:
                    label, title, kind = m_sub.group(1), m_sub.group(2), "numbered_subsection"
                current_section = clean_term(f"{label}. {title}")
                structural.append({"source": cid, "line": idx + 1, "kind": kind, "heading": current_section})
                if plausible_term(title):
                    add_term(title, cid, idx + 1, 0, stripped, "explicit_structural_heading")
            elif any(key in stripped.casefold() for key in ("governing thesis", "governing orientation", "closing synthesis", "final maxim", "final formula", "glossary")) and len(stripped) <= 180:
                structural.append({"source": cid, "line": idx + 1, "kind": "named_structural_marker", "heading": stripped})
            if m_num:
                number, term = m_num.group(1), clean_term(m_num.group(2))
                # Suppress sentence-like numbered notes; preserve authoritative
                # numbered headings and system-anchored compact terms.
                if plausible_term(term) and (len(WORD_RE.findall(term)) <= 14 or SYSTEM_ANCHOR_RE.search(term)):
                    p = pos_by_index[idx]
                    following = []
                    for next_idx in nonblank_indexes[p + 1:p + 5]:
                        nxt = lines[next_idx].strip()
                        if NUMBERED_RE.match(nxt) or ROMAN_SECTION_RE.match(nxt) or PART_RE.match(nxt) or SUBSECTION_RE.match(nxt):
                            break
                        following.append(nxt)
                    definition = " ".join(following)[:1400]
                    add_term(term, cid, idx + 1, 0, stripped, f"explicit_numbered_heading:{number}", definition)
            m_def = DEF_LABEL_RE.match(stripped)
            if m_def:
                p = pos_by_index[idx]
                if p:
                    prev_idx = nonblank_indexes[p - 1]
                    term = lines[prev_idx].strip()
                    if plausible_term(term):
                        add_term(term, cid, prev_idx + 1, 0, stripped, "glossary_definition_label", m_def.group(1))

        # Sentence-level traversal: definitions, negations, relations.
        for line_no, line in enumerate(lines, 1):
            for char_start, char_end, sentence in sentence_spans(line):
                compact = re.sub(r"\s+", " ", sentence).strip()
                loc = {"source": cid, "line": line_no, "char_start": char_start, "char_end": char_end}
                if NEGATION_RE.search(compact) and SYSTEM_ANCHOR_RE.search(compact):
                    negations.append({**loc, "text": compact[:1200]})
                if EDGE_RE.search(compact) and SYSTEM_ANCHOR_RE.search(compact):
                    edges.append({**loc, "text": compact[:1200]})
                for pattern in COPULA_PATTERNS:
                    m = pattern.match(compact)
                    if not m:
                        continue
                    lhs = clean_term(m.group(1))
                    rhs = clean_term(m.group(2))
                    if plausible_term(lhs, inferred=True) and len(rhs) >= 3:
                        add_term(lhs, cid, line_no, char_start, compact, "inferred_definitional_sentence", rhs)
                    break

                # Recall pass for source-coined hyphenated/system-anchored noun
                # phrases.  These remain candidates, never automatic ontology.
                for match in re.finditer(r"\b(?:[A-Za-z][A-Za-z’']*(?:[-‑–—][A-Za-z0-9][A-Za-z0-9’']*)+)(?:\s+[A-Za-z][A-Za-z’'\-‑–—]*){0,4}", compact):
                    phrase = clean_term(match.group(0))
                    if plausible_term(phrase, inferred=True):
                        add_term(phrase, cid, line_no, char_start + match.start(), compact, "inferred_hyphenated_or_compound")

        # Record exact existing-library surfaces actually attested in the file.
        normalized_text = normalize(text)
        padded_normalized_text = f" {normalized_text} "
        for norm, layers in base_map.items():
            # Boundary precision is handled by the application's regex layer;
            # this audit only needs a fast recall-oriented attestation check.
            if len(norm) >= 3 and norm in padded_normalized_text:
                exact_coverage.append({"source": cid, "normalized": norm, "library": "base", "layers": layers})
        for norm, layers in overlay_map.items():
            if len(norm) >= 3 and norm in padded_normalized_text:
                exact_coverage.append({"source": cid, "normalized": norm, "library": "seed_overlay", "layers": layers})

    # Finalize terminology classification and coverage.
    terms = []
    for key, rec in sorted(term_acc.items()):
        contexts = [x["text"] for x in rec["definitions_or_contexts"][:12]]
        rec["authorities"].sort()
        rec["surface_variants"].sort(key=lambda x: (len(x), x.casefold()))
        rec["locators"].sort(key=lambda x: (x["source"], x["line"], x["char_start"]))
        rec["definitions_or_contexts"].sort(key=lambda x: (x["source"], x["line"], x["authority"]))
        rec["roles"] = roles_for(rec["preferred_surface"], contexts, set(rec["authorities"]))
        rec["base_coverage"] = base_map.get(key, [])
        rec["overlay_coverage"] = overlay_map.get(key, [])
        if rec["overlay_coverage"]:
            rec["audit_disposition"] = "represented_in_seed_overlay_review_sense_and_relations"
        elif rec["base_coverage"]:
            rec["audit_disposition"] = "represented_in_base_only_review_for_seed_specific_sense"
        elif any(a.startswith("explicit_numbered_heading") or a == "glossary_definition_label" for a in rec["authorities"]):
            rec["audit_disposition"] = "potential_gap_explicit_source_term"
        elif "inferred_definitional_sentence" in rec["authorities"]:
            rec["audit_disposition"] = "potential_gap_implicit_definition_requires_human_review"
        else:
            rec["audit_disposition"] = "source_local_recall_candidate_do_not_auto_promote"
        terms.append(rec)

    # A complete token ledger guarantees that no lexical token is silently
    # dropped, while making clear that ordinary vocabulary is not ontology.
    token_ledger = [
        {"token": token, "count": count, "first_locator": token_first[token]}
        for token, count in sorted(token_counts.items())
    ]

    result = {
        "schema_version": "1.0.0",
        "audit_scope": {
            "sources": [cid for cid, _ in SOURCES],
            "method": "complete byte/character/newline/token/sentence traversal plus contextual human review",
            "semantic_limit": "Automated traversal is exhaustive; semantic close reading is recorded as selected source-bearing passages and cannot honestly be equated with an independent interpretation of every ordinary word.",
        },
        "coverage": {
            "files": file_coverage,
            "reading_tranche": {
                "manifest_path": str(READING_TRANCHE_MANIFEST.relative_to(ROOT)),
                "chunks": reading_chunks,
                "chunk_count": len(reading_chunks),
                "chunk_word_count": sum(x["word_count"] for x in reading_chunks),
                "all_chunk_hashes_verified": bool(reading_chunks) and all(x["sha256_verified"] for x in reading_chunks),
            "coordinate_note": "Reading chunks and Cxx:L citations use the corpus manifest's canonical Unicode logical-line convention (Python splitlines); optional character offsets disambiguate exceptionally long lines.",
            },
            "totals": {
                "manifest_words": sum(x["manifest_word_count"] for x in file_coverage),
                "newline_lines": sum(x["newline_line_count"] for x in file_coverage),
                "characters": sum(x["characters_traversed"] for x in file_coverage),
                "tokens": sum(x["tokens_traversed"] for x in file_coverage),
                "unique_normalized_tokens": len(token_counts),
            },
        },
        "library_comparison": {
            "base_path": str(BASE_PATH.relative_to(ROOT)),
            "base_sha256": sha256(BASE_PATH.read_bytes()),
            "overlay_path": str(OVERLAY_PATH.relative_to(ROOT)),
            "overlay_sha256": sha256(OVERLAY_PATH.read_bytes()),
            "exact_attestation_records": exact_coverage,
        },
        "structural_map": structural,
        "terminology": terms,
        "curated_semantic_findings": CURATED_FINDINGS,
        "negation_and_decollapse_passages": negations,
        "relation_and_recursion_passages": edges,
        "token_ledger": token_ledger,
        "counts": {
            "structural_markers": len(structural),
            "terminology_records": len(terms),
            "explicit_source_term_records": sum(any(a.startswith("explicit") or a == "glossary_definition_label" for a in t["authorities"]) for t in terms),
            "potential_explicit_gaps": sum(t["audit_disposition"] == "potential_gap_explicit_source_term" for t in terms),
            "potential_implicit_gaps": sum(t["audit_disposition"] == "potential_gap_implicit_definition_requires_human_review" for t in terms),
            "source_local_recall_candidates": sum(t["audit_disposition"] == "source_local_recall_candidate_do_not_auto_promote" for t in terms),
            "negation_decollapse_passages": len(negations),
            "relation_recursion_passages": len(edges),
            "exact_library_attestation_records": len(exact_coverage),
            "unique_tokens_in_token_ledger": len(token_ledger),
            "curated_semantic_findings": len(CURATED_FINDINGS),
            "curated_essential_updates": sum(x["action"] == "essential_update" for x in CURATED_FINDINGS),
            "curated_low_weight_additions": sum(x["action"] == "low_weight_addition" for x in CURATED_FINDINGS),
            "curated_preserve_existing": sum(x["action"] == "preserve_existing" for x in CURATED_FINDINGS),
        },
    }
    out = OUT_DIR / "tranche_a_machine_inventory.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["coverage"], ensure_ascii=False, indent=2))
    print(json.dumps(result["counts"], ensure_ascii=False, indent=2))
    print(out)


if __name__ == "__main__":
    main()
