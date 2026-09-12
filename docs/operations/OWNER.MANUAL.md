# GbotAR0 Owner Manual

**Version:** 1.20.7-decision-native  
**Print:** `gbotar0 operating manual`  
**Catalogue:** `docs/operations/CATALOGUE.md` · `gbotar0 operating catalog`  
**Tree:** `docs/operations/OPERATING.TREE.COMMANDS.md` · `gbotar0 operating tree`  
**Skills that refuse:** `write_inject` · `lane_send` · `sequence` · `receipt_gap` · `wf_calibrate` · `relay`

This is the single Owner book for the live app. The everyday face is look · type · write · stop. An id and a sha. One next verb. Throughput, Grill-Me, and the shard mirror are commands and Mac clocks. They are not a ninth routine. Not S13 LIVE.

---

## 0. Law

Relay rouses. Roots attest.  
Mini-only GREEN (exact **M-A0 / M-C0 / M-G0**).  
Bare A0 / C0 / G0 and Air never decide. Air never makes NOT_GREEN.  
INJECTED ≠ DONE. Same-text broadcast is a hard fail.  
`lane-send` is a spool (inbox write). `tty-inject` types the existing work TTY. `write-inject` types the existing WRITE TTY. Lane writes the ExecutionReceipt. Mini does not. typed ≠ ER. RECEIVED ≠ DONE.  
`gbotar0 can write-inject` is RUNNABLE or DEAD. DEAD does not invent `pbcopy`.  
Last measure at close: Mini GREEN. That is not product GREEN. S13 still NOT_LIVE.  
`triad-status` fails closed if registry pane ≠ attested pane, even if AEN says ATTESTED.  
Dirty does not block triad-fire. Dirty packages the wave only. Do not `--unpark` while dirty.

Individual commands only. Routines are names that fire commands; they are not extra commands.

`→` means: inspect the preceding result, then decide whether to continue or stop.  
Never read `A → B → C` as “run A, B, and C.”

Speak only: `stall | gate | green-claim | auth | holdout | land-fail | spooled | the STOP line`.  
Silence if moving. Incoming is a LOOK facet (`addressed`); it does not escalate or fire.  
`typed` (TTY confirmed, ExecutionReceipt missing) is silence — not spool, not moving, not unsent.

`land <message_id>` is the close look. It does not start repair. `pin --expect` is the verification look.  
`open-body` pins the Owner commission packet and prints `authorOffice` / `what` / `producerMust`. A cite hash is not the program. A later gap `next.Owner` does not displace it (`CITE_HASH_NOT_OPEN_BODY`).  
`follow` / `after` / `loop` are interstitial flags, not header verbs. `gbotar0 look <cmd>` is forensics.

Grill-Me and `plan` stay as tools. They are off the playbook header so they do not compete with `summon` and `triad-status`. **Not a gate.**

Throughput (Mac clock, not Bot MCP):

`throughput = auto exact next when proof-clear and Owner-not-required; Owner+proof still gates authority and join-child selection.`

`parallel slack ≠ CP advance; chase is Mac clock; Bot stays silent on throughput and speaks stall once.`

HOLD intersect + **G1 never-auto** are packet law. G1 is S13. Binding HOLDs `purchase` and `validator_start` apply to S13.

Update / shard (Mini → Grok Bot’s computer): Mini already wrote ≠ box updated. Compare `update_card.version` to box `gbotar0 version`. Lag → name `update ship` / CopyToBox / `update apply`. Match → silence. Never paste `lib/`. Full `GbotAR0-mirror.tgz` is cold-box only.

---

## 1. Four classes — do not collapse

| Class | What it is | What it is not | How you name it |
|---|---|---|---|
| **Command** | One atomic tool. One bounded operation. | Not a day-cycle. Not a pipe. | `gbotar0 measure` · MCP `cp_status` |
| **Sequence** | Conditional composition. Inspect, then decide. | Not a routine. Not a shell pipe. Not an unconditional batch. | `gbotar0 sequence <name>` · `gbotar0 orient` |
| **Routine** | Named day-cycle fire. There are eight. | Not extra commands. Not a sequence. | `gbotar0 morning` · `gbotar0 routine wave` |
| **Coupling** | Ad hoc grouping by arity (couple / triad / tetrad / pentad / larger). | Does not imply routine semantics. | Describe arity only |

There is **no ninth routine** named throughput. There is **no sequence** named throughput. Chase, `wf drain --release-expired`, and auto-`--act` on repair/dispatch are commands and Mac clocks.

`attest` exists in **two classes**. Keep both. Do not merge.

| Name | Class | Gate |
|---|---|---|
| `gbotar0 attest` | routine | Named day-cycle fire. No `--act` gate. Inspect still cuts GREEN before re-fire. |
| `gbotar0 sequence attest` | sequence | `triad_fire` only when `--act` **and** attestation is due. |

`wave` exists in **three names**. Do not merge.

| Name | What it is |
|---|---|
| `gbotar0 wave` | Assignment table. Not the 9-lane fire. |
| `gbotar0 routine wave` | 9-lane automation day-cycle. |
| `gbotar0 lane-wave` / MCP `lane_wave` | The 9-lane fire. |

Compact sequence set: **gap · complete · attest**. Do not start every turn with `orient`. `slack` is retired from the face catalog; `list_ready` is the side look.

Sequence vocabulary exists to prevent:

look → action · receipt → completion · delivery → execution · spool → TTY · typed → done · gate-check → approval · Mini GREEN → product GREEN · one broken handoff → nine-lane redispatch.

### 1.1 Three lanes — label only

These are labels on who may move. They are not classes and not routines.

| Lane | Who | What it may do | What it must not |
|---|---|---|---|
| **Owner** | You | HOLDs, `approve_gate`, mark-one CP child, close-day, Path-1 / LIVE / Gate 4, `decide`, `wf inject` / `forward` / `seed` / `--unpark`, `tty-inject`, `write-inject` | Hand these to Bot or chase |
| **Proof** | Stop until evidence | Join / complete / recover only on ExecutionReceipt. Spool → `stop` (do not resend). Typed + exec missing → `stop` | Resend because delivery exists · treat typed as done |
| **Throughput** | Mac, face silent | Exact named next already proof-clear and Owner-not-required | Wave, invent TTY, LAST_SEND, G1, HOLD-bound, dirty MOVE, `tty-inject` |

---

## 2. Who may name what

### 2.1 Owner / Mac only

```
caffeinate -s
grok mcp doctor relay
git -C "$WORKTREE" status --porcelain
gbotar0 wake
gbotar0 close-day
gbotar0 wf mcp start | status | stop | serve
gbotar0 wf inject <wo_id>
gbotar0 wf inject <wo_id> --unpark
gbotar0 wf forward <done_id>
gbotar0 wf seed
gbotar0 wf drain --release-expired
gbotar0 tty-inject <LANE>
gbotar0 write-inject <LANE|--due>
gbotar0 land <message_id>
gbotar0 pin <path> --expect <sha>
gbotar0 open-body S13B
gbotar0 may-act bind-hunt     # BLOCK · CITE_HASH_NOT_OPEN_BODY
gbotar0 chase
gbotar0 throughput last | parallel | predicate [LANE]
gbotar0 update ship
gbotar0 update snapshot
gbotar0 mirror-export [--full]
launchctl bootstrap gui/$(id -u) config/launchd/com.gbotar0.aen-attest.plist
launchctl load ~/Desktop/GbotAR0/config/launchd/com.gbotar0.throughput-chase.plist
```

