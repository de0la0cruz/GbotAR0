# SOP — Relay (FastMCP on GbotAR0)

**DO NOW:** `gbotar0 relay`  
**REFER:** `cards/RELAY.md` · skill `relay` · `config/relay.bind.json`

GbotAR0 is home. The worktree card is a pointer. Name `relay`. Do not paste the URL, tools, or bearer.

1. Socket: `gbotar0 wf mcp status`. After reboot: `gbotar0 wf mcp start`.
2. Mini Grok: already in `~/.grok/config.toml`. `grok mcp doctor relay` if Mini is blind.
3. Grok Bot.app: add Plugins `relay` once. Different store. Doctor healthy ≠ `user-relay` loaded — Bot needs GET /mcp (sessionful).
4. Tools: look + `approve_gate` + `lane_send` / `lane_receipt`.
5. Speak only when escalate is true. Never kernel-inject from this socket. `lane_send` names a card; Mac codes TTY.
