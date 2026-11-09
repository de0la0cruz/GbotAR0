# OPERATING TREE

**Version:** 1.20.22-referential-ir
**Written:** 2026-09-14
**Catalogue (face list):** `docs/operations/CATALOGUE.md` · `gbotar0 operating catalog`  
**Owner book:** `docs/operations/OWNER.MANUAL.md` · `gbotar0 operating manual`  
**Sequences:** `docs/operations/SEQUENCES.md` · `gbotar0 operating sequences`  
**Routines:** `docs/operations/EIGHT.ROUTINES.md` · `gbotar0 operating`

This is the tree. It is not a 64-door menu. Name a **routine**, a **sequence**, or a **face verb**.  
Buried commands stay under `gbotar0 look <cmd>`. `gbotar0 sequence` without `look` is BURIED.

Kinds: **command** · **sequence** (`→` = inspect) · **routine** (eight) · **coupling** (ad hoc).  
Grok Bot = face. `wf` = writer. Agentastic = executor. Owner = spine / merge / gates.  
Silence unless escalate. Ready ≠ CP. INJECTED ≠ DONE. MEASURED ≠ GREEN.  
spool ≠ typed ≠ ER. `SPOOL_ONLY` ≠ sent-to-lane. RECEIVED ≠ DONE. Mini GREEN ≠ product GREEN.  
`PASTE_LANDED` ≠ SIGNED. Jump ≠ act.

