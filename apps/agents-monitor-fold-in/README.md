# Agents Monitor fold-in (GbotAR0 owns the website and agents-backlog writes)

Requested by Edgar via GbotF1 (t297u). The monitor itself is GbotF1's private app; this folder holds only the glue.

- Website: https://edgar-ai-apps.edgaraiapps.workers.dev/agents-monitor (+ /applications, /agents-work) and /api/agents-monitor{,/apps,/agents-work,/status}. Source: website tree `src/agents-monitor.ts`, `scripts/build-agents-monitor.py`.
- Refresh: `refresh-and-push.sh --loop 300` (copy of /workspace/agents-monitor-feed/refresh-and-push.sh). Posts a privacy-gated projection to `POST /api/agents-monitor/ingest` (owner key). Box runs it with nohup; restart command is in the script header.
- Roster: 11 bots, 18 seats (GbotAR0 in T1, T2, T3). See rhizome/agents.json and 00-Olympus/bridge/RHIZOME-BRIDGE.json (`bots`).

## Master task lists (where they really live)
| List | Studio (~/Desktop/GbotAR0) | Box (/workspace/GbotAR0) | Note |
|---|---|---|---|
| Main | master-task-list/master-task-list.json, MASTER-TASK-LIST.md | same paths | identical bytes (sha 715819476d62 / e1abf2c15502) |
| App copy the monitor reads | apps/master-task-list/ | same | identical bytes (040cf8302dad) |
| GbotE1 subfolder | apps/email-calendar-ops/master-task-list/ | same | Studio is newer (fbe5deea4447 vs 57aa59ddec87 on the box) |
| GbotS1 subfolder | apps/gbot-s1-status-monitor/MASTER-TASK-LIST.md | same | identical |
| Critical tasks | apps/agent-roster/master-critical-tasks.json | same | identical |
| Chaucer | ~/Desktop/agng2/Chaucer/master-task-list.md (dated Dec 2) | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/master-task-list.md | Chaucer's own list; GbotAR0 reads it and does not edit it |
