#!/usr/bin/env python3
"""Build a layered regex vocabulary from the eight supplied AG:NG text files."""

from __future__ import annotations

import hashlib
import json
import re
from collections import OrderedDict
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent
UPLOAD = ROOT / "upload"
SOURCE_FILES = [
    "AntiGod v3 3.txt",
    "AntiGod v3 4.txt",
    "AntiGod v4 5.txt",
    "AntiGod v5.txt",
    "•AntiGod__NotGod• v1.txt",
    "•AntiGod__NotGod•, v2 3.txt",
    "•AntiGod__NotGod•, v3 6(1).txt",
    "•AntiGod__NotGod•, v4 2(1).txt",
]


CATEGORIES = OrderedDict(
    {
        "system_names_and_operators": [
            "• AntiGod_:_NotGod •",
            "AntiGod_:_NotGod",
            "AG:NG",
            "AG|NG",
            "AntiGod",
            "NotGod",
            "AntiGod_in_NotGod",
            "AntiGod-in-NotGod",
            "Sir Aging",
            "Rhizombic Pronotheologic Topologicratics",
            "Rhizombic Pronotheologic Topologicratics of a Registerial Monad",
            "AG:NG operator",
            "negative post-theist function",
            "post-theism",
            "post-theist",
            "post-theist symbolic seriousness",
            "anti-idolatrous partition",
            "anti-idolatrous demotion",
            "anti-illicit-divinization",
            "discipline of non-replacement",
            "self-negating closure",
            "charged signs seeking authority",
            "unauthorized gods",
            "replacement gods",
            "living context",
            "non-replacement",
            "parasubversis",
            "para-clusion",
            "final para-clusion",
            "paranostic overclaim",
            "para-megalo-manic cognitive distortion",
            "NotAngel",
            "NotDaemon",
            "open hands",
            "zero operational authority",
            "no-test rule",
        ],
        "discipline_and_method": [
            "Differential Topologicratics",
            "Differential Phenomenological Topologicratics",
            "Phenomenological Differential Topologicratics",
            "Phenomenological Differential Topologics",
            "Differential Phenomenological Topologics",
            "Differential Topologicracy",
            "Topologicratics",
            "Topologicracy",
            "topologicratic",
            "topologicratic power",
            "topologicratic eventhood",
            "topologicratic history",
            "topologicratic cosmology",
            "topologicratic multiverse",
            "phenomenological topologicratics",
            "Music-Heat Topologicratics",
            "mythropology",
            "pronotheology",
            "pronotheologic",
            "deferral",
            "difference",
            "discretion",
            "indirection",
            "trace reconstruction",
            "register discipline",
            "scale discipline",
            "branch, domain, and register discipline",
            "Pythagorean method",
            "Pythagorean modulation",
            "Transcendent Encryption Theory",
            "TET",
            "modulation as encryption",
            "demodulation as decryption",
            "register announcement",
            "threshold check",
            "virtue calibration",
            "susceptibility check",
            "factivity return",
            "archive check",
            "virial check",
            "ambit correction",
            "entanglement demotion",
            "package demotion",
            "protected-context narrowing",
            "field note",
            "interval",
            "instantiation",
        ],
        "register_architecture": [
            "register",
            "registerial",
            "registerial being",
            "registerial monad",
            "registerial relation",
            "registerial architecture",
            "register ontology",
            "threefold rhizomic architecture",
            "three-register architecture",
            "register triad",
            "primary triad",
            "para-real register",
            "para-real / spiritual register",
            "spiritual register",
            "mixed register",
            "mixed / consciential register",
            "consciential register",
            "real register",
            "real / factual register",
            "factual register",
            "virtual register",
            "virial register",
            "personal register",
            "zero register",
            "familial register",
            "social register",
            "erotic register",
            "para-real",
            "parareal",
            "para reality",
            "para-reality",
            "para-nature",
            "mixed",
            "real",
            "factual",
            "virtual",
            "virial",
            "subjunctive",
            "epistemic categories",
            "subjunctive, mixed, factual",
            "para-real to mixed",
            "mixed to real",
            "real to para-real",
            "real to mixed",
            "mixed to para-real",
            "real-register collapse",
            "register collapse",
            "register cooling",
            "cooling the register",
            "hot register",
            "lysergic register",
            "ghost-love register",
            "alien sighting register",
            "supreme being dream register",
            "Illuminati register",
            "public regard field",
        ],
        "monad_node_mode_mood_token": [
            "monad",
            "monadic",
            "monadical",
            "monadical universe",
            "non-center center",
            "node",
            "nodal",
            "nodality",
            "nodalize",
            "nodalization",
            "monadical nodalization",
            "nodal capacity",
            "nodal entanglement",
            "node modes",
            "modal nodes",
            "custodial centrality",
            "megalomaniac nodality",
            "family nodes",
            "opportunity nodes",
            "mode",
            "modal",
            "modalize",
            "modalization",
            "mood",
            "atmospheric mood",
            "token",
            "tokenal",
            "tokenize",
            "tokenized",
            "tokenization",
            "tokenization problem",
            "tokenization theory",
            "tokenized artifact",
            "artifact / person / persona / token",
            "monad, node, mode, mood, token",
            "node to monad",
            "kernel",
            "kernel and modulation",
        ],
        "topology_relation_and_change": [
            "topology",
            "topological",
            "topologics",
            "topology as invariant grammar",
            "topology as frozen history",
            "calligraphy of information",
            "invariant grammar",
            "relational invariance",
            "relational invariant",
            "invariant regime",
            "invariant change",
            "relation",
            "relational structure",
            "relational configuration",
            "relational field",
            "relational realism",
            "relation precedes number",
            "relation precedes calculation",
            "structure",
            "configuration",
            "field",
            "deformation",
            "modulation",
            "demodulation",
            "false modulation",
            "false demodulation",
            "criticality",
            "event",
            "eventhood",
            "topological transition",
            "topology change",
            "phase transition",
            "boundary formation",
            "boundary structure",
            "splitting",
            "merging",
            "defect formation",
            "singularity",
            "compactification",
            "partition",
            "reconnection",
            "horizoning",
            "access",
            "access structure",
            "access regime",
            "accessibility",
            "causal accessibility",
            "connectedness",
            "connectivity",
            "neighborhood",
            "boundary",
            "passage",
            "continuity",
            "discontinuity",
            "separation",
            "recollection",
            "bifurcation",
            "curvature",
            "metric",
            "metric modulation",
            "geometry",
            "topology / geometry distinction",
            "parameter",
            "parameter work",
            "parameter space",
            "gradient",
            "counter-gradient",
            "central gradient",
            "cooling attractor",
            "attractor",
            "rhizome",
            "rhizomic",
            "rhizombic",
            "rhizomatic",
            "rhizomic interconnection",
            "rhizomic interconnectivity",
            "local autonomy",
            "global recursion",
            "recursive",
            "recursion",
            "fractal rhizomic network",
            "orthogonality",
            "right angle",
            "correspondence",
            "non-correspondence",
            "ordinary fit",
            "irreversibility",
            "viriality",
            "virialization",
            "virtuality",
        ],
        "phenomenology_attention_and_situation": [
            "phenomenology",
            "phenomenological",
            "phenomenological field",
            "phenomenological translation",
            "phenomenological entanglement",
            "phenomenological differential",
            "appearance",
            "aspect",
            "regard",
            "respect",
            "consciousness",
            "self-consciousness",
            "ethical awareness",
            "self-situational conscience",
            "primordial awareness",
            "enacted awareness",
            "attention",
            "intention",
            "awareness",
            "attentional / intentional stack",
            "para-attention",
            "para-intention",
            "para-awareness",
            "salience",
            "recessiveness",
            "threat-salience",
            "hyperawareness",
            "hyper-awareness",
            "hyperalertness",
            "hyper-alertness",
            "imminence",
            "projected imminence",
            "environmental imminentiality",
            "susceptibility",
            "unexperiential susceptibility",
            "archived susceptibility",
            "future susceptibility",
            "vulnerability",
            "asymmetric exposure",
            "reciprocal asymmetric exposure",
            "felt co-presence",
            "felt almost-co-presence",
            "symbolic resonance",
            "attentional anchoring",
            "internal weather",
            "affective resonance",
            "field distortion",
            "para-real disturbance",
            "para-real phenomenon",
            "para-real event",
            "para-real expansion",
            "environment",
            "environment-as-encountered",
            "environment-as-evidence",
            "situation",
            "encounter",
            "happening",
            "self",
            "other",
            "belonging",
            "non-belonging",
            "around me",
            "about me",
            "around-me versus about-me",
            "parallax to attention",
            "occlusion",
            "horizon",
            "horizon-limitation",
            "degree of consciousness",
            "attention-to-existence distortion",
            "word-charge",
            "social charge",
            "symbolic charge",
            "para-real charge",
            "sacred charge",
            "charge",
        ],
        "resonance_affect_and_energy": [
            "resonance",
            "consonance",
            "dissonance",
            "resonation",
            "consonation",
            "dissonation",
            "resonational",
            "consonantal",
            "dissonant",
            "distress",
            "distress tolerance",
            "ease",
            "facility",
            "affect",
            "affective charge",
            "emotional state",
            "energetic homeostasis",
            "low-frequency energetic state",
            "inflective energetic",
            "heat",
            "field heat",
            "music-heat",
            "muse-pressure",
            "rhythmic cognition",
            "thermal intensification",
            "cadence",
            "recurrence",
            "counted recurrence",
            "rhythmized question",
            "fascination",
            "wonder",
            "delight",
            "exuberance",
            "happiness",
            "grief",
            "good grief",
            "void",
            "guilt",
            "shame",
            "anxiety",
            "fear",
            "hate",
            "erotic charge",
            "attraction",
            "orientation to the Good",
        ],
        "epistemology_evidence_and_guardrails": [
            "intuition",
            "paranoia",
            "intuitive intuition",
            "paranoid intuition",
            "intuition inflation",
            "conscience inflation",
            "pattern recognition",
            "pattern projection",
            "prior experience",
            "hidden archive",
            "available evidence",
            "exterior evidence",
            "evidential threshold",
            "evidence-exceeding meaning",
            "non-evidential recognition",
            "over-attribution",
            "personal significance",
            "significance communication",
            "suspicion",
            "perceived threat",
            "threat",
            "ambiguity",
            "fact",
            "factuality",
            "facticity",
            "factivity",
            "factivity drop",
            "factivity return",
            "reality-testing",
            "reality testing",
            "minimal factual correspondence",
            "minimal-factual-correspondence check",
            "Ockham's razor micro-pause",
            "Occam's razor approach",
            "micro-pause",
            "total metaphor risk",
            "analogy is not identity",
            "resemblance is not identity",
            "shared word is not shared ontology",
            "salience is not proof",
            "the gap is not proof",
            "occlusion-not-proof principle",
            "silence is not consent",
            "silence is not acquiescence",
            "authority of silence",
            "social telepathy",
            "telepathic linkage",
            "hostile intent",
            "erotic authorization",
            "external fact",
            "factual knowledge",
            "consent",
            "conspiracy",
            "command",
            "hidden agency",
            "mystical total encoding",
            "occult secrecy",
            "local anti-gravity",
            "cognitive distortion",
            "demotion",
            "disavowal",
            "real-register correction",
            "real-register override",
            "harm, safety, and real-register override",
        ],
        "projection_introjection_outrojection": [
            "projection",
            "projection as genus",
            "para-real projection",
            "mixed-register projection",
            "real-register projection",
            "soft projection",
            "consonant projection",
            "paranoid projection",
            "pattern projection",
            "authority projection",
            "erotic projection",
            "guilt projection",
            "shame projection",
            "projection into the other",
            "projection law",
            "projection and ease",
            "projection and exposure",
            "projection and the Good",
            "projection and the body",
            "projection and the para-nature",
            "projection and public speech",
            "projection and the mall",
            "projection and authority",
            "projection and disavowal",
            "projection and consonance",
            "projection and resonance",
            "projection and dissonance",
            "projection and distress",
            "projection and the field of custody",
            "projection and purpose",
            "projection and safety",
            "projection and authority of silence",
            "projection and the micro-pause",
            "introjection",
            "para-real introjection",
            "introjected suspicion",
            "outrojection",
            "internal outrojection",
            "healthy outrojection",
            "manifested outrojection",
            "outrojection and introjection",
        ],
        "archive_trace_information_and_artifact": [
            "trace",
            "historical trace",
            "social trace",
            "irreversible trace",
            "scar as trace",
            "archive",
            "para-real archive",
            "mixed archive",
            "real archive",
            "archive of intuition",
            "character archive",
            "archive of what was not done",
            "archive formation",
            "meta-archive",
            "meta-archived artifact",
            "meta-trace",
            "memory",
            "memory and deed",
            "information",
            "recoverable distinguishability",
            "recoverability",
            "irrecoverability",
            "mutual information",
            "entropy",
            "cost",
            "historical direction",
            "artifact",
            "person",
            "persona",
            "person in se",
            "persona per se",
            "artist ab se",
            "artifact ab se",
            "artifact pro se",
            "artifact/person distinction",
            "account/person distinction",
            "artifactic presence",
            "personal presence",
            "social artifact",
            "readerly relation",
            "living reciprocal relation",
            "identity-play",
            "irreplaceability",
            "encryption",
            "decryption",
            "encoding",
            "encryption key",
            "legibility",
        ],
        "ethics_good_conscience_and_conduct": [
            "the Good",
            "Good",
            "God",
            "Anti-Good",
            "Good without God",
            "deferral of the Good",
            "aberrational orientation to the Good",
            "orientation to the Good",
            "duty",
            "virtue",
            "responsibility",
            "duty / virtue / responsibility",
            "wish",
            "want",
            "desire",
            "need",
            "deed",
            "need-deed",
            "knee-deed",
            "wish / want / need-deed",
            "thought / word / deed",
            "rumination",
            "discernment",
            "deliberation",
            "rumination / discernment / deliberation",
            "conscience",
            "consciential",
            "conscience as co-knowing",
            "dignity",
            "honor",
            "respect",
            "regard",
            "aspect",
            "proper pride",
            "magnanimity",
            "proportion",
            "due proportion",
            "present proportionality",
            "proportionate deed",
            "next proportionate deed",
            "responsive duty",
            "proper duty",
            "field-custody",
            "field custody",
            "fields of custody",
            "self-custody",
            "affective self-custody",
            "self-custodial consonance",
            "protected context",
            "protective context",
            "protected element",
            "protected horizon",
            "context-ranked modulation",
            "contextual hygiene",
            "safety",
            "harm",
            "consent boundary",
            "non-action",
            "responsibility enacted locally",
            "sacred facticity",
            "generativity without objectification",
        ],
        "physics_information_and_cosmology": [
            "quantum entanglement",
            "formal quantum entanglement",
            "phenomenological entanglement",
            "entanglement in holography",
            "entanglement guardrail",
            "quantum information",
            "holography",
            "AdS/CFT",
            "bulk",
            "boundary theory",
            "boundary / bulk",
            "duality",
            "TQFT",
            "homology",
            "cobordism",
            "dark matter",
            "dark energy",
            "dark-sector scaffolding",
            "cosmic web",
            "gravitational scaffold",
            "anti-topologicratic resistance",
            "thermodynamic entropy",
            "statistical-mechanical entropy",
            "information-theoretic entropy",
            "quantum entropy",
            "gravitational entropy",
            "black-hole entropy",
            "horizon entropy",
            "entropic future",
            "dark-energy future",
            "topological future",
            "topological past",
            "thermodynamic arrow",
            "cosmological arrow",
            "entropic arrow",
            "topological arrow",
            "causal arrow",
            "informational arrow",
            "arrow of time",
            "arrow-osity",
            "expansion",
            "contraction",
            "Big Crunch",
            "Big Bounce",
            "heat death",
            "impansion",
            "metric expansion",
            "metric recollection",
            "cosmic event horizon",
            "scale factor",
            "Hubble parameter",
            "equation of state",
            "cosmological constant",
            "ΛCDM",
            "multiverse",
            "topologicratic multiverse",
            "parallel universe",
            "parallelism",
            "cosmic otherness",
            "outcome plurality",
            "initial-condition plurality",
            "parameter plurality",
            "law plurality",
            "meta-law plurality",
            "mathematical plurality",
            "para-real plurality",
            "virtual multiplicity",
            "real multiplicity",
            "monadic universe",
            "monadical universe",
            "exceptional universe",
            "worldhood",
            "access-structure",
            "virtual cosmology",
            "eternal inflation",
            "string landscape",
            "Everett branching",
            "decoherence",
            "decohered branch",
            "non-correspondent futures",
        ],
        "anthropology_social_form_and_entanglement": [
            "anthropology",
            "anthropological",
            "Anthropologie",
            "social form",
            "social field",
            "social construct",
            "rule of recognition",
            "relational realism",
            "kinship topology",
            "fatherhood",
            "fatherhoods",
            "biological procreation",
            "male embodiment",
            "co-residence",
            "legal custody",
            "affective care",
            "recognition",
            "obligation",
            "institution",
            "entanglement",
            "social entanglement",
            "phenomenological entanglement",
            "nodal entanglement",
            "felt co-presence",
            "ghost",
            "ghosting",
            "ghost-language",
            "public space",
            "public regard",
            "protected context",
            "personhood",
            "individual",
            "otherness",
            "mutual acknowledgment",
        ],
        "hygiene_and_operational_protocol": [
            "Parareal Hygiene Protocol",
            "parareal hygiene",
            "rhizome collapse",
            "meta-system",
            "wise-mind integration",
            "structured hygiene",
            "routine hygiene",
            "contextual hygiene",
            "self-custodial consonance",
            "minimal factual correspondence",
            "oversignification",
            "manic intensity addiction",
            "parareal hypervigilance",
            "sensitized wanting",
            "archived pattern dominance",
            "cognitive fusion",
            "cognitive defusion",
            "urge-driven enactment",
            "impulsive enactment",
            "affective charge",
            "micro-pause",
            "field protocol",
            "reality-testing protocol",
            "fact-checking",
            "register checking",
            "ordinary need deeds",
            "energetic cost",
            "factivity return",
            "field custody",
            "due proportion",
        ],
    }
)


