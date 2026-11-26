# SPINE.CURSOR.BLUEPRINT — real-time cursor calibrated pin

**Face:** `1.20.15-cursor-pin` · Mini SoT  
**Kind:** law + first cut · not GREEN · not LIVE · not a ninth routine  
**Written:** 2026-09-12

Chat memory is not the source of truth. Face reads the app pin.

---

## What’s broken (package, not head)

`GATE4.CURSOR.json` was a **Gate4Pred filter**:

- Needles only: `GATE4` / `REMEASURE` / `N8` / `GATE23` / `W6` / `CANARY`
- Law in code: *a later S13 / Delivery packet must not erase the Gate4Pred cursor*
- CLEARED_FENCE / RUNTIME_RESUME / fence ACK never became `end_id`
- PLAY kept pointing at BIND_REMEASURE `fb82729f…` while measure rewrote `measured_at`
- `nextExact` was written **null on every measure**; only `pin_next_exact` filled it
- Receipts’ own `nextExact` / `terminal` were ignored
- `every-end` needs standing word **and** pinned `nextExact`; both miss → Face hears empty STOP

The critical path moved (S13 fence → ack → runtime resume). The **cursor topology did not**.

---

## What “real-time cursor calibrated” means

After every atomic receipt that pins MATCH, the forward pin already answers:

1. **where we are** — `end_id` + sha  
2. **what’s next** — `nextExact` never null. Owner-decision is a named next, not emptiness  
3. **across which map** — S12 / S12A / S12.5 / S13 / S13A / S13B + active siblings  

---

## Law (seven)

### 1. Spine ledger, not Gate4-only cursor

- Live pin: `state/spine/SPINE.CURSOR.json` (GATE4.CURSOR.json is a compat mirror)
- Topologies: `Gate4Pred` | `S13Activation` | `S13Runtime` | `SectorMap` | …
- Gate4 needles stay **one class filter**, not the global freeze
- **Newest verified spine-class receipt advances the active topology.** Older classes stay in `history[]`, not as the live pin
- Delivery / non-spine LAST_ACTIVITY must not erase the pin

### 2. Receipt grammar

Create-once remasure / ack / Owner stamp must carry:

- `terminal`
- `nextExact` (string end-id or `OWNER_DECISION:<name>`)
- `sector` / `mapNodes` touched
- optional `clears` / `blocks`

Owner instruments already often have `nextExact`. G0 receipts and cursor measure **join** them.

### 3. Advance on `land` + `pin` (atomic)

When `pin MATCH` ∧ (`land` ER_PROVEN or Owner stamp) and the file is spine-class:

```text
cursor.end_id        ← receipt
cursor.sha256        ← pinned sha
cursor.nextExact     ← receipt.nextExact
                    || ownerInstrument.nextExact
                    || map.successor(receipt.terminal)
cursor.standing_word ← Owner stamp present for that end
cursor.measured_at   ← now
PLAY                 ← refresh from cursor
```

If `nextExact` would be null → write `OWNER_DECISION:unnamed` and escalate. Never silently freeze.

### 4. Sector critical-path projection

`look measure` / PLAY joins live package rows for S12–S13B (+ any active). Successor table: `machine/spine-successors.json` keyed by `terminal` then topology. Owner word only when the cell is `OWNER_DECISION`.

### 5. Kill `NO_OWNER_ACTION` as empty

`look sequence gap` / `successor_preview` must surface a **named** next:

- `ir-tty:<IR>` · `write-inject:<lane>` · `OWNER_DECISION:CLEARED_FENCE` · `HOLD:validator-start`

Empty next is a package bug, not a Face shrug. Gap-function unit layer may still say `NO_OWNER_ACTION`; the Face bundle overlays `SPINE.CURSOR.nextExact` as `named_next`.

### 6. Face tick consumes app pin

Mid-flight: `steer` → `look chase` → if digest changed **or** `cursor.end_id` moved → speak once. Named next comes from `SPINE.CURSOR.nextExact`. Front-run = watch cursor + newest relay files, not wait for chat.

### 7. Calibration (must not regress)

Fixture: drop CLEARED_FENCE + RUNTIME_RESUME into `.context/relay` after BIND_REMEASURE → `measure_cursor` shows resume/fence end, **not** `fb82729f…`. Assert `nextExact` non-null. Assert PLAY `id` == cursor `end_id`.

---

## First cut shipped here

1. Broaden needles / topologies so S13 fence + runtime receipts advance the cursor  
2. On `pin` MATCH / `land` ER_PROVEN of a spine-class receipt, copy `nextExact` into the cursor  
3. `machine/spine-successors.json` for the S12–S13B strip  
4. After pin MATCH of a spine-class file, refresh the cursor before STOP  

Does not invent GREEN / restamp LIVE / remint / Path-1.
