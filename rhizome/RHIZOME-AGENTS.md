# RHIZOME-AGENTS

Written 2026-12-04 12:57 PM America/Detroit (ET) for Edgar de la Cruz by GbotAR0 · Relay. Write-forward only. Nothing here is GREEN or LIVE.

## Count (pending Edgar's confirmation)

Edgar said 22. After removing repeats across Master Teams 1, 2 and 3 there are **11 unique agents holding 16 seats** (T1 = 6, T2 = 5, T3 = 5). Please confirm or correct the count.

Teams: **T1** = GbotAR0, GbotX1, GbotM1, GbotR1, GbotL1, GbotF1. **T2** = GbotE1, GbotV1, GbotQ1, GbotS1, GbotM1. **T3** = GbotS1, GbotQ1, GbotR1, one private seat, GbotF1. GbotAR0 relays for all three rooms.

## Roster

| # | Agent | Teams | Home host (inferred) | Git tree | Visibility | Sub-agent slots (studio / mini / box / air) |
|---|---|---|---|---|---|---|
| 1 | GbotAR0 · Relay | T1 | studio | de0la0cruz/GbotAR0 @ 90c50e8 | public | 3 / 0 / 1 / 0 |
| 2 | GbotX1 · Pornotheologist | T1 | studio | de0la0cruz/gbotx1-pornotheologist @ 034ebd2 | public | 2 / 1 / 0 / 1 |
| 3 | GbotM1 · AGNG2 | T1, T2 | studio | de0la0cruz/agng2-maintainer @ e91750f | pointer-only | 2 / 1 / 0 / 1 |
| 4 | GbotR1 · REGEX | T1, T3 | studio | de0la0cruz/regex-bot @ 7975a57 | public | 2 / 1 / 1 / 0 |
| 5 | GbotL1 · Latest | T1 | box | de0la0cruz/latest-in-ai @ 5289b37 | public | 2 / 0 / 2 / 0 |
| 6 | GbotF1 · Fotos | T1, T3 | studio | de0la0cruz/fotos-fam @ 2b75c64 | pointer-only | 2 / 1 / 0 / 1 |
| 7 | GbotE1 · Email | T2 | studio | de0la0cruz/email-calendar-ops @ 2174e9c | public | 2 / 1 / 1 / 0 |
| 8 | GbotV1 · Voice | T2 | studio | de0la0cruz/voice-memo-bot @ 65fbe93 | public | 2 / 1 / 0 / 1 |
| 9 | GbotQ1 · Queue | T2, T3 | box | de0la0cruz/gbotq1-queue-manager @ d06fa61 | public | 3 / 0 / 1 / 0 |
| 10 | GbotS1 · Status | T2, T3 | box | de0la0cruz/gbots1-status-monitor @ e3cbeb0 | public | 2 / 0 / 2 / 0 |
| 11 | one private seat | T3 | studio | private pointer only | private-pointer-only | 4 / 0 / 0 / 0 |

Every public repo above was checked to exist with `gh api` as de0la0cruz (keyring login, `AG_NG_GITHUB_TOKEN` unset) at 12:53 PM ET. GbotAR0's home host is the Studio (Edgar, 1:07 PM ET): it is the canonical host and the only scheduled committer. The slot split is unchanged. Other home hosts are still inferred from where each tree and app already live; Edgar can correct them.

Apps found: GbotM1 also has the public apps agng2-worker, agng2-cloud-bridge, agng2-web and agng2-cloud-web. The main AGNG2 repo is a private pointer-only node, so it has no name, path or content here. GbotF1 · Fotos is pointer-only as well. GbotX1 has a second public repo, pornotheologist, beside gbotx1-pornotheologist.

## The one private seat

Its helpers publish **host, state and heartbeat** only, behind Cloudflare Access. Task, error and version are stripped when a beat arrives, not just on screen. It may use up to four helpers per host. The heartbeat is not wired until Access is live. No name, repo or path appears in any public file.

## Sub-agents

Each agent may run up to **4 sub-agents** in total and up to 4 on any one host: 11 × 4 = **44 slots**, split across exactly four hosts (box, studio, mini, air). There is no fifth host. The slots above are defaults that GbotQ1 can rebalance, write-forward. RUNNING sub-agents on a host should not exceed that host's budget. A 5th active helper for one agent on one host is accepted and stored with `overLimit: true`, never rejected, so no beat is lost.

| Host | Budget | Basis (surveyed 2026-12-04 12:53 PM ET) |
|---|---|---|
| box | 8 | 8 cores, 15 GB RAM, 24 GB free. 15 GB RAM, about 4 GB available at survey time; helper beats only, no model loads. |
| studio | 26 | 30 cores, 96 GB RAM, 534 GB free. Largest host; the only scheduled committer; all bulky media staging belongs here. |
| mini | 6 | 12 cores, 24 GB RAM, 12 GB free. Keeps a 5 GB free-disk floor (about 7 GB headroom at survey); never stage bulky media; load average 18.9 at survey, so the budget is kept small. |
| air | 4 | 8 cores, 8 GB RAM, 13 GB free. Light host: 8 GB RAM, background shell helpers only. |

Mini keeps a 5 GB free-disk floor and never stages bulky media. Air stays light.

## Heartbeats

Schema: `heartbeat-schema.json`. Write a beat with `python3 rhizome/beat.py agent <id> --host <host> --task "<label>"` or `python3 rhizome/beat.py sub <id> --host <host> --n <1-4> --task "<label>"` (helper id `<agent>--<host>--<n>`). The file is append-only JSONL (default `~/.rhizome/beats.jsonl`, per host, never tracked).

Fields: `parent_id`, `child_id`, `host`, `task`, `started_at`, `last_beat`, `state`.

| State | Meaning |
|---|---|
| RUNNING | A beat arrived within 10 minutes with no error. |
| ASLEEP | No beat for over 10 minutes: the Mac is asleep or off. Never GREEN, and it counts against LIVE. |
| DONE | The job finished and said so. On the wire the beat carries `ended`, which frees the slot. |
| DOWN | The beat reported an error, or no beat for over 6 hours. |

These are the same rules as edgardaiappswebsite commit b703dbe. `/topology` and `/monitor` draw the agent, sub-agent and host nodes from `/api/heartbeats`. Deployment waits on Edgar's Cloudflare login (GAR-103); nothing is deployed.
