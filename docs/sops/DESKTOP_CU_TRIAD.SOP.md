# SOP — Mini desktop computer-use triad

## Why
Shell pixel / AppleScript UI automation on Mini is blocked for GbotAR0. Local CLI sessions with computer use move the desktop (including Capp0).

## Cycle
Rotate: **Codex → Grok → Claude → Codex …**  
Record last/next in `sessions/DESKTOP_CU_SESSION_REGISTRY.md`.

## Rules
1. Open (or reuse) the designated Agentastic terminal pane for that triad member.
2. Enable computer use for that CLI.
3. Record **pane id** + **session id** in the registry; reuse next cycle.
4. Do not mint a new pane if the prior one still lives.
5. Do not confuse desktop-CU Claude with M-A0 `DDB0799C` (Agentastic vocal lane).

## Codex notes (2026-09-01)
- Pane: `5F367D37-3DFF-41A3-B07A-2A6A98CB19C7` (zsh CU-Codex home)
- `~/.codex/config.toml`: `mcp_servers.computer-use` enabled; feature `computer_use=true`
- Launch example: `codex --enable computer_use -s danger-full-access`
