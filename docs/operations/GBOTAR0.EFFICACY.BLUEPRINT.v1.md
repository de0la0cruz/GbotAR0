# GBOTAR0.EFFICACY.BLUEPRINT.v1

**Kind:** application update blueprint (not LIVE, not GREEN, not a ninth routine)  
**Compound:** GbotAR0 tower — Mini SoT · Face silence · INJECTED≠DONE · HOLDs  
**Clock:** S13B receipts on disk through **S13B-07** `BLOCKED_S13B_HUMAN_REVIEWED_HOLDOUT_REQUIRED` (Owner probe-set `20260907T202911Z`). Measure still emits `ARCHIVE_PRESENT; CERG_DECOUPLED … prep/verify`.  
**Law:** make declared law true in the **measure plane**. Do not invent a dialect.

This document is the comprehensive map of both research passes: steal, refuse, file-exact patches, status machines, SLIs, and ranked build order. Kinds stay **command / sequence / routine / coupling**.

---

## 0. Law (do not throw away)

| Keep | Why |
|---|---|
| path+sha receipts | moved S13B 01→06 after OPEN; unit of progress is the digest, not the card |
| typed blockers | `BLOCKED_S13B_HUMAN_REVIEWED_HOLDOUT_REQUIRED` beats fake GREEN |
| four kinds | command ≠ sequence ≠ routine ≠ coupling |
| CHASE_95 / THROUGHPUT / LOOP | DeliveryReceipt → ExecutionReceipt → re-measure; silence when moving; Owner for authority |
| HOLDS.json as SoT | markdown is a render |
| Mini SoT · box one-way | no second writer |
| G1 never-auto · slack ≤2 | already packet law |
| Speak set | `stall \| gate \| holdout \| land-fail \| green-claim \| auth \| the STOP line` |

**Efficacy (unified):**

```text
efficacy = admitted_asset_advances / Owner_attention_minutes
```

Admitted = new content-addressed receipt that advances a sector status machine **or** a typed blocker that correctly stops live-switch (S13B-07 counts).  
Not admitted: DeliveryReceipt, LOOK, unchanged re-LOOK, `WF_CAPSULE` inbox-lens packets.

**Counter-metrics:** `relook_unchanged_count` · `measure_lie_events` · `wrong_sector_escapes` · `er_gap_open_minutes` · `go_sector_lag_s` (target <30s).

---

## 1. Honest diagnosis (measured against this tree)

### 1.1 Tower lag is a one-predicate status machine — **highest leverage**

`lib/measure/engine.py` `derive_state` for `S13B` (lines 438–449):

```text
if archive_zip PRESENT or sha starts fd83c55d
  → "ARCHIVE_PRESENT; CERG_DECOUPLED … prep/verify"
```

Probes (`config/probes/SECTORS_20.PROBES.json` S13B) only name `package_dir` + `archive_zip` + special `s13b_parent`. **They never walk** `.agng/state/{a0,c0,owner}/s13b/*`.

**On disk right now (worktree):**

| Step | Asset (required_receipt) | Path | Honest |
|---|---|---|---|
| 01 | PACKAGE_VERIFICATION | S13B `verify-package` status `CANDIDATE_NOT_ADOPTED` | STAGED |
| 02 | PARENT_BINDING | `.agng/state/a0/s13b/PARENT_BINDING.S13B-02.20260907T191413Z.v1.json` | BOUND |
| 03 | MODE_AND_PLAN | `…/c0/s13b/M_C0_S13B-03_MODE_AND_PLAN_POSTLIVE_…` | PLANNED POSTLIVE |
| 04 | CORPUS_WITNESS_PROFILE | `…/c0/s13b/M_C0_S13B-04_…` | WITNESS |
| 05 | SCHEMA_AND_STAGING | `…/c0/s13b/M_C0_S13B-05_…` | SCHEMA |
| 06 | HOST_PROFILE | `…/c0/s13b/M_C0_S13B-06_…` | HOST |
| 07 | PROBE_SET | `…/owner/s13b/OWNER_S13B-07_PROBE_SET.20260907T202911Z.v1.json` | **BLOCKED_07_HUMAN_HOLDOUT** |
| 08–11 | — | only `WF_CAPSULE.S13B-0N.20260907T190600Z` inbox-lens | **not assets** |

