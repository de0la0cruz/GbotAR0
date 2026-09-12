# SOP — WRITE_FORWARD skills (Grok Bot face)

**Version:** 1.18.0-spool-act  
**ACT GATE:** LIVE Owner 2026-09-06T19:21ET · Face pin `act_gate` only
**DO NOW:** load `wf_calibrate` → `docs/operations/WRITE_FORWARD.BOT.PACKET.md`  
**REFER:** `GbotAR0/skills/*.md` (names only)  
**Books:** Owner Manual `docs/operations/OWNER.MANUAL.md` · Command catalogue `docs/operations/OPERATING.TREE.COMMANDS.md`

There is no `skills/incoming.md`. Incoming is a LOOK facet, not a skill.  
There is no `skills/tty-inject.md`. `tty-inject` is Owner/Mac only. Bot-on-tty-inject is NEVER.  
Do not mint `slim_summon`, `host_pulse`, `route_debt`, or `inbox_archive`. One Face pin: `act_gate`.

| Skill | Command | Speak |
|---|---|---|
| `morning` | `gbotar0 morning` | FIRE triad-fire + lane-wave · STOP dirty\|triad-land-fail\|land-fail\|decide |
| `attest` | `gbotar0 attest` | FIRE triad-fire · STOP GREEN\|holdout\|land-fail |
| `steer` | `gbotar0 steer` | FIRE lane-pulse · STOP stall\|gate\|join |
| `decide` | `gbotar0 decide` | STOP Owner yes/no |
| `wave` | `gbotar0 routine wave` | FIRE lane-wave · STOP land-rollup |
| `pulse` | `gbotar0 pulse` | FIRE stall-only · STOP stall\|gate\|green-claim\|auth |
| `join` | `gbotar0 join` | FIRE lane-join · STOP mark-one + predicate |
| `close` | `gbotar0 close` | FIRE lane-pulse · STOP Owner close-day |
| `routine` | `gbotar0 <name>` | STOP line only |
| `lane_send` | `gbotar0 lane-send <card>` | land silence · block once. INJECTED ≠ DONE. Spooled ≠ typed |
| `relay` | `gbotar0 relay` — card `cards/RELAY.md` | doctor/status only if blind |
| `fastmcp` | `gbotar0 fastmcp` — process card | bind/start only if down |
| `remote` | `gbotar0 remote` — Funnel card | never localhost / 100.x |
| `wf_calibrate` | read the packet | once, on drift |
| `cp_status` | `gbotar0 wf cp` | failed / gated / missing / end-idle |
| `wf_status` | `gbotar0 wf status` | failed / gated / stale counts |
| `list_ready` | `wf status` → `ready` | never as a queue |
| `approve_gate` | `gbotar0 wf approve <id>` | refuse. Owner-on-Mac. escalate only |
| `measure_tree` | `gbotar0 measure` | dirty-unrelated blocks `--unpark` |
| `compile_forwarder` | propose `lib/wf/scripts/<sector>_<action>.py` | after two identical successes |
| `sequence` | `gbotar0 sequence <name>` · `gbotar0 orient` | STOP or NO_OWNER_ACTION · never wave |
| `receipt_gap` | `gbotar0 receipt-gap [key]` | one next · lane ≠ identity · typed/spool → stop |
| `state_delta` | `gbotar0 state-delta` | changed facts only |
| `successor_preview` | `gbotar0 successor-preview` | do not select a child |
| `resume_check` | `gbotar0 resume-check` | do not duplicate after close |
| `follow` | `gbotar0 follow` · `gbotar0 after <cmd>` | after-table · `--act` required for send/fire · never wave |
| `grill_me` | `gbotar0 grill-me` | interview before a new routine · not a gate |
| `update` | `gbotar0 update` | version card · Mini→box shard · do not paste `lib/` |
| `operating` | `gbotar0 operating` | name only · do not paste the tree |
| `act_gate` | `gbotar0 summon --slim` → `gbotar0 may-act <intent>` | ALLOW only then one Mac command |

**Not skills (do not summon, do not MCP):**

| Thing | What it is |
|---|---|
| `incoming` | LOOK facet. `gbotar0 incoming`. Cite pointers. Never send / inject / unpark |
| `incoming --archive` | LOOK incoming_total. Not a skill. Do not bury owed-ER |
| `host-pulse` | folded into slim. Optional LOOK. Not a second preflight skill |
| `route debt` | chase table command. Not a skill |
| `tty-inject` | Owner/Mac act. `gbotar0 tty-inject <LANE>`. Same card. Tail-confirm. Not Bot |

Loop: summon → name skill → one command → judge `escalate`.  
Silence on `noop_*`, `injected`, `blocked`, `retry_unpark`, `cas_held`.  
Forbidden: compose `WORK_ORDER.md`, inject, unpark, nine terminals, watch-as-kernel, route-as-kernel, `tty-inject`, `lane-wave` from a sequence.

**MCP (20 — stay 20).** No `inject`. No `write_forward`. No `run_shell`. No `tty_inject`. No `incoming`.

`cp_status` · `wf_status` · `list_ready` · `approve_gate` · `measure_tree` · `lane_send` · `lane_receipt` · `lane_wave` · `lane_pulse` · `lane_join` · `triad_status` · `triad_fire` · `receipt_gap` · `state_delta` · `successor_preview` · `resume_check` · `follow_through` · `grill_me` · `execution_plan` · `update_card`
