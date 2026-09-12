# OPERATING TREE

**Version:** 1.20.7-decision-native  
**Catalogue (face list):** `docs/operations/CATALOGUE.md` · `gbotar0 operating catalog`  
**Owner book:** `docs/operations/OWNER.MANUAL.md` · `gbotar0 operating manual`  
**Sequences:** `docs/operations/SEQUENCES.md` · `gbotar0 operating sequences`  
**Routines:** `docs/operations/EIGHT.ROUTINES.md` · `gbotar0 operating`

This is the tree. It is not a 64-door menu. Name a **routine**, a **sequence**, or a **face verb**.  
Buried commands stay under `gbotar0 look <cmd>`.

Kinds: **command** · **sequence** (`→` = inspect) · **routine** (eight) · **coupling** (ad hoc).  
Grok Bot = face. `wf` = writer. Agentastic = executor. Owner = spine / merge / gates.  
Silence unless escalate. Ready ≠ CP. INJECTED ≠ DONE. MEASURED ≠ GREEN.  
spool ≠ typed ≠ ER. RECEIVED ≠ DONE. Mini GREEN ≠ product GREEN.

```
FACE  (help + catalogue)
├── can [VERB]                 RUNNABLE | DEAD
├── summon [--slim]            one card. default no-args
├── measure                    re-sample
├── land <message_id>          close look. one next verb
├── pin <path> --expect SHA    MATCH | miss
├── open-body [S13B]           pin + print commission body. cite ≠ open
├── triad-status               pane bind first. fail closed
├── receipt-gap <message_id>   no IR.* id → NAME_AN_ID
├── route debt [--archive]     live sentence
├── incoming [LANE]            --lanes = old inboxes
├── may-act tty-inject --lane G0  ALLOW | HOLD | BLOCK. --list
├── play                       next lives here
├── tty-inject <LANE>          type work TTY. Owner / Mac
├── write-inject <LANE>        type WRITE. Lane writes ER
├── lane-send <CARD>           spool. not a type door
├── triad-fire                 rouse Mini holdout
├── chase                      Mac clock
├── update                     Mini→box shard
└── look <cmd>                 forensics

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

SEQUENCES  (→ = inspect; not a pipe; slack retired from the face)
├── orient      measure_tree → cp_status → lane_pulse     STOP if moving
├── recover     … → lane_receipt → lane_join → cp_status  ExecutionReceipt required
├── repair      … → lane_receipt → lane_pulse             then land the id; no 9-lane redo
├── gate-check  … → lane_receipt → approve_gate           STOP Owner yes/no
├── attest      triad_status → triad_fire → triad_status  pane bind before GREEN
├── dispatch    … → lane_receipt → lane_send → lane_receipt
│                 land is spool; tty-inject / write-inject are separate acts
├── gap         state_delta → receipt_gap → successor_preview
│                 prefer this after absence. NO_OWNER_ACTION or one decision
├── ir-tty      stamp → route send --file → tty-inject → land
│                 named IR only. standing spool forbidden. not a ninth routine
└── complete    lane_receipt → lane_join → cp_status
      slack     retired. list_ready is the side look. ready ≠ spine

REPAIR BRANCH  (same message_id; land names the next verb)
├── no DeliveryReceipt              STOP · NAME_AN_ID / NO_DELIVERY
├── spool · prompt-miss             tty-inject
├── typed · ER ABSENT               write-inject
├── ER RECEIVED (not proven)        STOP · RECEIVED_NOT_DONE
├── ER EXECUTING | WAITING          STOP
└── ER TERMINAL_*                   STOP

TYPE DOORS  (two, not five)
├── tty-inject     existing work TTY
├── write-inject   existing WRITE TTY   can write-inject must be RUNNABLE
├── lane-send      spool only
└── buried         route send · gbotar0-dev-send · route wave · route inject
                   never a clipboard dump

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
└── box: update apply /workspace/mirrors/gbotar0-shard.tgz --dest /home/box/GbotAR0

LOOK FORENSICS  (gbotar0 look <cmd> — off help)
now · status · sectors · blockers · render · tree · jumps · go · open
host-pulse · inboxes · next · follow · after · loop · grill-me · plan
graphify · bridges · hosts · horizon · planes · roster · gaps
manifest · identity · sessions · next-cu · capp0-ask · capsule · fanin
namespace-check · stamp-check · inject-queue · receipts-index · assets
route registry|verify|resolve|envelope|rebind|card|join doctor

BOT SKILLS  (refuse-skills stay; stubs fold into operating / SEQUENCES)
├── write_inject · lane_send · sequence · receipt_gap · wf_calibrate · relay
└── folded: act_gate · pulse · follow · grill_me · measure_tree · cp_status
            list_ready · approve_gate · state_delta · successor_preview
            resume_check · routine names · fastmcp · remote · update · compile_forwarder

NEVER
├── invent paste / pbcopy / bare dev send because write-inject was DEAD
├── fifth injector · ninth routine · S12 activator dressed as tower leverage
├── treat RECEIVED as DONE · Mini GREEN as product GREEN · S13 LIVE as runtime
├── remint S12A · Path-1 · lift HOLD · stamp LIVE
├── wf drain --release-expired on WO-S13-RLDLOMLAN
└── Bot on tty-inject / write-inject / --unpark
```