`WF_CAPSULE.*` (`documentClass: S13B_WF_CAPSULE`, protocol `AGNG-COSMOS-IL-INBOX-LENS`) is **mail**, not `installation-plan.json` `required_receipt`. Treating 08–11 capsules as REGISTERED/LIVE would be a new measure lie.

`gbotar0 go S13B` / `state/CRITICAL_PATH.md` still print `ARCHIVE_PRESENT`. Face + Owner re-LOOK. Lanes already wrote. Kubernetes anti-pattern: event (zip present) as status.

### 1.2 Delivery >> Execution — chase half-surfaced

`lib/measure/chase.py` already computes `who_owes`, `er_stale`, `unrecorded_n`.  
`lib/measure/surface.py` ~733 only alerts `WHO_OWES_ER` when `chase.open && who_owes_n`. Default summon is still sector prose first. If the glance is not the **first line**, Owner types into typed-but-not-Terminal.

### 1.3 Catalog / standing pin lies about sector

| Source | C1 | Sector |
|---|---|---|
| `config/instructions/CATALOG.json#C1` | capability `COMPUTER_USE_CUSTODY` | **none** |
| `config/instructions/WAVE.STANDING.json` C1 | card `CU` | **S15B** |
| Play / CRITICAL_PATH | M-C1 owns **S13B CERG** | S13B |
| `lane_send._fire_card` | `sector=sector or graph.get("sector")` | standing **S15B** wins |

`lane-send C1 --dry-run` packages S15B. No refuse. Wrong pin → wrong tty-inject → hours of recovery. S15B is computer-use custody (`sectors/S15B.md`). S13B is CERG.

### 1.4 Sep-3 frictions — same wound class

| Friction | Now | Still open |
|---|---|---|
| TTL/reuse wrong rouse | summon slim exists | reuse can still hide receipt mtime |
| HOLDs stale prose | `HOLDS.json` + aliases in `test_friction` | Face must not read markdown as SoT |
| Empty S05–S08 | probes `parked: true` → `PARKED_NO_PROBE` | default glance must not list UNMEASURED |
| Inbox plane | `lib/measure/inboxes.py` + `state/inbox/LATEST.json` | no **sensor** on `.agng/state/**/s13b` mtime |
| Mirror flaps | `MIRROR_STALE` in doctor | andon not wired to freeze MOVE |

### 1.5 Face cost is the scarce resource

Re-LOOK of unchanged C0/S13B spends Owner minutes the tower already knew. Oversight research (inverted-U): max escalation *reduces* safety. Efficacy = admitted write-forward **per Owner minute**, not cards landed.

`WF_CAPSULE` mail also inflates `addressed_fresh` (CRITICAL_PATH: C0 23, A0 10, G0 12, C1 5). WIP without a consumer contract. Little’s Law.

---

## 2. Steal map (fit-first) — both passes