Do not load `com.gbotar0.wf-drain.plist` until Owner asks.  
Chase plist is its own job (`RunAtLoad=false`, 900s). Loading chase does **not** load wf-drain.

`wf mcp start` / `wf mcp status` — morning-row only. Bot does not name them standalone.

Owner-only forever: LIVE stamp · remint · Path-1 · lift HOLD · mark-one `cp=true` child · close-day · `decide` · `wf inject` / `forward` / `seed` / `--unpark` · `tty-inject` · `write-inject`.

### 2.2 Bot may name on the Mac face (LOOK + routine-legal)

LOOK:

```
gbotar0 can [VERB]
gbotar0 measure · summon [--slim]
gbotar0 land <message_id> · pin <path> --expect SHA
gbotar0 triad-status · receipt-gap <message_id> · route debt [--archive]
gbotar0 incoming [LANE] · incoming --lanes · incoming --archive
gbotar0 may-act <intent> · play
gbotar0 relay · operating · operating catalog · operating tree · operating manual
gbotar0 update · version
gbotar0 chase --look
gbotar0 look <cmd>                 # forensics (now/status/tree/…)
```

Routine-legal:

```
wf cp · wf status · wf approve <wo_id>   # approve only after Owner yes
wf drain                                 # no --unpark. --release-expired is Mac
triad-fire · triad-fire --lanes A0,C0 · triad-fire --force · triad-fire --hourly · triad-fire --dry-run
lane-wave · lane-wave --dry-run · lane-wave --lanes A0,C0,…
lane-pulse · lane-pulse --repair
lane-join
lane-send <CARD|LANE|PRED> · lane-send catalog · --dry-run · --lane A0
lane-receipt <message_id>          # no IR.* id → NAME_AN_ID
route triad-status · route <same> · router · ir
routine · routine show <name> · routine wave
attest-hour                              # wrapper; fire is triad-fire --hourly
sequence <name>                          # LOOK. --act is Mac / whitelist only
```

Sequence-only reads (no extra Mac-entry wrappers beyond what exists):

```
state_delta · receipt_gap · successor_preview
```

Used inside sequence `gap` (aliases `resume`, `preview`). Do not invent new `gbotar0` wrappers.

### 2.3 Bot calls MCP on the Relay socket — not raw shell

Mac surface is hyphenated (`gbotar0 lane-wave`).  
Relay MCP is underscored (`lane_wave`). Same lever, two surfaces.

Twenty tools (`HEALTH_TOOLS` in `lib/wf/mcp_http.py`; health test asserts `tools_n == 20`):

```
cp_status · wf_status · list_ready · approve_gate · measure_tree
lane_send · lane_receipt · lane_wave · lane_pulse · lane_join
triad_status · triad_fire
receipt_gap · state_delta · successor_preview · resume_check
follow_through · grill_me · execution_plan · update_card
```

`tty_inject` is **not** an MCP tool. Stay at twenty. Owner types the TTY on the Mac.

Every MCP tool returns `{ result, after, hops, speak }`. Inspect `after` before the next call.

`execution_plan` is awareness, not a gate.  
`update_card` is LOOK only.  
`grill_me` interviews and saves. Not `decide`.  
`follow_through` names the interstitial hop.

Forbidden on that socket: `inject` · `write_forward` · `run_shell`.  
Chase is **not** an MCP tool. Do not put chase on Relay / Funnel (`fetch failed` would false-`stall`).

Reload the Relay plugin so Bot sees `triad_fire` / `triad_status` / `lane_wave` / `follow_through` / `grill_me` / `execution_plan` / `update_card`.

### 2.4 Bot must not name / must not treat as fire

```
wf inject · wf inject --unpark · wf forward · wf seed
wf drain --unpark
gbotar0 route inject          # name lane_send instead
gbotar0 tty-inject            # Owner / Mac. Not Bot. Not chase.
gbotar0 write-inject          # Owner / Mac. can write-inject first. Not Bot.
dev agent task …              # kernel already has the pointer
--unpark while dirty
gbotar0 wave                  # assignment table, not 9-lane fire
gbotar0 chase                 # Mac clock. Name --look only. Never Bot MCP
wf drain --release-expired    # Mac. Bot may notice a stale claim; Mac releases
```

NEVER: Bot yes · Relay attest · invent GREEN · wait on Air · LIVE · remint · Path-1 · lift HOLD · same-text DM · compose TTY · kernel inject · nine terminals · paste `lib/` · silence because Mini already wrote · auto-resume `gbotar0-mini-mirror-pull` · treat `triad_status` or `lane_receipt` as a fire · treat `lane-send` as TTY injection · G1 auto.

---

## 3. Day map — which name to fire

| Condition | Name this |
|---|---|
| Boot / open the day | routine `morning` |
| Mid-flight look, system moving | routine `steer` or sequence `gap` (not orient-every-turn) |
| Strongest read-only look after absence | sequence `gap` (`resume` / `preview`) |
| Named IR, one next verb | `land <message_id>` |
| Hash / assert / exclusive listing | `pin <path> --expect SHA` |
| One executive gate | routine `decide` or sequence `gate-check` |
| Nine-lane fire | routine `wave` / `lane-wave` |
| One broken handoff | sequence `repair` — never `lane_wave` |
| One known card / lane / predicate | sequence `dispatch` |
| Card is spooled; prompt empty | Mac `tty-inject` (same `message_id`). `land` says prompt-miss |
| Card is typed; ExecutionReceipt ABSENT | Mac `write-inject` (same `message_id`). Not a resend of the work card |
| ER file present, lifecycle RECEIVED | STOP. RECEIVED ≠ DONE. Do not collapse to progress |
| Side work, not CP | `list_ready` / `wf status` ready[]. `slack` sequence is retired from the face |
| Work looks finished, CP has not advanced | sequence `recover` |
| Verified completion vocabulary | sequence `complete` |
| Fan-in after land | routine `join` |
| Mini attestation due | routine `attest` or sequence `attest` |
| Hourly Mini attestation | `attest-hour` → `triad-fire --hourly` |
| Stall / low-maintenance | routine `pulse` |
| Close the day | routine `close` then Owner `close-day` |
| Inspect any one command’s next hop | `gbotar0 look after <command>` (buried) |
| Desktop just changed / new automation | `gbotar0 grill-me` then `gbotar0 plan <intent>` |
| Box version lags Mini | `update ship` → CopyToBox → box `update apply` |
| Expired `wf-kernel` claim, LOCK dead | Mac `wf drain --release-expired` |
| Proof-clear hop, Owner not required | Mac `chase` (launchd). Bot silent. `stall` once |
| C0 `TERMINAL_PASS`, children unsent | Mac parallel slack (max 2). Owner still marks one CP child |

Name `morning` to rouse the triad **and** move the nine.  
Name `attest` to rouse Mini only.  
Name `chase` only on the Mac. Do not name it as a routine.

---

## 4. Eight routines

Name a routine — Mac entry:

```
gbotar0 morning
gbotar0 steer
gbotar0 decide
gbotar0 routine wave
gbotar0 pulse
gbotar0 join
gbotar0 attest
gbotar0 close
gbotar0 attest-hour
gbotar0 close-day          # Owner / Mac
gbotar0 routine
gbotar0 routine show <name>
```

