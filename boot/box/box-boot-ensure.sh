#!/bin/bash
# box-boot-ensure.sh — box (Relay's computer) boot keeper (GbotAR0, 2026-12-16).
# The box has no systemd/cron (PID 1 is tini) and no xfce4-session, so XDG autostart is NOT honored.
# Started from the guarded ~/.bashrc hook "box-boot-ensure" (first shell after a box restart).
# Single instance via flock. It:
#   1. starts box Ollama if down (ollama-autostart.sh ensure-quiet),
#   2. opens the "ollama log" xfce4-terminal on the visible display once per boot (retries ~10 min for X),
#   3. re-warms qwen2.5-3b-hf:latest with keep_alive -1 every 10 minutes (ollama-warm).
# Usage: box-boot-ensure.sh [daemon|once|status]
unset BASH_ENV ENV
set -u
BIN="$HOME/.local/ollama/bin"
STATE="$HOME/.local/share/ollama"
LOG="$STATE/box-boot-ensure.log"
LOCK="$STATE/box-boot-ensure.lock"
OLOG="$STATE/ollama-serve.log"
MODELS="${BOX_WARM_MODELS:-qwen2.5-3b-hf:latest}"
export OLLAMA_WARM_LOG="$STATE/ollama-warm.log"
mkdir -p "$STATE"
log() { echo "$(date '+%F %T %Z') $*" >> "$LOG"; }
term_running() { pgrep -f "tail -n 20 -F $OLOG" >/dev/null 2>&1; }
open_term() {
  term_running && return 0
  command -v xfce4-terminal >/dev/null || return 1
  for d in 2 1; do
    [ -S "/tmp/.X11-unix/X$d" ] || continue
    rt="/tmp/xdg-runtime-box-$d"
    env DISPLAY=":$d" XDG_RUNTIME_DIR="$rt" DBUS_SESSION_BUS_ADDRESS="unix:path=$rt/bus" \
      setsid nohup xfce4-terminal --title "ollama log" -x tail -n 20 -F "$OLOG" >/dev/null 2>&1 < /dev/null &
    sleep 3
    term_running && { log "opened ollama log terminal on :$d"; return 0; }
  done
  return 1
}
once() {
  "$BIN/ollama-autostart.sh" ensure-quiet >/dev/null 2>&1 || log "ollama-autostart failed"
  # shellcheck disable=SC2086
  "$BIN/ollama-warm" --wait 120 $MODELS >/dev/null 2>&1 || log "warm round reported a failure (see $OLLAMA_WARM_LOG)"
}
case "${1:-daemon}" in
  status)
    if pgrep -f "box-boot-ensure.sh daemon" >/dev/null; then echo "box-boot-ensure: RUNNING"; else echo "box-boot-ensure: NOT running"; fi
    if term_running; then echo "log terminal: open"; else echo "log terminal: not open"; fi
    tail -n 3 "$LOG" 2>/dev/null; exit 0 ;;
  once) once; open_term; exit 0 ;;
  daemon)
    exec 9>"$LOCK"
    flock -n 9 || exit 0
    log "daemon start pid $$"
    tries=0
    until open_term; do tries=$((tries+1)); [ $tries -ge 20 ] && { log "no X display / terminal after 20 tries"; break; }; sleep 30; done
    while true; do once; sleep 600; done ;;
esac
