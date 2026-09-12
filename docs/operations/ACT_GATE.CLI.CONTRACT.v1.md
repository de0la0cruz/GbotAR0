# ACT GATE — RESEARCH + CLI CONTRACT v1.1

**Kind:** Mini receipt · command contracts (not skills) · Face-gated  
**Path:** `docs/operations/ACT_GATE.CLI.CONTRACT.v1.md`  
**Status:** LIVE · Owner stamped 2026-09-06T19:21ET · ACT GATE CLI only (not S13 · not Path-1 · MEASURED ≠ GREEN)  
**Stamp receipt:** `receipts/OWNER_STAMP_ACT_GATE.20260906T1921ET.v1.md`  

**Depends:** EVERY_ACT_SUMMONS · MEASURED ≠ GREEN · Jump ≠ act · INJECTED ≠ DONE · SPOOL_IS_NOT_A_MOVE · WRITE_IS_AN_INJECT · CURRENT_IS_NOT_A_FIRE  
**Planes:** do not collapse Measure / Mirror / Jump  
**Skills:** no new skill sprawl. Optional later: one Face pin `act_gate` → `may-act` only.

Ship order (max leverage / min risk): **1 slim summon → 2 inbox first-line → 4 host-pulse-in-slim → 3 may-act → 5 route debt**.  
Add-on inside slice 1 (small, high leverage): WRITE_FORWARD spine one-liner + `WF_CP_LAG` / `CAPSULE_EMPTY_EVIDENCE`.  
Items 6–7 (watch deferred / bridges amber) are polish after the summon tax and flap class cool.

This file is the overhaul receipt. It maps **what already exists**, **what to build**, **where it lands on Mini vs the bound worktree**, and the **CLI JSON cards**. It does not invent GREEN.

---

## A. Research — what already exists (do not rebuild)

Measured against live Mini `1.19.0-write-follow` (post ingest-`set_cp` shard). Summon schema today: `gbotar0.summon/1.4`. Inbox schema: `gbotar0.inbox/1.3`.

### A1. Summon is already a novel (excellent truth, wrong default)

| Piece | Where | Today |
|---|---|---|
| CLI | `bin/gbotar0` → `lib/measure/cli.py` `cmd_summon` | flags: `--force` / `-f` / `--measure` only |
| Builder | `lib/measure/surface.py` `build_summon` / `write_summon` / `render_summon_md` | always writes `state/summon/LATEST.{json,md}` and **prints the full MD** |
| Alerts | same, assembled ~alerts list | WRONG_WORKTREE, NO_LIVE_PANES, LAST_SEND_*, MINI_FLAP_*, COPY_TO_BOX_UNCONFIRMED, PULL_RECEIPT_ABSENT, OWNER_WAVE_OPEN, WHO_OWES_ER, ER_STALE, DELIVERY_UNRECORDED, RAW_DEV_SEND_DETECTED, TRIAD_HOLDOUT, ROSTER_FALLBACK, SECTOR_REALITY_UNCHANGED |
| DO NOW pin | `lib/leverage/instruct.py` `donow_pin` | `inbox_ready_do ∪ fresh_incoming_do ∪ last_send_do` — already the right *set* |
| Token tax | MD sections always rendered | Alerts, DO NOW, critical map, sector reality, wave, Agentastic panes, last send, last activity, inbox, mini-link, triad currency, chase lanes, measure focus |

**Missing:** `--slim`, `--full`, `--lane`, `--json`. Slim is a **projection** of `build_summon`, not a second measurer.

**Relay tax:** `lib/wf/mcp_http.py` already truncates `summon_head` to 40 MD lines. Slim JSON is the real MCP win — Face still pays the novel unless the socket serves slim.

### A2. EVERY_ACT_SUMMONS is law, not a gate

| Piece | Today |
|---|---|
| Canon | `docs/sops/EVERY_ACT_SUMMONS_GBOTAR0.CANON.v1.md` — minimum is `measure` + `inboxes`, **not** summon |
| Worktree pointer | `.context/relay/OWNER_EVERY_ACT_SUMMONS_GBOTAR0.20260902T0912ET.v1.md` cites the Mini canon. Worktree `docs/operations/sector-sops/EVERY_ACT_SUMMONS_…` is **absent** |
| Code | morning routine names summon; `lib/router/inject.py` `preflight` and `lib/router/cli.py` `_emit` do **not** require a fresh summon |
| Loop | `lib/loop/after.py` FOLLOW: `summon` → `play` (look). Jump commands STOP (`jump ≠ act`) |