Routines name fires. They are not extra commands. Owner-only lines inside a routine stay Owner-only.  
After each step the loop inspects. Later hops are skipped or the routine STOPs when the deliverable forbids them.

Routines print a one-line AWARENESS header at start (`gbotar0 plan`). That line does not STOP the routine.

| Name | Fires | STOP |
|---|---|---|
| `morning` | triad-fire remaining Mini holdout (skip current) **then** lane-wave (commit if hop clean) | dirty · triad-land-fail · land-fail · decide |
| `steer` | lane-pulse (look) | stall · gate · join |
| `decide` | none until Owner yes | Owner yes/no |
| `wave` | lane-wave (9 coded TTYs) | land-rollup |
| `pulse` | stall-only re-inject | stall · gate · green-claim · auth |
| `join` | lane-join | mark one `cp=true` + predicate |
| `attest` | triad-fire remaining Mini holdout (skip current; `--lanes` to narrow) | GREEN · holdout · land-fail |
| `close` | lane-pulse then Owner `close-day` | Owner close-day |

### 4.1 morning — boot, rouse Mini, then fire nine

Dirty does not block triad-fire.

```
1.  caffeinate -s                         Owner / Mac
2.  gbotar0 wf mcp start                  Owner / Mac row
3.  gbotar0 wf mcp status                 Owner / Mac row
4.  grok mcp doctor relay                 Owner / Mac. Mini handshake ≠ Bot loaded
5.  gbotar0 wake                          Owner / Mac
6.  gbotar0 measure
7.  gbotar0 summon
8.  gbotar0 wf cp
9.  gbotar0 play                          jump ≠ act
10. gbotar0 wf drain                      no --unpark
11. git -C "$WORKTREE" status --porcelain Owner / Mac
12. gbotar0 triad-fire                    always. skip current. Dirty does not block
13. gbotar0 lane-wave                     commit if hop clean; else package
```

Inspect cuts:

- dirty after porcelain → continue. Wave packaged only. Do not `--unpark`.
- triad-fire land-fail → STOP. Skip `lane-wave`. Name `attest`.
- land-fail after wave → `pulse`
- gated → `decide`
- holdout after a successful land → roots two-call `aen_attest`. Not GREEN yet.
- GREEN + land-rollup → silence. `pulse` later. `join` when a successor unlocks.

### 4.2 steer — mid-flight

```
gbotar0 measure
gbotar0 wf cp
gbotar0 wf status          # ready[] is slack
gbotar0 play
gbotar0 wf drain
gbotar0 lane-pulse         # look. Do not re-narrate
```

STOP: stall → `pulse` · gate → `decide` · successor ready → `join` · moving → silence · typed → silence · spooled → `tty-inject` (same card; `--repair` types leftover spool).

### 4.3 decide — one executive gate

Fires none until Owner yes. Look first:

```
gbotar0 measure
gbotar0 wf cp
gbotar0 lane-pulse
```

STOP: Owner yes / no. Bot waits.

Owner yes:

```
gbotar0 wf approve <wo_id>
gbotar0 wf drain
gbotar0 lane-pulse --repair
```

Approval is exact `wo_id` + exact gate. It does not apply to a later gate, other bytes, or another work order.

NEVER: Bot yes · LIVE · remint · Path-1 · lift HOLD.

Expired `wf-kernel` claims are **not** a decide. That is Mac `wf drain --release-expired`.

### 4.4 wave — 9-lane automation

Not a DM. Not the assignment table. Nine unique TTYs, shared DEPENDS / UNLOCKS.

```
gbotar0 measure
gbotar0 wf cp
gbotar0 play
gbotar0 lane-wave
```

STOP: land-rollup · land-fail → `pulse` · then `join`.  
Commit if hop clean; else package. Dirty → packaged only.

Throughput never names `lane-wave`. One broken handoff is `repair`, not this routine.

### 4.5 pulse — low-maintenance loop

```
gbotar0 measure
gbotar0 wf cp
gbotar0 lane-pulse --repair     # re-inject stalls; type leftover spool
```

Speak only `stall | gate | green-claim | auth | spooled`. Addressed annotates; it does not escalate. Silence if moving or typed.  
Pulse `--repair` re-injects stalls / unsent and types leftover spool (`tty-inject` same card). Do not `lane_send` a spool again.  
Pulse speak-subset is local to this quiet loop. Global speak list still includes `holdout | land-fail | the STOP line`.

Chase may already have fired the exact `lane_send` or `tty-inject`. Pulse does not re-invent a card.

### 4.6 join — fan-in

```
gbotar0 measure
gbotar0 wf cp
gbotar0 play
gbotar0 lane-join
```

STOP: Owner marks **one** unlocked child `cp=true` and names the predicate. Then `pulse`.  
Do not treat delivery alone as done. Do not mark the child yourself.  
Parallel slack after C0 is `cp=false`. It does not promote a child.

### 4.7 attest — Mini triad only *(routine class)*

```
gbotar0 triad-status            # Mini-only. Ignore Air and bare A0/C0/G0
gbotar0 triad-fire              # remaining holdout. skip current. Not a DM
gbotar0 triad-fire --lanes A0   # one
gbotar0 triad-fire --lanes A0,C0
gbotar0 triad-status            # GREEN or holdout
```

Inspect cuts: GREEN on the first status → do not fire. Pulse moving → in-flight, do not fire. Expired idle Mini GREEN → triad-fire --act (skips current). Subset → `--lanes A0,C0`. Holdout is not in-flight. Current root is not a default fire.

Hourly: `gbotar0 attest-hour` → launchd `com.gbotar0.aen-attest` every 3600s → `gbotar0 triad-fire --hourly`.  
Fires only if a LIVE triad pane or `caffeinate`. Inactive → skip, no escalate.

STOP: GREEN → silence · pulse moving → in-flight · expired idle → triad-fire --act · land-fail / same-text → re-rouse.

NEVER: Relay attest · invent GREEN · wait on Air · LIVE · Path-1.

Throughput may auto `triad_fire` **once, land-fail only**. Never on holdout. Never as the attest default.

### 4.8 close — handoff

```
gbotar0 measure
gbotar0 wf cp
gbotar0 wf status
gbotar0 play
gbotar0 incoming [LANE]         # addressee LOOK; addressed ≠ in flight
gbotar0 incoming --lanes        # old inboxes glance
gbotar0 incoming --archive      # LOOK incoming_total + aged IR; not DO NOW
gbotar0 lane-pulse
```

STOP: Owner `gbotar0 close-day`.  
Handoff = pulse classes + CP + dirty + HOLDs + Mini triad + RESUME_ANYTIME.  
Next touch: `gbotar0 resume-check` / sequence `gap`. Name `morning` only if you intend triad-fire + lane-wave.

---

## 5. Nine sequences

Named sequences are conditional compositions of tools.  
They are not routines, not shell pipes, not unconditional batches.

Arity: couple = 2 · triad = 3 · tetrad = 4 · pentad = 5.

```
gbotar0 sequence                 # catalog
gbotar0 sequence <name>          # LOOK
gbotar0 sequence <name> --act    # one exact authorized next. Never lane_wave
gbotar0 sequence <name> --key LANE|message_id
gbotar0 orient                   # alias of sequence orient
```

Names normalize: strip · lowercase · underscores = hyphens.  
Aliases: `orientation` → `orient` · `resume` → `gap` · `preview` → `gap`.

Lookup:

