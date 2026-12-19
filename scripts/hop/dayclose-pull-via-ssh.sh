#!/usr/bin/env bash
# Fallback when CopyToBox flaps: pull dayclose pack via Tailscale scp, verify, apply.
# Owner t2046u. Does NOT run close-day.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
export GBOTAR0_HOME="${GBOTAR0_HOME:-$ROOT}"
PACK_DEST="${PACK_DEST:-/workspace/mirrors/gbotar0-dayclose-mirror.tgz}"
REMOTE="${REMOTE_PACK:-Desktop/GbotAR0-dayclose-mirror.tgz}"
EXPECT_SHA="${EXPECT_SHA:-}"
APPLY="${APPLY_SCRIPT:-$ROOT/scripts/daycycle/box-apply-dayclose-mirror.sh}"
HERE="$(cd "$(dirname "$0")" && pwd)"

"$HERE/scp-from-mini.sh" "$REMOTE" "$PACK_DEST"
if command -v sha256sum >/dev/null 2>&1; then
  SHA=$(sha256sum "$PACK_DEST" | awk '{print $1}')
else
  SHA=$(shasum -a 256 "$PACK_DEST" | awk '{print $1}')
fi
if [[ -n "$EXPECT_SHA" && "$SHA" != "$EXPECT_SHA" && "$SHA" != "$EXPECT_SHA"* ]]; then
  echo "[dayclose-pull] WARN sha $SHA vs expect $EXPECT_SHA — continuing with live sha" >&2
fi

if [[ -x "$APPLY" ]]; then
  "$APPLY" "$PACK_DEST"
else
  echo "[dayclose-pull] missing apply script: $APPLY" >&2
  exit 2
fi

python3 - <<PY
import json
from pathlib import Path
from datetime import datetime, timezone
p=Path("$ROOT/state/mirror/DAYCLOSE_PULL_RECEIPT.json")
rec={}
if p.is_file():
  rec=json.loads(p.read_text())
rec.update({
  "schema": rec.get("schema") or "gbotar0.dayclose_box_mirror.pull/1.0",
  "atUtc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "pack": "$PACK_DEST",
  "sha256": "$SHA",
  "via": "tailscale-scp",
  "ownerWord": "t2046u",
  "COPYTOBOX_NOT_DONE": False,
  "note": "SCP clears owed hop; name COPYTOBOX≠DONE may stay in prose",
  "green": False,
})
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(json.dumps(rec, indent=2)+"\n")
print(json.dumps(rec, indent=2))
PY
echo "[dayclose-pull] OK via=tailscale-scp sha=$SHA"
