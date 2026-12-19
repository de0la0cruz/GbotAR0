#!/bin/bash
# poll every 25s up to ~12 min; log directory state
S=/workspace/GbotAR0/docs/contracts/ollama-synthesis
for i in $(seq 1 22); do
  echo "$(date '+%H:%M:%S') $(ls $S | tr '\n' ' ') manifest=$( [ -f /workspace/GbotAR0/INTEGRATION-MANIFEST-2026-12-19.md ] && echo yes || echo no) sop=$( [ -f /workspace/GbotAR0/SOP-Working-With-Edgar.md ] && echo yes || echo no) synth_proc=$(pgrep -f ollama_merge_synthesizer.py >/dev/null && echo running || echo done)"
  [ -f /workspace/GbotAR0/INTEGRATION-MANIFEST-2026-12-19.md ] && break
  sleep 25
done
echo POLL_END $(date '+%H:%M:%S')
