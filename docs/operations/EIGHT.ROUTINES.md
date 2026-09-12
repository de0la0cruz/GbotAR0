# EIGHT ROUTINES — Owner contract

**Canon.** What Owner names. What Mac fires. What Bot may speak.  
This replaces five-routine and seven-routine pastes.  
`gbotar0 operating` prints this file. Catalogue: `CATALOGUE.md` · `gbotar0 operating catalog`. Tree: `OPERATING.TREE.COMMANDS.md` · `gbotar0 operating tree`.

The day is eight named routines. Morning triad-fires first. `attest` is named and hourly. Dirty does not block triad-fire.

**Law:** Relay rouses. Roots attest. Mini-only GREEN (exact `M-A0` / `M-C0` / `M-G0`). Bare `A0/C0/G0` and Air never decide. Air never makes NOT_GREEN. INJECTED ≠ DONE. Same-text broadcast is a hard fail.

Mini GREEN is not product GREEN. S13 still NOT_LIVE.

Owner names one routine. Mac runs the commands. Bot speaks only `stall | gate | green-claim | auth | holdout | land-fail | the STOP line`. Routines are names that fire commands; they are not extra commands.

**Kinds:** a **command** is one tool. A **sequence** is a conditional composition (`→` = inspect). A **routine** is one of these eight day-cycle fires. A **coupling** is an ad hoc pair / triad / tetrad / pentad. Do not collapse sequences into routines. Throughput, Grill-Me, and the shard mirror are **not** a ninth routine. Canon for compositions: `SEQUENCES.md` · `gbotar0 operating sequences` · `gbotar0 sequence` · `gbotar0 orient`. Interstitial: `LOOP.md` · `gbotar0 follow` — no command without inspect → continue or STOP. Owner book: `OWNER.MANUAL.md` · `gbotar0 operating manual` (1.20.7-decision-native). Catalogue and tree are separate books. Do not mix.

---

