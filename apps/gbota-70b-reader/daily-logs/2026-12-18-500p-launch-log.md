# GbotA-70b-Reader — Final 500-page pass launch log — Friday 2026-12-18

Task: off-Studio final 500-page summary pass of Edgar's combined memory bundle (GAR-196).
All times America/Detroit (ET).

## Timeline
- 09:07 ET — Inspected box mirror `/workspace/GbotAR0/Chaucer/70b-reading-2026-12-16.md` (2,713,669 B, 425,845 words, 786 chunk readings F01_C001..F57_C001 across 57 source files, sha256 63e9c1be…a3e5) and `grok-reread/` (grok_reread.py invocation: `~/.grok/bin/grok --prompt-file … --system-prompt … --verbatim --max-turns 1 --disable-web-search --no-subagents --no-memory --output-format plain --cwd work`, stdin /dev/null).
- 09:08 ET — Mac mini (ec55850d…) checked read-only: `api/tags` lists gemma4:12b and qwen2.5-coder:7b; `ollama ps` shows gemma4:12b loaded, 100% GPU, context 4096, UNTIL Forever. Mini `ollama serve` (PID 16703) listens on 127.0.0.1:11434 only; from the box, http://edgars-mac-mini.tail9ff217.ts.net:11434 returns 403. So the backward worker runs ON the Mini, self-contained.
- 09:08 ET — Small non-intrusive probe on Mini gemma4:12b (think off, keep_alive -1): 127 tokens in ~8 s, context stayed 4096 (no reload).
- 09:09 ET — Created `/workspace/GbotAR0/Chaucer/final-500p-pass/` and ran `build_sections.py`: **50 sections** S001..S050, split only at chunk boundaries, balanced by words (8,210–8,810 source words each, avg 8,516). Target 3,500 words/section (~175,000 total; 150k–200k ≈ 500 pages).
- 09:09 ET — Wrote `run_grok_forward.py`, `run_mini_backward.py`, `assemble.py`, `status.py`, `manifest.json`.
- 09:10 ET — Transferred manifest + S026..S050 + `run_mini_backward.py` to Mini `~/relay-work/final-500p-mini-out/` via the Mini machine shell (base64 slices; sha256 verified 83033800717fd878b397f0828ed812248e5136845443078c37a009032db8c52e).
- 09:10:06 ET — Started box forward runner detached: PID **896982** (`nohup python3 run_grok_forward.py … < /dev/null &`), range S001..S025.
- 09:10:14 ET — Started Mini backward worker detached: PID **19312**, range S050..S026.
- 09:15:15 ET — Forward S001 done: 5,216 words, 308 s.
- 09:20:03 ET — Forward S002 done: 4,614 words, 289 s. S003 in progress.
- 09:20:18 ET — Backward S050 done on Mini: 3,569 words, 8 windows, ~604 s.
- 09:21 ET — Staged Mini S050.md/.json into box `mini-out/` (sha256 verified ed875259…30bd / 82a23a8e…b805).
- 09:22 ET — Both runners verified active; this log written.

## Layout (`/workspace/GbotAR0/Chaucer/final-500p-pass/`)
- `sections/S001.md..S050.md` — inputs
- `out/SNNN.md` (+ .json) — forward outputs (and staged backward outputs at assembly)
- `mini-out/` — staged copies of Mini backward outputs
- `manifest.json` — sections, source chunk/line ranges, source files, target words, assignment
- `run_grok_forward.py` — forward runner (resumable: skips non-empty out/SNNN.md; lock file; 3 tries with backoff; redacts secrets and child name like run70b.py). `--all` makes it cover S001..S050 as fallback.
- `run_mini_backward.py` — Mini backward worker (copy on Mini)
- `assemble.py` — stitches out/S*.md in order into `COMBINED-500P-SUMMARY-2026-12-18.md`; refuses unless all 50 exist (`--force` for partial)
- `status.py`, `sync_mini_out.md`, `logs/forward.log`

## Split
Fixed disjoint halves: forward S001..S025 (box Grok Build TUI), backward S050..S026 (Mini gemma4:12b). The Mini cannot see the box `out/`, so a dynamic meeting point was not possible; fixed halves avoid overlap and duplicate work.

## Mini context constraint
Mini gemma4:12b is loaded with context 4096. Raising it would reload the model, which is not allowed, so each ~8.5k-word section is processed as consecutive windows of whole chunk readings (~1,250 words each, 8–10 windows) and the window syntheses are joined in order. Several windows stop at the num_predict cap (done_reason "length"), so some window endings are cut mid-list; sections still land near target (S050 = 3,569 words). Worth a review pass at assembly.

## Progress at 09:22 ET
- Forward: 2/25 (S001, S002); ~299 s/section → 23 left ≈ 1 h 55 m → forward done ≈ 11:15 AM ET.
- Backward: 1/25 (S050); ~604 s/section → 24 left ≈ 4 h 0 m → backward done ≈ 1:20 PM ET.
- Then: sync Mini outputs to box `mini-out/`, run `assemble.py`.

## Guardrails observed
- No load on Mac Studio (not contacted in this launch).
- Zero deletes anywhere.
- Mini `ollama serve`, gemma4:12b, Codex ollama-tandem, tmux, launchd untouched; no model load/unload/reload.
- No recursive scans of iCloud Drive or ~/Desktop.
- Box disk 4.6 GiB free (noted only).
