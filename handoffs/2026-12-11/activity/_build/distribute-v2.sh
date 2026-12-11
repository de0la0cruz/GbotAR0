#!/bin/bash
SRC="$HOME/Desktop/GbotAR0/handoffs/2026-12-11/activity/BOT-ACTIVITY-RECORD-2026-12-11-v2.md"
[ "$(shasum -a 256 "$SRC" | cut -c1-64)" = 35d793c0a8c5b9ea6e3b881dfd346c9f6a596511745cc45f2a58869d175a8ade ] || { echo SHA-MISMATCH; exit 1; }
NAME=BOT-ACTIVITY-RECORD-2026-12-11.md
MODE=${1:-dry}
TSV="$HOME/Desktop/GbotAR0/handoffs/2026-12-11/activity/APP-FOLDERS-studio.tsv"
BASE="$HOME/Desktop/Edgar's AI Applications"
seen=" "
tail -n +2 "$TSV" | cut -f1 | while IFS= read -r n; do
  [ "$n" = ".claude" ] && { echo "SKIP(config dir, not an app)	$n"; continue; }
  d="$BASE/$n"
  [ -d "$d" ] || { echo "SKIP(not a dir)	$n"; continue; }
  rp=$(cd "$d" && pwd -P)
  [ -w "$rp" ] || { echo "FAIL(not writable)	$n	$rp"; continue; }
  ex=""; remote="-"; top="-"
  if top=$(git -C "$rp" rev-parse --show-toplevel 2>/dev/null); then
    ex=$(git -C "$rp" rev-parse --path-format=absolute --git-path info/exclude 2>/dev/null)
    remote=$(git -C "$rp" remote get-url origin 2>/dev/null || echo NO-REMOTE)
  else top="-"; fi
  tgt="$rp/BOT-ACTIVITY-RECORD-2026-12-11-v2.md"
  if [ "$MODE" = apply ]; then
    if [ -n "$ex" ]; then mkdir -p "$(dirname "$ex")"; for x in "$NAME" BOT-ACTIVITY-RECORD-2026-12-11-v2.md; do grep -qxF "$x" "$ex" 2>/dev/null || echo "$x" >> "$ex"; done; fi
    set -C
    if cp -n "$SRC" "$tgt" 2>/dev/null && [ -f "$tgt" ]; then echo "OK	$n	$rp	git=$top	remote=$remote"; else echo "FAIL(copy)	$n	$rp"; fi
  else
    echo "PLAN	$n	$rp	git=$top	remote=$remote	exclude=${ex:--}"
  fi
done
