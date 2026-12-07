# L2 Cosmos Chain Audit

Read-only audit, 2026-12-05, host studio. Verifier: `00-Olympus/cosmos/rt/cosmos_rt.py verify` (bridge ledger: `claude_bridge.py verify`).

## Summary

- Registry chains enumerated plus sub-app ledgers: 150 ledgers found and verified by cosmos_rt.py
- VALID: 150
- NOT-VALID: 0
- EMPTY: 0
- Missing (registry chain ledger file absent): 0 (all registry roots present, every main ledger exists)
- Skipped (forbidden AGNG2 realtime ledger paths): 0 enumerated by registry
- Claude bridge ledger (`apps/claude-backend-bridge/ledger/cosmos_chain.jsonl`): **VALID-FORKED** (height 17277, 17278 blocks, 6 forks, last fork at line 13173, 2026-12-05T11:59:06Z). Chain links reproduce but 6 recorded forks exist; this is a bridge-verifier status, not a cosmos_rt NOT-VALID.

Totals including the bridge ledger: 151 ledgers, 150 VALID, 1 VALID-FORKED, 0 NOT-VALID.

## Non-VALID ledgers

- None from cosmos_rt.py. Only the bridge ledger is VALID-FORKED (details above).

Note: sub-app ledgers on disk but excluded by the registry `exclude` lists (e.g. under GbotAR0/apps) were deliberately not enumerated, matching `cosmos_rt.py` behavior.

## Ledger table

