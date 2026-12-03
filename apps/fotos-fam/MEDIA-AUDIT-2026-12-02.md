# Fotos - Fam media audit (read-only, 2026-12-02, America/Detroit)

Task GAR-53. READ-ONLY: zero deletions, zero moves, zero zips. Drive move stays gated behind GAR-37 (Gallery upload) and quota verification.

| Host | Path | Files | Bytes | GiB |
|---|---|---|---|---|
| Mac Studio | `~/Desktop/07 Gallery/Family/Fotos - Fam` | 2,768 | 896,936,604 | 0.835 |
| Mac Studio | `~/Desktop/07 Gallery/Family/Fotos - Fam mirror-backups` | 8 | 60,136 | <0.001 |
| Mac Studio | iCloud `~/Library/Mobile Documents/com~apple~CloudDocs/Desktop/Fotos - Fam` | 200 | 25,576,244 | 0.024 |
| Mac Mini | `~/Desktop/07 Gallery/Family/Fotos - Fam` | 2,789 | 897,113,571 | 0.835 |
| Mac Mini | `.../Fotos - Fam mirror-backups` | not present | 0 | 0 |
| Mac Mini | iCloud `.../CloudDocs/Desktop/Fotos - Fam` | 200 | 25,576,244 | 0.024 |
| Mac Mini | 14 SOP Canon Archive snapshots `~/Desktop/06 Library/Canon and SOPs/SOP Canon Archives/<date>/sources/home/Desktop/Fotos - Fam` | 18 each | 25,881 each (362,334 total) | <0.001 |
| MacBook Air | `~/Desktop/07 Gallery/Family/Fotos - Fam` | 2,768 | 896,936,604 | 0.835 |
| MacBook Air | `~/Desktop/07 Gallery/Family/Fotos - Fam mirror-backups` | 8 | 60,136 | <0.001 |
| MacBook Air | iCloud `.../CloudDocs/Desktop/Fotos - Fam` | 200 | 25,579,773 | 0.024 |
| MacBook Air | `~/Downloads/fotosfam-mom26` | 12 | 3,395,684 | 0.003 |
| Linux box | `/home/box/Fotos - Fam` | 2,768 | 896,936,604 | 0.835 |
| Linux box | `/home/box/Fotos - Fam mirror-backups` | 4 | 43,578 | <0.001 |
| Linux box | `/home/box/Fotos-Fam.pre-v2.1.0-20261201T1545ET.tgz` | 1 | 291,417 | <0.001 |
| Linux box | `/workspace/Fotos - Fam` (stub) | 23 | 22,107 | <0.001 |
| Linux box | `/workspace/fotos0927`, `fotos0928`, `fotos0929`, `fotos1005` | 5 / 6 / 5 / 4 | 4,250,862 / 4,838,423 / 4,288,225 / 3,470,642 | 0.016 total |

(The Mini copy is 21 files / 176,967 bytes larger than Studio/Air/box, consistent with it being the live writer.)

Quality / parity checks (box and Studio):
- SHA-256 file manifests of Studio and box `Fotos - Fam` are byte-identical: 2,768 files, manifest digest `836d277e7bf8c9e79c382d227ab56fd4863c58cada9f46e0fc375392601023e5`.
- Composition: 1,479 json, 525 txt, 270 jpg, 124 png, 74 html, 69 md, 46 py, 26 swift. Media (jpg/jpeg/png/heic/mov/mp4) = 415 files, 859,887,664 bytes (0.801 GiB). Largest subtree: `state` 783,057,942 bytes (run history/quarantine), `media` 107,060,666 bytes.
- 8 zero-byte files. 1 of the first 600 image files fails a magic-number check: `state/runs-v2/mom.20261125t10473979080z/quarantine/stefano-raw.jpg` (left in place).
- No `.git` inside `Fotos - Fam` on Studio or box (the tree is not itself a git repo).

Drive fit: the app tree is ~0.835 GiB (0.801 GiB media), far inside the remaining 26 GB Drive headroom (after the 44 GB Gallery offload). Even all four hosts' app copies together total about 3.4 GiB. No zipping is needed on size grounds. Moving remains gated behind GAR-37 and quota verification. Note the Mini/Studio live copies are tens of MB from drifting; take the move snapshot from Studio (canonical) after the gate opens, and re-hash.
