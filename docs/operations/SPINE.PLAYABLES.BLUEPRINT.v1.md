# Spine playables — implementation blueprint

**Kind:** redress blueprint (not LIVE, not GREEN, not Face)  
**From:** Owner research 2026-09-12 — three passes + Task B  
**Face:** `1.20.13-spine`  
**This hop:** implemented. Ranked code is live. Not GREEN.

`→` means inspect. Never a pipe.

---

## 0. What already exists (do not collapse)

| Kind | What it is | Live names |
|---|---|---|
| **Command** | One tool | `pin` · `land` · `tty-inject` · `write-inject` · `route send` · `capp0 send` · `may-act` · `receipt-gap` · `successor-preview` |
| **Sequence** | Conditional composition | `orient` · `gap` · `repair` · `complete` · `ir-tty` · `dispatch` · `gate-check` · `attest` · `recover` |
| **Routine** | Day-cycle fire (eight) | morning · steer · decide · wave · pulse · join · attest · close |
| **Coupling** | Ad hoc pair/triad | `route send → tty-inject` · repair/dispatch auto-`--act` when proof-clear |

Face loop already encoded: **look → type → write → stop** with `identity · provenance · lifecycle · next_verb · stop_reason`.

Laws already named: `SPOOL_ONLY ≠ on-TTY` · `INJECTED ≠ DONE` · `RECEIVED ≠ DONE` · `PASTE_LANDED ≠ SIGNED` · Mini GREEN ≠ product GREEN · jump ≠ act · ready ≠ spine.

`look play` is supposed to be the spine tracker (DO NOW / DO NOT / REFER). Today it can lag the live Gate4 successor.

---

## 1. Recurring interaction (already a sequence, minus a cursor)

1. **Lane paste** — STATUS / GOAL / DELTA / PROOF / NEXT  
2. **Owner one-liner** — `execute` · `proceed` · `what’s the next sequence?` · `execute next on every end (spine)`  
3. **Face verify** — `pin --expect` · `land <IR>`  
4. **Narrow act** — create-once stamp · `ir-tty` · `capp0 send --act`  
5. **WRITE prompt** — `write-inject` when typed and ER ABSENT  
6. **Stop + name next spine end** — no invented GREEN/LIVE  

That is already `repair` / `complete` / `ir-tty` / `gap`. The **spine cursor** (W4 → n8 → Gate23 → remasure) lives in chat + memory, not as a first-class playable object.

Canonical later loop (still kinds, not a ninth routine):

```text
verify-end → (Owner word?) → advance-end → inject → write-chase → lane-close → refresh-play
```

---

## 2. Candidate playables (pass 1) — map, do not ship

| Working name | Unconscious pattern | Compose from | Kind later | Owner word? | Admission |
|---|---|---|---|---|---|
| `spine-verify` | Lane claimed DONE → pin RESULT/DONE + land IR | `pin` → `land` → `receipt-gap` | **sequence** | No (look) | none |
| `spine-advance` | After verify PASS, stamp next admitted end + fan | stamp-on-disk → `ir-tty` → `land` | **sequence** | Yes (`execute` / `proceed` / named admit) | explicit-word |
| `lane-close` | ER RECEIVED + evidence MATCH → STOP this card | `land` → `pin evidence` → `complete` | **sequence** | No | none |
| `capp0-courier` | Dry look → `--act` → pin DONE | `capp0 send` look → `--act` → `pin` | **coupling** | Yes (`courier` / `--act`) | explicit-word |
| `receipt-join` | Join Capp0 DONE + M-C0 RESULT + copies | multi-`pin` + existing Capp0 offline verifier | **command** (look) | No | none |
| `write-chase` | INJECTED, ER ABSENT | `write-inject` → `land` (no tight-resend) | **sequence** | Usually no once inject authorized | standing-spine-law or already-authorized type |
| `hold-lift` | “w6 lifted” / “lift holds: …” | create-once lift stamp + edit `HOLDS.json` same beat | **command** (Owner-hop) | Explicit Owner word | explicit-word |
| `wave-track` | Keep next waves visible | refresh `play` / NEXT from live spine cursor | **command** (look) | No | none |

`complete` already covers join-after-ER. `lane-close` is that plus **this card’s evidence MATCH**. Do not fork `complete`.

