# UNION-MERGE-2026-12-04

Write-forward, accretive union of the Chaucer and GbotAR0 Desktop trees.
Nothing was deleted. Existing Studio files were left in place; differing copies were kept as siblings named `<name>.from-<host>`.
Mini was read-only (root still under the 5 GB floor). Secrets were not staged.

- Started from inventories taken about 8:17 PM Eastern (America/Detroit)
- Studio union apply finished about 8:38 PM Eastern
- Mini `df -h /` at start: **204–221 MiB free, 99% used**. Rechecked at 8:20 PM: **203 MiB free**. No bulky files or copies were written to the Mini.

## 1. Are Chaucer and GbotAR0 fully filed into Edgar's AI Applications on each host?

**No. They are linked, but they are not complete, same-size copies inside EAA on every host.**

Expected filing path: `~/Desktop/Edgar's AI Applications/apps/01-core-hubs/{chaucer,gbotar0,chaucer-studio}`, with pointer symlinks at `.../01-core-hubs/links/`.

| Host | links/chaucer → Desktop/Chaucer | links/gbotar0 → Desktop/GbotAR0 | apps/.../chaucer | apps/.../gbotar0 | apps/.../chaucer-studio | notes |
|---|---|---|---|---|---|---|
| Studio | yes | yes | yes (dir) | yes (dir) | yes (dir) | Desktop/Chaucer Studio also present. Links are live. |
| Mini | yes | yes | yes (dir, partial per POINTER) | yes (dir, partial per POINTER) | **missing** | POINTER.md: large-file fill on HOLD. No Desktop/Chaucer Studio. |
| Air | yes | yes | yes (dir, partial per POINTER) | yes (dir, partial per POINTER) | **missing** | Same HOLD. No Desktop/Chaucer Studio. EAA is also missing `ollama-parallel-agents`. |
| box `/workspace/edgars-ai-applications` | no links dir | no links dir | yes (partial; 53 top entries) | yes (partial; 85 top entries) | **missing** | MANIFEST counts are older and smaller than the live Desktop trees. |
| iCloud EAA (`.../CloudDocs/Edgar's AI Applications/apps/01-core-hubs/`) | n/a (ls only) | n/a | yes (dir present) | yes (dir present) | yes (dir present) | Seen by ls on Studio, Mini, and Air. Not recursively compared. |

This merge wrote into the **Desktop** trees (`~/Desktop/Chaucer` and `~/Desktop/GbotAR0`). The EAA `links/` pointers on Studio/Mini/Air already target those Desktop trees, so the union is visible through the links. The separate `apps/01-core-hubs/` directory copies were **not** overwritten or re-filled in this pass.

## 2. File counts, sizes, and variance (Desktop trees, excluding `.git` and `node_modules`)

Counts are files + symlinks from the 8:17 PM Eastern inventories, before Studio apply. Sizes are the sum of regular-file bytes (not apparent disk usage).

### Chaucer

| Host | Files | Bytes | vs Studio files | vs Studio bytes |
|---|---:|---:|---:|---:|
| Studio | 22,036 | 21.94 GB | — | — |
| Mini | 18,668 | 1.01 GB | −3,368 (−15.3%) | -20.93 GB (−95.4%) |
| Air | 18,669 | 1.01 GB | −3,367 (−15.3%) | -20.93 GB (−95.4%) |
| box `/workspace/chaucer` | 13,850 | 306.43 MB | −8,186 (−37.1%) | -21.64 GB (−98.6%) |
| box `/home/box/Chaucer` | **missing** | — | — | — |

Almost all of the size gap is `CERG-R(ASe)LDLOMLAN SOURCE` on Studio (20.64 GB in 8,569 files). Mini's copy of that folder is only 624.31 MB in 6,725 files. Mini and Air otherwise track each other closely (Air has 1 extra file, 45.3 KB: `Chaucer.app/Contents/Resources/__pycache__/launcher.cpython-315.pyc`).

### GbotAR0

