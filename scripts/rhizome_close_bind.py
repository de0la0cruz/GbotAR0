#!/usr/bin/env python3
"""WRITE_FORWARD binds for RHIZOME.CLOSE.BLUEPRINT.v1. No LIVE. No GREEN."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

WT = Path("/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2")
GBOT = Path("/Users/edgardelacruz/Desktop/GbotAR0")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def write_json(path: Path, obj: dict) -> None:
    write(path, json.dumps(obj, indent=2))


def main() -> int:
    at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # --- canons ---
    seat = WT / "docs/operations/canons"
    seat.mkdir(parents=True, exist_ok=True)
    sources = {
        "RLDLOMLAN.EXPANSION.CANON.v1.md": WT / ".context/ax/RLDLOMLAN.EXPANSION.CANON.v1.md",
        "CERG.SEVEN_MODULES.CANON.v1.md": WT / ".context/ax/CERG.SEVEN_MODULES.CANON.v1.md",
        "CERG_RASE_LDLOMLAN.COMPLETE_NAME.CANON.v1.md": WT / ".context/ax/CERG_RASE_LDLOMLAN.COMPLETE_NAME.CANON.v1.md",
        "AGNG_RLDLOMLAN_RASE_CERG_NOMENCLATURE_CANON.v1.md": WT / ".context/ax/AGNG_RLDLOMLAN_RASE_CERG_NOMENCLATURE_CANON.v1.md",
        "LDLOMLAN_WRITE_FORWARD_PARALLEL_CERG.CANON.v1.md": WT / ".context/g0/LDLOMLAN_WRITE_FORWARD_PARALLEL_CERG.CANON.v1.md",
    }
    bind_canons = {"schema": "agng.canons.bind/1.0", "role": "AUTHORITY", "at": at, "canons": []}
    for name, src in sources.items():
        dest = seat / name
        if src.is_file():
            shutil.copy2(src, dest)
            digest = sha256_file(dest)
            bind_canons["canons"].append({"name": name, "path": str(dest), "sha256": digest, "courier": str(src)})
    write_json(seat / "CANONS.bind.json", bind_canons)
    write(
        seat / "README.md",
        "# Canon seat (authority)\n\nLane copies under `.context/*` are courier only.\n"
        "Authority is `CANONS.bind.json` path+sha. Do not mint forks.\n",
    )
    # GbotAR0 pointer
    write(
        GBOT / "docs/operations/canons/README.md",
        f"Authority seat is the worktree `{seat}`.\nSee `{seat / 'CANONS.bind.json'}`.\n",
    )

    # --- dest bind ---
    live = WT / "GENERATIONS_WAREHOUSE/02_PRESENT/RLDLOMLAN_S13/LIVE"
    live.mkdir(parents=True, exist_ok=True)
    gens = WT / "GENERATIONS"
    gens.mkdir(parents=True, exist_ok=True)
    alias = gens / "RLDLOMLAN"
    if alias.exists() or alias.is_symlink():
        alias.unlink()
    os.symlink(os.path.relpath(live, gens), alias)

    stub = WT / "RLDLOMLAN GENERATIONS"
    stub.mkdir(parents=True, exist_ok=True)
    write(
        stub / "README.md",
        "# SUPERSEDED pointer\n\nDo not write here.\n"
        "Live dest bind: `GENERATIONS/RLDLOMLAN` → "
        "`GENERATIONS_WAREHOUSE/02_PRESENT/RLDLOMLAN_S13/LIVE`.\n"
        "S13 runtime still NOT_LIVE.\n",
    )

    write_json(
        live / "BIND.json",
        {
            "schema": "agng.generations.present.bind/1.0",
            "product": "RLDLOMLAN_S13",
            "status": "QUEUED",
            "notLive": True,
            "alias": str(alias),
            "present_root": str(live),
            "superseded_stub": str(stub),
            "s13a": str(WT / "WORKFLOWS/agng-sector13a-rldlomlan-generation-routing-v1.0.0"),
            "note": "Dest exists. admitted=false. SWAP_FENCE_HOLDS missing. Do not stamp LIVE.",
        },
    )

    # --- SPARK + REGISTRY binds ---
    idx = WT / "GENERATIONS_WAREHOUSE/00_INDEX"
    write_json(
        idx / "SPARK.bind.json",
        {
            "schema": "agng.generations.spark.bind/1.0",
            "at": at,
            "classes": [
                {
                    "id": "SPARK_CANDIDATE_LAYER",
                    "authority": str(WT / ".sector12/generations/sector12a-wave_7700da7bf33f43fd/05-spark-component"),
                    "cite_safe_tip": str(WT / "GENERATIONS_WAREHOUSE/02_PRESENT/S12_CITE_SAFE/LIVE"),
                },
                {
                    "id": "APACHE_SPARK_CATALYSIS",
                    "path": str(WT / "WORKFLOWS/agng-sector13-g-rag-op-constitutional-v2.0.0/spark/jobs/catalysis.py"),
                    "note": "Letter A. Distinct evidence class.",
                },
            ],
            "snapshot_only": str(WT / "GENERATIONS_WAREHOUSE/99_SNAPSHOTS/icloud-2026-08-29-workflows-s12"),
            "forbidden": "Do not write iCloud as LIVE. Do not collapse names.",
        },
    )
    write_json(
        idx / "REGISTRY.bind.json",
        {
            "schema": "agng.generations.registry.bind/1.0",
            "at": at,
            "corpus": {
                "role": "SOURCE",
                "pin": "6282609efd8f88126b6cf4d7b81e82fa49b95d1125a98b21f51aacde7c5ee9d9",
                "path": "REGEX SOURCE / knowledge pin via .sector12/source-binding.json",
            },
            "runtime_face": {
                "role": "BOUND_RUNTIME",
                "pin": "68da53e1c415a157db5ebe966896b7e0cee97164c77153f97b73a9f5a73527a5",
                "core_count": 168,
                "path": str(WT / "REGEX GENERATIONS/REGISTRY/registry.yaml"),
            },
            "critic": "DEFERRED",
            "resolution_detector": "DEFERRED",
            "note": "Singular authority: SOURCE pin is corpus; yaml is runtime face. Do not pick a thicker count.",
        },
    )

    # --- critic HOLD ---
    write(
        GBOT / "receipts/REGEX_CRITIC_APORIA_DEFERRED.20260907T1547ET.v1.md",
        "# Owner HOLD — REGEX Stage-2 critic + aporia detector\n\n"
        "**Status:** DEFERRED (CONFIG.yaml). Not silently enabled.\n\n"
        "Close later by: named second endpoint **or** this HOLD remaining explicit.\n"
        "Fail-closed. Not GREEN.\n",
    )

    # --- parent bind ---
    write_json(
        GBOT / "receipts/S13B_PARENT_BINDING.20260907T1547ET.v1.json",
        {
            "schema": "agng.sector13b.parent-binding/1.0",
            "at": at,
            "mode_proposed": "POSTLIVE_WRITE_FORWARD_SUCCESSOR",
            "adopted": False,
            "status": "BLOCKED_S13B_PARENT_S14_2_UNMEASURED",
            "parents": {
                "s13_v2": {
                    "seated": (WT / "WORKFLOWS/agng-sector13-g-rag-op-constitutional-v2.0.0/machine/component-gates.json").is_file(),
                    "stamp": "19ddd7c6… permit only; runtimeEnabled=false",
                },
                "s13a": {
                    "seated": (WT / "WORKFLOWS/agng-sector13a-rldlomlan-generation-routing-v1.0.0/SEATED_AS_ROW_24.md").is_file(),
                    "admitted": False,
                    "missing": ["SWAP_FENCE_HOLDS"],
                },
                "s14_2": {
                    "package": str(WT / "WORKFLOWS/agng-sector14-2-aporia-resolution-charter-v1.0.0"),
                    "seated": False,
                    "state": "PACKAGE_UNMEASURED",
                },
            },
            "note": "Unknown/unmeasured parent is not guessed. CERG still CANDIDATE_NOT_ADOPTED. Not LIVE.",
        },
    )

    write(
        GBOT / "receipts/S13_PACKAGE_RESTORED_NOT_RUNTIME.20260907T1547ET.v1.md",
        "# S13 v2 package restored — not runtime\n\n"
        f"**At:** {at}\n"
        "**Zip:** `fb6f1d1def3670caab5e7e84d7da213ab51ab10e620bb0be8d590be7dca579e6`\n"
        "**Dest:** `WORKFLOWS/agng-sector13-g-rag-op-constitutional-v2.0.0`\n\n"
        "Restore ≠ LIVE. Stamp `19ddd7c6…` unchanged. `runtimeEnabled=false`.\n"
        "23 activationRequires are now **readable**. Pass/block is host_canary, not this receipt.\n",
    )

    print(json.dumps({"ok": True, "alias": str(alias), "canons": len(bind_canons["canons"])}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