`ir-tty` already owns named-IR two-hop. Do not invent a fifth injector. `spine-advance` **calls** `ir-tty`; it does not replace it.

---

## 3. Gaps (why Face still asks)

| # | Soft law today | Missing shape | Kind | Topology it must name |
|---|---|---|---|---|
| 1 | Next lives in chat + PLAY | Durable **spine cursor** receipt, create-once per end. `successor_preview` / `play` read it | command (look writer) | Gate4Pred ≠ WfCp |
| 2 | `execute next on every end (spine)` in memory | Coupling after `lane-close` when `nextExact` pinned + standing Owner word on disk | **coupling** — not a ninth routine | Gate4Pred |
| 3 | `may-act stamp` HOLDs; Owner JSON written by hand | `stamp-binding` Owner-hop, distinct from Path-1 / HOLDed `may-act stamp` | command (Owner-hop) | Gate4Pred / ICS-IC |
| 4 | Lane STATUS/PROOF parsed by Face labor | `look ingest-lane-report` → ordered `pin` set + MATCH/miss | command (look) | Delivery + Evidence |
| 5 | PLAY drowns live successor | `play` refresh from cursor, not Sep-3 wave table | already `look play` — fix source | Gate4Pred / Jump |
| 6 | `CU_FLAPPING` from aged CopyToBox blocks `may-act` | Split **mirror-flap** vs **inject-liveness** | `may-act` predicate | Throughput / Logistics |

---

## 4. Topologies (pass 2) — hops must name which clock they advance

A delivery fix must never pretend to be a Gate4 advance.

| Topology | Unit of progress | Who moves it | Failure we have lived | Lawful Face hop |
|---|---|---|---|---|
| **WfCp** | `wo_id` + one `cp=true` child | Owner marks; Mac drains | Treating `ready[]` as next | `gap` / `cp_status` · never `list_ready` as spine |
| **Gate4Pred** | W1…W6 / n8 / canary / remasure receipts | Owner admit + lane evidence | PLAY on old submit commission | cursor + `spine-verify` / `spine-advance` |
| **Delivery** | spool → typed → WRITE → ER → evidence_sha | Face type doors; lane writes ER | “execute” when only WRITE is due | `land` · `write-chase` · `look watch-card` |
| **Ring** | child publish → other-root approve | Roots; Relay never | Face stamping as AEN approve | STOP · Owner/root |
| **Triad** | Mini GREEN (M-A0/M-C0/M-G0) | `triad-fire`; roots attest | Mini GREEN as product GREEN | `attest` sequence |
| **Rhizome** | coordination / packages / generations | separate SoTs | Capsule mail as `required_receipt` | look only |
| **Throughput** | Owner · Proof · Throughput | Mac auto only when proof-clear | Auto-firing authority hops | chase Mac clock · never `approve_gate` |
| **Mixed register** | INSTRUCT + REFER on one card | every operator surface | Instruction without referent | Face cards always DO NOW / DO NOT / REFER |
| **ICS** | IC / Ops / Planning / Logistics | Owner / Face / reconcile / mirror | Face inventing IC stamps | before stamp: IC=Owner word present; Ops may type/spool only |

---

## 5. Other ways of seeing Owner↔Face (pass 2)

| View | Already encoded | Uncoded look |
|---|---|---|
| Utterance as typed subject | Owner dialect: execute / proceed / admit / lift / courier | Classify into Owner / Proof / Throughput **before** any act |
| Correspondence, not conversation | Progress = path+sha that advances a status machine | Ingest lane STATUS → ordered `pin` set (no prose “I verified”) |
| Jump ≠ act | `play` FOLLOW STOP | Refresh `play` from live cursor so the jump stays honest |
| Silence as success | LOOP speak-set; `typed` is silence | Enforce speak-set; spine-end announce is the Owner-asked exception |
| Authority does not move; compute does | Owner word gates authority hops | Cursor receipt moves the pointer; Owner word still gates PASS/GREEN/LIVE/daemon |

---

## 6. Subjects (nouns law already cares about)

A playable grammar is **subject + topology + next_verb**, not next_verb alone.