```
FACE  (gbotar0 with no args + can peers)
├── ir build --spec FILE --task ID [--act]  reusable on-disk task lens; never sends
├── ir view --capsule FILE --expect SHA    exact bounded reference read
├── ir verify --capsule FILE --expect SHA  integrity/current-bind check, not admission
├── play                            compact next-action card; no dispatch
├── chase [--act]                   observation default; act keeps authority gates
├── lean poll [--look]              exact receipt, semantic dedup; deterministic
├── lean provider-watch [--act]     brief only; PREPARED_NOT_STARTED
├── efficiency report RUN          measured usage + missing coverage
├── efficiency compare BASE CAND    matched audited runs only
├── efficiency record --file P --act  local append-only evidence import
├── can [VERB]                      RUNNABLE | DEAD
├── land <message_id>               close look. one next verb
├── pin <path> --expect SHA         MATCH | miss
├── open-body [S13B]                pin + print commission body. cite ≠ open
├── triad-status                    pane bind first. fail closed
├── receipt-gap <message_id>        no IR.* id → NAME_AN_ID
├── may-act tty-inject --lane G0    ALLOW | HOLD | BLOCK
│     └── may-act --list            closed LOOK / ACT set
├── tty-inject <LANE>               type work TTY. Owner / Mac. cli_confirmed
├── write-inject <LANE>             type WRITE. Lane writes ER
├── lane-send <CARD>                SPOOL_ONLY. not a type door
├── triad-fire                      rouse Mini holdout
├── mcp-pane-reload [--act]         restore triad MCP. dry-run default
└── look <cmd>                      forensics. not a peer door

CAPP0  (peer courier — Codex Desktop. not a fifth Agentastic injector)
├── capp0 send --file PATH          LOOK / dry
├── capp0 send --file PATH --act    PASTE_LANDED or COMPOSER_STAGED
├── capp0 focus                     activate ChatGPT.app
└── gbotar0-capp0-send              bin alias
      COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED

BRIDGE  (Cursor ↔ Grok Bot ping. not relay. not Quartermaster)
├── bridge doctor                 blocks[] hard · looks[] desktop · no click
├── bridge start|reload           mount /bridge on 8787. does not reset Funnel
├── ping-cursor [--from NAME]     file hi. chat line ≠ ping
├── bridge ping-grok [--dry]      one paste. PASTE_POSTED ≠ sent
└── card                          cards/BRIDGE.md · runbooks/CURSOR_GROK_BOT_BRIDGE.md
      AE_HANG if osascript · WRONG_CHAT if two Grok Bot windows
      do not paste the bearer · do not hairpin Funnel

TWO-HOP SEND  (named IR only)
├── hop 1  route send <LANE> --file IR      inbox · SPOOL_ONLY · sent_to_lane=false
├── hop 2  tty-inject <LANE>                on-TTY · INJECTED only if cli_confirmed
├── owner  look sequence ir-tty --key IR…   stamp → route send --file → tty-inject → land
└── --act on route send / ir-tty            owns hop 2. refuses sent-to-lane without confirm
      standing spool FORBIDDEN · sent-to-inbox ≠ on-TTY

ROUTINES
├── morning   FIRE triad-fire + lane-wave  STOP dirty|triad-land-fail|land-fail|decide
├── steer     FIRE lane-pulse             STOP stall|gate|join
├── decide    FIRE none                   STOP Owner yes/no
├── wave      FIRE lane-wave              STOP land-rollup
├── pulse     FIRE stall-only             STOP stall|gate|green-claim|auth
├── join      FIRE lane-join              STOP mark-one + predicate
├── attest    FIRE triad-fire holdout     STOP GREEN|holdout|land-fail
│     └── attest-hour  hourly if LIVE triad or caffeinate
└── close     FIRE lane-pulse             STOP Owner close-day

SEQUENCES  (gbotar0 look sequence · → = inspect · not a pipe)
├── orient      measure_tree → cp_status → lane_pulse     STOP if moving
├── recover     … → lane_receipt → lane_join → cp_status  ExecutionReceipt required
├── repair      … → lane_receipt → lane_pulse             then land the id; no 9-lane redo
├── gate-check  … → lane_receipt → approve_gate           STOP Owner yes/no
├── attest      triad_status → triad_fire → triad_status  pane bind before GREEN
├── dispatch    … → lane_receipt → lane_send → lane_receipt
│                 land is SPOOL_ONLY; tty-inject / write-inject are separate acts
├── gap         state_delta → receipt_gap → successor_preview
│                 DEFAULT after absence. NO_OWNER_ACTION or one decision
├── ir-tty      stamp → route send --file → tty-inject → land
│                 named IR only. standing spool forbidden. not a ninth routine
├── spine-verify  pin → land → receipt_gap          look. do not invent next end
├── lane-close    land → pin evidence → complete    this card STOP. not product DONE
├── write-chase   write_inject → land               WRITE due only. no tight-resend
├── front-run     land → pin → receipt_gap → preview  STOP if Owner-only
├── spine-advance stamp-on-disk → ir-tty → land     explicit Owner word. calls ir-tty
└── complete    lane_receipt → lane_join → cp_status
      slack     retired. list_ready is the side look. ready ≠ spine
      compact   gap · complete · attest
      wake      digest unchanged → SILENCE · else gap · never default orient
      every-end coupling after lane-close when nextExact + standing word. not a ninth routine

REPAIR BRANCH  (same message_id; land names the next verb)
├── no DeliveryReceipt              STOP · NAME_AN_ID / NO_DELIVERY
├── spool · prompt-miss             tty-inject
├── typed · ER ABSENT               write-inject
├── ER RECEIVED (not proven)        STOP · RECEIVED_NOT_DONE
├── ER EXECUTING | WAITING          STOP
└── ER TERMINAL_*                   STOP

TYPE DOORS  (two Agentastic, plus one Capp0 courier)
├── tty-inject     existing work TTY
├── write-inject   existing WRITE TTY   can write-inject must be RUNNABLE
├── lane-send      SPOOL_ONLY
├── capp0 send     Codex Desktop paste. not Agentastic TTY
└── buried         route send · gbotar0-dev-send · route wave · route inject
                   never a clipboard dump · never a fifth injector

P2 SPINE  (gbotar0 p2 · look · not a lift)
├── p2 | p2 app     seven Owner actions · measured head · writes state/p2/TIP.json
├── p2 tunnel       path + sha of the frozen blueprint. cite ≠ open
├── p2 domain       D1 Owner + three external operators
├── p2 open NAME    execute | owner blueprint words rfi evidence roster machine
│                   execute SoT = docs/operations/P2_EXECUTE.MANUAL.md
│                   iCloud copy is not SoT. Face sends no RFI until O1
└── p2 tip          tip json
      package p2/agng-p2-chain-w8-pass-blueprint-v1.0.0
      manifest 688465fde4c144ac34af74e1955fd27c800acf5feea6aae2b14564fde4a3c7f6
      first word OWNER_AUTHORIZE_P2_FOUR_OPERATOR_RFI_ONLY_NO_PURCHASE_NO_DEPLOY
      lane-send A0 and triad-fire stay STOP until may-act says otherwise
      p2Pass stays false until an independent verify receipt has an empty miss list

PLAY / SUMMON  (mixed register)
├── play (or look play)       DO NOW / DO NOT / REFER. jump ≠ act
├── look cursor               SPINE.CURSOR.json · named nextExact
├── look wave-track           refresh PLAY from live cursor
├── look summon [--slim]      one card. default no-args is slim
└── Gate4 cursor overlay      LAST_ACTIVITY remasure outranks stale W4 submit
      missing proof = auth · commission · package + live LC not POST-403
      not the 11-lane table · not SPOOL_ONLY as sent

SPINE LOOKS  (gbotar0 look · not a ninth routine · not GREEN)
├── cursor                    SPINE.CURSOR.json · named nextExact
├── wave-track                refresh PLAY from live cursor
├── classify '…'              utterance · topology · subject · hop
├── ingest-lane-report        STATUS/PROOF → pin list
├── watch-card <IR>           one-id Face clock. no auto type
├── receipt-join              multi-pin Capp0 + lane RESULT
├── stamp-binding             Owner-hop. create-once. not Path-1
├── hold-lift                 Owner-hop. exact lift holds:
├── capp0-courier             coupling. dry → --act → pin
└── every-end                 coupling. standing word + nextExact

SPINE
├── gbotar0 wf cp
├── gbotar0 wf status          ready[] is slack, not spine
└── gbotar0 relay

MOVE  (Mac / Owner — not Bot)
├── gbotar0 wf drain                    no --unpark
├── gbotar0 wf drain --release-expired  not on done WO-S13-RLDLOMLAN
├── gbotar0 wf inject | forward | seed
└── gbotar0 wf inject --unpark          NEVER while dirty

GATE
├── gbotar0 wf approve <wo_id>          after Owner yes
└── gbotar0 decide

UPDATE / SHARD
├── gbotar0 update
├── gbotar0 update ship [--since VER]
├── gbotar0 version                     must equal app.json / INDEX / PACKAGE
└── box: update apply /workspace/mirrors/gbotar0-shard.tgz --dest /home/box/GbotAR0
      refreshed is the ship clock · REFRESHED_STALE fails closed

LOOK FORENSICS  (gbotar0 look <cmd> — off help)
summon · measure · debt · incoming · update
sequence · routine · play · now · status · tree · go · burnin
open-body · host-pulse · inboxes · next · follow · after · loop
grill-me · plan · graphify · bridges · hosts · horizon · planes
roster · gaps · manifest · identity · sessions · next-cu
capp0-ask · capsule · fanin · namespace-check · stamp-check
inject-queue · receipts-index · assets
ingest-lane-report · watch-card · receipt-join · classify · cursor
wave-track · stamp-binding · hold-lift · capp0-courier · every-end
route registry|verify|resolve|envelope|rebind|card|join doctor

BOT SKILLS  (refuse-skills stay; stubs fold into operating / SEQUENCES)
├── write_inject · lane_send · sequence · receipt_gap · wf_calibrate · relay
└── folded: act_gate · pulse · follow · grill_me · measure_tree · cp_status
            list_ready · approve_gate · state_delta · successor_preview
            resume_check · routine names · fastmcp · remote · update · compile_forwarder

NEVER
├── invent paste / pbcopy / bare dev send because write-inject was DEAD
├── fifth injector · ninth routine · standing spool
├── treat SPOOL_ONLY as sent-to-lane · PASTE_LANDED as SIGNED
├── treat PASTE_POSTED as sent · a Grok Bot chat line as a Cursor ping
├── paste the MCP bearer · hairpin Funnel from the Mini · osascript Grok Bot
├── treat RECEIVED as DONE · Mini GREEN as product GREEN · S13 LIVE as runtime
├── remint S12A · Path-1 · lift HOLD · stamp LIVE · invent GREEN
├── waive Gate4-blocked as GREEN · drown Gate4 successor with a stale OPEN wave
├── wf drain --release-expired on WO-S13-RLDLOMLAN
└── Bot on tty-inject / write-inject / --unpark / capp0 --act
```