ALIASES = OrderedDict(
    {
        "• AntiGod_:_NotGod •": [
            "AntiGod_:_NotGod",
            "•AntiGod_:_NotGod•",
            "•AntiGod__NotGod•",
            "AntiGod__NotGod",
            "AG:NG",
        ],
        "AntiGod_in_NotGod [inflection]": [
            "AntiGod_in_NotGod",
            "AntiGod-in-NotGod",
            "AntiGod in NotGod",
            "AG_in_NG",
            "Sir Aging",
            "Sir ‘Aging’",
        ],
        "AG|NG [all-caps inflection]": ["AG|NG"],
        "para-real": [
            "para-real",
            "para real",
            "parareal",
            "ParaReal",
            "para-reality",
            "para reality",
        ],
        "Differential Phenomenological Topologicratics": [
            "Differential Phenomenological Topologicratics",
            "Phenomenological Differential Topologicratics",
            "Phenomenological Differential Topologics",
            "Differential Phenomenological Topologics",
            "Differential Topologicratics",
            "Differential Topologicracy",
            "differential phenomenological topologiratics",
            "phenomenological differential topologicicratics",
            "differential phenomenological topologocratics",
        ],
        "Topologicratics": [
            "Topologicratics",
            "Topologicracy",
            "topologicratic",
            "topological",
            "topologics",
        ],
        "rhizombic": ["rhizombic", "rhizomic", "rhizomatic"],
        "monadical": ["monadical", "monadic"],
        "nodalization": ["nodalization", "nodalize", "nodalized", "nodalizing"],
        "modalization": ["modalization", "modalize", "modalized", "modalizing"],
        "tokenization": ["tokenization", "tokenize", "tokenized", "tokenizing"],
        "resonance family": ["resonance", "resonation", "resonating", "resonational"],
        "consonance family": ["consonance", "consonation", "consonating", "consonantal"],
        "dissonance family": ["dissonance", "dissonation", "dissonating", "dissonant"],
        "field-custody": ["field-custody", "field custody", "field(s) of custody", "fields of custody"],
        "real register": ["real register", "real-register", "real / factual register", "factual register"],
        "mixed register": ["mixed register", "mixed-register", "mixed / consciential register", "consciential register"],
        "para-real register": ["para-real register", "para real register", "parareal register", "spiritual register"],
        "factivity return": ["factivity return", "factuality return", "return to fact", "real-register return"],
        "introjection / outrojection": ["introjection", "introjected", "outrojection", "outrojected"],
        "protected context": ["protected context", "protective context", "protected-context", "protected element", "protected horizon"],
        "need-deed": ["need-deed", "need deed", "knee-deed", "knee deed"],
        "Transcendent Encryption Theory": ["Transcendent Encryption Theory", "Transcendental Encryption Theory", "TET"],
    }
)


