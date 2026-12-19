# Syncing Mini backward outputs into the box (manual / coordinator step)

The Mac mini backward worker writes S050.md .. S026.md (+ .json) to
  Mini: ~/relay-work/final-500p-mini-out/
There is no SSH or Tailscale path from the box to the Mini (Mini Ollama is bound to 127.0.0.1 and the
tailnet address answers 403), so finished Mini sections are carried over through the Mini machine shell:

1. On the Mini:  cd ~/relay-work/final-500p-mini-out && COPYFILE_DISABLE=1 tar czf - S0*.md S0*.json | base64
2. On the box:   decode into /workspace/GbotAR0/Chaucer/final-500p-pass/mini-out/ and check sha256 against the Mini.
3. On the box:   python3 assemble.py   (stages mini-out/SNNN.md into out/ when out/ lacks it; refuses if any section is missing)

Already staged: S050.md + S050.json (sha256 verified 2026-12-18 09:21 ET).