## 1. Name a routine — Mac entry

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
gbotar0 close-day
gbotar0 routine
gbotar0 routine show <name>
```

`gbotar0 wave` is the assignment table. The 9-lane fire is `gbotar0 routine wave` or `gbotar0 lane-wave`.

---

## 2. Eight routines

### morning — boot, rouse Mini, then fire nine

FIRE `triad-fire` then `lane-wave`. Dirty packages the wave only. It does not block triad-fire.

```
caffeinate -s
gbotar0 wf mcp start
gbotar0 wf mcp status
grok mcp doctor relay
gbotar0 wake
gbotar0 measure
gbotar0 summon
gbotar0 wf cp
gbotar0 play
gbotar0 wf drain
git -C "$WORKTREE" status --porcelain
gbotar0 triad-fire
gbotar0 lane-wave
```

`grok mcp doctor relay` — Mini handshake ≠ Bot loaded.  
`gbotar0 play` — jump ≠ act.  
`gbotar0 wf drain` — no `--unpark`.  
`gbotar0 triad-fire` — always. Default skips already-current Mini roots.  
`gbotar0 lane-wave` — commit if hop clean; else package.

STOP: dirty · triad-land-fail · land-fail · gated → decide  
holdout after land + idle pulse → EXPIRED, not in-flight. `triad-fire --act` if the land window closed. Roots still attest. Not GREEN yet.  
GREEN + land-rollup → silence. `pulse` later. `join` when a successor unlocks.

### steer — mid-flight

```
gbotar0 measure
gbotar0 wf cp
gbotar0 wf status
gbotar0 play
gbotar0 wf drain
gbotar0 lane-pulse
```

`ready[]` is slack. `lane-pulse` looks. Do not re-narrate.  
STOP: stall → `pulse` · gate → `decide` · successor ready → `join`

### decide — one executive gate

Fires none until Owner yes. Bot waits.

```
gbotar0 measure
gbotar0 wf cp
gbotar0 lane-pulse
```

Owner yes:

```
gbotar0 wf approve <wo_id>
gbotar0 wf drain
gbotar0 lane-pulse --repair
```

STOP: Owner yes/no. NEVER: Bot yes · LIVE · remint · Path-1 · lift HOLD.

### wave — 9-lane automation

Not a DM. Not the assignment table. Nine unique TTYs, shared DEPENDS/UNLOCKS.

```
gbotar0 measure
gbotar0 wf cp
gbotar0 play
gbotar0 lane-wave
```

STOP: land-rollup · land-fail → `pulse` · then `join`

```
C0 BUILD     depends —        unlocks C1 C2 A1 A3
C1 CU        depends C0       unlocks C0
C2 TEE       depends C0       unlocks C0
A1 APORIA    depends C0       unlocks A0
A3 REGEX     depends C0       unlocks A0
A0 HANDOFF   depends A1+A3    unlocks G0
G0 FAN       depends A0       unlocks G1 G4
G1 MIRROR    depends G0       unlocks G0
G4 PEER      depends G0       unlocks G0
```

Silent: A2 C3 G2 G3. Same-text broadcast = fail.

### pulse — low-maintenance loop

```
gbotar0 measure
gbotar0 wf cp
gbotar0 lane-pulse --repair
```

Re-inject stalls. Type leftover spool (`tty-inject` same card). Speak only stall | gate | green-claim | auth | spooled. Addressed annotates; it is not a wave. Silence if moving or typed. Do not `lane_send` a spool again.

### join — fan-in

```
gbotar0 measure
gbotar0 wf cp
gbotar0 play
gbotar0 lane-join
```

STOP: Owner marks **one** unlocked child `cp=true` and names the predicate. Then `pulse`.

### attest — Mini triad only

```
gbotar0 route triad-status
gbotar0 triad-fire
gbotar0 route triad-status
```

Mini-only. Ignore Air and bare `A0/C0/G0`. Remaining holdout only — skip already-current. `--lanes A0` / `A0,C0` to narrow. Not a DM.

STOP: GREEN → silence · pulse moving → in-flight · expired idle → triad-fire --act · land-fail / same-text → re-rouse.

Hourly: `gbotar0 attest-hour` → `gbotar0 triad-fire --hourly` via launchd `com.gbotar0.aen-attest` every 3600s. Fires only if a LIVE triad pane or `caffeinate`. Inactive → skip, no escalate.

### close — handoff

```
gbotar0 measure
gbotar0 wf cp
gbotar0 wf status
gbotar0 play
gbotar0 inboxes
gbotar0 lane-pulse
gbotar0 close-day
```

`inboxes` is glance only. STOP: Owner `close-day`.  
Handoff = pulse classes + CP + dirty + HOLDs + Mini triad + RESUME_ANYTIME.  
Next touch: `gbotar0 resume-check` / sequence `gap`. Name `morning` only if you intend triad-fire + lane-wave.

---

## 3. Relay — Bot calls tools, not `gbotar0`

Reload the Relay plugin so Bot sees `triad_fire` / `triad_status` / `lane_wave`.

```
cp_status  wf_status  list_ready  approve_gate  measure_tree
lane_send  lane_receipt  lane_wave  lane_pulse  lane_join
triad_status  triad_fire
receipt_gap  state_delta  successor_preview  resume_check
```

Connect them conditionally (`→` = inspect). Everyday: `measure_tree → cp_status → lane_pulse`. Do not wave because you checked.

Forbidden on that socket: `inject` · `write_forward` · `run_shell`.  
Mini CLI is loopback. Grok Bot is Funnel. Mini doctor ≠ Bot loaded.

---

## 4. Standalone IR / triad levers

```
gbotar0 triad-fire [--dry-run] [--hourly] [--lanes A0,C0] [--force]
gbotar0 route triad-status
gbotar0 lane-wave [--dry-run] [--lanes A0,C0,…]
gbotar0 lane-pulse [--repair]
gbotar0 lane-join
gbotar0 lane-send <CARD|LANE|PRED> [--dry-run] [--lane A0]
gbotar0 lane-send catalog
gbotar0 tty-inject <LANE> [--dry-run]     # Owner / Mac. Not Bot. Not MCP.
gbotar0 lane-receipt [LANE|message_id]
gbotar0 receipt-gap [LANE|message_id]
gbotar0 state-delta [--snapshot]
gbotar0 successor-preview [LANE]
gbotar0 resume-check
gbotar0 sequence [show|orient|recover|repair|gap|…]
gbotar0 orient
```

Aliases: `gbotar0 route` · `gbotar0 router` · `gbotar0 ir`

---

## 5. Kernel — packets

Bot may name: `wf cp` · `wf status` · `wf approve` (after Owner) · `wf drain` (no `--unpark`).  
Bot may not name: `wf inject` · `--unpark` · `wf forward` · `wf seed`.

```
gbotar0 wf forward <done_id>
gbotar0 wf inject <wo_id>
gbotar0 wf inject <wo_id> --unpark
gbotar0 wf seed
gbotar0 wf mcp start|status|stop|serve
```

---

## 6. LOOK — face may name

```
gbotar0 measure
gbotar0 summon
gbotar0 play
gbotar0 next
gbotar0 jumps
gbotar0 go <SECTOR>
gbotar0 inboxes
gbotar0 relay
gbotar0 infra
gbotar0 fastmcp
gbotar0 remote
gbotar0 operating
gbotar0 operating sequences
gbotar0 sequence
gbotar0 orient
```

---

## 7. Owner / Mac only

```
caffeinate -s
grok mcp doctor relay
git -C "$WORKTREE" status --porcelain
gbotar0 wake
gbotar0 close-day
launchctl bootstrap gui/$(id -u) config/launchd/com.gbotar0.aen-attest.plist
```

Do not load `com.gbotar0.wf-drain.plist` until Owner asks.  
Chase is its own plist: `com.gbotar0.throughput-chase.plist` (900s). Owner loads it.

---

## 8. NEVER

`gbotar0 wf inject … --unpark` while dirty.  
`gbotar0 route inject` — name `lane_send` instead.  
`gbotar0 tty-inject` — Owner / Mac. Not Bot. Not chase. Same card only.  
`dev agent task …` — kernel already has the pointer.

NEVER: Bot yes · Relay attest · invent GREEN · wait on Air · LIVE · remint · Path-1 · lift HOLD · same-text DM · compose TTY · kernel inject · nine terminals · treat `lane-send` as TTY injection.

---

Card: `cards/ROUTINES.md`  
Packet: `WRITE_FORWARD.BOT.PACKET.md`  
Receipt: `receipts/OWNER_INJECT_RELAY_TRIAD_FIRE.20260904T2048ET.v1.md`  
Seven-routine paste is historical only.