| Chain id | Ledger path | Status | Entries | Last timestamp |
|---|---|---|---|---|
| claude-bridge | ~/Desktop/GbotAR0/apps/claude-backend-bridge/ledger/cosmos_chain.jsonl | VALID-FORKED | 17278 | n/a |
| gbotar0 | ~/Desktop/GbotAR0/00-Olympus/cosmos/cosmos-ledger.jsonl | VALID | 57 | 2026-12-05 |
| gbotar0/apps/agent-roster | ~/Desktop/GbotAR0/apps/agent-roster/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/agents-monitor-fold-in | ~/Desktop/GbotAR0/apps/agents-monitor-fold-in/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/four-host-ops | ~/Desktop/GbotAR0/apps/four-host-ops/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/github-security-sync | ~/Desktop/GbotAR0/apps/github-security-sync/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/icloud-sync-app | ~/Desktop/GbotAR0/apps/icloud-sync-app/ledger/cosmos_chain.jsonl | VALID | 24 | 2026-12-05T01:31:16Z |
| gbotar0/apps/master-task-list | ~/Desktop/GbotAR0/apps/master-task-list/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/memory-archive | ~/Desktop/GbotAR0/apps/memory-archive/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/podcast-weekly-ai | ~/Desktop/GbotAR0/apps/podcast-weekly-ai/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/publishing-skeleton | ~/Desktop/GbotAR0/apps/publishing-skeleton/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/room-playcard | ~/Desktop/GbotAR0/apps/room-playcard/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/social-posting | ~/Desktop/GbotAR0/apps/social-posting/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/status-and-queues | ~/Desktop/GbotAR0/apps/status-and-queues/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| gbotar0/apps/voice-live-transcript | ~/Desktop/GbotAR0/apps/voice-live-transcript/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer | ~/Desktop/Chaucer/Cosmos Organism/ledger/cosmos-ledger.jsonl | VALID | 6254 | 2026-12-05 |
| chaucer/Apps/agent-board | ~/Desktop/Chaucer/Apps/agent-board/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/ai-tree | ~/Desktop/Chaucer/Apps/ai-tree/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/aikido-security | ~/Desktop/Chaucer/Apps/aikido-security/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/answering-bell | ~/Desktop/Chaucer/Apps/answering-bell/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/application-calendar-deck | ~/Desktop/Chaucer/Apps/application-calendar-deck/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/archive-and-ledger | ~/Desktop/Chaucer/Apps/archive-and-ledger/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/archive-vault | ~/Desktop/Chaucer/Apps/archive-vault/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/assets | ~/Desktop/Chaucer/Apps/assets/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/assignment-atelier | ~/Desktop/Chaucer/Apps/assignment-atelier/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/audit-trail | ~/Desktop/Chaucer/Apps/audit-trail/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/backend-progress | ~/Desktop/Chaucer/Apps/backend-progress/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/boundaries | ~/Desktop/Chaucer/Apps/boundaries/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/calendar-atelier | ~/Desktop/Chaucer/Apps/calendar-atelier/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/completed-hall | ~/Desktop/Chaucer/Apps/completed-hall/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/conductors-podium | ~/Desktop/Chaucer/Apps/conductors-podium/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/contact-ledger | ~/Desktop/Chaucer/Apps/contact-ledger/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/conversation-archive | ~/Desktop/Chaucer/Apps/conversation-archive/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/cosmos-desk | ~/Desktop/Chaucer/Apps/cosmos-desk/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/cosmos-underground | ~/Desktop/Chaucer/Apps/cosmos-underground/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/critical-list | ~/Desktop/Chaucer/Apps/critical-list/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/daily-personality-quiz | ~/Desktop/Chaucer/Apps/daily-personality-quiz/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/daily-rhythm-desk | ~/Desktop/Chaucer/Apps/daily-rhythm-desk/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/daily-series-stage | ~/Desktop/Chaucer/Apps/daily-series-stage/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/daily-updates | ~/Desktop/Chaucer/Apps/daily-updates/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/dec-2-court-prep-grill | ~/Desktop/Chaucer/Apps/dec-2-court-prep-grill/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/disability-avenue | ~/Desktop/Chaucer/Apps/disability-avenue/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/edgar-personally | ~/Desktop/Chaucer/Apps/edgar-personally/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/edgareduardo-archive | ~/Desktop/Chaucer/Apps/edgareduardo-archive/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/entropy-the-game | ~/Desktop/Chaucer/Apps/entropy-the-game/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/essay-engine-room | ~/Desktop/Chaucer/Apps/essay-engine-room/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/family-desk | ~/Desktop/Chaucer/Apps/family-desk/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/grants | ~/Desktop/Chaucer/Apps/grants/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/hearing-room | ~/Desktop/Chaucer/Apps/hearing-room/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/hosts-watchtower | ~/Desktop/Chaucer/Apps/hosts-watchtower/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/interview-chase | ~/Desktop/Chaucer/Apps/interview-chase/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/invitation-desk | ~/Desktop/Chaucer/Apps/invitation-desk/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/journal | ~/Desktop/Chaucer/Apps/journal/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/latest-in-ai | ~/Desktop/Chaucer/Apps/latest-in-ai/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/les-bonheurs | ~/Desktop/Chaucer/Apps/les-bonheurs/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/les-bonheurs-podcast | ~/Desktop/Chaucer/Apps/les-bonheurs-podcast/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/linkedin-influencer-desk | ~/Desktop/Chaucer/Apps/linkedin-influencer-desk/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/master-task-list | ~/Desktop/Chaucer/Apps/master-task-list/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/meditating-inside-the-storm | ~/Desktop/Chaucer/Apps/meditating-inside-the-storm/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/mental-health-schools | ~/Desktop/Chaucer/Apps/mental-health-schools/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/money-desk | ~/Desktop/Chaucer/Apps/money-desk/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/mushroom-channel | ~/Desktop/Chaucer/Apps/mushroom-channel/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/narration-studio | ~/Desktop/Chaucer/Apps/narration-studio/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/ollama-engine-room | ~/Desktop/Chaucer/Apps/ollama-engine-room/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/operating-library | ~/Desktop/Chaucer/Apps/operating-library/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/operations-console | ~/Desktop/Chaucer/Apps/operations-console/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/operations-deck | ~/Desktop/Chaucer/Apps/operations-deck/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/penpal-desk | ~/Desktop/Chaucer/Apps/penpal-desk/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/philosophy-schools | ~/Desktop/Chaucer/Apps/philosophy-schools/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/podcast-video-posting | ~/Desktop/Chaucer/Apps/podcast-video-posting/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/posting-command | ~/Desktop/Chaucer/Apps/posting-command/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/psychology-philosophy-jobs | ~/Desktop/Chaucer/Apps/psychology-philosophy-jobs/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/qubit-gates-playground | ~/Desktop/Chaucer/Apps/qubit-gates-playground/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/scholarships | ~/Desktop/Chaucer/Apps/scholarships/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/sibling-channels | ~/Desktop/Chaucer/Apps/sibling-channels/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/six-surfaces | ~/Desktop/Chaucer/Apps/six-surfaces/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/sop-modus-operandi | ~/Desktop/Chaucer/Apps/sop-modus-operandi/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/star-one | ~/Desktop/Chaucer/Apps/star-one/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/the-application-calendar | ~/Desktop/Chaucer/Apps/the-application-calendar/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/the-doctrine | ~/Desktop/Chaucer/Apps/the-doctrine/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| chaucer/Apps/the-listening-hall | ~/Desktop/Chaucer/Apps/the-listening-hall/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/the-motifs | ~/Desktop/Chaucer/Apps/the-motifs/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/the-play-card-app | ~/Desktop/Chaucer/Apps/the-play-card-app/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/the-replica | ~/Desktop/Chaucer/Apps/the-replica/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/the-two-chairs-psychology-philosophy-jobs | ~/Desktop/Chaucer/Apps/the-two-chairs-psychology-philosophy-jobs/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| chaucer/Apps/video-atelier | ~/Desktop/Chaucer/Apps/video-atelier/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| bot/agng2-maintainer | ~/Desktop/bot-repos/agng2-maintainer/ledger/cosmos_chain.jsonl | VALID | 10 | 2026-12-05T01:31:16Z |
| bot/antigod-notgod-rhizombics-podcast | ~/Desktop/bot-repos/antigod-notgod-rhizombics-podcast/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-04T20:31:16-05:00 |
| bot/context-memory-bridge | ~/Desktop/bot-repos/context-memory-bridge/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T01:53:16Z |
| bot/email-calendar-ops | ~/Desktop/bot-repos/email-calendar-ops/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| bot/gbotq1-queue-manager | ~/Desktop/bot-repos/gbotq1-queue-manager/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:31:16Z |
| bot/gbots1-status-monitor | ~/Desktop/bot-repos/gbots1-status-monitor/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:31:16Z |
| bot/latest-in-ai | ~/Desktop/bot-repos/latest-in-ai/ledger/cosmos_chain.jsonl | VALID | 18 | 2026-12-04T20:31:16-05:00 |
| bot/master-team-1 | ~/Desktop/bot-repos/master-team-1/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| bot/master-team-2 | ~/Desktop/bot-repos/master-team-2/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| bot/master-team-3 | ~/Desktop/bot-repos/master-team-3/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| bot/master-teams | ~/Desktop/bot-repos/master-teams/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| bot/pornotheologist | ~/Desktop/bot-repos/pornotheologist/ledger/cosmos_chain.jsonl | VALID | 10 | 2026-12-04T20:31:16-05:00 |
| bot/regex-bot | ~/Desktop/bot-repos/regex-bot/ledger/cosmos_chain.jsonl | VALID | 5 | 2026-12-05T01:31:16.611162+00:00 |
| bot/voice-memo-bot | ~/Desktop/bot-repos/voice-memo-bot/ledger/cosmos_chain.jsonl | VALID | 150 | 2026-12-06T02:26:49Z |
| eaa | ~/Desktop/Edgar's AI Applications/ledger/cosmos_chain.jsonl | VALID | 18 | 2026-12-05T22:54:06Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/agng-mistral | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/agng-mistral/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/agng-posting | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/agng-posting/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/agng-posting-app | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/agng-posting-app/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/agng-rhizome-production | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/agng-rhizome-production/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/anima-renaissance | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/anima-renaissance/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/archives-frankie | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/archives-frankie/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/autoposting | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/autoposting/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/capp0 | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/capp0/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/capp0-desktop | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/capp0-desktop/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/charm | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/charm/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/chaucer-shards | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/chaucer-shards/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/chaucer-zip-incoming | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/chaucer-zip-incoming/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/codex | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/codex/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/consolidated-apps | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/consolidated-apps/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/edgars-life-feed | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/edgars-life-feed/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/financial-postpone-work-2026-12-04 | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/financial-postpone-work-2026-12-04/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/french-woman-podcast | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/french-woman-podcast/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/gbotar0-status-tracker | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/gbotar0-status-tracker/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/gbotr1-shots | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/gbotr1-shots/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/gm066-x-upload | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/gm066-x-upload/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/how-to-deal-with-edgar | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/how-to-deal-with-edgar/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-07-gallery | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-07-gallery/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-agng-modern-writing-sources | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-agng-modern-writing-sources/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-agng-posting-continuations | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-agng-posting-continuations/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-chaucer | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-chaucer/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-latest-in-ai | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-latest-in-ai/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-muse-ai | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-muse-ai/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-regex-generations-canon | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-regex-generations-canon/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-regex-source | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-regex-source/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-rhizome-26-100 | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-rhizome-26-100/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-voice-memos-canon | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-voice-memos-canon/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/icloud-voice-transcripts | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/icloud-voice-transcripts/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/latest-in-ai-desktop | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/latest-in-ai-desktop/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/le-droit-de-revenir | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/le-droit-de-revenir/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/master-task-list | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/master-task-list/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/mini-offload-archives | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/mini-offload-archives/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/mistral-agng2 | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/mistral-agng2/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/muse-ai | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/muse-ai/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/olympus | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/olympus/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/playing-god | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/playing-god/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/regex-bot-desktop | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/regex-bot-desktop/ledger/cosmos_chain.jsonl | VALID | 5 | 2026-12-05T01:31:16.611162+00:00 |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/sapp0 | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/sapp0/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/sapp0-operations | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/sapp0-operations/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:12:34Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/voice-memo-bot-desktop | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/voice-memo-bot-desktop/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:31:16Z |
| eaa/apps/03-extraneous-desktop-and-icloud-apps/voicememosexport | ~/Desktop/Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/voicememosexport/ledger/cosmos_chain.jsonl | VALID | 8 | 2026-12-05T21:10:51Z |
| eaa/edgardaiappswebsite | ~/Desktop/Edgar's AI Applications/edgardaiappswebsite/ledger/cosmos_chain.jsonl | VALID | 6 | 2026-12-05T01:38:03Z |
| eaa/ollama-parallel-agents | ~/Desktop/Edgar's AI Applications/ollama-parallel-agents/ledger/cosmos_chain.jsonl | VALID | 410 | 2026-12-05T21:10:51Z |
| eaa/email-calendar-ops | ~/Desktop/Edgar's AI Applications/email-calendar-ops/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T01:31:16Z |
| app/ollama-local-models | ~/Desktop/Ollama local models/ledger/cosmos_chain.jsonl | VALID | 28 | 2026-12-05T23:19:41Z |
| app/excuse-my-recursion | ~/Desktop/EXCUSE MY RECURSION/ledger/cosmos_chain.jsonl | VALID | 4 | 2026-12-05T22:54:06Z |