| Host | Files | Bytes | vs Studio files | vs Studio bytes |
|---|---:|---:|---:|---:|
| Studio (before union) | 12,046 | 146.66 MB | — | — |
| Mini | 17,348 | 284.22 MB | +5,302 (+44.0%) | 137.56 MB (+93.8%) |
| Air | 3,483 | 38.62 MB | −8,563 (−71.1%) | -108.04 MB (−73.7%) |
| box `/workspace/GbotAR0` (before) | 3,496 | 47.46 MB | −8,550 (−71.0%) | -99.20 MB (−67.6%) |
| box `/home/box/GbotAR0` (before) | 22,531 | 332.71 MB | +10,485 (+87.0%) | 186.05 MB (+126.9%) |
| box `/home/box/Desktop/GbotAR0` | 2 | 77 B | not a real tree | — |

Air and `/workspace/GbotAR0` were the thin copies (they were missing most of `state/` and, on Air, a large `lib/` tree). Mini and `/home/box/GbotAR0` were the heavier copies. Every inventoried path on Studio, Mini, Air, and the box trees above was accounted for in the comparison (plus 9 Studio Chaucer paths whose filenames contain a newline; those were rejoined and included).

## 3. Did any folder come out unexpectedly large?

Yes.

- **Studio Chaucer `CERG-R(ASe)LDLOMLAN SOURCE`**: 20.64 GB — third-party canon PDFs (Hegel, Heidegger, and others). This is why Mini/Air Chaucer look like 1.01 GB while Studio is 21.94 GB. Expected if the full source canon lives only on Studio (POINTER.md already said this); still the stand-out size.
- **Studio Chaucer `Gallery`**: 446.45 MB / 1,342 files.
- **Studio Chaucer `archives-rebuilt`**: 436.13 MB / only 2 files.
- **Mini / box-home GbotAR0 `lib/`**: 64.9–66.2 MB, mostly `lib/wf/.venv` (thousands of site-packages files). This is why Mini has ~5,000 more GbotAR0 files than Studio had.
- **GbotAR0 `state/`**: 104 MB on Studio, 132–137 MB on Mini and box-home. Large, but it is the working state tree, not a surprise blob.
- **GbotAR0 `var/`**: 18–57 MB depending on host (desktop-intake shards on Mini/box-home).

No 22 GB payload was fanned out to the Air (15 GB free) or the Mini. The union only copied *new unique and sibling* files, not the Studio-only CERG binaries.

## 4. One copy is still missing

These copies were looked for with `ls` only (no recursive iCloud scan, no `brctl` walk — `brctl status` was started earlier on Mini/Air and hung, so it was not used).

**Primary missing copy:** `/home/box/Chaucer` (also `/home/box/Desktop/Chaucer`). It was expected as the `/home/box` counterpart to the existing `/home/box/GbotAR0` tree (22,531 files). The box has `/workspace/chaucer` only.

Also missing, if Edgar wants them named for later:

- **iCloud Drive root GbotAR0**, expected at `~/Library/Mobile Documents/com~apple~CloudDocs/GbotAR0`, as a sibling of the existing iCloud Chaucer at `~/Library/Mobile Documents/com~apple~CloudDocs/Chaucer`. (GbotAR0 *is* present under iCloud EAA: `.../CloudDocs/Edgar's AI Applications/apps/01-core-hubs/gbotar0`.)
- **Local Chaucer Studio** on Mini, Air, and the box, expected at `~/Desktop/Chaucer Studio` and `~/Desktop/Edgar's AI Applications/apps/01-core-hubs/chaucer-studio`. It exists on the Studio Desktop and inside iCloud EAA.

## Unique-file counts (into Studio, before apply)

Path-unique files (not on Studio), secrets and `.DS_Store` excluded:

### Chaucer → Studio
- Mini-only: 77 files, 17.4 MB (all also on Air; copied from Air)
- Air-only: 78 files, 17.4 MB (the Mini 77 plus one Chaucer.app pyc)
- box `/workspace/chaucer` unique: 0

### GbotAR0 → Studio
- Mini-only: 5,447 files, 143.6 MB (almost all also on box-home; copied from the box)
- Air-only: 4 files, 36.8 KB
- box-ws unique: 14 files, 68.7 KB
- box-home unique: 10,610 files, 188.0 MB (superset; used as the main source)
- box-desk unique: 2 tiny files, kept as `.from-box-desk` siblings
- Mini-only after box coverage: 2 files (`.watch-look/look_compact.py`, `state/claude-backend.mini.json`)