Changing the minimum to `summon --slim` is a **canon bump**, not just a flag.

### A3. Inbox numbers already exist — the headline still lies

`lib/measure/inboxes.py` already computes `owner_inject_ready_total`, `addressed_fresh_24h_total`, `incoming_fresh_24h_total`, `incoming_total`. Pin law string already says do not treat `incoming_total` as DO NOW.

**Doctor / measure banner still prints `incoming=` first.** That is the 1490 scare. Fix the **first line**, not the schema.

Addressed/incoming scan `{worktree}/.agng/inbox/{lane}/incoming/` ∪ lane-root. Known miss: newest artifacts sometimes land one level above `incoming/`. No `inbox --archive`. No auto-age. `.agng/index/` is empty. Worktree `agent/inbox_index.py` is **gone** — do not rebuild it as the overhaul path.

### A4. Flap FSM exists (richer than three values)

`lib/measure/flap.py` `classify_flap` / `next_act_for_flap` / `render_flap_line`:

`UNKNOWN | DISCONNECTED | MACHINES_OK | CU_FLAPPING | COPY_FAIL | COPY_OK | CU_READY`

Persisted: `state/minilink/FLAP.json`. Doctor already prints `Mini flap: **CU_READY**`.

**Gap vs Face pain:** ListMachines-connected + Shell-fail mid-turn is **not** a probe. Today's `CU_FLAPPING` is copy-age / unconfirmed CopyToBox, not a dead Shell. Host-pulse must **project** the 7-state machine for agents and keep `raw_state` for Owner. A later `SHELL_PROBE` can join the same projector. Do not replace the FSM.

### A5. Delivery debt exists as chase, not as a table command

| Command | Role |
|---|---|
| `gbotar0 receipt-gap` | earliest missing proof |
| `gbotar0 route wave backfill-unrecorded` | mint unrecorded DeliveryReceipts |
| `gbotar0 write-inject` | type WRITE; lane writes ER |
| `gbotar0 lane-receipt` | last land LOOK |
| summon chase | `who_owes`, `er_stale_n`, `unrecorded_n` |

**Missing:** `gbotar0 route debt` one table. Do not invent a second plane — project chase + receipt-gap.

### A6. Proto may-act is the FOLLOW table

`lib/loop/after.py` already encodes: jump ≠ act; WRITE TTY unconfirmed → don't resend; `--act` multi-target / `lane_wave` STOP; spool → tty-inject; typed+no ER → write-inject; triad holdout / current-skip.

**Missing:** one LOOK command that returns `ALLOW|HOLD|BLOCK` before the expensive hop. Wire later into `_emit` / mandated follow. `look` always ALLOW.

### A7. Watch / bridges / WF spine

| Surface | Today | Gap |
|---|---|---|
| `gbotar0 watch status` | `running`, `pid`, `last_mode`, `admit_reason`, `last_at` | no `deferred` vs `stopped` headline, no next-retry ETA, no rearm receipt path+sha |
| `gbotar0 bridges` | inventory + law “listing ≠ starting” | no `--needed-for`; doctor prints `app-triad: MISSING server` as if a fail |
| WF sqlite CP | `gbotar0 wf cp` / `wf status`; ingest now `set_cp` on close | **not on summon/doctor** |
| `.wf/CRITICAL_PATH` | packet file from `atomic_write_wf` | **not** sqlite SoT. Compare as `packet_label` vs `cp`. Alert `WF_CP_LAG` when they differ or when running/delivered while CP still predecessor |
| Capsule | kernel refuses empty `evidence` as success | no summon/doctor `CAPSULE_EMPTY_EVIDENCE` while running |

### A8. Bound worktree (`openai-codex-execution-prompt-ag-ng-2`)

Mini is **not** a second worktree. The tree is corpus + lane evidence. The tower reads it and writes `GbotAR0/state/`.

