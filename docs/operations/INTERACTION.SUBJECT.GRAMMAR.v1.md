# Interaction subject grammar — Task B

**Kind:** calibration instrument (doc, not code)  
**Written:** 2026-09-12  
**Sample:** this Gate4 day on Mini · PLAY / LAST_ACTIVITY / LAST_SEND / ERs / FLAP  
**Not:** a sequence catalog. Not Face. Not GREEN.

Use this to score an Owner line or a lane paste **before** naming a hop.  
Wrong topology is the usual miss: a WRITE chase spoken as Gate4 `execute`.

---

## Schema

```text
UtteranceClass = OwnerWord | LaneReport | Question | Slack | Forbidden
Topology        = WfCp | Gate4Pred | Delivery | Triad | Ring | Rhizome | Throughput
Subject         = Binding | Evidence | Card | Hold | Jump | Capsule | Cursor
Hop             = look | type | write | stamp | stop
Admission       = none | standing-spine-law | explicit-word | proof-clear-auto
```

ICS is a **seat check** on stamp, not a tenth topology: IC=Owner word · Ops=Face type/spool · Planning=reconcile · Logistics=mirror.

| Field | Closed set | If underspecified |
|---|---|---|
| UtteranceClass | five | STOP · ask the exact class (do not guess `execute`) |
| Topology | seven | STOP · name the clock (Delivery ≠ Gate4Pred ≠ WfCp) |
| Subject | seven | STOP · name the noun (Card ≠ Evidence ≠ Binding) |
| Hop | five | default **look** |
| Admission | four | authority hop without a word → STOP |

`approve_gate`-grade exactness = **wo_id + gate** or **named IR + named end + named admit**.  
`yes` / `execute` / `proceed` without that tuple is underspecified for stamp / PASS / GREEN / LIVE / daemon.

---

## Classifier (look, later)

```text
if lane paste with STATUS|PROOF|GOAL|DELTA|NEXT     → LaneReport
else if lift holds: | admit <named> | courier | --act → OwnerWord
else if execute|proceed|yes without named end        → OwnerWord, underspecified
else if what’s the next sequence | next               → Question
else if ready[] | slack | 11-lane table               → Slack
else if invent GREEN|LIVE|Path-1|remint|fifth injector → Forbidden
```

Then pick Topology from the **noun**, not the verb:

| Noun in the line | Topology | Lawful hop |
|---|---|---|
| ER / WRITE / typed / spool / `IR.*` land | Delivery | `land` · `write-inject` · `look watch-card` |
| RESULT / DONE sha / remasure / n8 / Gate23 / W6 | Gate4Pred | `pin` · `spine-verify` (later) |
| `wo_id` / `cp=true` / drain | WfCp | `gap` · never ready-as-spine |
| Mini GREEN / triad / holdout | Triad | `attest` |
| other-root approve / AEN | Ring | STOP (roots) |
| capsule / inbox-lens | Rhizome | look · not `required_receipt` |
| chase / proof-clear auto | Throughput | Mac clock · never `approve_gate` |

---

## Score — last ~20 lines (this Gate4 day)

Sources: Owner dialect in the research brief · live PLAY · LAST_ACTIVITY · LAST_SEND · ERs · FLAP.  
Chat paste bodies are not stored here. Disk + the Owner words you already named are the sample.

| # | Utterance / disk fact | Class | Topology | Subject | Hop now | Admission | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | `execute` | OwnerWord | **underspecified** | Cursor? Card? | look | explicit-word missing | Need named end or named IR |
| 2 | `proceed` | OwnerWord | underspecified | Cursor | look | explicit-word missing | Same as execute |
| 3 | `what’s the next sequence?` | Question | Gate4Pred *or* Delivery | Cursor | look (`gap` / `land`) | none | Lawful. Do not fire |
| 4 | `execute next on every end (spine)` | OwnerWord | Gate4Pred | Cursor | stop until standing-word receipt | standing-spine-law **not on disk** | Soft law only. Underspecified for `--act` |
| 5 | `inject` | OwnerWord | Delivery | Card | type (`ir-tty` / `tty-inject`) | explicit-word + named IR | Lawful if `may-act` ALLOW and id named |
| 6 | `admit X` without X pinned | OwnerWord | Gate4Pred | Binding | stamp | explicit-word **incomplete** | `approve_gate`-grade fail |
| 7 | `yes` | OwnerWord | underspecified | — | stop | — | Never generic-yes (`gate-check` law) |
| 8 | `lift` / `lift holds: …` | OwnerWord | Gate4Pred / ICS-IC | Hold | stamp | explicit-word | Lawful only with named HOLD + same-beat `HOLDS.json` |
| 9 | `courier` | OwnerWord | Throughput / Capp0 peer | Evidence | look then `--act` | explicit-word | `capp0 send` dry first. PASTE_LANDED ≠ SIGNED |
| 10 | Lane paste `STATUS: DONE` + PROOF sha | LaneReport | Gate4Pred + Delivery | Evidence + Card | look (`pin` + `land`) | none | Missing verb: `ingest-lane-report` |
| 11 | Lane paste STATUS with no sha | LaneReport | Delivery | Card | look (`land`) | none | Cannot pin. Do not prose-verify |
| 12 | PLAY still `OWNER_GATE4_W4_SCOPED_PRODUCT_SUBMIT_COMMISSION` | — (instrument) | Gate4Pred | Jump + Cursor | look | none | **Misrouted successor.** LAST_ACTIVITY is remasure after n8/Gate23 |
| 13 | LAST_ACTIVITY `M_A0_GATE4_REMEASURE_AFTER_N8_GATE23` | LaneReport (on disk) | Gate4Pred | Evidence | look (`pin` / `land`) | none | Live cursor. PLAY did not move |
| 14 | `IR.A0.20260912T184955Z` ER `RECEIVED`, evidence null | — | Delivery | Card | write or stop | already-authorized type if WRITE due | RECEIVED ≠ DONE. Moving for chase only |
| 15 | `IR.A0.20260912T182712Z` ER `RECEIVED`, evidence null | — | Delivery | Card | write or stop | same | Same. Do not `execute` as Gate4 advance |
| 16 | `IR.G0.20260912T181346Z` ER RECEIVED + evidence sha `e4005f51` (W6 Gate23 canary; note: no Gate4/GREEN/LIVE) | LaneReport | Gate4Pred | Evidence | look (`pin` + `lane-close` later) | none | MATCH candidate. Product not DONE |
| 17 | `IR.C0.20260912T174431Z` ER RECEIVED, evidence null | — | Delivery | Card | look (`land`) | none | Delivery chase. Not Gate4 execute |
| 18 | LAST_SEND `IR.G0.20260912T185512Z` notify “daemon/runtime NOW … after Gate4 PASS + S13 GREEN/LIVE” | OwnerWord *if* you authorized that notify | **Triad / ICS** (not Gate4Pred close) | Binding? | type already fired | explicit-word required for daemon/runtime | High risk: Gate4 speak used as runtime IC. Instrument ≠ product GREEN |
| 19 | FLAP `CU_FLAPPING` · panes live · CopyToBox aged | — (instrument) | Throughput / Logistics | Flap | look | none | False BLOCK if `may-act` freezes inject |
| 20 | `may-act stamp` HOLD | Question if asked | Gate4Pred | Binding | stop | Owner HOLD | Correct. Missing playable is `stamp-binding`, not ALLOW |
| 21 | Sep-3 OPEN wave `OWNER_IMMEDIATE_20260903T1258ET` | Slack | Mixed register | Jump | stop | none | MUTED for this act. Not next |
| 22 | `ready[]` / slack as next | Slack | WfCp | Slack | stop | none | ready ≠ spine. `slack` retired |

