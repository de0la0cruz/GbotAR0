# Modus Operandi

Standing operating style for Email & Calendar Operations (updated 2026-12-04 6:32 PM ET). Newest dated instruction wins. Source: this repository's MODUS-OPERANDI.md, SOP.md, and GbotAR0 SOP-GitArchitecture / SOP-AppCreationModusOperandi (structure only).

1. **Write-forward only, no undo.** Move forward; never destroy the path behind. Status changes append a history row. _(source: GbotAR0 SOP-AppCreationModusOperandi / this MODUS-OPERANDI.md)_
2. **Secret-pattern scan before every commit.** scripts/secret-scan.sh must exit 0. Hits halt the commit. No tokens, keys, .env, phones, or personal emails. _(source: GbotAR0 SOP-GitArchitecture)_
3. **Double-ledger every action.** execution-log.md plus a master-task-list history entry. Authored is not executed. _(source: Chaucer GODISALIVE doctrine / this MODUS-OPERANDI.md)_
4. **Block tags instead of silent stalls.** When a path cannot be written, file [BLOCK:…] with a non-secret reason. _(source: this MODUS-OPERANDI.md §4)_
5. **Newest dated instruction wins.** This app's T−5 reminder, T−60 Zoom cancel, and no-overlap calendar rules supersede older Chaucer ladders. _(source: SOP.md 2026-12-03)_
6. **Zero fabrication.** Never invent GREEN or LIVE. Report only observed statuses and hashes. _(source: GbotAR0 SOP-AppCreationModusOperandi)_
7. **run.exe on every app and nested sub-app.** POSIX #!/usr/bin/env bash, chmod +x, --list / --help / direct plays via local Ollama Qwen. Required at every new app and nested sub-app root. _(source: this MODUS-OPERANDI.md §6 / SOP.md §10)_
8. **Discern then file.** Every chat prompt/response is classified by scripts/discern-update.js (Discerner 127.0.0.1:8795 or Ollama fallback) before write-forward updates. _(source: DISCERNER.md / GbotAR0 SOP-AppCreationModusOperandi §5)_
9. **Calendar availability and meeting existence (2026-12-03 afternoon).** Bookable window is 8 AM–9 PM ET daily except Tue/Fri 6–7 PM ET; enforce a 15-minute break between meetings; no overlaps; T−5 Apple Reminders. A scheduled interview without a Zoom link or a phone number does not exist — chase until received, then update the calendar invite and resend the link. Newest dated instruction wins over the earlier Tue/Thu hard-block label. _(source: 2026-12-03 afternoon operator instruction)_
10. **Operating files, never-idle, and handoff (2026-12-03).** SOUL.md, MEMORY.md, SOP.md, MODUS-OPERANDI.md and this ledger are read before acting. Three or more workers share one backlog and steal the next unblocked item from the longest queue (SOP section 13). Browser/GUI/host work goes to Grok Build TUI with the full context package; Ollama run.exe is the local lane (SOP section 14). _(source: t22u operator instruction 2026-12-03)_
11. **Standing Voice Generation Rule — ElevenLabs Creator via Chrome (2026-12-03 7:42 PM ET).** All videos and podcasts moving forward use ElevenLabs AI at the Creator tier, generated through Chrome. Voices are female or male, French or English, as specified. Never store ElevenLabs credentials in git. Integrates across all four hosts (Mac Studio, Mac Mini, MacBook Air, Linux box). See SOP.md section 15 and MODUS-OPERANDI.md section 11. _(source: 2026-12-03 7:42 PM ET operator standing rule)_

_Part of the [Master Task List](MASTER-TASK-LIST.md)._