| # | Pattern | Source | Steal as | Fits because |
|---|---|---|---|---|
| 1 | Level-triggered reconcile | K8s controllers | `gbotar0 reconcile S13B` desired ladder vs on-disk assets | Fixes ARCHIVE_PRESENT without new dialect |
| 2 | `.spec` vs `.status` | K8s CRDs | sector row: desired / observed / next_act | Zip present ≠ status |
| 3 | Software-defined assets + checks | Dagster | each S13B-0N = path+sha + `asset_check` | “07 ran” ≠ holdout exists |
| 4 | Sensors over polls | Dagster / K8s | wake on mtime/digest under `.agng/state/**/s13b/` | Face does not re-ask |
| 5 | Durable HITL wait | Temporal *idea* | `state/owner/waits/S13B-07.json` wake=`human_holdout_sha_present` | `decide` already; no Owner poll |
| 6 | Idempotent Activities | Temporal / Stripe | `(lane, message_id, attempt)` no-op second fire | half-law; enforce in router |
| 7 | Transactional outbox | Debezium lore | receipt + outbox row atomically; chase drains only that | spool → tty already the path |
| 8 | ParentClosePolicy.TERMINATE | Temporal | wave cancel tears child injects | morning/wave must kill children |
| 9 | Continue-as-new | Temporal | close-day trims chase history, keeps digests | unbounded hop history |
| 10 | Load-aware escalation (inverted-U) | FALCON / DeCCaF / arXiv 2606.08919 | Face speak-set + rate-limit Owner pings; silence on unchanged digest | attention is the safety budget |
| 11 | Andon / stop-the-line | Toyota + ICS | wrong-sector, measure_lie, ER_STALE>N → freeze auto MOVE; ATTEST ok | error budget → autonomy dial |
| 12 | Combined Ready+Active WIP | Kanban / LeSS | CP=1 + slack≤2 + addressed_fresh/lane ≤K | already cap slack; make it measurable |
| 13 | Backpressure | agent capacity | ER_gap or Owner waits >W → chase stops new `lane_send` | INJECTED≠DONE |
| 14 | ICS roles | Incident Command | IC=Owner · Ops=Face · Planning=measure/reconcile · Logistics=mirror | don’t collapse |
| 15 | OODA for Face | Boyd | Observe=reconcile once · Orient=gap class · Decide=silence\|one escalate · Act=one Mac command | re-LOOK addiction |
| 16 | Provenance journal + CAS | local-first | thin SQLite: sector, step, digest, terminal, wakes_owner; blobs stay files | you already write sha sidecars |
| 17 | Judgment SLI | SRE-for-agents | `owner_override_rate` is gold | Owner “no” is quality |
| 18 | Typed schemas at boundaries | AgentPatterns / MCP | card.sector ∈ play ∪ Owner-wave allowlist else refuse | S15B-on-C1 dies before TTY |
| 19 | Chaos drills | Agent SRE | weekly: wrong catalog sector must refuse; delete ER → who_owes; stale HOLDS prose | practice real failures |
| 20 | Agent SRE error budgets | MS agent-sre / Chanl | SLIs burn → freeze MOVE | throughput dial you already want |

**Sources to keep open:** Temporal durable multi-agent / HITL (ideas only) · controller-runtime level-trigger · Dagster assets+sensors · Microsoft Agent Governance / Chanl · agentpatterns.ai schemas · oversight-capacity / inverted-U.

---

## 3. Anti-patterns — do not steal

| Temptation | Why it fights this law |
|---|---|
| Second LLM inbox summarizer | CHASE_95; second SoT |
| Collapse measure / mirror / jump | three planes on purpose |
| Auto LIVE / auto HOLD lift | authority stays Owner |
| CrewAI / AutoGen chat mesh | same-text broadcast is a hard fail; conversation ≠ DAG node |
| Poll Owner TTY as default | durable wait, not spam |
| Ninth routine that is a pipe | kinds stay separate (`reconcile` is a **command**) |
| Box as second writer | mirror one-way |
| Tight-poll ExecutionReceipt | typed → silence until fresh evidence |
| Escalate every LOOK | inverted-U; rubber-stamp |
| Raise WIP (more lanes) | queueing raises cycle time |
| Task DAG without asset checks | capsule mail ≠ holdout |
| CRDT merge Mini+box | two writers |
| Temporal-as-product | fights Agentastic + HOLDs + Mini SoT |
| Treat `WF_CAPSULE.S13B-11` as LIVE_11 | inbox-lens, not `required_receipt` |

---

## 4. Status machines (desired)

### 4.1 S13B — concrete (today’s honest prefix)

```text
ABSENT_ARCHIVE
  → STAGED_01          verify-package ok (CANDIDATE_NOT_ADOPTED is enough)
  → BOUND_02           PARENT_BINDING sha
  → PLANNED_03         MODE_AND_PLAN POSTLIVE sha
  → WITNESS_04         CORPUS_WITNESS_PROFILE sha
  → SCHEMA_05          SCHEMA_AND_STAGING sha
  → HOST_06            HOST_PROFILE sha
  → BLOCKED_07_HUMAN_HOLDOUT   ← current honest terminal
  → SHADOW_08          only if 07 accepted (Owner yes + holdout sha)
  → AUDIT_09
  → REGISTERED_10      sole mutates_live_state; Owner/G0
  → READBACK_11        ACTIVATION_BINDING; still not product GREEN unless Owner
```

