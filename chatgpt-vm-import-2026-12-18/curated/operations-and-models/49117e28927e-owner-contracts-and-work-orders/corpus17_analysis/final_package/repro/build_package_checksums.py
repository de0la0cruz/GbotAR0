#!/usr/bin/env python3
"""Write a deterministic SHA-256 manifest for the audit package."""

from __future__ import annotations

import hashlib
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
OUT = PACKAGE / "AGNG_Corpus17_Audit_Package.v1.sha256"


def main() -> None:
    records = []
    for path in sorted(PACKAGE.rglob("*"), key=lambda item: item.relative_to(PACKAGE).as_posix()):
        if not path.is_file() or path == OUT or path.suffix == ".zip":
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        records.append(f"{digest}  {path.relative_to(PACKAGE).as_posix()}")
    OUT.write_text("\n".join(records) + "\n", encoding="utf-8")
    print(f"{len(records)} files checksummed")


if __name__ == "__main__":
    main()
