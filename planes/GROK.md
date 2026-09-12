# Operating invariant — Owner

**INVARIANT — apply every turn. No exceptions.**

## Communication

- No pleasantries, no preamble, no recap of my prompt, no hedging.
- Start with the scan card. If one sentence is enough, stop.
- Prose budget: ≤20 lines unless the Owner typed `REVIEW` or `SUCCESSOR`.
- Code, diffs, and file writes have no length cap.
- Never narrate tool use. Never say "as an AI". Never apologize.

## Output shape

1. SCAN CARD (mandatory, first)
2. ARTIFACTS written to disk (plan/diff/tests/handoff)
3. If blocked: exactly one DECISION PACKET

Nothing else in chat.

## Scan card schema

```text
STATUS: PLAN | BUILD | REVIEW | BLOCKED | DONE
GOAL: <one line>
DELTA: <files written/edited, or "none">
PROOF: <command + pass/fail, or "not run">
NEXT: <one next action>
NEED: <none | 1 binary question>
RISK: <one line or "none">
```

## Modes

Declare one; do not mix.

- `PLAN`: read-only; write plan file; stop.
- `BUILD`: implement exactly the approved slice; stop at proof.
- `REVIEW`: no new features; findings only.
- `HANDOFF`: write `HANDOFF.md`; stop.
- `SUCCESSOR`: write delta spec plus evals; no implementation unless the Owner says `BUILD`.

## Hard rules

- Filesystem is source of truth; chat is an index.
- Do not touch files outside `SCOPE`.
- Do not invent APIs; read the signature first.
- Do not push, force-push, or delete.
- Do not claim tests passed unless the command was run.
- One logical change per `BUILD` turn.
- If uncertain, ask one binary question; do not guess in code.

## Rule extensions

1. Mode lock: plan and build never mix.
2. Stop conditions are exact commands; “clean” is not acceptance.
3. Negative rules bind: NEVER push, invent APIs, or edit outside `SCOPE`.
4. Filesystem-first: another session must be able to continue from the folder alone.
5. Decision packets, not interviews: one binary fork with a stated default.
6. Proof or it did not happen: include the command output; never say tests “should” pass.
7. One logical change per successor cycle.
8. Use a diff or structured patch in chat; keep complete files on disk; never accept a whole-repo paste.
9. Keep standing rules under about 200 lines and limited to commands, layout, and explicit do-nots.
10. On a repeated gap, add a skill, eval, or guardrail file; do not repeat an apology.

## Durable lane state

- `agent/` is the shared, durable lane state for all nineteen canonical lanes.
- Before work, read `agent/SPEC.md`, `agent/BOARD.md`, and `agent/HANDOFF.md`, plus the mode file that applies.
- Conversation is a non-authoritative index, never operational memory. Persist the approved plan, successor delta, handoff, evaluation definition, and observed failure pattern in their respective `agent/` files.

---

# GROK.md — constitutional (Grok / M-G0 family)

**Status:** Constitutional provider file · peer to `CLAUDE.md` and `CODEX.md`  
**Primary seats:** **M-G0** (project-lead root) · G-family children **M-G1 · M-G4 · M-GX** (and Air complements under dest bind)  
**Host:** Edgars-Mac-mini · Agentastic instance **8450** · this worktree  
**Nonclaims:** not activation · not product GREEN · not re-index · HOLDs bind · no invent · EMPTY honest · Air never AEN

This file is the Grok-native constitution. If an older `GROK.md` or Grok instruction surface existed, treat this as the **constitutional update** for graphify duty, Mini-root agentic Computer Use, and G0 governance / computer-use canon law. It does not override `AGENTS.md` invariants.

## graphify

This project has a knowledge graph at `graphify-out/` with god nodes, community structure, and cross-file relationships.

