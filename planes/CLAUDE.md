@AGENTS.md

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

## WAVE PROTOCOL (always apply)

When a wave mode is invoked, read `agent/protocol/CONTRACT.addendum.md`, then
`agent/PATH.INTENT.md`, `agent/PATH.LIVE.md`, `agent/WAVE.md`, and
`agent/SOURCE.INDEX.md`. A successor without its WAVE, LANE, WORK ORDER, and
GATE PREDICATE is illegal. Never rewrite `PATH.LIVE.md` history or invent a
sector/addendum; write broadcasts only to `agent/broadcasts/`.

---

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- For codebase questions, first run `graphify query "<question>"` when graphify-out/graph.json exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).

@WORKFLOWS/METHOD_OVERLAYS/agng-six-agent-synchrony-v1.0.0/CONTRACT.md
@WORKFLOWS/agng-sector12-regex-astsp-sse-v1.0.0/AGENTS_READ_FIRST.md
@WORKFLOWS/agng-sector12-5-air-aen-publication-ring-v1.0.0/AGENTS_READ_FIRST.md

## Proof-Carrying Rhizome — 48 aphorisms (RULING OPERATIVELY)

`docs/operations/continuity/authority/AGNG_PROOF_CARRYING_RHIZOME_48_APHORISMS.v1.md`
(`75139a845913d25d…`, 15,557 B) · verbatim source `…v1.txt` (`22b8644ea90fe68c…`, 3,778 B).

Owner-issued 2026-08-30, canonical for all twenty lanes on Mini **and** Air. Interpretive only:
it fixes how existing gates are read and grants no authority, lifts no HOLD, and authorizes no
effect. Where an aphorism and a gate appear to conflict, the gate binds. Its duties A-1…H-48 are
the checkable form; the CANONICAL SEARCH ROUTE below is E-17 and V-31 in operational detail.

## Constitutional provider triad

This `CLAUDE.md` is the Claude-native constitution. Peers (same duty, provider deltas):

- `CODEX.md` — Codex / **M-C0** family
- `GROK.md` — Grok / **M-G0** family

## Mini-root agentic Computer Use (Claude / M-A0 lead; triad co-equal)

Project-lead roots: use outcome-driven Plan Mode prompts and persistent Computer Use rules. **M-A0** is the Claude architect / board-sink lead under that triad.

- SOP: `docs/operations/sector-sops/S11_MINI_ROOT_AGENTIC_COMPUTER_USE_PROMPTS.SOP.v1.md`
- Rules (Claude): `docs/operations/sector-sops/MINI_ROOT_CLAUDE_COMPUTER_USE_RULES.v1.md`
- Peers: `MINI_ROOT_CODEX_COMPUTER_USE_RULES.v1.md` · `MINI_ROOT_GROK_COMPUTER_USE_RULES.v1.md`
- Renderer: `scripts/mini-root-agentic/render_prompt.py --root M-A0 …`
- Adoption pointer: `.context/a0/MINI_ROOT_AGENTIC_CU_ADOPTION.LATEST.md`

Never prescribe click recipes. Demand finished state, Plan Mode, empirical screenshots under `./artifacts/visual_logs/<UTC>/`, and create-once receipts. HOLDs bind. Decoy `A13C28C4` is not M-A0.

## CANONICAL SEARCH ROUTE — run before believing any result

Twelve false findings were produced in one morning (2026-08-28). **Every one was correct bytes
read under the wrong frame, scope, subject, or anchor.** None was a reasoning error. A search
that returns nothing is not evidence until it passes all five:

1. **POSITIVE CONTROL.** Before believing a zero, run the same search for something you *know*
   exists. `B2_H2 0, S125 0, control P4_ADMISSION 90` — the control is what makes the zeros real.
2. **FRAME.** Time is UTC-or-local. Sort is numeric-or-lexicographic. Unicode is NFC-or-NFD.
   Name the frame or the number is meaningless.
3. **SCOPE.** Search the **destination**, not the author. A delivered artifact lives where the
   sender put it, not in the sender's own sink.
4. **SUBJECT.** A name is not a measurement. The same digest can belong to two different
   subjects. Count the contents.
5. **ANCHOR.** Cut on the **triggering event's** timestamp, never on your own publication time.
   A lane answers the Owner, not your paperwork.

### Mechanics that caused real failures — use the right-hand column

| Never | Always | Failure it caused |
|---|---|---|
| `glob.glob()` | `os.walk` / `find` | glob silently skips `.context/`, `.agng/` — most of this repo |
| `sorted()` on versions | parse `(major,minor,patch)` | `v1.0.9` sorted above `v1.0.12` |
| `stat -t %...Z` | `stat -f%m` epoch, then convert | prints **local** time with a fake `Z` — 4h error |
| `find -newermt <UTC>` | convert to local first | cutoffs landed in the future; all zeros |
| inline `ssh` + relative path | script file, first line `cd <repo> \|\| exit 1` | 5 commands silently ran in `$HOME` |
| grep a guessed symbol | read the emitter first | grepped `writeFile` where code uses `atomicWrite` |
| bare number as key (`82`) | the semantic key (`aphorism`) | `82` matched digests → 1571 false hits |

### Reporting rule

Every number carries its **scope** and its **method**. "15 files" is not a fact; "15 paths under
`.agng/state` by content scan, all file types" is. When two lanes disagree, enumerate the paths
and diff them — never re-derive and never argue counts.
