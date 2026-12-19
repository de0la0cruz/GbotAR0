#!/usr/bin/env python3
"""Split the 17-source corpus into contiguous, hash-bound reading tranches."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "corpus17_analysis"
MANIFEST = json.loads((ANALYSIS / "corpus17_manifest.json").read_text(encoding="utf-8"))
OUT = ANALYSIS / "reading_tranches"
TARGET_WORDS = 12_000
WORD_RE = re.compile(
    r"(?<![^\W_])\d+(?:[.,]\d+)+(?![^\W_])|[^\W_]+(?:[’'\-][^\W_]+)*",
    re.UNICODE,
)
TRANCHE_IDS = {
    "A": {"C01", "C02", "C03", "C04"},
    "B": {"C05", "C06", "C07", "C08", "C09"},
    "C": {"C10", "C11", "C12", "C13", "C14", "C15", "C16", "C17"},
}


def words(value: str) -> int:
    return len(WORD_RE.findall(value))


def sha(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def flush(*, tranche: str, source: dict, chunk_no: int, start_line: int, end_line: int, lines: list[str], records: list[dict]) -> None:
    if not lines:
        return
    # Lines include their original endings. Joining them directly preserves
    # LF, CR, U+2028/U+2029, terminal blank lines, and a missing final newline.
    # Concatenating all chunks therefore reconstructs the analysis source
    # byte-for-byte instead of merely preserving its words.
    text = "".join(lines)
    directory = OUT / tranche
    directory.mkdir(parents=True, exist_ok=True)
    name = f"{source['corpus_id']}_chunk_{chunk_no:03d}_lines_{start_line:06d}-{end_line:06d}.txt"
    path = directory / name
    path.write_text(text, encoding="utf-8")
    records.append(
        {
            "tranche": tranche,
            "corpus_id": source["corpus_id"],
            "source": source["filename"],
            "chunk": chunk_no,
            "start_line": start_line,
            "end_line": end_line,
            "word_count": words(text),
            "sha256": sha(text),
            "path": str(path.relative_to(ROOT)),
        }
    )


def main() -> None:
    # Regeneration can change line endpoints and therefore filenames. Remove
    # only prior generated chunk files so glob-based consumers cannot ingest
    # stale revisions alongside the authoritative manifest.
    for tranche in TRANCHE_IDS:
        directory = OUT / tranche
        if directory.is_dir():
            for stale in directory.glob("C*_chunk_*_lines_*.txt"):
                stale.unlink()
    records: list[dict] = []
    for tranche, ids in TRANCHE_IDS.items():
        for source in [item for item in MANIFEST["sources"] if item["corpus_id"] in ids]:
            path = ROOT / source["analysis_path"]
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
            buffer: list[str] = []
            buffer_words = 0
            start_line = 1
            chunk_no = 1
            for index, line in enumerate(lines, start=1):
                line_words = words(line)
                if buffer and buffer_words + line_words > TARGET_WORDS:
                    flush(
                        tranche=tranche,
                        source=source,
                        chunk_no=chunk_no,
                        start_line=start_line,
                        end_line=index - 1,
                        lines=buffer,
                        records=records,
                    )
                    chunk_no += 1
                    buffer = []
                    buffer_words = 0
                    start_line = index
                buffer.append(line)
                buffer_words += line_words
            flush(
                tranche=tranche,
                source=source,
                chunk_no=chunk_no,
                start_line=start_line,
                end_line=len(lines),
                lines=buffer,
                records=records,
            )

    by_tranche = {
        tranche: {
            "documents": sorted(TRANCHE_IDS[tranche]),
            "chunks": sum(item["tranche"] == tranche for item in records),
            "word_count": sum(item["word_count"] for item in records if item["tranche"] == tranche),
        }
        for tranche in TRANCHE_IDS
    }
    source_reassembly = []
    for source in MANIFEST["sources"]:
        chunks = sorted(
            (item for item in records if item["corpus_id"] == source["corpus_id"]),
            key=lambda item: item["chunk"],
        )
        reassembled = b"".join((ROOT / item["path"]).read_bytes() for item in chunks)
        original = (ROOT / source["analysis_path"]).read_bytes()
        source_reassembly.append(
            {
                "corpus_id": source["corpus_id"],
                "chunk_count": len(chunks),
                "analysis_sha256": hashlib.sha256(original).hexdigest(),
                "reassembled_sha256": hashlib.sha256(reassembled).hexdigest(),
                "byte_exact": reassembled == original,
            }
        )
    payload = {
        "schema_version": "1.0.0",
        "target_words_per_chunk": TARGET_WORDS,
        "chunks": records,
        "tranches": by_tranche,
        "source_reassembly": source_reassembly,
        "totals": {
            "chunks": len(records),
            "word_count": sum(item["word_count"] for item in records),
            "matches_corpus_manifest": sum(item["word_count"] for item in records) == MANIFEST["totals"]["word_count"],
            "all_sources_reassemble_byte_exactly": all(item["byte_exact"] for item in source_reassembly),
        },
    }
    (OUT / "reading_tranche_manifest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload["tranches"], indent=2))
    print(json.dumps(payload["totals"], indent=2))


if __name__ == "__main__":
    main()
