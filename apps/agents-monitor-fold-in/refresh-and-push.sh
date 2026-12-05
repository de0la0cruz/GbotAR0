#!/bin/bash
# Agents Monitor refresh (GbotAR0 fold-in). One pass: regenerate the monitor feed, build the public projection, privacy-gate it,
# POST it to the website (owner key from ~/.edgar-ai-apps/write_key, same key the host heartbeat uses; never printed), log one line.
# Write-forward: writes only under /workspace/agents-monitor-feed (latest files are regenerated outputs; ledger/refresh.jsonl only grows).
# Read-only on the Agents Monitor repo, agents-backlog and the GbotAR0 master task lists. No GitHub push. No Mini access.
# Usage: refresh-and-push.sh [--once] | [--loop [SEC]]  (default loop 300)
set -u
FEED=/workspace/agents-monitor-feed
AM="/workspace/edgars-ai-applications/02-independent-bot-apps/Agents Monitor"
SITE=/workspace/agents-backlog-site
BASE="$(cat "$HOME/.edgar-ai-apps/base_url" 2>/dev/null || echo https://edgar-ai-apps.edgaraiapps.workers.dev)"
KEYF="$HOME/.edgar-ai-apps/write_key"
export PRIVACY_TERMS_FILE="$HOME/.config/agents-backlog/public-gate-terms.txt"
once() {
  local ts rc code="skip" gate="skip" cnt=""
  ts="$(date '+%Y-%m-%dT%H:%M:%S%z')"
  exec 9>"$FEED/.refresh.lock"; flock -n 9 || { echo "$ts busy" >> "$FEED/ledger/refresh.log"; return 0; }
  cnt="$(python3 "$AM/tools/refresh-roster.py" --root "$FEED" --state-dir "$FEED/state" --curated "$AM/data/work-curated.json" --owners "$AM/data/app-owners.json" \
        --mtl /workspace/GbotAR0/apps/master-task-list/master-task-list.json --ct /workspace/GbotAR0/apps/agent-roster/master-critical-tasks.json 2>&1 | tail -1)"; rc=$?
  if python3 "$SITE/scripts/build-agents-monitor.py" --feed "$FEED" --out "$FEED/public/agents-monitor.public.latest.json" >/dev/null 2>&1; then
    if python3 "$SITE/scripts/privacy_gate.py" scan "$FEED/public/agents-monitor.public.latest.json" >/dev/null 2>&1; then
      gate=pass
      if [ -r "$KEYF" ]; then
        code="$(curl -s -m 30 -o "$FEED/public/last-ingest-response.json" -w '%{http_code}' -X POST -H "x-edgar-key: $(cat "$KEYF")" -H 'content-type: application/json' --data-binary @"$FEED/public/agents-monitor.public.latest.json" "$BASE/api/agents-monitor/ingest")"
      else code="nokey"; fi
    else gate=HIT; fi
  else gate=build-failed; fi
  printf '{"ts":"%s","refresh":%s,"gate":"%s","ingest_http":"%s","sha256_agents_work":"%s"}\n' "$ts" "${cnt:-null}" "$gate" "$code" "$(sha256sum "$FEED/state/monitor-data/agents-work.json" | cut -c1-16)" >> "$FEED/ledger/refresh.jsonl"
  flock -u 9
}
case "${1:-}" in
  --loop) iv="${2:-300}"; while true; do once; sleep "$iv"; done ;;
  *) once ;;
esac
