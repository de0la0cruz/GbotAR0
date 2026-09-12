# SOP — WRITE_FORWARD kernel (the Mac application)

Grok Bot is the face. Agentastic is the executor. This kernel writes packets.

**DO NOW:** Face loads `docs/operations/WRITE_FORWARD.BOT.PACKET.md`. Mac: `gbotar0 wf status`. Packet already on disk (`WO-NEXT`, no `--unpark`).
**REFER:** `docs/operations/WRITE_FORWARD.KERNEL.md` · `WRITE_FORWARD.SKILLS.SOP.md` · `skills/`

Not `gbotar0 watch`. Watch is CERG mtime fan-in. Different plane.

1. Capsule file is the signal. Kernel does not read Agentastic terminals.
2. Default drain/inject does **not** unpark. `--unpark` is explicit.
3. Live AG:NG-2 is dirty-unrelated. Unpark will refuse until the hop is a clean packet.
4. Bot speaks only when `escalate` is true.
5. launchd `config/launchd/com.gbotar0.wf-drain.plist` exists. Do not load until Owner asks.
6. Remote MCP wrap lists look tools only. FastMCP is not installed. No tunnel.