- no name → catalog (name, arity, chain, use-when, compact set, class distinction, `→` reminder)
- known → `ok = true`, canonical name, full definition, `→` reminder
- unknown → fail closed: `ok = false`, `block_reason = unknown sequence: <name>`, list known names; do not invent a sequence

Known names: `orient` · `recover` · `repair` · `gate-check` · `attest` · `dispatch` · `gap` · `complete`  
`slack` is retired from the face catalog (still runnable as machinery).  
Compact: **gap · complete · attest**

`--act` is allowed only for the exact authorized next (`lane_send` / `lane_join` / `triad_fire`).  
`--act` never means `lane_wave`. `--act` never means `tty-inject`.  
On **Mac** `repair` / `dispatch` only: auto-`--act` when the throughput predicate holds (`receipt_gap.next==lane_send`, catalog card, live pane, identity complete, not dirty, not HOLD, not G1, not spool, not typed). Orient / morning / join / attest-holdout stay unchanged. Bot MCP never auto-`--act`.

### 5.1 orient — triad · act = false

`measure_tree → cp_status → lane_pulse`

Use: returning to the system. Everyday look.

1. Run `measure_tree`. Inspect.
2. If appropriate, `cp_status`. Inspect the spine.
3. If appropriate, `lane_pulse`.
4. If the system is moving, STOP.

STOP: moving. Do not add `lane_wave` merely because you checked.  
NEVER: `lane_wave` · `approve_gate` · `lane_send`  
Action: none. Read-only.

### 5.2 recover — pentad · act = false

`measure_tree → cp_status → lane_receipt → lane_join → cp_status`

Use: work looks finished, but the critical path has not advanced.

Continue to `lane_join` only if ExecutionReceipt = `TERMINAL_PASS`.  
`--act` looks the join. Owner still marks one child.

STOP: Owner marks one child `cp=true` + named predicate.  
NEVER: `lane_wave` · treat delivery alone as done.

### 5.3 repair — tetrad, then evidence branch

`measure_tree → cp_status → lane_receipt → lane_pulse`

Use: one broken handoff. Not a reason to renew nine assignments.

After inspect, branch:

| Evidence | Next |
|---|---|
| delivery failed | `lane_send` for the existing verified card and intended lane |
| spool / prompt-miss (inbox write; TTY not confirmed) | `tty-inject` the same id. Do not `lane_send` again. Do not paste |
| typed; ExecutionReceipt ABSENT | `write-inject` the same id. Mini does not write the file |
| ER RECEIVED, not proven | STOP. RECEIVED ≠ DONE |
| delivered and running | STOP. Do not resend |
| execution passed, join pending | `lane_join` |
| gate blocking | `approve_gate` — wait for Owner |
| state unknown | STOP and reconcile. Do not resend |

After a resend: `lane_send → lane_receipt` only on fresh evidence. Do not tight-poll.

Prefer `gbotar0 land <message_id>` over starting this chain from `measure_tree`. Land names the next verb and stops.

NEVER: `lane_wave` · tight polling · invent TTY · invent paste.  
Action: exact authorized next only. Requires `--act`, **or** Mac whitelist auto-`--act` when the predicate holds. `--act` never means `write-inject` or `tty-inject`.

### 5.4 gate-check — tetrad · act = false

`measure_tree → cp_status → lane_receipt → approve_gate`

Use: a gate blocks the exact work order.

STOP: Owner yes/no for that exact `wo_id` and that exact gate.  
After applied: `wf_status → lane_pulse → lane_receipt` (inspect each).  
NEVER: generic yes · `lane_wave`.

### 5.5 attest — triad *(sequence class)*

`triad_status → triad_fire → triad_status`

Use: attestation is due. Independent of implementation.

`triad_fire` only when `--act` is present **and** attestation is due.  
STOP: GREEN · pulse in-flight · expired (fire due) · land-fail.  
NEVER: `lane_wave` · report holdout as in-flight · treat Mini GREEN as product GREEN.

Routine `attest` has no `--act` gate. Sequence `attest` is inspect-then-decide. Keep both.

### 5.6 dispatch — pentad

`measure_tree → cp_status → lane_receipt → lane_send → lane_receipt`

Use: one existing card, lane, or predicate needs attention.

Prove all four before send:

1. Exact target is known.
2. Current card and work identity are known.
3. Dependencies are satisfied and required permission exists.
4. There is no already-running, completed, or ambiguously duplicated instance.

`lane_send` only when `--act` **or** Mac whitelist auto-`--act`, **and** `receipt_gap.next` is `lane_send`.  
A committed `lane_send` is a **spool**. The TTY hop is Owner `tty-inject` on that same `message_id`. Dispatch does not auto-type.  
NEVER: `lane_wave` · invent TTY · invent message · `tty-inject` from `--act`.

### 5.7 slack — retired from the face

`measure_tree → cp_status → list_ready`

Retired as an everyday sequence. `list_ready` / `wf status` ready[] remains the side look.  
`ready ≠ CP`. Do not teach “don't make ready the spine” as a named reflex.

### 5.8 gap — triad · act = false

`state_delta → receipt_gap → successor_preview`

Use: strongest read-only look after absence or before any act.  
STOP: `NO_OWNER_ACTION`, or one exact decision.  
NEVER: `approve_gate` · `lane_send` · `lane_wave` · automatic dispatch.  
Aliases: `resume` → `gap` · `preview` → `gap`.

### 5.9 complete — triad · act = false

`lane_receipt → lane_join → cp_status`

Use: compact vocabulary for verified completion.  
Continue to join only on valid ExecutionReceipt.  
STOP: Owner marks one child.  
NEVER: `lane_wave` · treat delivery alone as completion.

### 5.10 Compact map

```
orient      measure_tree → cp_status → lane_pulse
recover     measure_tree → cp_status → lane_receipt → lane_join → cp_status
repair      measure_tree → cp_status → lane_receipt → lane_pulse   then branch
gate-check  measure_tree → cp_status → lane_receipt → approve_gate
attest      triad_status → triad_fire → triad_status
dispatch    measure_tree → cp_status → lane_receipt → lane_send → lane_receipt
            (land is spool; Owner tty-inject is a separate act, not this chain)
slack       retired from the face · list_ready is the side look
gap         state_delta → receipt_gap → successor_preview
complete    lane_receipt → lane_join → cp_status
```

---

## 6. Commands — exhaustive, with follow-through

Every command below is atomic. After it runs, inspect (`gbotar0 after <name>`). The **Follow** column is the authorized next, not a pipe.

### 6.1 Interstitial

| Command | Surface | Deliverable | Follow | Who |
|---|---|---|---|---|
| `gbotar0 look follow` | buried | catalog of kinds + follow tables | STOP | Bot / Owner |
| `gbotar0 look after <cmd>` | buried | one after-card | STOP | Bot / Owner |
| MCP `follow_through` | Relay | after-card for a named tool | STOP | Bot |

`--bare` on IR levers skips the envelope.

### 6.2 LOOK face

