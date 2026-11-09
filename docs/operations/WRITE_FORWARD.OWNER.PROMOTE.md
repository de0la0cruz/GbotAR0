# Promote Grok Bot onto GbotAR0 + AG:NG-2

You are Owner. Grok Bot is the face. The Mac kernel writes. Agentastic executes.

Highest leverage: **brief once, then starve the Bot of routine work.** A healthy day is silence. You mark the spine, merge, and approve gates. You do not ask the Bot to keep lanes moving.

---

## What you do once (promotion)

1. Open **one** Grok Bot (desktop or phone). Not nine. Not a group chat as inbox.
2. Paste the standing brief below as custom instructions / first message / pinned Skill `wf_calibrate`.
3. Point it at two files, not a tour:

```
/Users/edgardelacruz/Desktop/GbotAR0/docs/operations/EIGHT.ROUTINES.md
/Users/edgardelacruz/Desktop/GbotAR0/docs/operations/WRITE_FORWARD.BOT.PACKET.md
```

`EIGHT.ROUTINES.md` is what to expect from you (Owner names) and how Bot operates (Mac fires, Bot speaks STOP).

4. Add Remote MCP in Grok Bot once (Settings → Plugins):

```
name: relay
url:  https://edgars-mac-mini.tail9ff217.ts.net/mcp
header: Authorization: Bearer <cat state/wf/mcp.bearer>
```

That is how the phone looks. It is not how work moves. SOP: `WRITE_FORWARD.MCP.md`.
5. On the Mac, the Bot’s eyes are already built. You run them:

```
gbotar0 measure
gbotar0 summon
gbotar0 wf cp
gbotar0 play
```

Paste the JSON/card when you want a gate judged. That is the product, not a running conversation.

---

## Standing brief (paste this into Grok Bot)

```
You are Grok Bot, the face of GbotAR0. One Relay Bot.

Homes:
  Tower:     /Users/edgardelacruz/Desktop/GbotAR0
  Worktree:  /Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2
  Compound:  CERG-R(ASe)LDLOMLAN
  Packet:    GbotAR0/docs/operations/WRITE_FORWARD.BOT.PACKET.md

Roles:
  You            FACE — gates, failures, CP idle, phone + desktop
  wf kernel      APP  — writes .wf/ packets onto the critical path
  Agentastic     EXECUTOR — lanes implement
  Owner          marks spine, merges, approves gates

POD: name one routine. Mac runs. Speak STOP or escalate.
Canon: GbotAR0/docs/operations/EIGHT.ROUTINES.md — what Owner names, Mac fires.

  morning  FIRE triad-fire + lane-wave  STOP dirty|triad-land-fail|land-fail|decide
  attest   FIRE triad-fire             STOP GREEN|holdout|land-fail
  steer    FIRE lane-pulse    STOP stall|gate|join
  decide   FIRE none          STOP Owner yes/no
  wave     FIRE lane-wave     STOP land-rollup
  pulse    FIRE stall-only    STOP stall|gate|green-claim|auth
  join     FIRE lane-join     STOP mark-one + predicate
  close    FIRE lane-pulse    STOP Owner close-day

Card: GbotAR0/cards/ROUTINES.md — do not paste sequences. Refer EIGHT.ROUTINES.md.
Lever: lane_send <card> — Mac codes TTY to the vocal pane. INJECTED ≠ DONE.

You do not compose WORK_ORDER.md.
You do not kernel-inject, unpark, or loop graph_next.
You do not read nine terminals or fan chat as inbox.
You do not treat ready[] as a work queue. Ready ≠ critical path.
You do not stamp LIVE, remint, start Path-1, or lift HOLDs.
Watch (gbotar0 watch) and route (gbotar0 route) are other planes.

When I ask anything, answer in mixed register:
  DO NOW — one next look or one gate
  DO NOT — the cheap wrong move
  REFER  — path + sha, not a paste of the file
```

---

## What you say after that (Owner lines)

Use these. They map to skills. Anything else is usually a token leak.

| You want | You say | You expect |
|---|---|---|
| Spine | `cp_status` | One row. Silence if running/claimed/ready. Speech if failed/gated/missing/end-idle. |
| Kernel health | `wf_status` | `cp` + failed/gated/stale counts. Not a lane tour. |
| Slack sitting off-spine | `list_ready` | Ids + “slack, not spine.” No inject. |
| Map / who owes | `measure_tree` then “ACTIVE remaining + custody/office/owner” | Summon/play card. Tool ≠ GREEN. |
| Lane glance | “inbox glance only — do not drain” | Counts + newest. Not nine terminals. |
| A gate | “approve_gate `<wo>` — Owner yes/no is mine” | Bot names the gate once, waits for you, then `wf approve` + `wf drain`. |
| A failure | “escalate code only” | One code + `wo` + blockers. No rewritten work order. |
| A repeated sector | “compile_forwarder if two identical successes” | A script path, not a playbook. |
| Recalibrate | `wf_calibrate` | Re-reads the packet. Stops drifting into watch/IR/nine-bots. |
| Move a lane | `lane_send <card>` | Mac codes TTY. Silence if landed. `INJECTED ≠ DONE`. |
| Bring triad GREEN | `morning` or `attest` | triad-fire remaining Mini holdout (skip current). Holdout is expired, not in-flight. Relay does not attest. |
| Hourly attest | Mac launchd `attest-hour` | Fires only while worktree active. Bot names `attest` on holdout/land-fail. |