| Stay on worktree | Stay on Mini |
|---|---|
| `.agng/inbox/{lane}/`, `.context/`, `.agentastic/inbox/` | summon / measure / HOLDS / LAST_SEND / router receipts |
| `.wf/` packet files when present | sqlite `graph.sqlite` CP |
| AEN triad / app-triad **listing** | `gbotar0 bridges`, `windows`, `triad` names |
| IR pointers + `.ready` sidecars | inject / tty-inject / write-inject |

`agent/` (SPEC, BOARD, INSTRUCTION_ROUTER, inbox_index) is absent on disk. Graphify still indexes those paths — treat as stale. Overhaul **does not** restore `agent/` as a prerequisite.

---

## B. Gaps vs the ranked list (honest)

| Rank | Ask | Already | Missing | Risk if done wrong |
|---|---|---|---|---|
| 1 | slim summon | full card + alerts + pin | `--slim` projection, cite sha, `--lane` one pin, agents default | flipping bare `summon` to slim breaks Owner muscle memory |
| 2 | inbox first-line | fields + pin law | doctor/measure/summon **headline** still prints `incoming_total`; no `--archive`; no `READY_NOT_INJECTABLE` | auto-archive that buries owed-ER |
| 4 | host-pulse in slim | 7-state flap + doctor line | 3-value projection; Shell-live probe; slim refuse act | replacing FSM; treating ListMachines as Shell |
| 3 | may-act | FOLLOW + inject preflight | CLI + EVERY_ACT wire | second novel; blocking `look` |
| 5 | route debt | chase + receipt-gap + backfill | one table command | second debt plane |
| + | WF spine on slim | kernel `set_cp` | slim/doctor one-liner + two alerts | treating packet `CRITICAL_PATH` as sqlite |
| 6 | watch deferred | status JSON | headline + ETA + rearm receipt | polish |
| 7 | bridges amber | inventory | `--needed-for`; doctor must not fail | starting MCP |

---

## C. Further opportunities (after 1→2→4→3→5)

1. **MCP `summon_head` = slim JSON** (not 40-line MD). Highest Face-token leverage after CLI slim.  
2. **`GBOTAR0_SUMMON=slim` env** for agents; Owner bare stays `--full` until they flip it.  
3. **`--json` on slim / may-act / host-pulse** so Face does not parse markdown.  
4. **Shell-liveness probe** (`host-pulse.shell = live|dead|unknown`) distinct from ListMachines. Fail-closed → FLAPPING.  
5. **Lane-scoped chase** already half-built (`chase_wave_lanes`); `--lane` should filter pin + debt, not hide act-blockers.  
6. **Inbox glance depth** — also scan lane-root (already intended) so “ABSENT” misses stop. Archive is LOOK only in slice 2.  
7. **Hard gate:** `may-act` inside `router._emit` / `mandated_follow` after the LOOK card is trusted. Not in slice 3 (LOOK first).  
8. **Refresh graphify** after `agent/` loss so worktree queries stop citing ghosts. Not a GbotAR0 feature.  
9. **Canon path on worktree:** one relay pointer is enough; do not copy OWNER.MANUAL into the tree.  
10. **Do not** restore `inbox_index.py` as the board. Tower `state/inbox/LATEST.json` is the glance.

---

## D. Apply map — everywhere the overhaul touches

### D1. Implement on Mini (GbotAR0)