| Command | Deliverable | Follow | Never |
|---|---|---|---|
| `gbotar0 can [VERB]` | RUNNABLE \| DEAD + reason | STOP if DEAD. do not invent paste | pbcopy · bare `dev send` |
| `gbotar0 measure` | fresh sample. MEASURED ≠ GREEN | `summon --slim` | invent GREEN |
| `summon [--slim]` | one card. default no-args is slim | `land` / `may-act` | second measure as act |
| `land <message_id>` | spool \| typed \| prompt-miss \| ER \| one next | that next verb once | mint · repair chain · treat RECEIVED as DONE |
| `pin <path> --expect SHA` | MATCH \| miss | STOP | act · wave |
| `may-act <intent>` | ALLOW \| HOLD \| BLOCK + one reason | ALLOW → one Mac command | Jump · inject · invent GREEN |
| `play` | DO NOW / DO NOT / REFER | STOP. jump ≠ act. `next` lives here | `lane_wave` |
| `incoming [LANE]` | addressee LOOK | STOP. addressed ≠ in flight | `lane_send` · `wf_inject` · `--unpark` |
| `incoming --lanes` | old inboxes glance | STOP | drain |
| `incoming --archive` | incoming_total + aged IR | STOP. not DO NOW | bury owed-ER |
| `route debt` | live sentence. aged UNRECORDED behind `--archive` | STOP or the live `next` | treat Sep-4 UNRECORDED as work |
| `triad-status` | pane bind first; Mini GREEN look | GREEN→silence if bind holds · mismatch→STOP | print GREEN before pane identity |
| `relay` | RELAY card + socket | STOP. name, do not paste | paste bearer |
| `infra` · `fastmcp` · `remote` | names | STOP | paste URL/token |
| `operating` | eight-routine contract | STOP | |
| `operating catalog` | face catalogue | STOP | |
| `operating tree` | routines / sequences / buried | STOP | |
| `operating sequences` | sequence canon | STOP | |
| `operating manual` | this book | STOP | |
| `graphify "<q>"` | graph answer | STOP. navigation ≠ act | rebuild |

Sequence-only LOOK (also Mac-wired):

| Command | Deliverable | Follow |
|---|---|---|
| `receipt-gap <message_id>` | earliest missing proof. no IR.* → NAME_AN_ID | stall→`lane_send` · spool→`tty-inject` · typed+ER ABSENT→`write-inject` · RECEIVED→STOP · gate→Owner · else STOP |
| `state-delta` | checkpoint vs live | mandated `receipt_gap` |
| `successor-preview [LANE]` | unlocks. does not select a child | green-claim → routine `join` (Owner) · else STOP |
| `resume-check` | last close vs live | `receipt_gap` |

### 6.3 Measure plane (supporting)

`render` · `doctor [--deep]` · `sectors [--all]` · `now` · `blockers` · `status` · `wave [show\|seed\|open\|close]` (table) · `namespace-check` · `stamp-check` · `inject-queue` · `receipts-index`

Buried. `gbotar0 look <cmd>`. They do not authorize send. `gbotar0 wave` is the assignment table.  
`doctor` may print `MIRROR_STALE` when box version ≠ last export / pull.

### 6.4 Leverage plane

`gbotar0 look tree` · `look open` · `look bridges` · `windows`

Jump is not act. Route to AG:NG-2 is read-only.

### 6.5 Watch plane (not the kernel)

`watch start|stop|status|once`

CERG mtime fan-in. mtime sample ≠ packet ≠ GREEN. Not EOD. Not a LIVE stamp.

### 6.6 WRITE_FORWARD kernel

| Command | Deliverable | Follow | Who |
|---|---|---|---|
| `wf cp` | one spine row | `lane_pulse` look. gate → `decide` | Bot may name |
| `wf status` | CP + failed/gated/stale. ready ≠ CP | STOP. gate → `decide` | Bot may name |
| `wf drain` | heartbeat. default no `--unpark` | moving → silence · stall → `pulse` · gate → `decide` | Bot may name (no `--unpark`) |
| `wf drain --release-expired` | expired `wf-kernel` claim + LOCK missing/expired → `release_claim` → ready, **one** drain | STOP. no steal loop | Mac. Receipt `state/wf/RELEASE_EXPIRED.json` |
| `wf release-expired` | same release without the drain hop | STOP | Mac |
| `wf approve <wo_id>` | gated → ready | `wf drain` then `lane-pulse --repair` | after Owner yes |
| `wf inject <wo_id>` | persist packet | verify `ls .wf` + porcelain. Then notify only if clean | Owner / Mac. Bot must not name |
| `wf inject --unpark` | persist + wake Agentastic | NEVER while dirty | Owner / Mac |
| `wf forward <done_id>` | predecessor done → next | `wf drain` → new CP | Owner / Mac. Bot must not name |
| `wf seed` | seed packets | STOP | Owner / Mac |
| `wf mcp start\|status\|stop\|serve` | look socket | morning-row / reboot | Owner / Mac |

`--release-expired` rule: `claim_exp` past **and** owner `wf-kernel` **and** LOCK missing/expired. Foreign live LOCK → `cas_split`. After release: one drain, no steal loop. Do **not** release `WO-S13-RLDLOMLAN` — that row is **done**; expired LOCK is inert.

Sequence: PERSIST → VERIFY → NOTIFY. INJECTED ≠ DONE.

### 6.7 IR / triad levers

Do not collapse these hops:

```
lane-send      Bot / MCP     spool (inbox write)     → land <id>
tty-inject     Owner / Mac   type the work TTY       → land <id>
write-inject   Owner / Mac   type WRITE_RECEIPT      → land <id>
ExecutionReceipt             movement                → join / Owner marks one child
```

Two type doors. `route send` is machinery, never a clipboard dump. incoming is LOOK, not a fourth hop.  
`can write-inject` must be RUNNABLE. DEAD does not invent paste.

| Command | Deliverable | Follow | Notes |
|---|---|---|---|
| `triad-fire` | ATTEST TTYs for remaining Mini holdout. skip current. `--lanes A0` / `A0,C0` / `A0,C0,G0`. `--force` re-attests current | mandated `triad_status`. GREEN→silence · pulse moving→STOP in-flight · expired idle→look status then fire remaining if still expired · land-fail→routine `attest` · skipped (inactive or all current)→STOP | Relay does not attest. current root is not a default fire |
| `triad-fire --hourly` | same skip-current default, if LIVE triad or `caffeinate` | skip if inactive, no escalate | `attest-hour` wrapper |
| `triad-fire --dry-run` | package only | same inspect | |
| `triad-status` | Mini-only GREEN look. Pane bind first | mismatch→STOP · GREEN→silence · pulse moving→STOP in-flight · expired idle→`triad_fire` | ignore Air. Holdout ≠ in-flight. Mini GREEN ≠ product GREEN |
| `lane-wave` | 9 unique TTYs | land-fail→`pulse` · dirty→STOP packaged · land-rollup→silence | never same-text |
| `lane-wave --dry-run` | package | same | |
| `lane-wave --lanes A0,C0,…` | subset | same | |
| `lane-pulse` | classify nine receipts | stall→`pulse` · gate→`decide` · green-claim→`join` · auth→STOP · spool / prompt-miss→`tty-inject` · typed + ER ABSENT→`write-inject` · moving→silence | do not re-narrate |
| `lane-pulse --repair` | re-inject stalls / unsent; type leftover spool | same speak set | same card; do not lane_send a spool |
| `lane-join` | fan-in ready/blocked successors | STOP. Owner marks one child | do not mark yourself |
| `lane-send <CARD\|LANE\|PRED>` | one coded TTY **spool**. Not a type door | mandated `land <IR.*>` then `tty-inject` if still spool | never invent TTY/message |
| `lane-send catalog` | card catalog | STOP | |
| `lane-send … --dry-run` | package | `land <IR.*>` | |
| `lane-send … --lane A0` | pin lane | `land <IR.*>` | |
| `tty-inject <LANE\|--spooled>` | type the **same** work TTY | `land <IR.*>`. typed + ER ABSENT→`write-inject`. still spool→STOP do not tight-resend | Mac. Not MCP. same `message_id` |
| `tty-inject <LANE> --dry-run` | needles + paths only. no RPC | STOP | LOOK of the hop, not a type |
| `write-inject <LANE\|--due>` | type the existing WRITE TTY. Lane writes the ER | `can write-inject` first. DEAD→refuse. then `land <IR.*>` | Mini does not write the file. no pbcopy |
| `land <message_id>` | spool \| typed \| prompt-miss \| ER \| one next | that next verb once | mint · repair chain · RECEIVED as DONE |
| `pin <path> --expect SHA` | MATCH \| miss | STOP | act · wave |
| `lane-receipt --id <IR.*>` | last land | no `IR.*` → `NAME_AN_ID`. stall→`lane_send` · spool→`tty-inject` · typed + ER ABSENT→`write-inject` · RECEIVED→STOP · gate→Owner · join pending→`lane_join` · else STOP | receipt ≠ completion |

