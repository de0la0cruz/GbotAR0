# SOP — Agent & Sub-Agent Session Activity Logs and Reflections

- **Effective:** Friday, Dec 18, 2026 (9:43 AM ET, ordered by Edgar de la Cruz)
- **Scope:** `GbotAR0` (Relay), all 11 peer Grok Bot lanes, and every sub-agent spawned by any agent across all hosts (Mac Studio, Mac Mini, MacBook Air, Box VM) and GitHub.
- **Mode:** `WRITE_FORWARD` (append-only, never delete prior logs or reflections).

---

## 1. Folder Structure (No Separate Chats for Sub-Agents)
Each sub-agent gets a **named subfolder** inside its parent agent's folder — **not** a separate chat:

```text
<ParentAgentFolder>/
  subagents/
    <subagent-name>/
      README.md                         # Role, scope, host(s)
      YYYY-MM-DD-HHMM-session-log.md    # One Markdown file per awake session
      reflections-system.md             # Cumulative "How to Work with the System"
      reflections-edgar.md              # Cumulative "How to Work with Edgar"
```

For `GbotAR0 · Relay`, the canonical root is `/workspace/GbotAR0/subagents/<subagent-name>/` (mirrored across all devices and published to GitHub).

## 2. Mandatory End-of-Session Write (Before Going Offline)
Every time an agent or sub-agent wakes up, completes a task, and prepares to go offline, it **must** write a Markdown session file (`YYYY-MM-DD-HHMM-session-log.md`) containing:

1. **Session Metadata:** Agent/sub-agent name, parent agent, start/end time (America/Detroit ET), host(s) touched, and task goal.
2. **Activity Log:** Concrete actions completed, files written/committed (paths + commit hashes), verified metrics, blockers hit, and open next steps.
3. **Reflection — How to Work with the System:** Practical lessons learned about the hosts, Git trees, disk ceilings, iCloud safety rules, Tailscale/SSH, Ollama/local models, or tooling quirks so future sessions avoid repeating mistakes.
4. **Reflection — How to Work with Edgar:** Standing preferences, communication norms, priority ordering, approval gates, and working style takeaways so every future session aligns faster with Edgar.

## 3. Continuous Improvement Loop
- **Before starting work:** Read the latest `reflections-system.md`, `reflections-edgar.md`, and most recent session log in your subfolder (and parent folder) to inherit prior lessons.
- **Before going offline:** Write your session `.md` file and append any durable new lessons to `reflections-system.md` and `reflections-edgar.md`.
- **Publishing:** Commit write-forward to the Git tree, push to GitHub, and mirror to all active devices and apps (without recursive iCloud/Desktop scans and without exposing secrets).

## 4. Hard Safety Rules (Still Bind Every Session)
- Never delete files without Edgar's explicit approval.
- Never recursively scan iCloud Drive, `~/Library/Mobile Documents`, `~/Desktop`, or `Desktop - Edgar's ...`.
- Never kill or disturb non-Grok Bot sessions (Ollama, Codex tmux, Mini `ollama-tandem`, `launchd` services).
- Never force-push, `reset --hard`, rebase, amend, or print secrets/tokens.
