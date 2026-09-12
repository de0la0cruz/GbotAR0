#!/usr/bin/env bash
# Box-side pull. Prefer the sharded pack. Full tgz is cold-box fallback.
# First hop on an old box: extract APPLY.py from the pack (this script may not exist yet).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export GBOTAR0_HOME="${GBOTAR0_HOME:-$ROOT}"
PACK="${1:-/workspace/mirrors/gbotar0-shard.tgz}"
FULL="${GBOTAR0_FULL:-/workspace/mirrors/gbotar0-mirror.tgz}"

if [[ ! -e "$PACK" && -f "${HOME}/Desktop/GbotAR0-shard.tgz" ]]; then
  PACK="${HOME}/Desktop/GbotAR0-shard.tgz"
fi
if [[ ! -e "$PACK" && -d "${HOME}/Desktop/GbotAR0-shards" ]]; then
  PACK="${HOME}/Desktop/GbotAR0-shards"
fi

apply_pack() {
  local pack="$1" dest="$2"
  if [[ -f "$ROOT/lib/update/apply.py" ]]; then
    python3 "$ROOT/lib/update/apply.py" --dest "$dest" --pack "$pack"
    return
  fi
  if [[ -d "$pack" && -f "$pack/APPLY.py" ]]; then
    python3 "$pack/APPLY.py" --dest "$dest" --pack "$pack"
    return
  fi
  if [[ -f "$pack" ]]; then
    local work
    work="$(mktemp -d)"
    tar xzf "$pack" -C "$work"
    if [[ -f "$work/APPLY.py" ]]; then
      python3 "$work/APPLY.py" --dest "$dest" --pack "$pack"
      return
    fi
  fi
  echo "no APPLY.py in pack and no lib/update/apply.py on this tree" >&2
  return 1
}

if [[ -e "$PACK" ]]; then
  apply_pack "$PACK" "$GBOTAR0_HOME"
  exec "$ROOT/bin/gbotar0" mirror-pull-receipt
fi

if [[ -f "$FULL" ]]; then
  echo "no shard pack; extracting full $FULL (cold-box fallback)" >&2
  parent="$(dirname "$GBOTAR0_HOME")"
  mkdir -p "$parent"
  COPYFILE_DISABLE=1 tar xzf "$FULL" -C "$parent"
  exec "$ROOT/bin/gbotar0" mirror-pull-receipt
fi

echo "no shard at $PACK and no full tgz at $FULL" >&2
exit 1