| Subject | What it is | Face already | Missing |
|---|---|---|---|
| Binding | height / hash / appHash / commitment | Owner create-once JSON | `stamp-binding` |
| Evidence | RESULT / DONE / acceptance path+sha | `pin --expect` | ingest that names the pin list |
| Card | `message_id` (not lane name) | `land` · `receipt-gap` | Face clock on the active card |
| Owner word | exact admit / lift / execute-every-end | chat memory | create-once standing-word receipt |
| HOLD | standing vs wave-local | `HOLDS.json` | `hold-lift` same-beat as chat |
| Capsule vs asset | inbox lens ≠ `required_receipt` | efficacy blueprint | refuse capsule-as-DONE |
| Jump | DO NOW that must not fire | `play` STOP | honest successor |
| Slack | `ready[]` off-spine | `list_ready` retired from Face | keep retired |
| Flap | CopyToBox age vs Mini inject liveness | `FLAP.json` · `may-act` BLOCK | split the two clocks |

---

## 7. Soft-enforced, not yet coded

| Enforced today (soft) | Missing code shape | Must not become |
|---|---|---|
| `execute next on every end (spine)` | Coupling after `lane-close` when `nextExact` pinned + standing word recorded | ninth routine · auto-GREEN |
| Lane paste → verify | `look ingest-lane-report` | LLM inbox summarizer |
| Create-once Owner stamp | `stamp-binding` Owner-hop | `may-act stamp` ALLOW-as-fire · Path-1 |
| Spine cursor ≠ WF CP | `state/spine/SPINE.CURSOR.json` (GATE4.CURSOR.json mirror) measured | chat memory as SoT · Gate4-only freeze |
| Capp0 DONE join | `receipt-join` look | treating `PASTE_LANDED` as SIGNED |
| `pin` / `land` / `capp0 send` FOLLOW | rows in the follow table | treating MATCH as act |
| RECEIVED+evidence vs invent-GREEN | ER RECEIVED can be **moving** for chase, still ≠ product DONE | GREEN-claim from RECEIVED |
| CU_FLAPPING from aged box pull | Split mirror-flap from inject-liveness | BLOCK Mini inject because shard is old |
| Mixed register on Face replies | Always DO NOW / DO NOT / REFER | prose-only next |
| ICS seat checks | Before stamp: IC=Owner word; Ops type/spool only | Face inventing IC |

---

## 8. Pass 3 — watch vs paste (existing verbs only)

The lag is not missing tools. It is a missing **Face clock on the active card**. `chase` exists and is buried. `gbotar0 watch` is a **different plane** (CERG mtime). `ir-tty` / `tty-inject` / `write-inject` / `land` / `pin` fire when something names the id — usually Owner paste.

Observed lawful loop this Gate4 day:

```text
stamp IR → route send → tty-inject → (write-inject) → land
# later, after paste:
pin RESULT --expect → next stamp/fan
```

Front-run that already worked without paste: `summon last_activity + land IR + ls .agng/state/{lane}/s13 mtime`.

| Later Face look | Compose from | Speak | Never |
|---|---|---|---|
| `look watch-card <IR>` | Unbury chase for **one named id**. Poll delivery → typed → WRITE → ER → evidence → `pin` | Silence while moving. One line on MATCH / stall / write-due | Auto-`tty-inject`. Overload `gbotar0 watch` |
| `look sequence front-run --key IR…` | `land → pin evidence → receipt-gap → successor_preview` | If next is Owner-only → STOP with exact word. If proof-clear + standing every-end → **name** `ir-tty` / stamp target | Fire PASS / GREEN / LIVE / daemon |
| Pane bind before watch | `triad-status` fail-closed if registry pane ≠ live pane | Same pane `LAST_SEND` used | Watch on a guessed pane |

Keep `ir-tty` the only `--act` type door for named IR. Type only when `next_verb` says so and `may-act` ALLOW, or standing spine law + named IR.

Win: same digests, less Owner courier time. Trust earns itself when Face shows MATCH from disk **before** the paste.

---

## 9. Later implement — file-exact, ranked

Do not start with Gate4 autopilot. That leaves play stale, flap false-blocks, and topology confusion intact.

### Rank 1 — instruments (stop the lie)