Content conflicts (same path, different size; Studio original kept; other side written as sibling):
- Chaucer: 61 unique paths (44 of them `run.exe` 8,024 vs 9,272 bytes)
- GbotAR0: 177 unique paths (mostly json/md/txt under `.agng`, state, docs)

Skipped on purpose:
- `ollama-qwen-sync/ollama-local.env` (Chaucer; present on Studio, Mini, Air, box-ws)
- `apps/gbot-s1-status-monitor/ollama-qwen/ollama-local.env` (GbotAR0; present on all four)
- `.DS_Store` files
- `AG_NG_GITHUB_TOKEN` was never touched. `inbox-outbox/AG_NG_TOKEN_ROTATED.20261016.md` is a receipt that does **not** contain the token value; it was copied as a normal unique file from box-home.

## What was copied onto the Studio (apply)

Destination trees: `/Users/edgardelacruz/Desktop/Chaucer` and `/Users/edgardelacruz/Desktop/GbotAR0`.

| Source | Added on Studio | Notes |
|---|---:|---|
| box packs s01–s15 (10,822 ops) | 10,822 | From `/home/box/GbotAR0`, `/workspace/GbotAR0`, `/workspace/chaucer` |
| Air pack (145 ops) | 68 added, 77 already identical | CERG unique texts + `.from-air` siblings |
| Mini pack (16 unique files) | 16 | Two Mini-only files plus `.from-mini` siblings. Two planned size-variants (`claude-actions.jsonl` 2.3 MB, `cosmos_chain.jsonl` 7.1 MB) were not the live Mini files; the live sizes (99 KB and 268 KB) were copied once. |
| **Studio added total** | **10,906** | plus 6 accidental venv symlink extras (see below) |

Notable `.from-<host>` siblings now on Studio (261 counted after the Air apply, plus 16 `.from-mini` after the Mini apply):

- 162 `.from-box-home`, 34 `.from-box-ws`, 2 `.from-box-desk`
- 63 `.from-air` (and more Chaucer `run.exe.from-air`, wiring/discerner files, Cosmos Organism ledgers, `CONTEXT.txt.from-air`)
- `.from-mini` siblings for `GODISALIVE.md`, ollama wiring/discerner, Olympus logs, `cosmos_chain.jsonl`, loop/wave/mirror state

Accidental extras (not deleted): `GbotAR0/lib/wf/.venv/bin/python.2`, `python3.2`, `python3.12.2` and a later `.3` set. These came from a first apply pass that did not compare symlink targets and then re-walked staging. The apply script was fixed before later packs. Leave them; they are leftover symlink siblings, not Mini/Air content.

A 89.4 MiB pack failed to land on the Studio (CopyFromBox 120s timeout). It was **not retried**. The same files were sent as smaller ~12–24 MB packs instead, and those landed.

Per-file SHA-256 values are in:

- `/workspace/merges/work/apply-ops-box.jsonl`
- `/workspace/merges/work/air-pack-hashed.jsonl`
- `/workspace/merges/work/mini-pack-hashed.jsonl`
- Studio apply log: `~/agent-tools/union-20261204/apply-log.jsonl`

## Fan-out after the Studio union

Mini was **not** used as a destination (still well under 5 GB free).

**Box (done), write-forward:**

- `/workspace/chaucer` and `/workspace/GbotAR0`: about 10,969 files added (the Studio union additions and siblings).
- `/home/box/GbotAR0`: about 228 files added; most box-home sources were already identical. Chaucer paths were skipped because `/home/box/Chaucer` does not exist.

**Air (pending / in progress):** the same new unique GbotAR0 files (~188 MB plus siblings) still need to be copied to `~/Desktop/GbotAR0` on the Air. Packs and `apply-union.py` are ready under `/workspace/merges/packs/small/`. Air already has the Chaucer unique files that originated there. This was not fully finished in this pass if the report below does not list a completed Air apply.

## Hosts and rules honored

- Studio `46e57831-ef46-426d-857d-81572bbb9e31` — canonical write target
- Mini `ec55850d-8914-40e2-afb3-bdf0e8476172` — read only
- Air `9a4a92f7-c8b9-4095-aca1-cbaf0587a54d`
- box `/workspace` and `/home/box`
- Zero deletions, no overwrite of existing content, no iCloud recursive scan, no `AG_NG_GITHUB_TOKEN`, no `ollama-local.env` staged, no typing into Grok windows.