**Emit:** highest satisfied prefix **+** first blocker **+** `next_act` (office + required_receipt).  
Never `ARCHIVE_PRESENT … prep/verify` once 02+ exists.  
Never jump 07→08 on a `WF_CAPSULE`.

`asset_check` table (from `WORKFLOWS/agng-sector13b-…/machine/installation-plan.json`):

| id | office | required_receipt | mutates_live | Accept as observed iff |
|---|---|---|---|---|
| S13B-01 | INSTALLER | PACKAGE_VERIFICATION | false | verify JSON `ok` + manifest sha |
| S13B-02 | MINI/A0 | PARENT_BINDING | false | `documentClass`/`requiredReceipt` match + sha sidecar |
| S13B-03 | MINI/C0 | MODE_AND_PLAN | false | POSTLIVE or PRELIVE named; not guessed |
| S13B-04 | MINI/C0 | CORPUS_WITNESS_PROFILE | false | SOURCE unread-write + snapshot digest |
| S13B-05 | MINI/C0 | SCHEMA_AND_STAGING | false | schema digest bound |
| S13B-06 | MINI/C0 | HOST_PROFILE | false | measured host; not always-on |
| S13B-07 | OWNER | PROBE_SET | false | terminal `BLOCKED_*` **or** accepted holdout sha |
| S13B-08 | MINI/C0 | SHADOW_EVALUATION | false | 07 accepted |
| S13B-09 | MINI/A0 | A0_AUDIT | false | 08 present |
| S13B-10 | MINI/G0 | G0_REGISTRATION | **true** | Owner yes; new permit; not stamp re-read |
| S13B-11 | MINI/A0 | ACTIVATION_BINDING | false | SOURCE before==after |

### 4.2 Generalize the same machine

| Sector | Desired source | Observed | First-blocker today (honest) |
|---|---|---|---|
| S13 | 23 `activationRequires` + restore | `host_canary` + package verify | readable gates; runtimeEnabled=false; NOT runtime GREEN |
| S13A | bind-host + Row 24 | `admitted=false`, `SWAP_FENCE_HOLDS` | dest bound; not admitted |
| S12 | package verify + canary | `PACKAGE_VERIFIED_CANDIDATE_NOT_ACTIVE` | NOT_GREEN; do not stamp APPROVED_ACTIVE |
| Path-1 | permits + HOLDs | `validator-start` / `purchase` | Owner only |

---

## 5. Ranked build order (P0 → P3) with exact file touches

`reconcile` is a **command**. It is not a ninth routine. `→` means inspect, then decide.

### P0 — Make measure tell the truth (1–3 days)

#### P0.1 S13B (and S13) receipt reconcile

**New:** `lib/measure/assets.py`

- `load_install_plan(sector) → steps[]` from worktree `machine/installation-plan.json`
- `scan_receipts(worktree, "s13b")` walks `.agng/state/{a0,c0,g0,owner}/s13b/` **and** package verify JSON
- Classify each file: `required_receipt` match vs `S13B_WF_CAPSULE` (ignore as observed)
- `derive_ladder(steps, observed) → {prefix, blocker, next_act, digest}`
- Cache `state/assets/S13B.json` + sha; `go_sector_lag_s` = now − latest receipt mtime

**Patch:** `lib/measure/engine.py` `derive_state` S13B branch — call `derive_ladder`; zip PRESENT is **predicate 01 only**, not the whole state.

**Patch:** `config/probes/SECTORS_20.PROBES.json` S13B `special`: add `s13b_ladder` (not more zip probes).

**Patch:** `lib/measure/render.py` / `cli.py` `go S13B` / `state/blockers/S13B*` — print prefix + blocker + next_act.

**Patch:** `lib/measure/test_friction.py` — fixture with 02–06 + 07 blocker → state must contain `BLOCKED_07` / `HUMAN_HOLDOUT`, must **not** contain `prep/verify` as the headline.

**Acceptance:** after any new `*S13B-0N*` **asset** receipt, `gbotar0 go S13B` names exact step/blocker within 30s. Capsules do not advance the ladder.