META_HEADINGS = {
    "continued",
    "core terms",
    "core system terms",
    "governing thesis",
    "governing architecture",
    "governing correction",
    "central thesis",
    "final synthesis",
    "final compression",
    "final law",
    "final axioms",
    "final protocol",
    "final glossary",
    "final glossary maxim",
    "final synthetic compression",
    "final synthetic formula",
    "final compressed laws",
    "corrective operations",
}


NUMBERED_HEADING = re.compile(r"^\s*(?:\d+(?:\.\d+)*[.)]?|[IVXLCDM]+[.)])\s+(.+?)\s*$")
TITLE_WORD = re.compile(r"^[A-ZÀ-ÞΛ•“‘][^.!?]{1,119}$")


def clean_term(value: str) -> str:
    value = value.replace("\u2028", " ").replace("\ufeff", " ")
    value = re.sub(r"\s+", " ", value).strip()
    return value.rstrip(":").strip()


def looks_like_title(line: str) -> bool:
    line = clean_term(line)
    if not (2 <= len(line) <= 120) or not TITLE_WORD.match(line):
        return False
    words = re.findall(r"[A-Za-zÀ-ÞΛ]+(?:[-’'][A-Za-zÀ-Þ]+)?", line)
    if not (1 <= len(words) <= 15):
        return False
    lower_ok = {
        "a", "an", "and", "as", "at", "by", "for", "from", "in", "into", "is",
        "not", "of", "on", "or", "the", "to", "under", "versus", "with", "without",
    }
    titleish = sum(w[0].isupper() or w.lower() in lower_ok or w.isupper() for w in words)
    return titleish / len(words) >= 0.72


