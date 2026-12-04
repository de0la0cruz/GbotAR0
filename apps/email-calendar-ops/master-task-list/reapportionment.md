# Reapportionment / Priority Allocation

Updated 2026-12-04 6:32 PM ET. **Real concurrency cap: 4-6 active workstreams.** Sixteen numbered tasks exist; only 4–6 should be active workstreams at once. Mail triage (1, 2, 7, 10) and quiz/contacts work (11, 12) may run in parallel; calendar writes (4, 5, 6, 13) stay sequential on the shared calendar path. Allocated slots remain 4 of a 4–6 cap; new tasks 10–16 are tracked at 0 slots until a later reapportionment frees capacity.

## Priority lanes
| Lane | Priority | Tasks | Allocated slots | Gate |
|---|---|---|---:|---|
| Four-day mail + portals | P0 | 1, 2, 7, 10 | 2 | Replies sent; categorized .txt split produced; no private bodies in git |
| Calendar / reminders / Zoom | P1 | 4, 5, 6, 13 | 1 | No overlaps; 8 AM–9 PM ET except Tue/Fri 6–7 PM ET; 15-minute gaps; T−5 reminder; meeting requires Zoom link or phone number |
| USPS Huntington category | P1 | 3 | 1 | Arrived only when physical piece is in hand; no images in git |
| Public tree hygiene | P2 | 8, 9, 16 | 0 | secret-scan and --check both green; run-lib.sh NODE_BIN fix tracked as task 16 |
| Quiz lists and shared profile | P0 | 11, 12 | 0 | Split quiz .txt produced; profile and contacts stay host-local |
| OS permissions and transcripts | P1 | 14, 15 | 0 | Permissions granted on Studio, Mini, and Air; transcripts delivered privately |

Total allocated slots: **4** of 4-6.

## Tasks by tier

### P0 — Mail, portals, and Zoom hygiene
- 1. Gmail triage last 4 days (in-progress, slots 1)
- 2. iCloud Mail triage last 4 days (in-progress, slots 1)
- 6. Zoom-link chaser T minus 60 (in-progress, slots 0)
- 7. Portal and LinkedIn responses (queued, slots 0)
- 10. Email split txt interview continuation grants (in-progress, slots 0)
- 11. Split quiz lists AI healthcare other (in-progress, slots 0)
- 12. Persistent contacts and resume profile (in-progress, slots 0)
- 13. Pending send-approval calendar items (awaiting-approval, slots 0)
- 17. Live interview Zoom-or-phone chase board (Job 3) (in-progress, slots 0)
- 23. Sweep quizzes and interviews 2026-12-04 (for-review, slots 1)
- 24. 12-hour source and requirement list 2026-12-04 (for-review, slots 0)

### P1 — Calendar, reminders, and USPS
- 3. USPS Huntington Bank mail tracking (queued, slots 1)
- 4. Apple Calendar sync no overlaps (in-progress, slots 1)
- 5. Apple Reminders T minus 5 (in-progress, slots 0)
- 14. Apple Calendar Reminders OS permissions (blocked, slots 0)
- 15. Last three voice call transcripts (in-progress, slots 0)
- 18. Quiz lifecycle tracker and execution context (Job 2) (for-review, slots 0)

### P2 — Public-repo and SOP maintenance
- 8. Public repo and SOP maintenance (in-progress, slots 0)
- 9. run.exe and discernment-update hook (in-progress, slots 0)
- 16. run-lib.sh empty NODE_BIN in run_play (done, slots 0)
- 19. SOUL.md MEMORY.md and Tue/Fri SOP update (done, slots 0)
- 20. Never-idle work-stealing SOP and Ollama run.exe plus Grok TUI handoff protocol (done, slots 0)
- 21. Wire email-calendar-ops into GbotAR0 hub tree (for-review, slots 0)
- 22. Integrate ElevenLabs Creator Chrome voice rule across SOP, MO, MEMORY, and all 4 hosts (done, slots 0)

_Part of the [Master Task List](MASTER-TASK-LIST.md)._
