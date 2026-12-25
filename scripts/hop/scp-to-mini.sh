#!/usr/bin/env bash
# Push SRC (box) → DEST on Mini. Usage: scp-to-mini.sh SRC DEST
set -euo pipefail
SRC="${1:?SRC}"
DEST="${2:?DEST}"
source "$(cd "$(dirname "$0")" && pwd)/../../lib/private-addresses.sh"
MINI_IP="${MINI_IP:-$([ -n "${MINI_HOST:-}" ] || private_addr MINI_TAILSCALE_IP)}" || exit 2
HOST="${MINI_HOST:-edgardelacruz@${MINI_IP}}"
test -e "$SRC"
scp -o BatchMode=yes -o ConnectTimeout=15 "$SRC" "$HOST:$DEST"
echo "[scp-to-mini] $SRC → $HOST:$DEST"
