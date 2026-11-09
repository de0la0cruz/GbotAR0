# WRITE_FORWARD kernel

The application on the Mac. Grok Bot is the face. Agentastic is the executor.

```
Phone / Desktop  →  Grok Bot (gates only)
Mac (always on)  →  wf drain / wf inject   ← this
                 →  Agentastic `dev`        ← executor
```

Token rule: reason once → write the forwarder → run the forwarder forever.
A healthy day of critical-path motion costs zero Grok Bot tokens.

## Commands

```
wf drain [--unpark]          heartbeat
wf forward <done_id>         one completed node → CP successor
wf inject <wo_id> [--unpark] write packet; unpark only if asked
wf cp                        spine row
wf approve <wo_id>           gated → ready
wf status
wf seed                      pickup contract (WO-PICKUP → WO-NEXT)
```

Default inject/drain does **not** wake Agentastic. `--unpark` is explicit.
Live AG:NG-2 is dirty-unrelated (~18M additions). Unpark will refuse until the tree is a clean packet hop.

## Packet (`{worktree}/.wf/`)

```
WORK_ORDER.md   Goal / Constraints / Acceptance / Artifact refs / Capsule path
capsule.json    PACT — no reasoning
CRITICAL_PATH   wo_id now on the spine
RECEIPT         stored | queued | delivered | read | accepted
LOCK            {owner, token, exp, wo_id}
```

Capsule is the signal. The kernel does not read Agentastic terminals.

## Bot may

`cp_status` · `approve_gate` · compile_forwarder proposal · escalations
(`cas_split`, `cas_missing`, `cp_fork`, `failed`, `incomplete_template`).

Speak only when `escalate` is true. Silence on `noop_*`, `injected`, `blocked`, `cp_idle`, `cas_held`.
Done CP + no successor is `cp_idle` silence (exit 0). Steer continues to `lane-pulse`. Owner marks the next WO. Empty kernel (`cp` null) still escalates once.  
After packet write, Mini may append a WF_PACKET_CITE to the CP lane incoming sink. Cite is glance. Unpark text stays `Execute .wf/WORK_ORDER.md`. stored ≠ injected. incoming ≠ actuator.

Bot must not compose WORK_ORDER.md, loop graph_next, read nine terminals, or sit on the hot path.

## Not this kernel

`lib/writeforward/` — CERG mtime fan-in (`gbotar0 watch`). Different plane.
`lib/router/` — IR inject/send/join. Different plane.

## Heartbeat (do not load until Owner asks)

`config/launchd/com.gbotar0.wf-drain.plist` — `wf drain` every 10 minutes. Do not load until Owner asks.

Face packet: `docs/operations/WRITE_FORWARD.BOT.PACKET.md`.

## Remote MCP (Tailscale Funnel — look only)

Live: `https://edgars-mac-mini.tail9ff217.ts.net/mcp`  
Tools only: `cp_status`, `measure_tree`, `list_ready`, `approve_gate`, `wf_status`.  
Do not expose `inject` / `write_forward` / `run_shell`.  
Bearer: `state/wf/mcp.bearer`. Add in Grok Bot as `relay`. SOP: `WRITE_FORWARD.MCP.md`.
