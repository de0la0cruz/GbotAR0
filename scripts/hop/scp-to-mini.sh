#!/usr/bin/env bash
# Push SRC (box) → DEST on Mini. Usage: scp-to-mini.sh SRC DEST
set -euo pipefail
SRC="${1:?SRC}"
DEST="${2:?DEST}"
MINI_IP="${MINI_IP:-100.127.206.115}"
HOST="${MINI_HOST:-edgardelacruz@${MINI_IP}}"
test -e "$SRC"
scp -o BatchMode=yes -o ConnectTimeout=15 "$SRC" "$HOST:$DEST"
echo "[scp-to-mini] $SRC → $HOST:$DEST"