#### P0.2 `who_owes` on every summon

**Patch:** `lib/measure/surface.py` summon banner — first line always:

```text
who_owes=N · er_stale=N · unrecorded=N · [lane:reason age]*
```

even when `who_owes_n=0` (print `who_owes=0`). Keep alert when N>0.

**Patch:** `lib/measure/chase.py` — run chase glance for STANDING + OPEN (not only OPEN Owner-wave). Delivery without ER still owes.

**Acceptance:** OPEN wave: 0 ER-absent >15m or typed BLOCKED. Historical 131 vs 81 becomes a visible first line.

#### P0.3 Catalog sector gate

**New:** `lib/router/sector_gate.py`

```text
allowed = play_pin(sector) ∪ owner_wave.allowlist ∪ card.sector
refuse SECTOR_PIN_MISMATCH if packaged sector ∉ allowed for that lane/office
```

**Patch:** `lane_send.py` `_fire_card` **before** TTY write. Dry-run also refuses (so `--dry-run` cannot package S15B-on-C1 for an S13B play).

**Patch:** `WAVE.STANDING.json` is **not** silently rewritten to S13B (standing automation stays S15B CU). The gate is: if Face/play says S13B, standing S15B card cannot ride C1. Owner-wave overlay already “overlays sector/note only” (`lane_wave.py`) — enforce that overlay **or refuse**, never inherit S15B by default when play pin is S13B.

**Tests:** `lib/router/test_lane_send.py` — S15B card + S13B play → refuse; matching pin → pack.

**Acceptance:** `wrong_sector_blocks > 0`, `wrong_sector_escapes = 0`.

### P0b — Attention budget + andon (insert after P0)

#### P0b.1 Face silence on unchanged reconcile digest

**New:** `state/reconcile/S13B.LATEST.json` `{digest, at, prefix, blocker}`.  
**Patch:** `lib/loop/speak.py` / `lib/loop/after.py` — if new digest == last and class is look-complete → **silence** (no “unchanged LOOK”).  
**Acceptance:** `relook_unchanged_count` does not increment when digest unchanged.

#### P0b.2 Durable Owner wait (S13B-07)

**New:** `state/owner/waits/S13B-07.json`

```json
{
  "schema": "gbotar0.owner.wait/1.0",
  "step": "S13B-07",
  "wake": "human_holdout_sha_present",
  "terminal": "BLOCKED_S13B_HUMAN_REVIEWED_HOLDOUT_REQUIRED",
  "parked": true,
  "next_if_wake": "S13B-08 SHADOW_EVALUATION"
}
```

Face silent. `decide` already waits Owner yes. Do not escalate C0-08. Wake only on holdout sha **or** Owner yes recorded.

#### P0b.3 Andon on measure_lie / wrong-sector / ER_STALE

**Patch:** `lib/throughput/act.py` + `lib/measure/may_act.py`  
If `measure_lie` (go state vs ladder digest diverge) **or** `SECTOR_PIN_MISMATCH` **or** `ER_STALE>N` → freeze auto `lane_send` / MOVE. `triad_fire` / ATTEST still allowed.

**Alert code:** `ANDON_MEASURE_LIE` · `ANDON_WRONG_SECTOR` · `ANDON_ER_STALE`.

### P1 — Reconcile controller (1 week)

#### P1.1 `gbotar0 reconcile [SECTOR]`

**New command** (not a routine): `lib/measure/reconcile.py` + `cli.py` `cmd_reconcile`.

```text
desired  = installation-plan + Owner ladder receipt
observed = assets.py scan
output   = one exact next office+receipt  OR  silence
```

Face skill: name `reconcile`, not re-LOOK. `gbotar0 go S13B` becomes a thin render of last reconcile.

#### P1.2 Idempotency keys

**Patch:** `lane_send.py` / `tty_inject.py`  
Key = `(lane, message_id, attempt)`. Second fire with same `message_id` → `noop_same_attempt` (like WF `cas_same_attempt`).  
`integrity_mismatch` → sequence `repair` on **same** wo_id / same message_id. Never remint.

#### P1.3 Error-budget → throughput dial

**New:** `state/sli/LATEST.json` + `lib/throughput/budget.py`

