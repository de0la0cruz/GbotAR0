# SOP — Canonical locations for Edgar's AI Applications

Written 2026-12-04 1:46 PM America/Detroit (ET) by GbotAR0 · Relay, from GbotE1's read-only parity audit (`/workspace/edgars-ai-applications-parity-2026-12-04.md`, generated 1:37 PM ET the same day) and a read-only path check on the Mac Studio. Write-forward only. Nothing here is GREEN or LIVE.

## Canonical name

The canonical folder name is **Edgar's AI Applications**, pending Edgar's final word on the name **Edgar's AI Apps**.

- Do not rename the existing Applications folders.
- Do not create a new top-level **Edgar's AI Apps** folder on any Desktop or on the box until Edgar says so.
- If a merge into or out of an **Edgar's AI Apps** folder is later approved, it is a **copy-in with zero deletions**. Existing files stay. Nothing is moved as a substitute for a verified copy, and nothing is overwritten.

On 2026-12-04, `~/Desktop/Edgar's AI Apps` did not exist on the Studio, the Mini, the Air, or the box. iCloud already has a folder of that name; it is not the apps tree (see below).

## One exact path per host

Every agent (GbotAR0, GbotE1, GbotS1, and any other measurer) scores completeness against **these same paths** and the **same 53-app `MANIFEST.json`**. Do not invent a second folder, a shortened name, or a different manifest for the count.

| Host | Canonical path |
|---|---|
| Box (Linux) | `/workspace/edgars-ai-applications` |
| Mac Studio (`46e57831-ef46-426d-857d-81572bbb9e31`) | `~/Desktop/Edgar's AI Applications` → `/Users/edgardelacruz/Desktop/Edgar's AI Applications` |
| Mac Mini (`ec55850d-8914-40e2-afb3-bdf0e8476172`) | `~/Desktop/Edgar's AI Applications` → `/Users/edgardelacruz/Desktop/Edgar's AI Applications` |
| MacBook Air (`9a4a92f7-c8b9-4095-aca1-cbaf0587a54d`) | `~/Desktop/Edgar's AI Applications` → `/Users/edgardelacruz/Desktop/Edgar's AI Applications` |
| iCloud Drive (each Mac's local view of the same Drive) | Finder: `iCloud Drive/Edgar's AI Applications`. Filesystem: `~/Library/Mobile Documents/com~apple~CloudDocs/Edgar's AI Applications` → `/Users/edgardelacruz/Library/Mobile Documents/com~apple~CloudDocs/Edgar's AI Applications` |

The iCloud path is the Drive folder itself, not a Desktop alias. The box has no iCloud Drive copy of this tree; its canonical tree is the `/workspace` path above.

## iCloud name that is not canonical

iCloud also has **Edgar's AI Apps** at `~/Library/Mobile Documents/com~apple~CloudDocs/Edgar's AI Apps` (`/Users/edgardelacruz/Library/Mobile Documents/com~apple~CloudDocs/Edgar's AI Apps`). As of the 2026-12-04 audit it holds only an `AGNG2` folder (442 files, 5.4 MB) on the Studio, Air, and Mini views. It is not the apps tree and is not a second place to measure the 53-app manifest. Leave it in place. Any later merge is a copy-in with zero deletions, and only after Edgar's word on the name.

## The 53-app manifest (shared measuring stick)

- File: `MANIFEST.json` at the root of the canonical Applications folder.
- Measuring copy: the 53-app manifest last updated 2026-12-04 02:04 (host=air), 37,885 bytes, identical on the Studio, Air, and Mini Desktop copies at audit time.
- The box still had an older 44-app manifest (updated 2026-12-03 22:15). Completeness on every host, including the box, is still scored against the **53-app** list, not the box's older file.
- A row is **complete** only when that host's copy has at least 98% of the maximum file count **and** 98% of the maximum bytes seen for that app across box, Studio, Air, Mini, and iCloud. Present-but-below is **partial**. No folder, or zero files, is **missing**.
- Private or medical folders are skipped by name and are never walked.

Until Edgar chooses otherwise, do not point agents at two different Applications folders, and do not mix the iCloud **Edgar's AI Apps** tree into the completeness count.
