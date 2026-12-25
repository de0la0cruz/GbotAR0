#!/bin/bash
# GAR-78 — write-forward Olympus action-event emitter. Works on macOS + Linux (bash, curl, perl only).
# Usage: emit-event.sh <type> "<text>" [device] [source]
#   env: OLYMPUS_HUB     hub base URL (default port 8790 on STUDIO_TAILSCALE_IP, read from the private address note)
#        OLYMPUS_DEVICE  device label (default: short hostname)
#        OLYMPUS_ICLOUD_INBOX  iCloud fallback dropbox (default: iCloud Drive/Chaucer/REALTIME/inbox-<device>/ if present)
#        OLYMPUS_SPOOL   local spool dir (default ~/.olympus-spool) when nothing is reachable
# Behaviour: (1) flush any spooled events, (2) POST to hub /api/event (instant),
#            (3) on failure drop a JSON file in the iCloud inbox (eventual; Studio watcher ingests it),
#            (4) else spool locally and retry on the next call. Never deletes anything except a spool file AFTER a confirmed 200.
set -u
private_addr() { # NAME -> value from this machine's private address note (never in the repository)
  local f v
  for f in "${GBOTAR0_ADDRESSES:-}" "$HOME/.gbotar0/private-addresses.env" "$HOME/Desktop/GbotAR0/state/private-addresses.env"; do
    [ -r "$f" ] || continue
    v="$(sed -n "s/^$1=\([^[:space:]#]*\).*/\1/p" "$f" 2>/dev/null | head -n 1)"
    [ -n "$v" ] && { printf '%s\n' "$v"; return 0; }
  done
  return 1
}
HUB="${OLYMPUS_HUB:-}"
if [ -z "$HUB" ]; then
  if A="$(private_addr STUDIO_TAILSCALE_IP)"; then HUB="http://$A:8790"
  else echo "emit-event: no private address note, so the hub is skipped and the event is kept for later" >&2; fi
fi
DEV="${OLYMPUS_DEVICE:-$(hostname -s 2>/dev/null || echo unknown)}"
SPOOL="${OLYMPUS_SPOOL:-$HOME/.olympus-spool}"
ICL="${OLYMPUS_ICLOUD_INBOX:-}"
if [ -z "$ICL" ]; then
  B="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Chaucer/REALTIME"
  [ -d "$B" ] && ICL="$B/inbox-$(echo "$DEV" | tr 'A-Z' 'a-z' | tr -c 'a-z0-9\n-' '-' | sed 's/-*$//')"
fi
TYPE="${1:-note}"; TEXT="${2:-}"; DEVICE="${3:-$DEV}"; SRC="${4:-emit-event.sh@$DEV}"
esc() { printf '%s' "$1" | perl -0pe 's/\\/\\\\/g; s/"/\\"/g; s/\n/\\n/g; s/\r/\\r/g; s/\t/\\t/g; s/([\x00-\x08\x0b\x0c\x0e-\x1f])/sprintf("\\u%04x",ord($1))/ge'; }
TS="$(date -u +%Y-%m-%dT%H:%M:%S.000Z)"
ID="emit-$DEV-$(date +%s)-$$-$RANDOM"
BODY="{\"id\":\"$ID\",\"ts\":\"$TS\",\"host\":\"$(esc "$DEV")\",\"type\":\"$(esc "$TYPE")\",\"source\":\"$(esc "$SRC")\",\"device\":\"$(esc "$DEVICE")\",\"text\":\"$(esc "$TEXT")\"}"
post() { [ -n "$HUB" ] || return 0; curl -sS -m 5 -o /dev/null -w '%{http_code}' -H 'content-type: application/json' --data-binary "$1" "$HUB/api/event" 2>/dev/null; }
# 1. flush spool (oldest first)
if [ -d "$SPOOL" ]; then for f in $(ls "$SPOOL"/*.json 2>/dev/null | sort); do [ "$(post "$(cat "$f")")" = "200" ] && rm -f "$f" || break; done; fi
# 2. live POST
if [ "$(post "$BODY")" = "200" ]; then echo "emitted:hub:$ID"; exit 0; fi
# 3. iCloud dropbox fallback
if [ -n "$ICL" ] && mkdir -p "$ICL" 2>/dev/null && printf '%s\n' "$BODY" > "$ICL/$ID.json" 2>/dev/null; then echo "emitted:icloud-inbox:$ID"; exit 0; fi
# 4. local spool
mkdir -p "$SPOOL" && printf '%s\n' "$BODY" > "$SPOOL/$ID.json" && echo "emitted:spooled:$ID" && exit 0
echo "emit FAILED" >&2; exit 1
