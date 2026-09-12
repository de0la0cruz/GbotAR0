# SOP — HOLDs SoT

**DO NOW:** Edit `state/HOLDS.json` in the same beat as the Owner chat decision. Then `gbotar0 measure`.  
**REFER:** `state/HOLDS.json` · `state/HOLDS.md` (render) · `lib/measure/holds.py`

1. Measure reads **JSON only**. Markdown is a render (`write_holds_md`).
2. Probe `holds` arrays reference HOLD **ids** (e.g. `generate_post_056`), not prose that bitrots.
3. `holds_applied` on a sector row is the **effective** set after `status` / `except` / `effective: false`.
4. Scoped exception example: GENERATE after 056 is `status: scoped` / `effective: false` for CERG-R(ASe)LDLOMLAN critical-path 057+ (Owner 2026-09-02). Predicate `generate_hold` = `SCOPED_LIFT`.
5. Path-1 / `validator_start` remains binding. Tower does not lift HOLDs, stamp LIVE, or remint.
6. Relay/OSE may chase the SoT edit; measure cannot invent a lift from chat text.
