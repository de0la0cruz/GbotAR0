#!/usr/bin/env python3
"""Zero-network verifier for the Sector 13 A routing addendum."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "README.md",
    "AGENTS_READ_FIRST.md",
    "docs/NORMATIVE_ADDENDUM.md",
    "config/routing-map.v1.0.json",
    "schemas/generated-artifact-envelope.schema.json",
    "prompts/OWNER_PARALLEL_ADOPTION_PROMPT.md",
    "scripts/verify_package.py",
    "tests/test_contracts.py",
    "MANIFEST.sha256",
}


def fail(message: str) -> None:
    raise SystemExit(f"VERIFY_FAIL: {message}")


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"invalid JSON {path.relative_to(ROOT)}: {exc}")


def verify_manifest() -> None:
    manifest = ROOT / "MANIFEST.sha256"
    if not manifest.is_file():
        fail("MANIFEST.sha256 missing")
    listed: set[str] = set()
    for line_number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        if not line:
            continue
        try:
            digest, relative = line.split("  ", 1)
        except ValueError:
            fail(f"malformed manifest line {line_number}")
        if relative == "MANIFEST.sha256":
            fail("manifest must not recursively list itself")
        target = ROOT / relative
        if not target.is_file() or target.is_symlink():
            fail(f"missing or symlinked manifest target: {relative}")
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != digest:
            fail(f"digest mismatch: {relative}")
        listed.add(relative)
    actual_files = {
        str(path.relative_to(ROOT))
        for path in ROOT.rglob("*")
        if path.is_file() and not path.is_symlink() and path.name != "MANIFEST.sha256"
    }
    if listed != actual_files:
        fail(f"manifest coverage mismatch: listed={sorted(listed)} actual={sorted(actual_files)}")


def main() -> int:
    existing = {
        str(path.relative_to(ROOT))
        for path in ROOT.rglob("*")
        if path.is_file() and not path.is_symlink()
    }
    missing = EXPECTED - existing
    if missing:
        fail(f"missing expected files: {sorted(missing)}")
    symlinks = [str(path.relative_to(ROOT)) for path in ROOT.rglob("*") if path.is_symlink()]
    if symlinks:
        fail(f"symlinks prohibited: {symlinks}")

    routing = load_json(ROOT / "config/routing-map.v1.0.json")
    schema = load_json(ROOT / "schemas/generated-artifact-envelope.schema.json")
    if routing.get("rootBinding", {}).get("canonicalRelativeRoot") != "GENERATIONS/RLDLOMLAN":
        fail("exact generation root not bound")
    if len(routing.get("contracts", [])) != 10:
        fail("ten component contracts required")
    if schema.get("additionalProperties") is not False:
        fail("artifact envelope must forbid extra fields")

    verify_manifest()
    child_env = dict(os.environ)
    child_env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
        env=child_env,
    )
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    if result.returncode:
        fail("contract tests failed")
    print("PACKAGE_VERIFIED_PARALLEL_ADDENDUM_NOT_ADOPTED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