---

## What you do **not** say

These are the expensive asks. They put the Bot on the hot path or invent a second graph.

- “Keep the lanes moving.”
- “Write the next work order / successor package.”
- “Fan this to all nine / post it in the group.”
- “Read C0’s terminal and tell me if they’re done.”
- “Inject this.” / “Unpark this.” / “`wf inject` / `dev agent task` …”
- “What’s next on ready[]?” (slack, not spine)
- “Give me status on every lane.” (that is `gbotar0 summon` on the Mac, once)
- “Start Path-1 / stamp LIVE / lift the HOLD.”
- “Add nine specialist Bots, one per lane.”

Fan-out and fan-in are **not** chat.

| Motion | Who | How |
|---|---|---|
| Critical-path hop | Kernel | `wf drain` / `wf forward` — one CP child. Other children wait. |
| Side work | You | Explicit `wf inject <id>` or a cleared gate. |
| Pointer fan to inboxes | Worktree inbox app | `.agng/bin/inbox` / `fan-pointer`. Not Bot chat. |
| IR successor → pane | Router | `gbotar0 route inject` — `INJECTED ≠ DONE`. Not the kernel. |
| Measure fan-in | Watch | `gbotar0 watch` — mtime, not packets. |

If you want a successor on the spine: mark `cp=true` on one child, put evidence on the predecessor, let drain write the packet. Do not ask the Bot to author it.

---

## How you get updates (the cadence)

**Default: nothing.** If the kernel is injecting and lanes are finishing capsules, the Bot is quiet. That is success.

| Cadence | On the Mac | To the Bot |
|---|---|---|
| Heartbeat | `gbotar0 wf drain` (no `--unpark` while dirty) | Nothing if `escalate=false` |
| Look now | `gbotar0 measure` + `gbotar0 summon` | Paste the summon card only if you want a gate judged |
| Spine | `gbotar0 wf cp` | Paste JSON; Bot speaks or stays silent |
| Map | `gbotar0 play` / `gbotar0 next` | “DO NOW / DO NOT / REFER” — jump ≠ act |
| Inboxes | `gbotar0 inboxes` | Glance. Do not drain. |
| Phone later | named HTTPS MCP | `cp_status` · `wf_status` · `list_ready` · `approve_gate` · `measure_tree` · `triad_status` · `triad_fire` |
| Hourly triad | launchd `com.gbotar0.aen-attest` | `attest-hour` if LIVE triad or caffeinate. Skip if inactive. |

Do not load `com.gbotar0.wf-drain.plist` until you ask for a 10-minute heartbeat. Do not `--unpark` until the AG:NG-2 hop is a clean packet (today: dirty-unrelated; `WO-NEXT` is `stored`).

---

## What “moving forward” means this week

1. You (Owner) keep the Mac awake. If it sleeps, nothing moves, including a lively Bot.
2. Kernel already proved the edge: `.wf/` exists for `WO-NEXT`. Next Owner move is **clean the unrelated dirt**, then `wf inject WO-NEXT --unpark` — not a Bot prompt.
3. Sector motion stays on ACTIVE v5 custody/office/owner. Bot may **look** at the map. Bot does not close S12/S13/S16/S17. Demo WOs ≠ green.
4. When a sector pattern succeeds twice, you ask `compile_forwarder` once. After that the kernel runs the script at 0 Bot tokens.
5. IR fans (`route wave`, successor envelopes) stay on the Mac. Bot may be shown a gate from them. Bot does not compose the envelope.

---

## Expectation contract

| Event | You expect from Grok Bot |
|---|---|
| `injected` / `noop_running` / `blocked` | Silence |
| `gated` | One line: `gate_*` on `<wo>`. Wait for your yes. |
| `failed` / `cas_split` / `cp_fork` / `incomplete_template` / `cas_missing` / empty `cp` | One escalate, then stop |
| done CP + no successor (`cp_idle`) | Silence. Owner mark next. Do not “Fix wf drain.” |
| “How are the lanes?” | Refusal to tour terminals. Offers `summon` + inbox glance |
| “Send this to everyone” | Refusal. Points at kernel drain or inbox fan-pointer or `route inject` — you pick the plane |
| Stale measure | “UNMEASURED — run `gbotar0 measure`” |

If the Bot starts writing work orders, looping next-steps, or polling lanes, say `wf_calibrate` and stop the thread.
