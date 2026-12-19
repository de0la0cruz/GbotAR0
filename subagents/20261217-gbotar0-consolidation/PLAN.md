# PLAN — GbotAR0 consolidated package (box side), 2026-12-17

## Status: STOPPED after inventory + plan
Edgar's 10:13 ET scope update says: if the included content is over 10 GB, stop after the inventory and plan and report back. It is far over.

## Numbers
| Item | Size |
|---|---:|
| Disk /dev/vdb (holds /workspace and /home/box) | 125G, 107G used, **12G free** |
| Usable before the 1.5 GB floor | ~10.5 GB |
| Included Edgar content (docs, code, SOPs, skills, memory, context, transcripts, media, data) | **76.6 GiB** on disk, 798,542 unique files (73.5 GiB apparent) |
| Of which files >= 1 MB | 66.0 GiB; exact duplicate copies among them: **16.1 GiB**; unique by content 49.9 GiB |
| Excluded rebuildable (Ollama models, caches, node_modules, venvs, browser profiles) | 31.0 GiB |
| Excluded credentials (always) | ~11 MB matched; confirmed credential files ~1 MB, see credentials_excluded_CONFIRMED.txt |
| Compressibility | Poor: 24.7 GiB .mp4, 3.1 GiB .jpg, 1.8 GiB .png, ~13 GiB tgz/tar/zip already compressed. Expect the archive to be roughly 90%+ of input. |

Even after removing exact duplicates (~57 GiB) the full content cannot fit on the box, staged or archived. Staging a copy is impossible; only streaming straight off the box works.

## Largest included areas
voice-memo-posts 8.7G, mirrors 5.8G, sand-data (agent stores/transcripts) 4.5G, pornotheology-dead 4.0G, regex 3.7G, edgars-ai-applications 2.5G, rhizome-youtube 2.3G, handoff 2.1G, bluesky-xpost 2.0G, Co-Parenting Aide 2.0G, ig-edgar-catchup 1.8G, milestones 1.8G, cpa-shards45 1.8G (+ Co-Parenting-Aide-mirror-full.tgz 1.8G), fotos-fam-app 1.7G, bunuel-mission 1.7G, .local 1.7G, chaucer 1.6G. Full table: INVENTORY.md.

## Smaller scopes that fit (for Edgar to choose)
- **Context/memory/skills/SOPs only (the original 10:13 request):** /workspace/GbotAR0, /home/box/GbotAR0, the 11 skills in agent-data/workflows, profile/settings, handover-20261216, relay*, sop-* folders, Chaucer trees. Roughly 3.0 GB uncompressed, mostly text, so the .tar.gz should be well under 1.5 GB. Fits with the floor held.
- **All text/docs/code box-wide** (.md .txt .json .jsonl .yaml .tsv .csv .py .sh .js .ts .toml .html): 10.0 GiB uncompressed, 461,853 files. Compresses maybe 3-5x, so probably 2-4 GB archived; would need a test pass.
- **Everything included (76.6 GiB):** only by streaming parts directly to the Mac Studio over the existing connection (tar | split, each part <= 4 GB, written on the Studio, never stored on the box), then sha256 per part. Needs Edgar's OK, and the Mac copy is on hold anyway.

## Proposed package layout (when approved)
GbotAR0-consolidated-20261217/GbotAR0/ with paths preserved under box-workspace/... and box-home/...; sections context/, memory/, skills/ (workflows + versions/), sops/, profile/ (profile.json, settings.json copies), subagents/20261217-gbotar0-consolidation/ (this folder), INDEX.md, MANIFEST.tsv (path, bytes, sha256, source, included/excluded reason). Excluded items are listed in MANIFEST with reason.

## Rules kept
Copy only; nothing deleted or moved; no git operations; grok re-read runner untouched; no secret values printed; nothing copied to any Mac.