| Slice | Files | What changes |
|---|---|---|
| 1 slim | `lib/measure/cli.py` `cmd_summon`; `lib/measure/surface.py` `project_slim` + `render_summon_slim_md`; `bin/gbotar0` help | flags, slim write `state/summon/LATEST.slim.{json,md}`; full still written |
| 1 cite | reuse measure digest from `state/measure/LATEST.json` | `digest` + `measured_at` + `measure_sha` |
| 1 lane | `instruct.donow_pin` filter; chase filter | one pin, one do-not; **alerts stay global** |
| 1 wf | `lib/wf` status + read worktree `.wf/RECEIPT` + `.wf/CRITICAL_PATH` + capsule | slim `wf` object + two alerts |
| 2 inbox | `lib/measure/cli.py` `_print_measure_banner` + `cmd_doctor`; `lib/measure/inboxes.py` | first line = inject_ready / addressed_fresh / LAST_SEND only; `incoming --archive` LOOK |
| 4 pulse | `lib/measure/flap.py` `project_pulse`; slim.host; optional `cmd_host_pulse` | 7→3 projection; keep `raw_state` |
| 3 may-act | **new** `lib/measure/may_act.py` (or `lib/loop/may_act.py`); `bin/gbotar0` + measure/router cli | LOOK card; reuse flap + slim alerts + FOLLOW STOPs |
| 5 debt | `lib/router/cli.py` + `lib/measure/chase.py` | table; no new plane |
| 6 watch | `lib/writeforward/watch.py` `status` | `lifecycle`, `next_retry_eta`, rearm receipt |
| 7 bridges | `lib/leverage/bridges.py`; doctor line | `--needed-for`; amber LOOK |
| Wire | `docs/sops/EVERY_ACT_SUMMONS_GBOTAR0.CANON.v1.md`; `lib/loop/after.py`; morning routine; `lib/grill/plan.py`; `lib/wf/mcp_http.py` | minimum becomes slim; summon → may-act (look) not play; MCP head = slim |
| Tests | `lib/measure/test_friction.py` + new `lib/measure/test_act_gate.py` | golden slim / ALLOW / BLOCK(host) / BLOCK(tty) |
| Cards | `cards/LOOP.md`, `cards/ROUTINES.md`, `cards/UPDATE.md` only if Face names change | do not paste OWNER.MANUAL |

`app.json` version: **do not bump unless Owner asks.** Feature flags may list `summon-slim` / `may-act` after stamp.

### D2. Consume on the bound worktree (do not duplicate)

| Consumer | How |
|---|---|
| Cursor / Codex pens | EVERY_ACT: `gbotar0 summon --slim` then `gbotar0 may-act <intent>` before tty/unpark/inject. Do not add a worktree summon. |
| Agentastic panes | no new prompt files required; Face names the Mac command |
| Lane inboxes | stay corpus; archive LOOK is tower-driven; do not bury open owed-ER |
| AEN triad / app-triad | listing only; `bridges --needed-for` amber; Owner starts MCP |
| `.wf/` | packet + capsule evidence; sqlite CP stays Mini |
| Graphify | query-only; refresh after `agent/` loss is a worktree hygiene act, not this kit |
| Daycycle / eight routines | morning/pulse/join/attest/close call slim, not the novel, unless Owner `--full` |

### D3. What not to apply on the worktree

- A second measure/summon implementation  
- Invent GREEN / LIVE / remint / Path-1 / HOLD lifts to make slim prettier  
- Start MCP because doctor is amber  
- Rebuild `agent/` as a blocker for this overhaul  
- Treat `.wf/CRITICAL_PATH` as kernel CP  

---

## E. CLI contracts

### E0. Law (unchanged)

1. Agents run `gbotar0 summon --slim` before every external act.  
2. Slim is fail-closed: **same act-blockers**, less prose.  
3. `may-act` is the boolean before expensive Mini / Agentastic work.  
4. Host flap is inside slim (not a second hop).  
5. Do not invent GREEN. Do not start MCP from doctor amber.

Face SOP after stamp: **`summon --slim` → `may-act <intent>` → (ALLOW only) one Mac command → judge escalate**.

### E1. `gbotar0 summon [--slim|--full] [--lane <id>] [--json] [--force]`

| Flag | Who | Meaning |
|---|---|---|
| `--slim` | **default for agents** | 30-second decision card |
| `--full` | Owner / drift / grill | today's novel |
| *(bare)* | Owner muscle memory | **`--full` until Owner flips.** Agents pass `--slim` or `GBOTAR0_SUMMON=slim`. Do not silently change bare. |
| `--lane REGEX\|A0\|A3\|C0\|M-C0\|…` | optional | scopes **DO NOW pin + do-not + debt row**. Alerts stay global. |
| `--json` | Face / MCP | print slim/full JSON, not MD |
| `--force` | either | re-measure (existing) |

Slim is a projection of the same `build_summon` card. Full JSON continues to be written so `--full` and grill never go stale.

#### Slim blocks (only these)

1. **Cite** — `digest` + `measured_at` + `measure_sha`  
2. **Host** — projected pulse + `raw_state` + `last_copy_ok_age_s` + `live_panes`  
3. **Act-block alerts** — subset with `blocks_act=true` (see E1b)  
4. **Inbox now** — `inject_ready ∪ addressed_fresh ∪ LAST_SEND` only  
5. **WF spine** — `cp` + `state` + `receipt` + `packet_label` + `path_match`  
6. **One DO NOW pin** — lane-scoped if `--lane`  
7. **One do-not line**

