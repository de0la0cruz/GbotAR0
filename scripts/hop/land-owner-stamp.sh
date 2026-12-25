#!/usr/bin/env bash
# Land Owner stamp JSON onto Mini owner path AND GbotAR0 courier.
# Usage: land-owner-stamp.sh STAMP.json SECTOR
# Does NOT mutate stamp bytes. LANDED_ON_MINI ≠ DONE.
set -euo pipefail
STAMP="${1:?STAMP.json}"
SECTOR="${2:?sector e.g. s13b}"
source "$(cd "$(dirname "$0")" && pwd)/../../lib/private-addresses.sh"
MINI_IP="${MINI_IP:-$([ -n "${MINI_HOST:-}" ] || private_addr MINI_TAILSCALE_IP)}" || exit 2
HOST="${MINI_HOST:-edgardelacruz@${MINI_IP}}"
WT="${WORKTREE:-/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2}"
GBOT="${GBOTAR0_MINI:-/Users/edgardelacruz/Desktop/GbotAR0}"
BASE=$(basename "$STAMP")
test -f "$STAMP"
HERE="$(cd "$(dirname "$0")" && pwd)"

OWNER_DIR="$WT/.agng/state/owner/$SECTOR"
COURIER_DIR="$GBOT/state/relay/courier/$SECTOR"

ssh -o BatchMode=yes -o ConnectTimeout=15 "$HOST" "mkdir -p '$OWNER_DIR' '$COURIER_DIR'"
"$HERE/scp-to-mini.sh" "$STAMP" "$OWNER_DIR/$BASE"
"$HERE/scp-to-mini.sh" "$STAMP" "$COURIER_DIR/$BASE"

if [[ -f "${STAMP}.sha256" ]]; then
  "$HERE/scp-to-mini.sh" "${STAMP}.sha256" "$OWNER_DIR/${BASE}.sha256"
  "$HERE/scp-to-mini.sh" "${STAMP}.sha256" "$COURIER_DIR/${BASE}.sha256"
fi

LATEST_NAME=$(python3 -c "import re,sys; b=sys.argv[1]; m=re.match(r'(OWNER_DECISION_[^.]+)', b); print((m.group(1) if m else b.rsplit('.',2)[0])+'.LATEST.json')" "$BASE")
"$HERE/scp-to-mini.sh" "$STAMP" "$OWNER_DIR/$LATEST_NAME"
"$HERE/scp-to-mini.sh" "$STAMP" "$COURIER_DIR/$LATEST_NAME"

if command -v sha256sum >/dev/null 2>&1; then
  SHA=$(sha256sum "$STAMP" | awk '{print $1}')
else
  SHA=$(shasum -a 256 "$STAMP" | awk '{print $1}')
fi
python3 - <<PY
import json
from datetime import datetime, timezone
print(json.dumps({
  "schema":"gbotar0.owner_stamp_land/1.0",
  "atUtc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "stamp":"$BASE",
  "sha256":"$SHA",
  "sector":"$SECTOR",
  "via":"tailscale-scp",
  "targets":["$OWNER_DIR/$BASE","$COURIER_DIR/$BASE"],
  "LANDED_ON_MINI":True,
  "DONE":False,
  "green":False,
  "ownerWord":"t2046u",
  "next":"pin MATCH · mint/bind IR · inject_clean · land · chase ER",
}, indent=2))
PY
echo "[land-owner-stamp] LANDED_ON_MINI ≠ DONE sha=$SHA"
