# OWNER_ADMIT_FAN.SOP.v1 — Owner word → stamp land → IR bind → inject → chase

**Owner:** t2046u (encode lived failures) · example admit t2035u S13B  
**Kind:** Gate4Pred / Delivery sequence `owner-admit-fan` (+ `ir-clean`)  
**Play:** `gbotar0 look sequence owner-admit-fan --key IR…` → inspect gates → supervised `--act` only when stamp sha MATCH + named mid  
**Never:** auto-fire without key · standing-spool bind · invent GREEN

## Chain (`→` = inspect)
```text
Owner word (chat / explicit admit)
  → pin_stamp (Mini path + sha MATCH)
  → land stamp via hop if needed (scp ok; LANDED_ON_MINI ≠ DONE)
  → mint_or_bind_ir  (.raw.tty.txt for THAT mid only)
  → inject_clean (ir-tty OR direct socket agent.send)
  → land
  → look chase ER
```

## Tonight example (S13B)
- Stamp: `OWNER_DECISION_S13B_ADMIT.20260913T005140Z.v1.json`
- sha256: `3ae19826add31b3c57191a0078b32a3b80d523c412b14bb7b2880b116681b7c3`
- Land targets:
  - worktree `.agng/state/owner/s13b/`
  - `Desktop/GbotAR0/state/relay/courier/s13b/`
- Courier: stamp JSON + `.sha256` (+ LATEST) on box → `scripts/hop/land-owner-stamp.sh`
- Journal: pin MATCH for land · **LANDED_ON_MINI ≠ DONE**
- Keep `nextExact` chase honest (e.g. `LOOK_CHASE_MC1_S13B_ER`) — do not clear chase because stamp landed

## Courier pattern
```text
box courier dir → scp → Mini .agng/state/owner/<sector>/
                 → scp → Desktop/GbotAR0/state/relay/courier/<sector>/
```
Use Tailscale when CopyToBox flaps. Hop lands bytes; Face still pins sha.

## Critical playable laws (lived 2026-09-12/13 — never repeat)

### E1 — Standing-spool / wrong body bind
`ir-tty --act` for a **new** mid can type **OLD** C1 standing card body (e.g. S13BWRITE.20260911) while labeling the new `message_id`.  
**Law:** named IR must bind `tty_path` to **THAT mid's** `.raw.tty.txt`. Never follow standing spool for a new admit.

### E2 — `_latest` overwrite bug
`tty_inject` merges `{**full, **receipt}` where `receipt=_latest(lane)` — newer **FAILED** route-send garbage can overwrite a good `tty_path`.  
**Fix:** archive bad `IR.*.delivery.json` / outbox tty away from receipts; **OR** direct `agent.send` via Agentastic socket RPC with explicit body; write delivery receipt yourself.

### E3 — Stale `dev --instance 40635`
`route send` can fail: `no live instance matches --instance 40635` while socket RPC (`~/.agentastic/sockets/agentastic-*.sock`, resolve_socket → newest) still works.  
**Prefer** socket `agent.send` when route send is TERMINAL_FAIL on instance.

### E4 — Focus vs send
`terminal.focus` may Unknown `terminal_id` while `agent.send` still returns ok — message can sit in Codex “Messages to be submitted after next tool call” queue.  
**INJECTED≠DONE**; chase ER; **do not tight-resend**.

### E5 — Clean successor
Mint new mid (e.g. `IR.C1.20260913T010500Z`) citing wrong prior binds. **Never retype the same mid with a different body.** Sequence: `ir-clean`.

### E6 — `may-act stamp` Owner HOLD ≠ Owner-decision file
Path-1 HOLDed `may-act stamp` is **not** the same as Face/Relay landing an Owner-decision JSON when Owner already said the word (t2035u admit). Distinguish HOLD stamp from Owner-decision file land.

### E7 — CU_FLAPPING vs Tailscale
CU_FLAPPING can block `may-act` lane-send even when Tailscale SSH is live. Split **mirror-flap** vs **inject-liveness**. Hop restores logistics without waiting CopyToBox.

## Inject doors (Face-supervised)
1. Preferred when clean: `gbotar0 sequence ir-tty --key IR… --act` (named mid · correct tty_path)
2. When route/instance FAIL or wrong body bound: `ir-clean` then direct RPC — see `scripts/inject/README.md`
3. Never unattended auto-inject from watch

## Sequence registration
- `owner-admit-fan` (aliases: `s13b-admit`, `admit-fan`)
- `ir-clean` (alias: `ir_clean`)
- Look returns gates; `--act` only when `--key` = named mid **and** stamp sha MATCH

## Never
- Standing-spool for new admit
- Retype same mid / different body
- Invent GREEN / LIVE / product DONE from INJECTED or LANDED_ON_MINI
- Treat may-act HOLD as blocking Owner JSON land when Owner word already exists
- Tight-resend while message sits in post-tool queue