#### E1b. Act-block alerts (slim keeps; full keeps all)

Always act-block when present:

- HOLDs that block the named intent (from `state/HOLDS.json`, not chat)  
- `TRIAD_HOLDOUT`  
- `SECTOR_REALITY_UNCHANGED`  
- Gate4 BLOCKED (tool ≠ GREEN)  
- `MINI_FLAP` in `{DISCONNECTED, CU_FLAPPING, COPY_FAIL}` or projected `FLAPPING|OFFLINE`  
- `READY_NOT_INJECTABLE` (`addressed_fresh>0` ∧ `inject_ready=0`)  
- `WF_CP_LAG`  
- `CAPSULE_EMPTY_EVIDENCE` (capsule `success` + `evidence=[]` + wo `running`)  
- `WHO_OWES_ER` / `ER_STALE` when the intent is `write-inject` resend or tight-resend  
- `LAST_SEND` in `{FAILED, BLOCKED}` for inject-class intents  

Informational on full, **omitted from slim** unless they block: `OWNER_WAVE_OPEN`, chase narrative, critical-map roster, measure focus, triad seq dump.

#### Inbox first-line (slim + doctor + measure banner)

```
now inject=<n> addressed_fresh=<n> last_send=<OK|DISK_QUEUED|FAILED|…>
```

`incoming_total` moves to `gbotar0 incoming --archive` (LOOK).  
Derived: `addressed_fresh>0` ∧ `inject_ready=0` → `READY_NOT_INJECTABLE`.  
Auto-archive (later, not slice 2): TERMINAL_PASS / expired IR pointers older than N days only — **never** bury open owed-ER cards.

#### WF spine one-liner

```
wf: cp=<id> state=<…> receipt=<stored|queued|delivered|∅> packet=<id|∅> path_match=<true|false>
```

`path_match` = sqlite `get_cp()` equals `.wf/CRITICAL_PATH` **text** (packet label). Mismatch or running/delivered while CP still predecessor → `WF_CP_LAG`. This is the 2026-09-06 class of miss.

#### Slim example JSON

```json
{
  "schema": "gbotar0.summon.slim/1.0",
  "ok": true,
  "mode": "slim",
  "digest": "378034c7",
  "measured_at": "2026-09-06T22:40:00Z",
  "measure_sha": "sha256:…",
  "lane": "C0",
  "host": {
    "pulse": "CU_READY",
    "raw_state": "CU_READY",
    "last_copy_ok_age_s": 12,
    "live_panes": 9
  },
  "alerts": [
    {"code": "WHO_OWES_ER", "n": 1, "detail": "M-C0:ER_RECEIVED", "blocks_act": true}
  ],
  "inbox_now": {
    "inject_ready": 0,
    "addressed_fresh": 2,
    "last_send": {"delivery": "OK", "path": "state/router/LAST_SEND.json", "sha256": "…"}
  },
  "wf": {
    "cp": "WO-NEXT",
    "state": "done",
    "receipt": "delivered",
    "packet_label": "WO-NEXT",
    "path_match": true
  },
  "do_now": "gbotar0 write-inject C0 --act",
  "do_not": "do not treat incoming_total as DO NOW; do not invent GREEN; do not tight-resend a typed card",
  "full": "gbotar0 summon --full"
}
```

### E2. `gbotar0 may-act <intent> [--lane <id>] [--target <ref>] [--json]`

Tiny card. One boolean. Does not Jump. Does not inject.

#### Intents

| Intent | Class | Notes |
|---|---|---|
| `look` | look | always `ALLOW` |
| `inject` | act | spool / `route inject` / lane-send class |
| `lane-send` | act | IR lever |
| `tty-inject` | act | Owner / Mac type hop |
| `write-inject` | act | WRITE_RECEIPT / RUN |
| `unpark` | act | `wf --unpark` |
| `wf-inject` | act | packet only (default) |
| `wf-drain` | act | kernel drain |
| `triad-fire` | act | attest rouse |
| `attest` | act | root attest path |
| `stamp` | act | owner-approve / LIVE |
| `path1` | act | Path-1 domain |
| `remint` | act | remint class |

