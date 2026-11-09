#!/usr/bin/env bash
# Playable hop: after close-day (or with it), pack today's Mini GbotAR0 updates
# for Face CopyToBox → box apply. Owner t2040u. Fallback: Tailscale scp (t2046u).
# Chain (→ = inspect): close_receipt? → update ship → dayclose pack → CopyToBox|tailscale-scp → RECEIPT
# Include scripts/hop + topology SOPs when packing (FILE_IN_PACKAGE).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
export GBOTAR0_HOME="${GBOTAR0_HOME:-$ROOT}"
export PATH="$ROOT/bin:$PATH"
DESKTOP="$(dirname "$ROOT")"
DAY="${1:-$(TZ=America/Detroit date +%Y-%m-%d)}"
OUT="$DESKTOP/GbotAR0-dayclose-mirror.tgz"
RECEIPT_DIR="$ROOT/state/mirror"
mkdir -p "$RECEIPT_DIR" "$ROOT/daycycle/archive/$DAY"

# 1) Prefer existing close; do not remint if CLOSE_RECEIPT present unless FORCE=1
CLOSE_RECEIPT="$ROOT/daycycle/archive/$DAY/CLOSE_RECEIPT.json"
if [[ ! -f "$CLOSE_RECEIPT" && "${SKIP_CLOSE:-0}" != "1" ]]; then
  echo "[box-mirror-day] no CLOSE_RECEIPT for $DAY — run: gbotar0 close-day" >&2
  if [[ "${RUN_CLOSE:-0}" == "1" ]]; then
    gbotar0 close-day
  else
    echo "[box-mirror-day] set RUN_CLOSE=1 to close-day here, or SKIP_CLOSE=1 to pack only" >&2
  fi
fi

# 2) Ship changed package bytes (everyday shard)
gbotar0 update ship || true

# 3) Day-close pack = shard wrapper + today's archive/handoff + scripts/docs touched
#    Full enough that box gets the day's SOPs/playables/scripts, not only app.json.
STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT
mkdir -p "$STAGE/daycycle/archive" "$STAGE/daycycle/handoff" "$STAGE/meta"

# always include ship artifact if present
if [[ -f "$DESKTOP/GbotAR0-shard.tgz" ]]; then
  cp -f "$DESKTOP/GbotAR0-shard.tgz" "$STAGE/GbotAR0-shard.tgz"
fi
if [[ -d "$DESKTOP/GbotAR0-shards" ]]; then
  cp -a "$DESKTOP/GbotAR0-shards" "$STAGE/GbotAR0-shards" || true
fi

# today's close archive + handoff
[[ -d "$ROOT/daycycle/archive/$DAY" ]] && cp -a "$ROOT/daycycle/archive/$DAY" "$STAGE/daycycle/archive/$DAY"
[[ -d "$ROOT/daycycle/handoff" ]] && cp -a "$ROOT/daycycle/handoff/." "$STAGE/daycycle/handoff/"
# playables / scripts / ops SOPs that must land on box
for rel in \
  scripts/tier-a \
  scripts/daycycle \
  scripts/lean \
  docs/operations/BOX_KERNEL_FACE_POKER.v1.md \
  docs/operations/MINI_GLASS_WATCHER.v1.md \
  docs/operations/LEAN_CHASE.SOP.v1.md \
  docs/operations/DAYCLOSE_BOX_MIRROR.SOP.v1.md \
  docs/operations/TAILSCALE_BOX_MINI_HOP.SOP.v1.md \
  docs/operations/DUAL_TIER_TOPOLOGY.SOP.v1.md \
  docs/operations/OWNER_ADMIT_FAN.SOP.v1.md \
  docs/operations/FILE_IN_PACKAGE.SOP.v1.md \
  docs/sops/BOX_MIRROR.SOP.md \
  docs/operations/SEQUENCES.md \
  lib/sequences/catalog.py \
  lib/sequences/cli.py \
  aide/BOX_MIRROR_DAY.SEQUENCE.v1.json \
  schemas/watcher-last.schema.json \
  state/lean \
  app.json
 do
  if [[ -e "$ROOT/$rel" ]]; then
    mkdir -p "$STAGE/GbotAR0/$(dirname "$rel")"
    cp -a "$ROOT/$rel" "$STAGE/GbotAR0/$rel"
  fi
done

# meta
python3 - <<PY
import json, hashlib, os
from pathlib import Path
from datetime import datetime, timezone
day=os.environ.get("DAY","$DAY")
stage=Path("$STAGE")
out_paths=[]
for p in stage.rglob("*"):
  if p.is_file():
    out_paths.append(str(p.relative_to(stage)))
meta={
  "schema":"gbotar0.dayclose_box_mirror/1.0",
  "day":"$DAY",
  "atUtc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "ownerWord":"t2040u",
  "source":"$ROOT",
  "files":sorted(out_paths),
  "copyToBox":{"from":"$OUT","to":"/workspace/mirrors/gbotar0-dayclose-mirror.tgz"},
  "boxApply":"tar xzf /workspace/mirrors/gbotar0-dayclose-mirror.tgz -C /tmp && (test -f /tmp/.../APPLY or merge GbotAR0/ into /home/box/GbotAR0); prefer gbotar0 update apply on embedded shard",
  "never":["box as second writer","invent GREEN","skip CopyToBox because Mini wrote"]
}
(stage/"meta"/"DAYCLOSE_MIRROR.json").write_text(json.dumps(meta, indent=2)+"\n")
print(json.dumps({"day":"$DAY","n_files":len(out_paths)}, indent=2))
PY

tar -C "$STAGE" -czf "$OUT" .
SHA=$(shasum -a 256 "$OUT" | awk '{print $1}')
BYTES=$(wc -c < "$OUT" | tr -d ' ')
python3 - <<PY
import json
from pathlib import Path
from datetime import datetime, timezone
rec={
  "schema":"gbotar0.dayclose_box_mirror.receipt/1.0",
  "day":"$DAY",
  "atUtc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "path":"$OUT",
  "sha256":"$SHA",
  "bytes":int("$BYTES"),
  "ownerWord":"t2040u",
  "next":"Face CopyToBox → /workspace/mirrors/gbotar0-dayclose-mirror.tgz → box apply → gbotar0 version",
  "INJECTED_NOT_DONE":True,
  "COPYTOBOX_NOT_DONE":True
}
p=Path("$RECEIPT_DIR/DAYCLOSE_MIRROR_RECEIPT.json")
p.write_text(json.dumps(rec, indent=2)+"\n")
Path(str(p)+".sha256").write_text("$SHA  DAYCLOSE_MIRROR_RECEIPT.json\n")
# also dated
p2=Path("$RECEIPT_DIR/DAYCLOSE_MIRROR_RECEIPT.$DAY.json")
p2.write_text(json.dumps(rec, indent=2)+"\n")
print(json.dumps(rec, indent=2))
PY
echo "[box-mirror-day] packed $OUT sha=$SHA bytes=$BYTES"
echo "[box-mirror-day] NEXT: CopyToBox then box apply — COPYTOBOX≠DONE until then"