Router aliases: `gbotar0 route <same>` · `gbotar0 router` · `gbotar0 ir`.

Other router commands (Owner / Mac plumbing, not Bot fire):

`route registry [--lanes]` · `route verify <G0\|C0\|A0>` · `route resolve <PRED>` · `route envelope <PRED>` · `route inject <PRED>` (name `lane_send` instead) · `route send <PANE> <text>` (spool) · `route tty-inject <LANE>` (alias of `gbotar0 tty-inject`) · `route execution write\|show` · `route wave inject` · `route join show\|doctor` · `route card <PRED>`

### 6.8 Grill-Me (not a gate)

Interview before new automation or after a desktop change. Saved in the app. Not `decide`. Not a brake.

```
gbotar0 grill-me                         # prompt + question bank
gbotar0 grill-me start [--goal TEXT]
gbotar0 grill-me save --goal TEXT [--answers JSON] [id=answer …]
gbotar0 grill-me list
gbotar0 grill-me show [id]
gbotar0 plan <morning|repair|lane-wave|…>
gbotar0 grill-me plan <intent>
```

MCP: `grill_me(action, goal, answers_json)` · `execution_plan(intent)`

Writes:

- `state/grill/sessions/<id>.json`
- `state/grill/LATEST.md`
- `docs/grill/sessions/<id>.md`
- `skills/saved/grill-<id>.md`

Question bank (all required for `status=saved`):  
goal · desktop_delta · host · path · permanence · who_fires · class · stop · dirty · implicit

Awareness capsule classifies each hop:

| Field | Values |
|---|---|
| path | `critical-path` · `slack` |
| permanence | `reversible` · `permanent` · `historically-marked` |

`gate: false`. `owner_okay_required: false`.  
Permanent hops are highlighted. Historically-marked hops leave receipts. Reversible hops are LOOK.

Pin `skills/grill_me.md` and the latest `skills/saved/grill-*.md`.  
Canon: `docs/operations/GRILL.ME.md`.

NEVER: treat grill-me as `decide` · wait for okay of a sequence · skip the interview when the desktop just changed · promote slack to CP because a session exists · invent GREEN from a saved answer.

### 6.9 Update / shard mirror (Grok Bot’s computer)

Mini writes. Box does not have the files until a shard lands on `/home/box/GbotAR0`. Mini already having the files does **not** update the box.

```
gbotar0 update                 # LOOK card (needs_ship, version)
gbotar0 update snapshot        # write INDEX after a material Mini write
gbotar0 update ship            # shard pack on Desktop (routine)
gbotar0 update apply <tgz>     # box (or --dest) verify sha, extract
gbotar0 update pull            # apply default workspace/Desktop shard
gbotar0 update refresh         # refresh the LOOK card
gbotar0 version                # 1.20.7-decision-native
gbotar0 mirror-export          # same as update ship
gbotar0 mirror-export --full   # full tree. cold box only
gbotar0 mirror-sha
gbotar0 mirror-pull            # alias of update pull
gbotar0 mirror-pull-receipt
```

MCP: `update_card` — LOOK only. Returns the card. Forbidden: inject, file bodies, `run_shell`.

Hop:

1. Mini: `gbotar0 update ship` → `~/Desktop/GbotAR0-shard.tgz` (also `~/Desktop/GbotAR0-shards/` + MANIFEST + `APPLY.py`)
2. CopyToBox that file → `/workspace/mirrors/gbotar0-shard.tgz`
3. Box: `gbotar0 update apply /workspace/mirrors/gbotar0-shard.tgz`
4. First hop on an old box (no `lib/update/apply.py`): extract and run `APPLY.py --dest /home/box/GbotAR0`
5. Judge: box `gbotar0 version` == Mini card `version`

Referential set: `app.json` · `INDEX.md` · `PACKAGE.md` · `bin/` · `cards/` · `skills/` · `docs/operations/` · `config/` · `lib/` (no `.venv`, no `__pycache__`).  
Not shipped as routine: receipts history, measure runs, media, git.

15-min tick (`com.gbotar0.mirror-export.plist`) calls `update ship`, not the full tree.

Bot loop:

1. SUMMON `gbotar0 measure` (or skip if this beat already summoned)
2. NAME `update`
3. RUN MCP `update_card` or `gbotar0 update`
4. JUDGE compare `card.version` to box `gbotar0 version`  
   `needs_ship=true` → name `update ship`  
   box version ≠ Mini version → name CopyToBox + `update apply`  
   versions match → silence

Standing Relay routine `gbotar0-mini-mirror-pull` remains **Owner-paused 2026-09-02**. Do not auto-resume.

NEVER: paste `lib/` · paste this book · shard file bodies in chat · treat the full tarball as the everyday path · silence because Mini already wrote · become a second writer on box.

Canon: `docs/operations/UPDATE.DELTA.md` · `docs/sops/BOX_MIRROR.SOP.md` · `skills/update.md`.

### 6.10 Throughput / chase (Mac clock)

Not Bot MCP. Not a routine. Not a sequence. Face silent. `stall` once per identity.

```
gbotar0 chase                        # look then whitelist auto-act
gbotar0 chase --look                 # look only
gbotar0 throughput last              # state/throughput/LAST_ACT.json
gbotar0 throughput parallel          # capped slack after C0 TERMINAL_PASS
gbotar0 throughput predicate [LANE]  # evaluate, do not fire
```

Chase plist: `config/launchd/com.gbotar0.throughput-chase.plist` (900s, `RunAtLoad=false`).  
Owner load: `launchctl load ~/Desktop/GbotAR0/config/launchd/com.gbotar0.throughput-chase.plist`.  
Log: `state/throughput/CHASE.log`. Receipts: `LAST_ACT.json` · `LAST_CHASE.json`.

Auto-fire predicate — **all** must hold. Surface is Mac (`sequence repair` / `sequence dispatch` / chase tick). Never Bot MCP / Funnel.

