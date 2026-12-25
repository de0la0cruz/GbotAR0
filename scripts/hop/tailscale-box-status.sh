#!/usr/bin/env bash
# Box-side: tailscaled up? status? ping Mini? → hop mode. Owner t2046u.
# Never invent GREEN. Look-only unless WRITE_HOP=1.
set -euo pipefail
source "$(cd "$(dirname "$0")" && pwd)/../../lib/private-addresses.sh"
MINI_IP="${MINI_IP:-$(private_addr MINI_TAILSCALE_IP)}" || exit 2
MINI_HOST="${MINI_HOST:-edgardelacruz@${MINI_IP}}"
SOCK="${TAILSCALED_SOCKET:-/var/run/tailscale/tailscaled.sock}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT_DIR="${GBOTAR0_HOME:-$ROOT}/state/minilink"
mkdir -p "$OUT_DIR"

ts_up=0
pgrep -x tailscaled >/dev/null 2>&1 && ts_up=1
[[ -S "$SOCK" ]] || ts_up=0

status_txt=""
if command -v tailscale >/dev/null 2>&1 && [[ $ts_up -eq 1 ]]; then
  status_txt=$(tailscale status 2>/dev/null | head -40 || true)
fi

ping_ok=0
if [[ $ts_up -eq 1 ]]; then
  if ping -c 1 -W 2 "$MINI_IP" >/dev/null 2>&1; then
    ping_ok=1
  fi
fi

ssh_ok=0
if [[ $ts_up -eq 1 ]]; then
  if ssh -o BatchMode=yes -o ConnectTimeout=8 "$MINI_HOST" true 2>/dev/null; then
    ssh_ok=1
  fi
fi

flap="unknown"
if [[ -f "$OUT_DIR/FLAP.json" ]]; then
  flap=$(python3 -c "import json;print(json.load(open('$OUT_DIR/FLAP.json')).get('state','unknown'))" 2>/dev/null || echo unknown)
fi

mode="blocked"
if [[ $ssh_ok -eq 1 ]]; then
  if [[ "$flap" == "CU_FLAPPING" ]]; then
    mode="tailscale-scp"
  else
    mode="copytobox"
  fi
fi

export TS_UP="$ts_up" PING_OK="$ping_ok" SSH_OK="$ssh_ok" FLAP="$flap" MODE="$mode" MINI_IP OUT_DIR
export STATUS_TXT="$status_txt"
python3 <<'PY'
import json, os
from datetime import datetime, timezone
from pathlib import Path
rec={
  "schema":"gbotar0.mini_hop/1.0",
  "atUtc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "ownerWord":"t2046u",
  "green":False,
  "live":False,
  "tailscaled":bool(int(os.environ.get("TS_UP","0"))),
  "mini_ip":os.environ.get("MINI_IP"),
  "ping_ok":bool(int(os.environ.get("PING_OK","0"))),
  "ssh_ok":bool(int(os.environ.get("SSH_OK","0"))),
  "flap":os.environ.get("FLAP"),
  "mode":os.environ.get("MODE"),
  "peers":{"box":"gbotar0-box","mini":"edgars-mac-mini","air":"agng-aen-rpc"},
  "law":"ListMachines green ≠ CopyToBox alive · hop ≠ second writer · mirror-flap ≠ inject-liveness",
  "never":["invent GREEN","100.x in public MCP","box second writer"],
  "status_head":"\n".join((os.environ.get("STATUS_TXT") or "").splitlines()[:8]),
}
path=Path(os.environ["OUT_DIR"])/"HOP.json"
if os.environ.get("WRITE_HOP") == "1":
  path.write_text(json.dumps(rec, indent=2)+"\n")
print(json.dumps(rec, indent=2))
PY
