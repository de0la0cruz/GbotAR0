# SOP — lane_send (Relay → Agentastic TTY)

**DO NOW:** `gbotar0 lane-send catalog`  
**REFER:** `cards/LANE.md` · `docs/operations/WRITE_FORWARD.LANE.md`

1. Bot names one card (`A0`…`G4` or alias, or `MOVE --lane`).
2. Mac loads `config/instructions/CATALOG.json`, resolves pane, codes TTY.
3. Land via existing IR (`send_raw` / `route inject` for predicates).
4. Bot reads `{ok, lane, pane, message_id, delivery, lifecycle, block_reason}`.
5. Silence on `INJECTED`. Speak `block_reason` once if escalate.

Never: compose TTY in chat · kernel `inject` · bare `dev send` · novel paragraphs.