#### Verdict

`ALLOW | HOLD | BLOCK` + **one** reason + referent `path`+`sha256` (or null).

| Verdict | Meaning |
|---|---|
| `ALLOW` | one Mac command may proceed |
| `HOLD` | Owner / decide — not a silent go |
| `BLOCK` | do not fire; follow `do` |

#### Hard STOPs (encode existing law — do not invent new policy)

- Host projected `FLAPPING|OFFLINE` → `BLOCK` act intents · reason `host_pulse` · do = stage on box / wait for stick  
- `look` → always `ALLOW` (even if host flapping — look may be box-staged)  
- WRITE TTY unconfirmed → `BLOCK` `write-inject` **resend** / tight-resend of a typed card  
- `--act` multi-target / `lane_wave` as the *intent* → `BLOCK`  
- Slim `blocks_act` alert present → `HOLD` or `BLOCK` per code (HOLDs/Gate4/path1/remint → BLOCK; triad holdout → HOLD unless intent is `triad-fire`)  
- Dirty-unrelated worktree → `BLOCK` `unpark`  
- Capsule empty-evidence while running → `BLOCK` `wf-drain` close / invent-evidence  
- `stamp` / `path1` / `remint` → `BLOCK` unless Owner HOLD file already authorizes that exact hop  

#### Wire (EVERY_ACT after stamp)

```
measure --force? → summon --slim → may-act <intent> → (ALLOW only) one command
```

Slice 3 ships the LOOK command. Hard-gating `_emit` is a follow-on (C7).

#### Example JSON

```json
{
  "schema": "gbotar0.may-act/1.0",
  "ok": true,
  "intent": "tty-inject",
  "lane": "C1",
  "verdict": "BLOCK",
  "reason": "write_tty_unconfirmed",
  "referent": {"path": "state/router/LAST_SEND.json", "sha256": "…"},
  "do": "STOP — wait ER or write-inject the same mid; do not tight-resend the work card",
  "summon_digest": "378034c7"
}
```

ALLOW:

```json
{
  "schema": "gbotar0.may-act/1.0",
  "ok": true,
  "intent": "look",
  "lane": null,
  "verdict": "ALLOW",
  "reason": "look_always",
  "referent": null,
  "do": "read-only; jump ≠ act",
  "summon_digest": "378034c7"
}
```

### E3. Host pulse (folded into slim; optional bare LOOK)

`gbotar0 host-pulse [--json]` returns the same object as `summon --slim.host`. Agents **must not** add a second preflight hop when slim already carries it. Bare command is for doctor / grill.

#### Projection (7 → 3)

| pulse | raw_state included | Meaning |
|---|---|---|
| `CU_READY` | `CU_READY` | fresh copy_ok + live_panes; act intents may pass the host gate |
| `FLAPPING` | `CU_FLAPPING`, `MACHINES_OK`, `COPY_OK`, `COPY_FAIL`, `UNKNOWN` | ListMachines/route-live ≠ Shell-live or copy unusable |
| `OFFLINE` | `DISCONNECTED` | no live Mini path |

Fields: `pulse`, `raw_state`, `last_copy_ok_age_s`, `live_panes`, `checked_at`, `do`.

Later (C4): add `shell: live|dead|unknown`. `dead` forces `FLAPPING` even if ListMachines is green.

```json
{
  "schema": "gbotar0.host-pulse/1.0",
  "ok": true,
  "pulse": "FLAPPING",
  "raw_state": "MACHINES_OK",
  "last_copy_ok_age_s": 480,
  "live_panes": 0,
  "checked_at": "2026-09-06T22:41:00Z",
  "do": "stage on box / wait for stick — may-act BLOCK on act intents"
}
```

### E4. Related (ship after 1–3; contracts stubbed)

#### `gbotar0 route debt [--lane <id>] [--json]`

Table only: `card → lane → land_ack → er → age_s → next`.  
Reuse chase / receipt-gap / `WHO_OWES_ER` / `DELIVERY_UNRECORDED`.  
`next` is one of: `backfill-unrecorded` | `write-inject` | `STOP`.  
Not a second debt plane.

#### `gbotar0 incoming --archive` (LOOK)

