# SOP — Edgar's AI Applications: one canonical path per device (and iCloud)

Written 2026-12-04 (America/Detroit) per Edgar, Master Team 2: "Yes, copy then delete only at my word." Write-forward: this file adds a rule; it deletes and moves nothing.

## 1. The one path per place

Every count, parity audit, status board and copy job points at exactly these paths and no others. All were checked to exist on 2026-12-04 by a directory listing on each host.

| Place | Host | Canonical path | Seen at check |
|---|---|---|---|
| Mac Studio | 46e57831 | `~/Desktop/Edgar's AI Applications` (`/Users/edgardelacruz/Desktop/Edgar's AI Applications`) | exists, 15 top-level entries |
| Mac Mini | ec55850d | `~/Desktop/Edgar's AI Applications` | exists, 14 top-level entries |
| MacBook Air | 9a4a92f7 | `~/Desktop/Edgar's AI Applications` | exists, 13 top-level entries |
| Linux box | this box | `/workspace/edgars-ai-applications` (lowercase, hyphenated; the box has no `Desktop`) | exists, 17 top-level entries |
| iCloud Drive | all Macs | `~/Library/Mobile Documents/com~apple~CloudDocs/Edgar's AI Applications` | exists on Studio, Mini and Air, 15 top-level entries |

Notes from the check:
- Common top-level layout on the Macs and iCloud: `00-schematics-and-audit`, `01-core-hubs`, `02-independent-bot-apps`, `03-extraneous-desktop-and-icloud-apps`, `04-centralized-archive-bin`, `apps`, `edgardaiappswebsite`, `ollama-parallel-agents`, `MANIFEST.json`, `README.md`, `POINTER.md`, `make-links.sh`, `run.exe`. Counts differ by host because each host is at a different copy stage; that is what the parity audit measures.
- Not canonical: iCloud `Edgar's AI Apps` exists only as a small folder holding `AGNG2` (one entry). It is not an apps tree and is never counted as one. `~/Desktop/Edgar's AI Apps` does not exist on any Mac or on the box.
- Not canonical: `/workspace/edgars-ai-applications-build` on the box (scratch for rebuilds) and any `GbotAR0` git checkout. A git checkout is not an Edgar's AI Applications tree; do not count it as one.
- Private, family and court folders inside the tree are never walked, sized or copied by a count or a parity job. Skip them by name.

## 2. Counting rule

Counts, percent-complete figures and parity audits use only the five paths above, the same way on every host: whole apps complete out of `MANIFEST.json`, regular files and symlinks only, excluding macOS `._*` and `.DS_Store`. GbotE1's parity audit and GbotS1's status board both use this rule and these paths.

## 3. Copy, unzip, verify, delete only on Edgar's word

Applies to every big folder (galleries, archives, app trees) moved between any two of the five places.

1. **Copy.** Zip the source folder (or copy in place) and copy it to the destination under the canonical path. The original is never touched by this step.
2. **Unzip** at the destination, in a new folder. Never overwrite an existing folder.
3. **Verify.** Compare file count and total bytes, and a SHA-256 for every file (or the manifest of them). Every file must match. Record the result in a short path note left in the app (`PATH-NOTE.md`: source path, destination path, date, counts, verification result).
4. **Report** the verification to Edgar.
5. **Delete only on Edgar's explicit word**, naming the folder. No agent deletes an original on its own judgment, after a passing check, to free space, or because a duplicate exists. Until Edgar says delete, the originals stay where they are.

Merging iCloud into the canonical iCloud folder is also a copy, never a move.

Other standing limits: Mini keeps its 5 GB free-disk floor, so bulky staging is not done on the Mini; no force-push; no reset --hard; no deletions.

## 4. Where this is referenced

- `SOP-AppCreationModusOperandi.md`, addendum dated 2026-12-04.
- Parity and percent counts (GbotE1), status board (GbotS1), copy jobs (GbotAR0) all cite this file.