1. `receipt_gap.next == lane_send` — **only** fire trigger in this slice.
2. Identity complete **from that gap**: lane + message_id + wave + attempt + revision + wo_id + card. Not LAST_SEND / pulse last-seen.
3. Card in `CATALOG.json` as `MOVE`, lane card, or `ATTEST`. Else `UNKNOWN_INSTRUCTION` (same refuse as `lane_send.py`).
4. Pane live.
5. Worktree not `dirty_unrelated` (`.wf/` excluded). Dirty → package only. ATTEST / triad-fire ok. No auto MOVE / child send.
6. Sector not HOLD-bound: `HOLDS.json` `status=binding` + `effective=true` whose `applies_to` contains the assignment sector, **or** card/predicate matches `GENERATE|remint|LIVE|Path-1|lift HOLD`.
7. **G1 never auto.**

A3 / S12 remint is a machine check, not a vibe. `no_s12a_remint` is S12A. `generate_post_056` is S12 but `effective=false`. A3 usually **allowed**.

Follow vs fire (do not blur):

| next | Auto may | Must not |
|---|---|---|
| `lane_send` | Fire once (repair / dispatch / chase) | Wave, invent TTY, LAST_SEND, treat as typed |
| `tty-inject` | Never | Owner / Mac only. Not chase. Not `--act` |
| `lane_receipt` | Look (already mandated) | Count as WIP / progress |
| `triad_status` | Look after fire | Treat as fire trigger |
| `triad_fire` | Once, **land-fail only** | Holdout, attest default `act=True` |
| `lane_join` | Look after ExecutionReceipt | Mark `cp=true` |
| `approve_gate` / `decide` | Never | — |

Parallel slack after C0 `TERMINAL_PASS`: max **2** child `lane_send`s per beat from C1 / C2 / A1 / (A3 if HOLD check). G4 after G0 join if not HOLD. G1 never. Auto-dispatch is **`cp=false` slack**. Only Owner promotes one child.

Audit `state/throughput/LAST_ACT.json`: `{at, who, sequence, what, why, gap.next, identity, dirty, hold_check}`.

Explicitly out: morning lane-wave as throughput · auto-GREEN · re-`triad_fire` on holdout · auto mark-child · `--unpark` · inject / forward / seed · `tty-inject` · tight-poll · chase on Relay · sector-prose cards.  
Spool and typed both block auto-fire. `receipt_gap.next` on those lands is `stop`.

Canon: `docs/operations/THROUGHPUT.md`.

### 6.11 Daycycle / identity / ops

| Command | Who | Note |
|---|---|---|
| `wake` | Owner / Mac | morning row |
| `close-day` | Owner / Mac | after routine `close` |
| `capsule` · `fanin` | Owner / Mac | daycycle, not LIVE |
| `triad` | LOOK | live AEN CLI (worktree). Not `triad-fire` |
| `identity` · `sessions` · `next-cu` | LOOK | |
| `home-path` · `worktree-path` | LOOK | |
| `manifest` · `version` | LOOK | version is `1.20.7-decision-native` |
| `hosts` · `horizon` · `planes` · `roster` · `gaps` | LOOK | topology |
| `ose` · `ose-status` · `ose-asks` | LOOK | |
| `sop list` · `sop show <name>` | LOOK | |
| `capp0-ask` | LOOK | |
| `windows` | LOOK | AG:NG-2 read-only |

---

## 7. Command → follow table (machine)

This is what `lib/loop/after.py` enforces.

| Command | On class | Next |
|---|---|---|
| measure | default | `cp_status` look |
| measure | gate | routine `decide` (Owner) |
| summon | default | `play` look |
| play | default | STOP (jump ≠ act) |
| cp_status / wf cp | default | `lane_pulse` look |
| cp_status | gate | routine `decide` |
| wf_status | default | STOP (ready ≠ CP) |
| wf_drain | moving | STOP silence |
| wf_drain | stall | routine `pulse` |
| wf_drain | gate | routine `decide` |
| wf_approve | default | `wf_drain` then pulse `--repair` |
| list_ready | default | STOP (ready ≠ CP) |
| lane_pulse | stall | routine `pulse` |
| lane_pulse | gate | routine `decide` |
| lane_pulse | green-claim | routine `join` (Owner) |
| lane_pulse | auth | STOP |
| lane_pulse | moving | STOP silence |
| lane_pulse | spooled | `tty_inject` (same card; do not resend) |
| lane_pulse | typed | STOP silence |
| incoming / inboxes | default | STOP (addressed ≠ in flight) |
| tty_inject | default | STOP (typed; wait ExecutionReceipt) |
| tty_inject | spooled | STOP (TTY not confirmed; do not tight-resend) |
| lane_wave | land-fail | routine `pulse` |
| lane_wave | dirty | STOP packaged only |
| lane_wave | land-rollup | STOP silence |
| lane_send | spool | mandated `tty_inject` (same card) |
| lane_receipt | stall | `lane_send` (`--act`) |
| lane_receipt | spooled | `tty_inject` (same card; not resend) |
| lane_receipt | typed | STOP (wait ExecutionReceipt) |
| lane_receipt | gate | `approve_gate` (Owner) |
| lane_receipt | green-claim | `lane_join` look |
| lane_receipt | holdout | `triad_status` look |
| lane_join | default | STOP Owner mark-one |
| triad_fire | default | mandated `triad_status` |
| triad_fire | GREEN | STOP silence |
| triad_fire | expired / holdout | mandated `triad_status` (not in-flight) |
| triad_fire | moving | STOP in-flight |
| triad_fire | land-fail | routine `attest` |
| triad_fire | skipped | STOP no escalate |
| triad_status | GREEN | STOP silence |
| triad_status | expired / holdout | `triad_fire` (`--act`) — not in-flight |
| triad_status | moving | STOP in-flight |
| triad_status | land-fail | `triad_fire` (`--act`) |
| approve_gate | default | STOP Owner yes/no |
| receipt_gap | stall / gate / join / holdout | as named above |
| receipt_gap | spooled | `tty_inject` |
| receipt_gap | typed / default | STOP |
| state_delta | default | mandated `receipt_gap` |
| successor_preview | default | STOP |
| resume_check | default | `receipt_gap` |
| git porcelain | dirty | CONTINUE (does not block triad-fire; wave packaged) |
| update | default | STOP (`needs_ship` → name ship; box lags → apply; match → silence) |
| update_ship | default | STOP (CopyToBox then box apply) |
| update_apply | default | STOP (verify versions match) |
| chase | stall | STOP (`stall` once) |
| chase | default | STOP (Mac clock; face silent) |
| throughput | default | STOP (auto exact next or STOP; parallel slack ≠ CP) |

---

## 8. Standing graph

Concurrent start. Join on ExecutionReceipt.

| Lane | Name | Depends | Unlocks |
|---|---|---|---|
| C0 | BUILD | — | C1 C2 A1 A3 |
| C1 | CU | C0 | C0 |
| C2 | TEE | C0 | C0 |
| A1 | APORIA | C0 | A0 |
| A3 | REGEX | C0 | A0 |
| A0 | HANDOFF | A1+A3 | G0 |
| G0 | FAN | A0 | G1 G4 |
| G1 | MIRROR | G0 | G0 |
| G4 | PEER | G0 | G0 |

Silent: A2 · C3 · G2 · G3.  
Mini attest roots: **M-A0 / M-C0 / M-G0** only.  
Same-text broadcast = hard fail. Re-rouse.

After C0 `TERMINAL_PASS`, Mac may auto-send at most two of C1 / C2 / A1 / A3 as **`cp=false` slack**. G1 never. G4 only after G0 join and not HOLD. Owner still marks the one `cp=true` child.

---

## 9. Hard separations