| Change | Where (later) | Acceptance | Forbidden |
|---|---|---|---|
| Gate4 cursor receipt | `state/spine/GATE4.CURSOR.json` create-once per end | `look play` REFER = cursor, not W4 submit after remasure exists | mint GREEN |
| `play` reads cursor | play projector | muted OPEN wave stays muted; successor = live end | Sep-3 table as DO NOW |
| Split flap | `may-act` host pulse | aged CopyToBox → HOLD **update ship / CopyToBox**; inject ALLOW if panes live + last inject `cli_confirmed` path works | BLOCK tty because shard aged |
| FOLLOW rows | follow table | `pin` MATCH → STOP · `land` write-due → `write-inject` · `capp0 send` PASTE_LANDED → STOP (not SIGNED) | MATCH as fire |

### Rank 2 — looks that replace paste

| Change | Compose | Acceptance | Forbidden |
|---|---|---|---|
| `look ingest-lane-report` | parse STATUS/PROOF → pin list | MATCH/miss set, no “I verified” prose | second inbox SoT |
| `look watch-card <IR>` | one-id chase on Face | silence while moving; one speak-set line | auto type · name clash with `gbotar0 watch` |
| `look sequence front-run --key IR` | land → pin → receipt-gap → successor_preview | STOP with exact Owner word when required | fifth injector |
| `receipt-join` | multi-pin + Capp0 verifier path | join receipt or miss | PASTE_LANDED as SIGNED |

### Rank 3 — Owner-hops

| Change | Admission | Acceptance | Forbidden |
|---|---|---|---|
| `stamp-binding` | explicit Owner word; ICS IC present | create-once binding on disk; `may-act stamp` still HOLD for Path-1 | Relay as AEN approve |
| `hold-lift` | exact “lift holds: …” | `HOLDS.json` + receipt same beat | generic yes |

### Rank 4 — sequences + one coupling

| Change | Kind | Admission | Acceptance | Forbidden |
|---|---|---|---|---|
| `spine-verify` | sequence | none | pin+land+gap; STOP | invent next end |
| `lane-close` | sequence (thin on `complete`) | none | this card STOP | product DONE |
| `write-chase` | sequence | already-authorized type | WRITE then land; no tight-resend | new card |
| `capp0-courier` | coupling | `--act` / `courier` | dry → act → pin | fifth injector |
| `spine-advance` | sequence | explicit execute/proceed/admit | stamp + `ir-tty` + land | fire without verify PASS |
| every-end | **coupling** | standing-spine-law receipt + `nextExact` pinned | names next `ir-tty` / stamp; still Owner-hop for PASS/GREEN/LIVE/daemon | ninth routine · whitelist `--act` on authority |

Day hygiene stays the eight routines. Throughput stays a Mac clock.

---

## 10. Calibration on pass 1 (keep)

Still accurate: `ir-tty` · verify→advance · write-chase · capp0-courier.

Incomplete alone: treated Gate4 as *the* interaction. Underweighted WfCp / triad / mixed register / FOLLOW gaps / utterance class / ICS.

Risk if only pass 1 is coded: Gate4 autopilot with **stale play**, **flap false-blocks**, **topology confusion**. Efficacy stays low.

---

## Never (this package)

Ninth routine · fifth injector · paste `lib/` · invent GREEN · restamp Gate4 · rewrite bind or probe · Path-1 · remint S12A · `wf drain --release-expired` on done `WO-S13-RLDLOMLAN` · auto-`tty-inject` from watch · `gbotar0 watch` overload · ready-as-spine · Mini GREEN as product GREEN · RECEIVED as DONE · `PASTE_LANDED` as SIGNED · capsule as `required_receipt`.

---

## Logistics topology admitted (t2046u) — pointer

Playables (sequences, not ninth routines): `mini-hop` · `owner-admit-fan` · `ir-clean` · `box-mirror-day` (scp fallback).  
SOPs: `TAILSCALE_BOX_MINI_HOP.SOP.v1.md` · `DUAL_TIER_TOPOLOGY.SOP.v1.md` · `OWNER_ADMIT_FAN.SOP.v1.md` · `FILE_IN_PACKAGE.SOP.v1.md`.  
Gap #6 (mirror-flap vs inject-liveness) remains soft in `may-act` code — hop restores logistics; do not invent inject ALLOW from SSH-up alone.
