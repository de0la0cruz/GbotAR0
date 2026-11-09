# GbotAR0 catalogue — Face cards

**Version:** 1.20.22-referential-ir
**Written:** 2026-09-14
**Print:** `gbotar0 operating catalog`  
**Tree:** `gbotar0 operating tree` · `docs/operations/OPERATING.TREE.COMMANDS.md`  
**Book:** `gbotar0 operating manual` · `docs/operations/OWNER.MANUAL.md`

This is the everyday list. It matches `gbotar0` with no args plus the peer doors `can` advertises.  
It is not a menu of 64 renders. `gbotar0 can [VERB]` is the capability matrix. DEAD verbs do not invent paste.

Look · type · write · stop. An id and a sha. One next verb.

---

## Face verbs

`ir build|view|verify`: [scripted reference lenses](REFERENTIAL_IR.SOP.v1.md).
Build only writes tower objects with --act. Capsule-aware route sends preview by
default and retain live routing checks, same-ID delivery and receipt watches.

Current lightweight doors: `play` (local next card), `chase` (observation default),
`lean` (deterministic exact receipt watch), `efficiency` (usage report/import).
`lean provider-watch --act` means PREPARED_NOT_STARTED, never model launch.
Help on these doors does not dispatch. Named-root dispatch requires fresh exact
identity; a stale route blocks without rebinding. Direct tools remain admissible
under the same authority; return receipts and account for their usage.
Legacy `look` is a namespace, not a universal no-write sandbox: inspect each
older explicit-act sequence's contract. See the short [guide](OWNER.MANUAL.md).

Stage 1 [supervisor bind](SUPERVISOR.GUIDING_BIND.v1.json): Tier-A legacy launchers
are disabled; unknown/stale telemetry denies automatic chase/parallel.
`supervisor status` reads local rollout/tasks. [Supervisor operator guide](SUPERVISOR.OPERATING.v1.md)
defines the scoped integrated controls; no Grok wake, new routine or service deployment.

| Verb | Class | One line | Success | False-positive |
|---|---|---|---|---|
| `can [VERB]` | LOOK | RUNNABLE or DEAD + reason | DEAD list is empty or named | treating DEAD as a paste ritual |
| `land <message_id>` | LOOK | ER present → STOP. RECEIVED ≠ DONE | one `next_verb` or STOP | starting repair from land |
| `pin <path> --expect SHA` | LOOK | MATCH or miss | MATCH | acting because it matched |
| `open-body [S13B]` | LOOK | Pin + print commission body | `BODY_OPEN` / MATCH | a cite hash as the program |
| `triad-status` | LOOK | Pane bind first | bind holds, then GREEN look | Mini GREEN as product GREEN |
| `receipt-gap <message_id>` | LOOK | No `IR.*` → NAME_AN_ID | earliest missing proof | no-id as a new send |
| `may-act <intent>` | LOOK | ALLOW \| HOLD \| BLOCK. `--list` | closed set printed | unknown intent as a new verb |
| `tty-inject <LANE>` | TYPE | Existing work TTY. Same id | `cli_confirmed` | inbox write as on-TTY |
| `write-inject <LANE>` | WRITE | WRITE_RECEIPT. Lane writes the ER | typed WRITE TTY | Mini writing the ER |
| `lane-send <CARD>` | SPOOL | Name a card. Not a type door | `lifecycle: SPOOL_ONLY` | `ok: true` as sent-to-lane |
| `triad-fire` | ACT | Rouse Mini holdout | remaining holdout typed | Relay attest · invent GREEN |
| `mcp-pane-reload [--act]` | ACT | Restore triad MCP. Dry-run default | plan, or `--act` + relaunch | INJECTED as DONE |
| `look <cmd>` | FORENSICS | Buried peers | one look | treating look as a peer door |

`may-act` example that Face prints: `gbotar0 may-act tty-inject --lane G0`.  
First token of a prose string may be the intent. Unknown intent prints the closed set.

---

## Closed `may-act` set

Print live with `gbotar0 may-act --list`. Do not invent a thirteenth intent.

**LOOK:** `can` · `classify` · `cursor` · `front-run` · `ingest-lane-report` · `land` · `look` · `open-body` · `pin` · `receipt-join` · `watch-card` · `wave-track`  
**ACT:** `attest` · `hold-lift` · `inject` · `lane-send` · `mcp-pane-reload` · `path1` · `remint` · `stamp` · `stamp-binding` · `triad-fire` · `tty-inject` · `unpark` · `wf-drain` · `wf-inject` · `write-inject`

`path1` · `remint` · `stamp` · `unpark` stay Owner-hop. ALLOW here is not a fire.

---

## Two type doors (not five)

| Door | What it types | Never |
|---|---|---|
| `tty-inject` | Existing work TTY | Mint a card · tight-resend · Bot MCP · standing spool |
| `write-inject` | Existing WRITE TTY | Mini `write_execution_receipt` · paste-once · `pbcopy` |

`lane-send` and `route send` write inbox. That is `SPOOL_ONLY`.  
`sent-to-inbox ≠ on-TTY`. Green light for sent-to-lane is only `cli_confirmed: true`.  
If `can write-inject` is DEAD: refuse. Do not invent a clipboard ritual.

---

## Two-hop send (named IR)