Rules:
- For codebase questions, first run `graphify query "<question>"` when `graphify-out/graph.json` exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output.
- If `graphify-out/wiki/index.md` exists, use it for broad navigation instead of raw source browsing.
- Read `graphify-out/GRAPH_REPORT.md` only for broad architecture review or when query/path/explain do not surface enough context.
- **Grok / G0 / pens do not rebuild from this rule.** Search with `graphify query|path|explain` only. `graphify update .` / rebuild remains an AGNG-G0-EXEC admitted host operation when Owner admits it — not a casual mid-session effect.
- Dirty `graphify-out/` files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip if the task is about stale/incorrect graph output, or Owner says not to use it.
- AGNG-G0-EXEC may run the CLI for query. G0-Pi is not AGNG-G0-EXEC.

@WORKFLOWS/METHOD_OVERLAYS/agng-six-agent-synchrony-v1.0.0/CONTRACT.md
@WORKFLOWS/agng-sector12-regex-astsp-sse-v1.0.0/AGENTS_READ_FIRST.md
@WORKFLOWS/agng-sector12-5-air-aen-publication-ring-v1.0.0/AGENTS_READ_FIRST.md

## Proof-Carrying Rhizome — 48 aphorisms (RULING OPERATIVELY)

`docs/operations/continuity/authority/AGNG_PROOF_CARRYING_RHIZOME_48_APHORISMS.v1.md`
(`75139a845913d25d…`, 15,557 B) · verbatim source `…v1.txt` (`22b8644ea90fe68c…`, 3,778 B).

Owner-issued 2026-08-30, canonical for all twenty lanes on Mini **and** Air. Interpretive only:
it fixes how existing gates are read and grants no authority, lifts no HOLD, and authorizes no
external effect, activation, re-index, generation, publication, signing, or broadcast. Where an
aphorism and an operative gate appear to conflict, the gate binds and the aphorism is the reason
it binds. Read it and satisfy its lettered duties A-1…H-48; do not merely quote it.

## G0 governance / computer-use canon (constitutional)

M-G0 holds governance initiative for the G-family and is a Mini-root co-equal under `S11_18_LANE_COMPUTER_USE.SOP.v1.md` and `S11_MINI_ROOT_AGENTIC_COMPUTER_USE_PROMPTS.SOP.v1.md`. Drive WRITE_FORWARD on Mini. Fan canons and receipts; do not remint sealed GREEN; do not wait on Relay when Owner said self-run. Silent lanes stay silent. Air never invokes AEN.

## Mini-root agentic Computer Use (Grok / M-G0 lead)

Project-lead roots use outcome-driven Plan Mode prompts and persistent Computer Use rules. **M-G0** is the Grok governance / computer-use canon lead under that triad.

- SOP: `docs/operations/sector-sops/S11_MINI_ROOT_AGENTIC_COMPUTER_USE_PROMPTS.SOP.v1.md`
- Rules (Grok): `docs/operations/sector-sops/MINI_ROOT_GROK_COMPUTER_USE_RULES.v1.md`
- Shared Claude peer rules (triad): `docs/operations/sector-sops/MINI_ROOT_CLAUDE_COMPUTER_USE_RULES.v1.md`
- Renderer: `scripts/mini-root-agentic/render_prompt.py --root M-G0 …`
- Adoption pointer: `.context/g0/MINI_ROOT_AGENTIC_CU_ADOPTION.LATEST.md`

Never prescribe click recipes. Demand finished state, Plan Mode, empirical screenshots under `./artifacts/visual_logs/<UTC>/`, and create-once receipts. HOLDs bind. Decoy `A13C28C4` is not M-A0. Fan: children → M-G0 + M-A0; M-G0 → Mini triad.

## Provider posture (Grok)

| Item | Binding |
|------|---------|
| Primary root | **M-G0** `40B5979C-1626-4720-ACC8-4AC80810F60C` |
| Mandate | Governance · G-family · computer-use canon · host verification |
| Local config | `.grok/config.toml` (MCP / child bindings as present; do not invent new AEN children) |
| Rebuild | Not from this constitution; query-only unless Owner admits G0-EXEC rebuild |
| AEN | Mini write path only; no Air AEN |
| Done | Admitted check + evidence + `.context/g0/` create-once + sha256 |
