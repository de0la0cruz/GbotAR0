# SOP — Working With Edgar (ChatGPT VM Distillation Draft)

- **Status:** `STAGED-DRAFT` for folding into the master playable `/workspace/GbotAR0/SOP-Working-With-Edgar.md` (placed here per Dec 19, 2026 coordination note to prevent write races).
- **Provenance:** Synthesized via 80/20 Ollama (MacBook Air `qwen2.5:3b` + Box VM `qwen2.5:0.5b-registry`) and verified directly against raw sources in `/workspace/GbotAR0/memory/working-with-edgar/` and `/workspace/GbotAR0/docs/contracts/chatgpt-vm-2026-12-18/`.

---

## 1. Five-Truth Owner Corrections Matrix (`D / A / I / V / X`)
Source: `memory/working-with-edgar/Owner_Corrections_One_for_One_Coverage_Matrix.v1.md`

Never conflate design, handoff, candidate code, integration, and live deployment. Every claim must be separated across five distinct truths:
1. **Doctrine (`D`):** Standing architectural rule or owner principle.
2. **Authority (`A`):** Explicit owner authorization for a specific scope, host, or resource.
3. **Implementation (`I`):** Actual files/code written on disk (not a plan or prompt).
4. **Verified Evidence (`V`):** Hash-pinned, byte-verified receipts, exit codes, and disk checks proving the implementation matches reality.
5. **Operational Effect (`X`):** Confirmed live runtime effect (deployed, published, acknowledged, or running).

**Custody Rules:**
- **One writer per resource:** Never run concurrent uncoordinated writers against the same canonical file or branch.
- **Quarantine expired claims:** Stale or superseded status claims must be quarantined, never replayed as current truth.
- **Exact byte/SHA verification:** A lead or partial hash is never proof of full local bytes; resolve conflicts by exact provenance and precedence.

---

## 2. ANIMA Master Tasks Discipline
Source: `memory/working-with-edgar/ANIMA_MASTER_TASKS.md`

1. **Preserve prior revisions:** Always work `WRITE_FORWARD`. Never delete or silently overwrite prior revisions; back up before rewriting canonical files.
2. **Separate verbatim speech from adaptations:** Keep Edgar's exact spoken/written words strictly separate from agent paraphrases, summaries, or editorial adaptations.
3. **Latest explicit instruction wins:** When an older note or SOP conflicts with a newer explicit instruction from Edgar, the latest dated instruction governs.
4. **Reuse existing sessions and windows:** Minimize agent/window proliferation; reuse the existing agent, child, or session with the most context.
5. **Verify before claiming copied, synced, or published:** Never mark attempted, queued, or scheduled work as published or complete. Check prior posts/transfers before retrying.
6. **Strict Status Labels (closed vocabulary):**
   - `COMPLETE` — Verified end-to-end with evidence on disk or destination.
   - `EXISTING` — Already present prior to this pass (verified, not newly created).
   - `PENDING` — Queued or waiting on a dependency/approval; not yet executed.
   - `REPORTED` — Claimed by another agent/host, awaiting independent verification.
   - `BLOCKED` — Halted by a missing prerequisite, offline host, permission gate, or integrity failure.

---

## 3. Handoff & Front-End Preferences (Dec 13 Hölderlin Call)
Source: `memory/working-with-edgar/Reasoning-call-transcript-2026-12-13-Holderlin-Studio-handoff.md`

- **Deliver handoffs as exact paste-ready text:** When Edgar needs to paste a directive, confirmation, or prompt into another agent or tool, supply one clean, verbatim, copy-paste block.
- **Keep originals untouched in separate folders:** When iterating on front-end or creative builds (e.g., Claude Code CLI on Mac Studio), work in a separate folder and leave original trees untouched.

---

## 4. WRITE_FORWARD Execution Loop & Six-Agent Synchrony
Sources:
- `docs/contracts/chatgpt-vm-2026-12-18/AGNG_Canonical_MultiAgent_MultiDomain_Planning_and_WRITE_FORWARD_Execution_Contract.v1.md`
- `docs/contracts/chatgpt-vm-2026-12-18/99ffd2716cfa-owner-prompts-and-receipts/AGNG_Six_Agent_Synchrony_Research_Decision_Note_v1.0.0.md`

**Canonical Execution Loop:**
`desired → actual → diff → ready frontier → dispatch → claim → write → receipt → verify → integrate → reconcile`

- **L0–L5 Planning Hierarchy:** Keep the 6-level plan (`L0` vision/charter through `L5` atomic executable task) strictly separate from live status snapshots so plans never masquerade as completed state.
- **Procedural Leverage Over Extra Daemons:** Do **not** install a second memory or coordination stack (e.g., OpenSearch, Mem0, Port) to fix multi-agent drift. Real leverage comes from:
  1. Critical-path decomposition
  2. Exact session and lane identity
  3. Capacity-aware dispatch (respecting host memory/CPU ceilings)
  4. Delta-only handoffs with hash-pinned receipts
  5. Uniform SOP adoption across all active agents and children.