| SLI | Freeze MOVE when |
|---|---|
| `measure_lie_rate` | any lie in last daycycle |
| `wrong_sector_inject` | any escape (refuse should have caught) |
| `er_absent_p95` | >15m on OPEN wave |
| `owner_override_rate` | Owner “no” burst (judgment SLI; freeze auto, not ATTEST) |

ATTEST still allowed. G1 never-auto stays.

### P1b — CAS index + WIP/backpressure

#### P1b.1 Tower asset SQLite

**New:** `state/assets/graph.sqlite` (thin; **not** a second WF kernel).

```text
(sector, step, path, sha256, terminal, wakes_owner, at)
```

Blobs stay files. `gbotar0 assets S13B` lists 01–11 digests/terminals. Populate from `assets.py` scan.

#### P1b.2 Addressed WIP cap

**Patch:** `lib/router/incoming.py` + chase  
`addressed_fresh` per lane ≤K or age-out **ir-pointers** (never bury owed-ER).  
`WF_CAPSULE` mail can age into `--archive` without counting as assets.

#### P1b.3 Backpressure

When ER_gap open or Owner wait parked >W: chase **stops new** `lane_send`. Pulse `--repair` may type leftover spool only.

### P2 — Finish CHASE_95 + inbox plane

7. Inbox `state/inbox/LATEST.json` already exists — add **mtime sensor** so reconcile wakes without Face.  
8. Wave inject must record `message_id`/`inject_sha` or explicit `UNRECORDED` (chase already flags `unrecorded_n`; make write path refuse silent omit).  
9. ParentClosePolicy: `gbotar0 routine wave` / morning cancel → stop child injects (no zombie TTY).  
10. S05–S08 already `parked` — **filter PARKED out of default glance** (`render.py` focus list). No fake UNMEASURED.

### P2b — Chaos + ICS card

**New:** `docs/operations/CHAOS.SOPS.md` — quarterly:

1. Wrong catalog sector must refuse  
2. Delete one ExecutionReceipt → `who_owes`  
3. Stale HOLDS prose must not false-block (JSON SoT)  
4. Plant a zip-only S13B tree → must not say prefix 06  

**OWNER.MANUAL** one-page ICS: IC=Owner · Ops=Face · Planning=reconcile · Logistics=mirror/update. Do not collapse.

### P3 — Temporal primitives only (optional)

- Durable waits (P0b.2)  
- Continue-as-new on `close-day` (trim chase history, keep asset digests)  
- Compensation hooks **only** for S13B-10+ (mutable). Receipts never compensate.

No Temporal cluster. No CrewAI.

---

## 6. Fix matrix (pass 1 ∪ pass 2)

| Problem | Mechanism | Plane | Acceptance | Owner burden |
|---|---|---|---|---|
| go S13B lies after 02–07 | `assets.derive_ladder` + probe | measure `engine.py` | exact step/blocker <30s | ↓ re-LOOK |
| Re-LOOK addiction | OODA + unchanged-digest silence | Face / loop | silence on same digest | ↓ attention |
| Wrong sector tty | sector gate before TTY | router | 0 escapes | ↓ incident hours |
| Delivery≫Execution | who_owes first line; ER_STALE andon | chase + summon | 0 ER-absent >15m or BLOCKED | ↓ thrash |
| Addressed pile | archive stale ir-pointers; WIP cap | incoming | per-lane ≤K | ↓ noise |
| S13B-07 holdout | durable wait; no C0-08 escalate | owner waits | Face silent until sha | time spent once |
| integrity_mismatch remint | idempotent repair | sequences | same id, never remint | ↓ |
| Mirror/Face split | MIRROR_STALE andon | update | box==Mini or one escalate | ↓ ghost acts |
| Empty UNMEASURED | parked + hide from glance | probes / render | no fake UNMEASURED | ↓ |
| HOLDs false positive | JSON only | HOLDS | scoped lifts same day | ↓ false stops |
| Parallel overload | slack≤2 + G1 never in chase | throughput | andon on violate | ↓ |
| No index | assets SQLite | new thin index | `gbotar0 assets S13B` | ↓ |
| Chaos unpracticed | CHAOS.SOPS | ops | quarterly pass | scheduled |
| Error budget unused | SLI → freeze MOVE | throughput | burn freezes MOVE; ATTEST ok | ↓ bad autonomy |
| Capsule≠asset | ignore `S13B_WF_CAPSULE` in ladder | assets.py | 08–11 capsules do not LIVE | ↓ fake GREEN |