---

## Missing verbs (from the score)

| Missing | Why the score needs it | Kind later | Hop |
|---|---|---|---|
| `look ingest-lane-report` | #10–11: STATUS/PROOF is Face labor | command | look |
| `look watch-card <IR>` | #14–15, #17: Owner paste stands in for a card clock | command | look |
| spine cursor + play refresh | #12 vs #13 | command (writer) + existing `play` | look |
| `stamp-binding` | #6, #20 | Owner-hop command | stamp |
| standing-word receipt | #4 | Owner-hop receipt | stamp |
| flap split | #19 | `may-act` predicate | look |
| `receipt-join` | Capp0 DONE + lane RESULT (not in this ER set, still a named gap) | command | look |

Existing verbs already cover: `pin` · `land` · `ir-tty` · `write-inject` · `receipt-gap` · `gap` · `complete` · `capp0 send` · `may-act --list`.

---

## Misrouted topologies (from the score)

| Spoken as | Actually | Correct hop |
|---|---|---|
| `execute` after typed / ER ABSENT | Delivery WRITE | `write-inject` then `land`. Silence while waiting ER |
| `execute` after ER RECEIVED, no evidence | Delivery chase | `land` / `watch-card`. Not Gate4 advance |
| `execute` after evidence MATCH | Gate4Pred verify | `pin` + `lane-close`. Then ask for admit to advance |
| PLAY DO NOW = W4 submit | Cursor already remasure | Refresh play. Jump ≠ act still |
| daemon/runtime notify as Gate4 close | Triad / ICS IC | Owner word for runtime is not a Gate4 receipt |
| `may-act` BLOCK on CU_FLAPPING | Logistics mirror age | CopyToBox / `update ship`. Do not freeze Mini type if panes live |
| ready / 11-lane table as next | Slack | MUTE / retire. Not spine |

---

## Owner words — `approve_gate`-grade

| Word | Exact enough? | Need |
|---|---|---|
| `admit <named end> <IR or sha>` | Yes, if end + bytes named | Keep |
| `lift holds: <hold-id>` | Yes, if id ∈ `HOLDS.json` | Same-beat SoT edit |
| `courier` / `capp0 send --act --file PATH` | Yes, if file named | Dry look first |
| `look sequence ir-tty --key IR… --act` | Yes | Named IR only |
| `execute` / `proceed` / `yes` | **No** | Named end + named IR or `nextExact` pin |
| `execute next on every end (spine)` | Standing law only after a create-once receipt that names the spine | Until then: memory, not `--act` |
| `inject` | Only with lane + `message_id` | Else NAME_AN_ID |

`gate-check` already: Owner yes/no for the **exact** work order and gate. Spine admits inherit that exactness.

---

## How to use (Face, still no new verb)

On every Owner line or lane paste:

1. Classify utterance.  
2. Name topology. If two clocks, **two cards** (mixed register), not one execute.  
3. Name subject.  
4. Hop = look unless `next_verb` is type/write and admission is met.  
5. Speak-set only. Exception: one spine-end announce when Owner asked for “every end” **and** a standing-word receipt exists.

If any of 1–3 fails: STOP with the missing field. That is the calibration. That is the package.

---

## Never

Invent a class. Collapse Delivery into Gate4Pred. Treat this score as GREEN. Treat LAST_SEND runtime notify as product LIVE. Paste `lib/`. Code the classifier this beat.