Hop 1 — inbox: `gbotar0 route send <LANE> --file IR` → `lifecycle: SPOOL_ONLY` · `sent_to_lane: false`  
Hop 2 — TTY: `gbotar0 tty-inject <LANE>` or `route send … --act` → `INJECTED` only after `cli_confirmed`

Owner of both hops: `gbotar0 look sequence ir-tty --key IR… [--act]`  
Named IR only. Standing spool forbidden. Not a ninth routine.  
`gbotar0 sequence` without `look` is BURIED. Face path is `look sequence`.

---

## Capp0 courier (peer of route send, not a fifth injector)

Codex Desktop / ChatGPT.app. Relay never holds an Owner private key.

```
gbotar0 capp0 send --file PATH           # LOOK / dry
gbotar0 capp0 send --file PATH --act     # paste + fire until bubble
gbotar0-capp0-send --file PATH --act
gbotar0 capp0 focus
```

`--act` exit `0` = `PASTE_LANDED`. Exit `1` = `COMPOSER_STAGED` (incomplete — not sent).  
`COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED`. Paste is not Gate4 PASS.

---

## Bridge (Cursor ↔ Grok Bot)

Not relay. Not Quartermaster. `gbotar0 bridge doctor`.

```
gbotar0 bridge doctor
gbotar0 bridge reload
gbotar0 ping-cursor --from "GbotAR0 · Agentastic Relay"
gbotar0 bridge ping-grok --dry
```

`ping_cursor` writes `inbox-outbox/FROM_GROK_BOT.txt` (first line `hi`).  
`ping_grok` is one paste. `PASTE_POSTED` ≠ sent. Card: `cards/BRIDGE.md`.

---

## Decision object

Every look that may license an act returns:

`identity` · `provenance` · `lifecycle` · `next_verb` · `stop_reason`

Clocks key off `next_verb`. If STOP, silence. If `write-inject` / `tty-inject`, one type of that existing TTY. Same `message_id`. No inferred repair chain.

---

## Spine looks (buried under `gbotar0 look`)

| Look | Kind | One line |
|---|---|---|
| `classify '…'` | command | utterance · topology · subject · hop |
| `cursor` | command | SPINE.CURSOR.json — newest spine-class end + named nextExact |
| `wave-track` | command | refresh PLAY from the live cursor |
| `ingest-lane-report` | command | STATUS/PROOF → ordered pin set |
| `watch-card <IR>` | command | one-id Face clock. no auto type |
| `receipt-join` | command | multi-pin Capp0 + lane RESULT |
| `stamp-binding` | Owner-hop | create-once binding. not Path-1 |
| `hold-lift` | Owner-hop | exact `lift holds:` + HOLDS.json |
| `capp0-courier` | coupling | dry → name `--act` → pin |
| `every-end` | coupling | standing word + nextExact. not a ninth routine |

Face path: `gbotar0 look <cmd>`. `ir-tty` stays the only `--act` type door for a named IR.

## PLAY / summon (mixed register)

`gbotar0 look play` — DO NOW / DO NOT / REFER. Jump ≠ act. Reads `SPINE.CURSOR.json`.  
`gbotar0 look cursor` · `look wave-track` — persist / refresh the live spine-class end.  
`gbotar0 look summon --slim` — one card. Sample ≠ now.

An Owner-authorized Gate4 commission overlays a stale OPEN Owner-wave for that act.  
`look play` pins the successor (auth · commission · package), not the 11-lane assignment table.  
A stale OPEN wave is MUTED for that PLAY, not closed as a day-cycle.

Missing proof for “ready to inject Gate4 header”: those three shas + a live LC that is not POST-403.  
Not S16/S17 assignment lines. Not inbox `SPOOL_ONLY`.

---

## Sequences — compact default is gap

Face catalog (via `gbotar0 look sequence`):

orient · recover · repair · gate-check · attest · dispatch · **gap** · complete · **ir-tty** · spine-verify · lane-close · write-chase · front-run · spine-advance

`slack` is retired from the face. `list_ready` remains a side look. ready ≠ spine.  
Compact: **gap · complete · attest**. Default after absence: **gap**. Do not start every turn with orient.

Wake: unchanged measure digest → SILENCE. Else **gap**. Never default orient. Never invent GREEN.

## Routines (8)

morning · steer · decide · wave · pulse · join · attest · close

Throughput, Grill-Me, the shard mirror, and `ir-tty` are **not** a ninth routine.

## Skills that refuse a wrong act

`write_inject` · `lane_send` · `sequence` · `receipt_gap` · `wf_calibrate` · `relay`

The rest fold into `operating` / `SEQUENCES.md`.

## Version surface

`app.json` · `INDEX.md` · `PACKAGE.md` must quote the same version.  
`app.json` `refreshed` is the ship clock. A stale refreshed stamp fails closed (`REFRESHED_STALE`).  
This book banners the live Face. It does not mint GREEN.

## Never

Path-1 · remint S12A · invent GREEN · fifth injector · standing spool · ninth routine  
paste `lib/` · treat S13 `LIVE` as runtime · `wf drain --release-expired` on done `WO-S13-RLDLOMLAN`  
treat RECEIVED as DONE · treat Mini GREEN as product GREEN · treat `SPOOL_ONLY` as sent-to-lane  
treat `PASTE_LANDED` as SIGNED · waive Gate4-blocked as GREEN · quote a refreshed stamp the version did not bump