def extract_named_phrases(text: str) -> tuple[list[str], list[str]]:
    lines = text.splitlines()
    named: set[str] = set()
    defined: set[str] = set()
    for i, raw in enumerate(lines):
        m = NUMBERED_HEADING.match(raw)
        if m:
            term = clean_term(m.group(1))
            if term and term.casefold() not in META_HEADINGS:
                named.add(term)
                context = "\n".join(lines[i + 1 : i + 8])
                if re.search(r"(?im)^\s*(?:Definition|Register|Function|Formula|Topologicratic role|Guardrail)\s*:", context):
                    defined.add(term)
            continue
        term = clean_term(raw)
        if looks_like_title(term) and term.casefold() not in META_HEADINGS:
            named.add(term)
            context = "\n".join(lines[i + 1 : i + 6])
            if re.search(r"(?im)^\s*(?:Definition|Register|Function|Formula|Topologicratic role|Guardrail)\s*:", context):
                defined.add(term)
    return sorted(named, key=str.casefold), sorted(defined, key=str.casefold)


def flexible_literal(term: str) -> str:
    """Escape a term while allowing Unicode dash and whitespace variation."""
    out: list[str] = []
    in_space = False
    for char in clean_term(term):
        if char.isspace():
            if not in_space:
                out.append(r"\s+")
            in_space = True
            continue
        in_space = False
        if char in "-‐‑‒–—":
            out.append(r"[-‐‑‒–—]")
        elif char == "/":
            out.append(r"\s*/\s*")
        else:
            out.append(re.escape(char))
    return "".join(out)


