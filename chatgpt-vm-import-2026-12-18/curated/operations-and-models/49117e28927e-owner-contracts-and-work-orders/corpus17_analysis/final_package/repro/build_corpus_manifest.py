#!/usr/bin/env python3
"""Build a reproducible complete-text manifest for the 17-source AG:NG corpus.

TXT files are decoded without editorial changes. DOCX files are read directly
from their OOXML text-bearing parts so tables, text boxes, headers, footers,
footnotes, endnotes, and comments cannot disappear merely because a paragraph
converter ignored them. The extracted files are analysis copies only.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
UPLOAD = ROOT / "upload"
OUT_DIR = ROOT / "corpus17_analysis" / "extracted"
MANIFEST_JSON = ROOT / "corpus17_analysis" / "corpus17_manifest.json"
MANIFEST_TSV = ROOT / "corpus17_analysis" / "corpus17_manifest.tsv"

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
# Match formatted numbers before the general Unicode alphanumeric branch so
# values such as 12,000 and 3.14 count as one token, as the manifest declares.
WORD_RE = re.compile(
    r"(?<![^\W_])\d+(?:[.,]\d+)+(?![^\W_])|[^\W_]+(?:[’'\-][^\W_]+)*",
    re.UNICODE,
)


SOURCES = [
    # Seed / early architecture
    ("C01", "seed", "AntiGod v1 8.txt", "AntiGod_v1_seed.txt"),
    ("C02", "seed", "AntiGod v2 6.txt", "AntiGod_v2_seed.txt"),
    ("C03", "seed", "NotGod v1 3(1).docx", "NotGod_v1_seed.txt"),
    ("C04", "seed", "NotGod v2 3(1).docx", "NotGod_v2_seed.txt"),
    ("C05", "seed", "NotGod v3 4(1).docx", "NotGod_v3_seed.txt"),
    ("C06", "seed", "NotGod v4(2).docx", "NotGod_v4_seed.txt"),
    ("C07", "seed", "NotGod v6(1).docx", "NotGod_v6_seed.txt"),
    ("C08", "seed", "NotGod v7.docx", "NotGod_v7_seed.txt"),
    ("C09", "seed", "NotGod v8.docx", "NotGod_v8_seed.txt"),
    # Later / synthetic editions supplied at the start of the conversation
    ("C10", "later", "•AntiGod__NotGod• v1.txt", "AGNG_v1_later.txt"),
    ("C11", "later", "•AntiGod__NotGod•, v2 3.txt", "AGNG_v2_later.txt"),
    ("C12", "later", "AntiGod v3 3.txt", "AntiGod_v3a_later.txt"),
    ("C13", "later", "AntiGod v3 4.txt", "AntiGod_v3b_later.txt"),
    ("C14", "later", "•AntiGod__NotGod•, v3 6(1).txt", "AGNG_v3_later.txt"),
    ("C15", "later", "AntiGod v4 5.txt", "AntiGod_v4_later.txt"),
    ("C16", "later", "•AntiGod__NotGod•, v4 2(1).txt", "AGNG_v4_later.txt"),
    ("C17", "later", "AntiGod v5.txt", "AntiGod_v5_later.txt"),
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def normalized_text_hash(text: str) -> str:
    value = unicodedata.normalize("NFKC", text).casefold()
    value = re.sub(r"\s+", " ", value).strip()
    return sha256_bytes(value.encode("utf-8"))


def count_words(text: str) -> int:
    return len(WORD_RE.findall(text))


def paragraph_text(paragraph: ET.Element) -> str:
    parts: list[str] = []
    for node in paragraph.iter():
        if node.tag == W + "t":
            parts.append(node.text or "")
        elif node.tag == W + "tab":
            parts.append("\t")
        elif node.tag in {W + "br", W + "cr"}:
            parts.append("\n")
    return "".join(parts).strip()


def extract_docx(path: Path) -> tuple[str, list[dict]]:
    part_patterns = [
        re.compile(r"word/document\.xml$"),
        re.compile(r"word/header\d+\.xml$"),
        re.compile(r"word/footer\d+\.xml$"),
        re.compile(r"word/footnotes\.xml$"),
        re.compile(r"word/endnotes\.xml$"),
        re.compile(r"word/comments\.xml$"),
    ]
    parts: list[dict] = []
    output: list[str] = []
    with zipfile.ZipFile(path) as archive:
        names = [name for name in archive.namelist() if any(p.fullmatch(name) for p in part_patterns)]
        names.sort(key=lambda name: (name != "word/document.xml", name))
        for name in names:
            root = ET.fromstring(archive.read(name))
            paragraphs = [paragraph_text(node) for node in root.iter(W + "p")]
            paragraphs = [text for text in paragraphs if text]
            part_text = "\n".join(paragraphs)
            parts.append(
                {
                    "part": name,
                    "paragraphs": len(paragraphs),
                    "words": count_words(part_text),
                    "sha256": sha256_bytes(part_text.encode("utf-8")),
                }
            )
            if part_text:
                output.append(part_text)
    return "\n\n".join(output).rstrip() + "\n", parts


def decode_txt(data: bytes) -> tuple[str, str]:
    for encoding in ("utf-8-sig", "utf-8", "utf-16", "windows-1252"):
        try:
            return data.decode(encoding), encoding
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace"), "utf-8-replace"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    for corpus_id, phase, filename, extracted_name in SOURCES:
        source = UPLOAD / filename
        if not source.is_file():
            raise FileNotFoundError(source)
        raw = source.read_bytes()
        if source.suffix.casefold() == ".docx":
            text, parts = extract_docx(source)
            extraction = "direct_ooxml_visible_text"
            encoding = None
        else:
            text, encoding = decode_txt(raw)
            text = text.replace("\r\n", "\n").replace("\r", "\n")
            parts = [
                {
                    "part": "text_file",
                    "paragraphs": sum(bool(line.strip()) for line in text.splitlines()),
                    "words": count_words(text),
                    "sha256": sha256_bytes(text.encode("utf-8")),
                }
            ]
            extraction = "decoded_text_no_editorial_change"
        out = OUT_DIR / extracted_name
        out.write_text(text, encoding="utf-8")
        records.append(
            {
                "corpus_id": corpus_id,
                "phase": phase,
                "filename": filename,
                "source_format": source.suffix.casefold().lstrip("."),
                "source_bytes": len(raw),
                "source_sha256": sha256_bytes(raw),
                "extraction_method": extraction,
                "source_encoding": encoding,
                "analysis_path": str(out.relative_to(ROOT)),
                "analysis_bytes": out.stat().st_size,
                "analysis_sha256": sha256_bytes(out.read_bytes()),
                "normalized_text_sha256": normalized_text_hash(text),
                "word_count": sum(part["words"] for part in parts),
                # Python splitlines recognizes LF/CR as well as Unicode line
                # and paragraph separators. This is the canonical locator
                # convention used by reading chunks and Cxx:L citations.
                "line_count": len(text.splitlines()),
                "lf_delimited_line_count": text.count("\n") + (0 if text.endswith("\n") else 1),
                "parts": parts,
            }
        )

    normalized_hashes: dict[str, list[str]] = {}
    for record in records:
        normalized_hashes.setdefault(record["normalized_text_sha256"], []).append(record["corpus_id"])
    exact_duplicate_groups = [ids for ids in normalized_hashes.values() if len(ids) > 1]
    totals = {
        "documents": len(records),
        "seed_documents": sum(record["phase"] == "seed" for record in records),
        "later_documents": sum(record["phase"] == "later" for record in records),
        "word_count": sum(record["word_count"] for record in records),
        "source_bytes": sum(record["source_bytes"] for record in records),
        "analysis_bytes": sum(record["analysis_bytes"] for record in records),
        "exact_normalized_duplicate_groups": exact_duplicate_groups,
        "word_definition": "Unicode alphanumeric token; internal apostrophes and hyphens retained; formatted numbers count as one token",
    }
    manifest = {"schema_version": "1.0.0", "sources": records, "totals": totals}
    MANIFEST_JSON.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    headers = ["corpus_id", "phase", "filename", "source_format", "word_count", "source_bytes", "source_sha256", "analysis_path"]
    lines = ["\t".join(headers)]
    for record in records:
        lines.append("\t".join(str(record[key]) for key in headers))
    lines.append("\t".join(["TOTAL", "", "17 documents", "", str(totals["word_count"]), str(totals["source_bytes"]), "", ""]))
    MANIFEST_TSV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(totals, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
