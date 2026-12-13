#!/usr/bin/env python3
"""Pack finished Cosmos app chains into checksummed archives in iCloud.

DRY RUN by default. With --apply it writes archives + manifests to iCloud and
verifies them by reading them back. It NEVER deletes or edits the local chain;
freeing local space is a separate step you approve after seeing the manifest.

  archive_chain.py [--days 14] [--min-bytes 0] [--include-live] [--apply]
A chain is "finished" if its tip is older than --days. The two live writers
(claude-backend-bridge, ai-notary) are skipped unless --include-live, which
makes a backup copy only.
"""
import argparse, gzip, hashlib, json, shutil, sys, time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anchor as A  # noqa: E402

DEST = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/Chain Archives"
LIVE = ("claude-backend-bridge", "ai-notary")


def file_sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def age_days(tip_time):
    try:
        t = datetime.strptime(tip_time, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - t).days
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--min-bytes", type=int, default=0)
    ap.add_argument("--include-live", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()

    picks = []
    for p in A.find_chains():
        leaf = A.leaf_for(p)
        live = any(k in str(p) for k in LIVE)
        age = age_days(leaf["tip_time"])
        if leaf["bytes"] < a.min_bytes:
            continue
        if live and not a.include_live:
            continue
        if not live and (age is None or age < a.days):
            continue
        picks.append((p, leaf, live, age))

    saved = sum(l["bytes"] for _, l, _, _ in picks)
    print(f"{'APPLY' if a.apply else 'DRY RUN'}: {len(picks)} chain(s), {saved:,} bytes source")
    for p, l, live, age in picks[:40]:
        print(f"  {'LIVE-COPY' if live else 'finished '} {l['bytes']:>11,}  age={age}d  {l['path']}")
    if not a.apply:
        print("Nothing written. Re-run with --apply to create archives. Local files are never deleted.")
        return

    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    out = DEST / stamp
    out.mkdir(parents=True, exist_ok=True)
    manifest = {"schema": "cosmos.chain-archive-manifest/v1", "created": stamp, "items": []}
    bad = 0
    for p, l, live, age in picks:
        slug = l["path"].replace("~/Desktop/", "").replace("/ledger/", "__").replace("/", "_").replace(" ", "_")
        gz = out / f"{slug}.gz"
        with open(p, "rb") as src, gzip.open(gz, "wb", 9) as dst:
            shutil.copyfileobj(src, dst)
        src_sha = file_sha(p)
        h = hashlib.sha256()
        with gzip.open(gz, "rb") as fh:  # verify by reading back
            for c in iter(lambda: fh.read(1 << 20), b""):
                h.update(c)
        ok = h.hexdigest() == src_sha
        bad += 0 if ok else 1
        manifest["items"].append({"source": l["path"], "archive": gz.name, "source_bytes": l["bytes"],
                                  "source_sha256": src_sha, "archive_sha256": file_sha(gz),
                                  "archive_bytes": gz.stat().st_size, "chain_id": l["chain_id"],
                                  "height": l["height"], "tip_hash": l["tip_hash"],
                                  "kind": "live-copy" if live else "finished", "readback_verified": ok})
        print(("OK   " if ok else "FAIL ") + gz.name)
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=1))
    print(f"wrote {out}\nverified {len(picks) - bad}/{len(picks)}; local files untouched.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