def alternation(terms: list[str]) -> str:
    unique = sorted({clean_term(t) for t in terms if clean_term(t)}, key=lambda x: (-len(x), x.casefold()))
    return "(?:" + "|".join(flexible_literal(t) for t in unique) + ")"


def dedupe(terms: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for term in terms:
        term = clean_term(term)
        key = term.casefold()
        if term and key not in seen:
            seen.add(key)
            out.append(term)
    return out


def main() -> None:
    all_named: set[str] = set()
    all_defined: set[str] = set()
    sources = []
    for name in SOURCE_FILES:
        path = UPLOAD / name
        data = path.read_bytes()
        text = data.decode("utf-8", errors="replace")
        named, defined = extract_named_phrases(text)
        all_named.update(named)
        all_defined.update(defined)
        sources.append(
            {
                "file": name,
                "lines": len(text.splitlines()),
                "sha256": hashlib.sha256(data).hexdigest(),
                "named_phrases_extracted": len(named),
                "defined_terms_extracted": len(defined),
            }
        )

    category_terms = {key: dedupe(value) for key, value in CATEGORIES.items()}
    curated = dedupe([term for values in category_terms.values() for term in values])
    alias_terms = dedupe([term for values in ALIASES.values() for term in values])
    defined = sorted(all_defined, key=str.casefold)
    named = sorted(all_named, key=str.casefold)
    high_specificity = dedupe(
        [
            term
            for term in curated + alias_terms + defined
            if len(re.findall(r"[\wΛ]+", term, flags=re.UNICODE)) >= 2
            or any(marker in term for marker in ["AG:NG", "AG|NG", "AntiGod", "NotGod", "Topologicratics", "TET"])
        ]
    )
    comprehensive = dedupe(curated + alias_terms + defined + named)

    category_regex = {key: alternation(value) for key, value in category_terms.items()}
    regex = {
        "recommended_high_specificity_alternation": alternation(high_specificity),
        "curated_architecture_alternation": alternation(curated + alias_terms),
        "defined_terms_alternation": alternation(defined + alias_terms),
        "comprehensive_named_phrases_alternation": alternation(comprehensive),
        "javascript_unicode_wrapper": r"(?<![\p{L}\p{N}_])(?:ALTERNATION)(?![\p{L}\p{N}_])",
        "python_unicode_wrapper": r"(?<!\w)(?:ALTERNATION)(?!\w)",
        "recommended_flags": {
            "javascript": "giu",
            "python": "re.IGNORECASE | re.UNICODE",
            "PCRE2": "giu (or i plus UTF/UCP mode)",
        },
    }

    database = {
        "title": "Phenomenological Differential Topologics Regex Database",
        "generated": date.today().isoformat(),
        "canonical_system_name": "• AntiGod_:_NotGod •",
        "canonical_acronym": "AG:NG",
        "scope": {
            "description": "Layered controlled vocabulary derived from eight supplied corpus files. It separates curated architecture terms, attested aliases, explicitly defined terms, and all extracted short named phrases/headings.",
            "caution": "The comprehensive layer maximizes recall and includes local entry-specific named phrases. Use high_specificity or per-category patterns when precision matters.",
            "normalization": "Case-insensitive matching is recommended. Generated alternations tolerate whitespace and Unicode dash variants but otherwise preserve wording.",
        },
        "counts": {
            "source_files": len(sources),
            "curated_unique_terms": len(curated),
            "alias_surface_forms": len(alias_terms),
            "explicitly_defined_terms": len(defined),
            "named_phrases_and_headings": len(named),
            "high_specificity_terms": len(high_specificity),
            "comprehensive_unique_terms": len(comprehensive),
        },
        "sources": sources,
        "canonical_alias_map": ALIASES,
        "categories": category_terms,
        "explicitly_defined_terms": defined,
        "corpus_named_phrases_and_headings": named,
        "regex_by_category": category_regex,
        "regex": regex,
    }

    json_path = ROOT / "Phenomenological_Differential_Topologics_Regex_Database.json"
    json_path.write_text(json.dumps(database, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    flat_path = ROOT / "Phenomenological_Differential_Topologics_Terms.txt"
    with flat_path.open("w", encoding="utf-8") as fh:
        fh.write("Phenomenological Differential Topologics — Comprehensive Terms\n")
        fh.write(f"Generated {database['generated']} from {len(sources)} corpus files\n")
        fh.write(f"Total unique terms: {len(comprehensive)}\n\n")
        for category, terms in category_terms.items():
            fh.write(f"[{category}]\n")
            for term in terms:
                fh.write(term + "\n")
            fh.write("\n")
        fh.write("[explicitly_defined_terms_extracted_from_corpus]\n")
        for term in defined:
            fh.write(term + "\n")
        fh.write("\n[all_corpus_named_phrases_and_headings]\n")
        for term in named:
            fh.write(term + "\n")

    md_path = ROOT / "Phenomenological_Differential_Topologics_Regex_Guide.md"
    with md_path.open("w", encoding="utf-8") as fh:
        fh.write("# Phenomenological Differential Topologics Regex Guide\n\n")
        fh.write("This is a layered regex vocabulary for the eight supplied • AntiGod_:_NotGod • corpus files.\n\n")
        fh.write("## Recommended database design\n\n")
        fh.write("Do not use one undifferentiated expression for every search. Use four scopes:\n\n")
        fh.write("1. `recommended_high_specificity_alternation` — best default; favors multiword and system-specific terms.\n")
        fh.write("2. `curated_architecture_alternation` — the controlled conceptual vocabulary plus known variants.\n")
        fh.write("3. `defined_terms_alternation` — expressions explicitly given definitions, formulas, registers, functions, or guardrails.\n")
        fh.write("4. `comprehensive_named_phrases_alternation` — maximum recall, including every extracted short title and numbered or Roman-numeral heading.\n\n")
        fh.write("## Counts\n\n")
        for key, value in database["counts"].items():
            fh.write(f"- {key.replace('_', ' ')}: {value}\n")
        fh.write("\n## JavaScript use\n\n")
        fh.write("```js\n")
        fh.write("const alternation = db.regex.recommended_high_specificity_alternation;\n")
        fh.write("const pattern = db.regex.javascript_unicode_wrapper.replace('ALTERNATION', alternation);\n")
        fh.write("const rx = new RegExp(pattern, 'giu');\n")
        fh.write("```\n\n")
        fh.write("## Python use\n\n")
        fh.write("```python\n")
        fh.write("alternation = db['regex']['recommended_high_specificity_alternation']\n")
        fh.write("pattern = db['regex']['python_unicode_wrapper'].replace('ALTERNATION', alternation)\n")
        fh.write("rx = re.compile(pattern, re.IGNORECASE | re.UNICODE)\n")
        fh.write("```\n\n")
        fh.write("## Canonical naming rule\n\n")
        fh.write("The standard axiomatic name is **• AntiGod_:_NotGod •**, abbreviated **AG:NG**. `AntiGod_in_NotGod` and `Sir Aging` are retained only as inflections. `AG|NG` is retained only as the all-caps inflection marking transcendent difference.\n\n")
        fh.write("## Precision warning\n\n")
        fh.write("Single-word terms such as `field`, `real`, `Good`, `mode`, `trace`, and `register` are architecturally important but highly polysemous. Query them through their category regex or require nearby co-occurrence with `AG:NG`, `para-real`, `topologicratic`, `monad`, `archive`, or another system anchor.\n")

    print(json.dumps({"json": str(json_path), "terms": str(flat_path), "guide": str(md_path), "counts": database["counts"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
