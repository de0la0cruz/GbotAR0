#!/usr/bin/env bash
# Box-side apply for dayclose mirror pack. Owner t2040u.
# Hop: prefer CopyToBox; fallback scripts/hop/dayclose-pull-via-ssh.sh (t2046u).
# Receipt may set via=copytobox|tailscale-scp — SCP also clears owed hop.
set -euo pipefail
PACK="${1:-/workspace/mirrors/gbotar0-dayclose-mirror.tgz}"
DEST="${GBOTAR0_HOME:-/home/box/GbotAR0}"
test -f "$PACK"
STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT
tar xzf "$PACK" -C "$STAGE"
merge_tree() {
  local source="$1" target="$2"
  mkdir -p "$target"
  if command -v rsync >/dev/null 2>&1; then
    rsync -a "$source/" "$target/"
  else
    # Linux mirror may not have rsync. Merge dotfiles too; never delete extras.
    cp -a "$source/." "$target/"
  fi
}
# apply embedded shard first if present
if [[ -f "$STAGE/GbotAR0-shard.tgz" ]]; then
  if [[ -x "$DEST/bin/gbotar0" ]]; then
    "$DEST/bin/gbotar0" update apply "$STAGE/GbotAR0-shard.tgz"
  else
    echo "embedded shard requires the installed gbotar0 applier" >&2
    exit 1
  fi
fi
# merge staged GbotAR0 tree
if [[ -d "$STAGE/GbotAR0" ]]; then
  merge_tree "$STAGE/GbotAR0" "$DEST"
fi
# daycycle archive onto box (Owner t2040u: day's updates land on box)
if [[ -d "$STAGE/daycycle" ]]; then
  mkdir -p "$DEST/daycycle"
  merge_tree "$STAGE/daycycle" "$DEST/daycycle"
fi
# receipt
python3 - <<PY
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
pack=Path("$PACK")
sha=hashlib.sha256(pack.read_bytes()).hexdigest()
rec={
  "schema":"gbotar0.dayclose_box_mirror.pull/1.0",
  "atUtc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "pack":str(pack),
  "sha256":sha,
  "dest":"$DEST",
  "ownerWord":"t2040u",
  "COPYTOBOX_NOT_DONE":False
}
Path("$DEST/state/mirror").mkdir(parents=True, exist_ok=True)
Path("$DEST/state/mirror/DAYCLOSE_PULL_RECEIPT.json").write_text(json.dumps(rec, indent=2)+"\n")
print(json.dumps(rec, indent=2))
PY
"$DEST/bin/gbotar0" version 2>/dev/null || true
echo "[box-apply-dayclose] OK → $DEST"