| Never collapse | Meaning |
|---|---|
| Look ≠ action | A measurement does not authorize a send. |
| Delivery ≠ completion | A delivered message is not an executed task. |
| Receipt ≠ TERMINAL_PASS | Inspect the receipt’s semantic state. |
| TERMINAL_PASS ≠ automatic CP movement | Join and Owner child selection remain distinct. |
| Ready ≠ critical path | `list_ready` is slack. |
| Gate found ≠ gate approved | Only Owner answers the exact gate. |
| Holdout ≠ in-flight | Holdout is expired Mini GREEN. In-flight is pulse motion only. |
| Mini GREEN ≠ product GREEN | Do not upgrade scope. S13 still NOT_LIVE. |
| One failed handoff ≠ lane wave | Repair the one handoff. |
| Unknown ≠ resend | Unknown means reconcile. |
| INJECTED ≠ DONE | Land is not execution. |
| spool ≠ CLI | `lane-send` wrote inbox markdown. That is not a prompt. `dev send` is buried machinery. |
| typed ≠ ExecutionReceipt | Tail-confirmed TTY is not movement. Do not resend. |
| `lane-send` ≠ `tty-inject` | Spool the card vs type the same card. Second hop is Owner / Mac. |
| incoming ≠ actuator | Addressee LOOK does not type, send, or unpark. |
| MEASURED ≠ GREEN | Sample is not attestation. |
| `gbotar0 wave` ≠ `lane-wave` | Table ≠ fire. |
| Routine attest ≠ sequence attest | Day-cycle fire ≠ inspect-then-decide. |
| Throughput ≠ ninth routine | Auto exact next is a Mac clock, not a day-cycle. |
| Parallel slack ≠ CP advance | Auto children stay `cp=false`. Owner marks one. |
| `lane_receipt` / `triad_status` ≠ fire | Looks. Chase must not treat them as WIP. |
| Mini wrote ≠ box updated | Shard must land. Version match is the judge. |
| Grill-Me ≠ `decide` | Interview is awareness. Okay is still Owner. |
| Chase ≠ Bot MCP | Funnel/`fetch failed` would false-`stall`. |
| G1 ≠ auto | G1 is S13. Packet law. |

---

## 10. Setup, boot, daily minimum

### 10.1 One-time setup

One Grok Bot only. Pin `docs/operations/WRITE_FORWARD.BOT.PACKET.md` and `cards/RELAY.md`.  
Also pin `skills/grill_me.md` · `skills/update.md` · latest `skills/saved/grill-*.md`.  
Read the bearer locally (`cat state/wf/mcp.bearer`). Never paste it into chat, maps, or git.

Bind: Grok Bot → Plugins → relay  
URL: `https://edgars-mac-mini.tail9ff217.ts.net/mcp`  
Header: `Authorization: Bearer <that file>`  
FastMCP: `127.0.0.1:8787` behind Funnel.

```
gbotar0 wf mcp start
grok mcp doctor relay
```

Optional heartbeat `com.gbotar0.wf-drain.plist` — do not load until Owner asks.

Owner-only forever: stamp LIVE · remint · Path-1 · lift HOLD · `tty-inject`.  
Bot does not create `WORK_ORDER.md`. Kernel creates the packet.

Chase (optional, Owner load):

```
launchctl load ~/Desktop/GbotAR0/config/launchd/com.gbotar0.throughput-chase.plist
```

Attest hourly (optional, Owner load):

```
launchctl bootstrap gui/$(id -u) ~/Desktop/GbotAR0/config/launchd/com.gbotar0.aen-attest.plist
```

### 10.2 Boot / reboot

```
caffeinate -s
gbotar0 wf mcp start
gbotar0 relay
grok mcp doctor relay
gbotar0 measure
```

Then name `morning` to rouse the triad and move the nine.

If box may be stale after a Mini write in this session: `gbotar0 update ship` → CopyToBox → box `update apply`.

### 10.3 Ordinary healthy day

```
gbotar0 measure
gbotar0 wf cp
gbotar0 wf status
```

Resolve only when a successor needs routing. Persist / forward / unpark are Owner / Mac.  
If gated: present once → Owner yes → `wf approve` → `wf drain`.  
If a `wf-kernel` claim is expired and LOCK is dead: Mac `wf drain --release-expired`.  
If a hop is proof-clear and Owner-not-required: chase fires it. Bot stays silent.  
If a card is **spooled** and the TTY is missing: Owner `gbotar0 tty-inject` on that same `IR.*`. Then `gbotar0 land <IR.*>`.  
If a card is **typed** and ExecutionReceipt is ABSENT: Owner `gbotar0 write-inject` on that same `IR.*` (`can write-inject` first). Do not resend the work card.  
If the ER file is present and lifecycle is RECEIVED: STOP. RECEIVED ≠ DONE.  
If nothing needs escalation: SILENCE.

---

## 11. Name index

**Routines (8):** morning · steer · decide · wave · pulse · join · attest · close  
**Wrappers:** attest-hour · close-day · routine · routine show  
**Sequences (face 8):** orient · recover · repair · gate-check · attest · dispatch · gap · complete  
**Retired from the face:** slack (`list_ready` is the side look)  
**Compact sequences (3):** gap · complete · attest  
**Not a routine / not a sequence:** throughput · chase · grill-me · update  
**IR Bot-legal:** triad-fire · triad-status · lane-wave · lane-pulse · lane-join · lane-send · lane-receipt  
**IR Owner-only:** `tty-inject` · `write-inject` · `land` · `pin` · `tty-inject --dry-run`  
**Kernel Bot-legal:** wf cp · wf status · wf drain · wf approve  
**Kernel Owner-only:** wf inject · wf forward · wf seed · wf mcp · `--unpark` · `wf drain --release-expired`  
**LOOK face:** can · measure · summon [--slim] · land · pin · triad-status · receipt-gap · route debt · incoming · incoming `--lanes` / `--archive` · may-act · play · relay · operating · operating catalog / tree / sequences / manual · update · version · chase `--look` · look `<cmd>`  
**LOOK buried (`gbotar0 look`):** host-pulse · next · jumps · go · inboxes · follow · grill-me · plan · state-delta · successor-preview · resume-check · now · status · tree  
**Mac clocks:** chase · throughput last/parallel/predicate · `update ship` · mirror-export · attest-hour  
**Box:** `update apply` · `update pull` · `mirror-pull`  
**MCP (20):** `cp_status` · `wf_status` · `list_ready` · `approve_gate` · `measure_tree` · `lane_send` · `lane_receipt` · `lane_wave` · `lane_pulse` · `lane_join` · `triad_status` · `triad_fire` · `receipt_gap` · `state_delta` · `successor_preview` · `resume_check` · `follow_through` · `grill_me` · `execution_plan` · `update_card`  
**Forbidden MCP:** inject · write_forward · run_shell · `tty_inject` · `write_inject`  
**Launchd (Owner load):** `com.gbotar0.aen-attest.plist` · `com.gbotar0.throughput-chase.plist` · `com.gbotar0.mirror-export.plist`  
**Do not load until asked:** `com.gbotar0.wf-drain.plist`

---

*Commands are atomic. Sequences are conditional. Routines fire the day-cycle. Couplings describe composition. Throughput is a Mac clock. Grill-Me is awareness. The shard is Mini → box. `lane-send` spools. `tty-inject` types the work TTY. `write-inject` types the WRITE TTY. `land` closes the look. ExecutionReceipt moves.*  
*Inspect before continuing.*
