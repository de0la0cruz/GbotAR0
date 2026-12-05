# CONTEXT SOP — how Chaucer's context is kept, dumped, and reloaded
(Edgar's order, Nov 29, 2026; formalized Dec 1, 2026, 12:48 PM ET.)

## The law
1. **Context is never disposable.** ~/workspace/CONTEXT.txt is the living operating context and is part of the SOP. Edgar's rule: "do not refresh context ever."
2. **Reload baseline.** After ANY compaction, restart, or new session, reload from the baseline BEFORE acting:
   - ~/workspace/CONTEXT.txt
   - ~/MEMORY.md (+ the day logs under ~/memory/)
   - the master task list (~/workspace/master-task-list.md / .txt)
   - the newest context dump in ~/workspace/ (context-dump-*.md), when one exists
3. **Real-time updates (double-ledger).** CONTEXT.txt updates with EVERY message and EVERY act, in real time. Every action is also logged as it happens in the master task list / work order audit section, the day log (~/memory/YYYY-MM-DD.md), and the relevant department archive. No action counts as complete until its log entries exist.
4. **Context dumps.** A context dump is written:
   - BEFORE any compaction (whenever a compaction is anticipated or announced), and
   - at Edgar's request, at any time.
   A dump captures, at minimum: (a) every pending question, card, and authorization awaiting Edgar; (b) the day's verified state (counts from their governing ledgers, never estimates); (c) legal/court state and deadlines; (d) blocked items with the blocker named; (e) the expanded contacts list — compact, but no important contact is dropped; (f) a standing-rules summary.
   Dumps are named ~/workspace/context-dump-YYYY-MM-DD-HHMM.md and live BOTH in ~/workspace/ AND in the app (the Operating Library / Control Room app folder and the master-task-list app folder in ~/workspace/muse-ai-archive/CONSOLIDATED-APPS/), mirrored to all hosts with the app sync.
5. **Verify by read-back.** A dump, an SOP, or a mirror is only done when it has been read back (byte size + spot content) on the surface it was written to. Never claim a mirror or write route that was not verified in the same run.
6. **Facts discipline inside context.** Counts come from their governing ledgers (e.g. applications.json for Star One). Discrepancies between records are flagged, never silently resolved. Stale stores are caveated as stale. A premature "complete" is the one unforgivable error (Star Zero lesson, Nov 30, 2026).

## Where this SOP lives
- ~/workspace/CONTEXT-SOP.md and ~/workspace/CONTEXT-SOP.txt (canonical)
- The Operating Library / Control Room app folder: ~/workspace/muse-ai-archive/CONSOLIDATED-APPS/operating-library/
- The master-task-list app folder: ~/workspace/muse-ai-archive/CONSOLIDATED-APPS/master-task-list/
- Mirrored to the Mac Studio, Mac mini, and MacBook Air Desktops (Muse AI/Apps) with the standing app sync, and staged to the box with every update cycle (staged ≠ shipped — Face's receipt in TO_MUSE.txt is the ship proof).
