#!/usr/bin/env bash
# Pull SRC from Mini → DEST on box. Usage: scp-from-mini.sh SRC DEST
set -euo pipefail
SRC="${1:?SRC}"
DEST="${2:?DEST}"
source "$(cd "$(dirname "$0")" && pwd)/../../lib/private-addresses.sh"
MINI_IP="${MINI_IP:-$([ -n "${MINI_HOST:-}" ] || private_addr MINI_TAILSCALE_IP)}" || exit 2
HOST="${MINI_HOST:-edgardelacruz@${MINI_IP}}"
mkdir -p "$(dirname "$DEST")"
scp -o BatchMode=yes -o ConnectTimeout=15 "$HOST:$SRC" "$DEST"
echo "[scp-from-mini] $HOST:$SRC → $DEST"
ls -la "$DEST"
