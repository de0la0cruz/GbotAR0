# SOP — Mini inject / Auto-review

- Mini is canonical. MachineId: use ListMachines (Edgars-Mac-mini).
- Dest worktree: `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2`
- Always-approve already correct for Mini desktop.
- Face land is `lane-send` (spool) then `tty-inject` / `write-inject`. `can` first. DEAD → refuse. Do not invent `pbcopy` or bare `dev send`.
- `route send` / `dev send` are buried machinery, not the land path.
- GbotAR0: `gbotar0 lane-send <CARD>` then `gbotar0 land <IR.*>`. Type doors are Owner / Mac. Same `message_id`.
- If send blocked: leave packet on disk; stay on Mini; fix path; do not use Owner as a workaround card.
- Re-resolve pane ids with `dev terminals` before any buried send.
- Prefer ListMachines before Mini Shell when connectivity flaps.
- Flap states (`state/minilink/FLAP.json`): `DISCONNECTED` · `MACHINES_OK` · `CU_FLAPPING` · `COPY_FAIL` · `COPY_OK` · `CU_READY`. ListMachines green ≠ CopyToBox alive.