---

## 7. Command / kind map (do not collapse)

| Name | Kind | Does | Does not |
|---|---|---|---|
| `gbotar0 reconcile [S]` | **command** | desired vs observed; one next or silence | not a routine; not a pipe |
| `gbotar0 assets [S]` | command (LOOK) | list step/digest/terminal | not inject |
| `gbotar0 go S13B` | command (LOOK) | render last reconcile | not recompute if digest fresh |
| `lane-send` / `tty-inject` | command | spool / type; sector-gated; idempotent | not remint |
| `gbotar0 decide` | routine | wait Owner yes | not auto 07→08 |
| `chase` | Mac clock | drain outbox; backpressure | not Face speech |
| `morning` / `wave` | routine | existing; cancel = ParentClose | not ninth |

---

## 8. ICS / OODA (Face)

```text
Observe   reconcile once (or go if digest fresh)
Orient    gap class: stall | gate | holdout | land-fail | measure_lie | wrong_sector | er_gap
Decide    silence  OR  one escalate (Owner-shaped only)
Act       one Mac command
```

Load-aware: batch LOOK digests; cap Owner pings/day. Mid escalation > max.  
Andon: measure_lie / wrong_sector / ER_STALE>N → freeze MOVE.

---

## 9. What “P0 done” looks like (still not product GREEN)

`gbotar0 go S13B` / `gbotar0 reconcile S13B`:

```text
S13B  HOST_06 + BLOCKED_07_HUMAN_HOLDOUT
next  Owner fill holdout (PROBE_SET) — durable wait parked
not   ARCHIVE_PRESENT prep/verify
not   LIVE
```

`gbotar0 summon` first line: `who_owes=…`.  
`lane-send C1` under S13B play: **refuse** S15B standing pin.  
Face: silence if reconcile digest unchanged.  
S13 still **NOT_LIVE**. CERG still **not adopted**. S13B-10 still Owner. G1 never-auto.

---

## 10. Proof this blueprint is grounded

| Claim | File fact |
|---|---|
| Measure lies | `engine.py` 438–449 zip-only |
| Receipts exist 02–07 | `.agng/state/{a0,c0,owner}/s13b/` |
| 07 is typed holdout | `OWNER_S13B-07_PROBE_SET.…` `terminal=BLOCKED_S13B_HUMAN_REVIEWED_HOLDOUT_REQUIRED` |
| Capsules are mail | `WF_CAPSULE.*` `documentClass=S13B_WF_CAPSULE` |
| C1 standing is S15B | `WAVE.STANDING.json` C1 `sector=S15B` card `CU` |
| who_owes computed not default | `chase.py` 511–530; `surface.py` 733 gated on open+n |
| S05–S08 parked | probes `parked: true`; `test_friction.ParkedSectors` |
| Plan steps | `installation-plan.json` S13B-01…11 |
| Slack/G1 law | OWNER.MANUAL · THROUGHPUT |

---

## 11. Explicit non-acts

Do not: Temporal cluster · CrewAI mesh · inbox LLM SoT · auto LIVE · auto HOLD lift · remint on integrity_mismatch · treat stamp as runtime · raise WIP · ninth routine named reconcile · two writers · tight-poll ER · promote WF_CAPSULE to LIVE_11 · invent GREEN counts.

---

## 12. First WRITE_FORWARD packet (when Owner says implement)

Single packet, still no LIVE claim:

1. `lib/measure/assets.py` + S13B `derive_state` + tests  
2. `lib/router/sector_gate.py` + `lane_send` refuse + tests  
3. summon `who_owes` first line  
4. `state/owner/waits/S13B-07.json` + silence-until-wake  
5. andon codes on measure_lie / wrong_sector  

That is P0+P0b. P1+ (`reconcile` CLI, SQLite index, budget dial) is the next packet.