Prints `incoming_total` + aged IR pointers. Not DO NOW. Slice 2.

#### `gbotar0 watch status` (polish)

Always print: `lifecycle=running|deferred|stopped`, `admit_reason`, `next_retry_eta`, `last_event`, and when rearm fires: receipt `path`+`sha256`.  
`deferred` = daemon alive + M06 rejected. `stopped` = no PID. Do not conflate.

#### `gbotar0 bridges --needed-for <play>` (polish)

Amber LOOK: names + `present|missing` + “do not start unless Owner.”  
Doctor must **not** fail closed on `MISSING server`.

---

## F. Implementation slices (when Owner stamps)

**Slice 1 — slim + WF one-liner**  
`project_slim(full_card)` in `surface.py`. `cmd_summon` grows argv. Tests: slim has no `critical_map` / chase prose; cite keys present; `--lane C0` one pin; `WF_CP_LAG` fixture (running + delivered + CP predecessor); empty-evidence alert fixture.

**Slice 2 — inbox first-line**  
Change `_print_measure_banner` + doctor inbox line. Add `READY_NOT_INJECTABLE` in `build_summon`. `incoming --archive` LOOK. Tests: banner regex has no `incoming=`.

**Slice 4 — host fold**  
`project_pulse(flap)` . Slim.host required. Optional `host-pulse` command. Tests: `MACHINES_OK` → pulse `FLAPPING`; `DISCONNECTED` → `OFFLINE`; `CU_READY` stays.

**Slice 3 — may-act LOOK**  
New module reading last slim (or building slim if missing). Tests: look ALLOW; inject + FLAPPING → BLOCK; write-inject + unconfirmed TTY → BLOCK; unpark + dirty-unrelated → BLOCK.

**Slice 5 — route debt**  
Project chase into a table. Tests: one row per OPEN wave lane; `next` matches receipt-gap.

**Slice 6–7** after tax/flap cool.

**Wire last:** EVERY_ACT canon minimum → slim; MCP `summon_head`; morning/orient sequences; FOLLOW `summon` default → `may-act look` (not `play`). Hard `_emit` gate is post-slice-3.

---

## G. Skills stance

| Add? | Name | Role |
|---|---|---|
| No (default) | — | Face names the Mac command |
| Optional later | `act_gate` | 40-token pin → `gbotar0 may-act …` only |

Do **not** mint: `slim_summon`, `host_pulse`, `route_debt`, `inbox_archive` as skills.

---

## H. Non-goals

- Collapse Measure / Mirror / Jump  
- Invent GREEN / LIVE / remint / Path-1 / HOLD lifts for prettier slim  
- Start MCP from doctor / bridges amber  
- Second novel inside `may-act`  
- Auto-archive open owed-ER cards  
- Raw SQL on wf graph  
- Flip bare `summon` to slim without Owner  
- Replace flap FSM with three raw states  
- Treat `.wf/CRITICAL_PATH` as sqlite CP  
- Rebuild worktree `agent/` as a prerequisite  
- Mini-write ExecutionReceipts  

---

## I. Acceptance (implementation later)

1. Agent EVERY_ACT path uses slim; full only on Owner ask / grill.  
2. Slim cite line alone proves summon in a Face turn (`digest` + `measured_at` + `measure_sha`).  
3. FLAPPING slim → `may-act inject` returns BLOCK.  
4. Spine mismatch raises `WF_CP_LAG` on slim.  
5. Doctor/measure first line has no `incoming=`.  
6. No new Face skills required.  
7. Tests: golden JSON for slim / may-act ALLOW / BLOCK(host) / BLOCK(tty).  
8. MCP `summon_head` length ≤ slim card (after wire).

---

## J. Owner stamp

- [x] Contract accepted (this file) — Owner **Stamped.** 2026-09-06T19:21ET  
- [x] Bare `summon` stays `--full` (recommended). Flip not authorized.  
- [x] Implement slim + host fold + WF one-liner  
- [x] Inbox first-line + READY_NOT_INJECTABLE + `incoming --archive`  
- [x] Implement may-act LOOK  
- [x] route debt table  
- [ ] Watch / bridges polish (not this stamp)  
- [ ] Canon bump EVERY_ACT + MCP head (not this stamp)  
- [x] Optional `act_gate` skill — yes (one Face pin only)
