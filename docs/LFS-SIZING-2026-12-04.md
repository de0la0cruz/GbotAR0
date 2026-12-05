# LFS and Git-tree sizing — 4 December 2026

**Measured:** Friday, 4 December 2026, from 8:17 PM to about 8:21 PM, America/Detroit (Eastern Time)  
**Method:** `du -sk` / `du -sh` on specific repository and Desktop folders only. File counts for 50 MiB and 100 MiB thresholds from a walk of those same folders. iCloud Drive and `~/Library/Mobile Documents` were not walked. The Mac Mini was not measured (222 MiB free; read-only, small commands only).  
**Nothing was purchased or enabled.**  
**Companion design:** `docs/LFS-RHIZOME-DESIGN.md`.

Units are **GiB** (2^30 bytes). GitHub bills LFS in **GiB** as well.

---

## 1. Headline totals (unique, Studio canonical, duplicates removed)

These figures count each bulky tree **once**. Copies under `Edgar's AI Applications` of Chaucer, Sapp0, Muse, life-feed, shards, and the materialized REGEX / Chaucer iCloud copies were not added on top of the Desktop originals.

| Measure | Unique GiB | Notes |
|---|---:|---|
| Files at or above **100 MiB** (required LFS payload) | **234.4** | 881 such files in Studio git repos, of which a Chaucer copy and nested caches were de-duplicated; plus 12 files in non-git Desktop / AI Applications folders that are not already inside those repos |
| Files at or above **50 MiB** (includes the 100 MiB set) | **355.3** | For reference, if the threshold is later tightened |
| Unique working set (git trees + Desktop apps + unique AI Applications extras, no duplicate copies) | **470.2** | The amount of space a full accretive copy of the live trees would occupy |
| Raw sum of every Studio git repo as discovered (66 repos, **includes copies and nested trees**) | 481.3 | Do not use this for billing; it double-counts |
| `Edgar's AI Applications` folder as stored on Studio | 156.2 | Mostly copies (Sapp0 49.9, Chaucer copy 22.0, materialized iCloud trees, plus unique extras) |

**Recommended LFS storage to budget for, at the 100 MiB rule plus the whole website:** **234.4 GiB**, rounded up with headroom in §5.

The website itself is 0.375 GiB on Studio, of which 0.284 GiB is already inside the 100 MiB count (two files). Putting the whole website in LFS adds about **0.09 GiB** beyond the 100 MiB set, which does not change the rounded budget.

---

## 2. Per-root breakdown (Studio, as measured)

| Root (Studio `~/Desktop/…`) | Total GiB | `.git` GiB | Files >= 100 MiB | GiB >= 100 MiB | Files >= 50 MiB | GiB >= 50 MiB | Remote / visibility |
|---|---:|---:|---:|---:|---:|---:|---|
| AGNG2 canonical tree (`openai-codex-execution-prompt-ag-ng-2`) | 325.840 | 2.724 | 586 | 145.663 | 1,863 | 245.632 | Private corpus remote (see `SOP-GitArchitecture.md`) |
| `agng2` folder (includes the `agng2 Studio` git tree) | 57.561 | 0.152 | 44 | 54.282 | 58 | 55.265 | Local git tree, no GitHub remote recorded |
| `Sapp0.app` (same payload as the AI Applications `sapp0` git tree) | 49.950 | 0.020 | 204 | 25.811 | 378 | 40.891 | Local git tree, no GitHub remote recorded |
| `Chaucer` | 23.083 | 1.094 | 22 | 4.349 | 71 | 7.659 | Private GitHub remote (name withheld) |
| `Edgar's AI Applications` (entire folder, **includes copies**) | 156.245 | — | — | — | — | — | Control room; see §2.1 |
| of which unique extras not already on Desktop (gallery copy, Fotos, generation pack, transcripts, rhizome 26–100, website, voice-memos copy) | ~8.4 | — | 7 | 2.021 | 24 | 3.269 | Local materialized copies; iCloud itself was not walked |
| `Mini-Offload-Archives` | 1.960 | — | 2 | 1.314 | 3 | 1.386 | Not a top-level git repo |
| `edgars-life-feed` | 0.775 | 0.375 (site) | 0 | 0 | 0 | 0 | Public website/feed remote |
| `Anima Renaissance - publication en attente` | 0.624 | — | 2 | 0.580 | 2 | 0.580 | Not a git repo |
| `Chaucer Studio` | 0.468 | — | 0 | 0 | 0 | 0 | No `.git` at the top level |
| `edgardaiappswebsite` (inside Edgar's AI Applications) | 0.375 | 0.001 | 2 | 0.284 | 2 | 0.284 | Public (`de0la0cruz/edgardaiappswebsite`) |
| `Muse AI` | 0.354 | — | 0 | 0 | 0 | 0 | Not measured as a git repo |
| `GbotAR0` | 0.186 | 0.014 | 0 | 0 | 0 | 0 | Public (`de0la0cruz/GbotAR0`) |
| `gm066-x-upload` | 0.242 | — | 1 | 0.121 | 3 | 0.242 | Not a git repo |
| `chaucer-zip-incoming` + `chaucer-shards` | 0.447 | — | 0 | 0 | 0 | 0 | Not top-level git repos |
| `bot-repos` (all bot remotes together) | 0.021 | ~0.01 | 0 | 0 | 0 | 0 | Public and private bot remotes; no file >= 50 MiB |
| `AGNG-Posting` | 0.058 | 0.000 | 0 | 0 | 0 | 0 | Bundle origin only |
| Other small Desktop folders (Charm, Capp0, french-woman-podcast, and similar) | < 0.05 | — | 0 | 0 | 0 | 0 | Mixed |

The AI Applications copy of Chaucer (22.045 GiB, same 22 files over 100 MiB) and the apps-folder copy of GbotAR0 (0.366 GiB) are **duplicates** for LFS planning and are omitted from the unique 234.4 GiB.

### 2.1 Unique extras inside Edgar's AI Applications

These local folders under `apps/03-extraneous-desktop-and-icloud-apps/` (and Fotos under `02-independent-bot-apps`) were measured **on the Desktop copy**, not by walking iCloud:

| Folder (short name) | Total GiB | >= 100 MiB GiB (count) | >= 50 MiB GiB (count) |
|---|---:|---|---|
| Gallery copy | 5.134 | 0.964 (6) | 1.779 (18) |
| REGEX generations canon copy | 1.057 | 1.057 (1) | 1.057 (1) |
| Fotos family app | 0.871 | 0 | 0 |
| Voice transcripts copy | 0.481 | 0 | 0.081 (1) |
| Rhizome 26–100 copy | 0.381 | 0 | 0.352 (4) |
| Voice-memos canon copy | 0.093 | 0 | 0 |

A large materialized REGEX-source copy (54.9 GiB) and a materialized Chaucer copy (14.2 GiB) also sit in that folder. They overlap the AGNG2 and Chaucer canonical trees and were **not** added to unique LFS storage.

---

## 3. Other hosts

| Host | What was measured | Git-repo total (raw sum) | Files >= 100 MiB | Notes |
|---|---|---:|---:|---|
| Mac Studio | Canonical roots listed above | 481.3 (raw) / 470.2 (unique working set) | Unique 234.4 GiB | 346 GiB free at the start of the evening |
| MacBook Air | Same class of roots, where present | 2.39 | 0.284 (2 files) | Matches the website's two large files; 15 GiB free; Air does not hold the AGNG2 or Sapp0 bulk |
| Linux box | `/workspace/edgars-ai-applications`, `/workspace/GbotAR0`, `/workspace/chaucer`, and related mirrors | 0.99 | 0 | Lean mirrors; Chaucer on the box is the copy without the bulky binaries |
| Mac Mini | Not measured | — | — | 222 MiB free. Prior audit only, see §4 |

Air and box totals are **not** added to Studio. They are mirrors, not a second copy that GitHub LFS would store again. LFS storage is counted once per object on GitHub, regardless of how many hosts later download it. Downloads use **bandwidth**, not additional storage.

---

## 4. Check of the earlier ~292 GiB AGNG2 figure

GbotM1's earlier estimate of about **292 GiB** for "Studio REGEX canon plus the Mini's November 9 snapshot" was **not confirmed** and is **low** against tonight's Studio measurements.

- Studio AGNG2 canonical git tree, `du -sh` tonight: **326G** (325.840 GiB). `.git` is only 2.724 GiB; the rest is the working tree. This tree already contains a Mini fetch under a November 26 REGEX canon bundle (`DESKTOP_FETCH_FULL/FETCHED_0400_MINI`).
- Studio `~/Desktop/agng2`, measured separately: **58G** (57.561 GiB).
- A 25 November 2026 Desktop audit (`REGEX-CANON-SCOPE-AUDIT.txt`) had older figures (Mini execution-prompt folder about 101 GB / 914,000 files; Studio about 21 GB / 321,000 files). Those figures are stale.
- The Mini's November 9 snapshot was **not** re-measured tonight. The Mini had 222 MiB free and was treated as read-only.

Treat **325.8 GiB** as the current Studio AGNG2 canon size, and **234.4 GiB** as the unique >= 100 MiB LFS payload across all measured roots.

---

## 5. GitHub LFS pricing and recommended monthly limit

### 5.1 Official sources

- Allowances and how usage is measured: [Git Large File Storage billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs). GitHub Free and GitHub Pro include **10 GiB of LFS storage** and **10 GiB of LFS bandwidth** per month. GitHub Team and GitHub Enterprise Cloud include 250 GiB of each. Uploads do not consume bandwidth; downloads do. Each new version of an LFS file counts again toward storage.
- Overage rates, as published when metered billing was introduced: [New Enterprise accounts have metered billing for Git LFS](https://github.blog/changelog/2024-06-03-new-enterprise-accounts-have-metered-billing-for-git-lfs/) — **$0.07 per GiB-month** for storage and **$0.0875 per GiB** for download bandwidth. The current billing page points at the [GitHub pricing calculator](https://github.com/pricing/calculator) rather than restating the unit price in the concept article.
- How to cap spending: [Setting up budgets to control spending on metered products](https://docs.github.com/en/billing/how-tos/set-up-budgets).

### 5.2 Payment and budget portal (do not pay from this document)

**Portal:** [https://github.com/settings/billing](https://github.com/settings/billing)

On that page open **Budgets and alerts**, then **New budget**, choose a **Product-level budget** for **Git Large File Storage**, set the monthly amount, and (recommended) enable **Stop usage when budget limit is reached** so a overrun cannot bill past the cap. This document does not set that budget and does not add a payment method.

### 5.3 Math at the 100 MiB rule (234.4 GiB stored)

Assume a GitHub Free or Pro allowance of 10 GiB storage and 10 GiB bandwidth, and assume the 234.4 GiB unique payload sits in LFS for a full month, with no extra versions.

**Storage**

- Billable storage: 234.4 − 10 = **224.4 GiB-months**
- Cost: 224.4 × $0.07 = **$15.71 per month**

**Bandwidth** (depends on how often hosts download)

- One full extra pull of the 234.4 GiB payload in a month: (234.4 − 10) × $0.0875 = **$19.64**
- Two full extra pulls (for example Air and the box, Mini skipped): 2 × 234.4 − 10 = 458.8 GiB billable × $0.0875 = **$40.15**

**Headroom.** Large files that are edited and re-pushed count again in full. A 25 percent storage cushion is 224.4 × 1.25 × $0.07 = **$19.64** storage. Adding two pull-downs and a small leftover for website and version growth:

- Storage with 25% headroom: $19.64
- Bandwidth for two full pulls: $40.15
- Subtotal: $59.79
- Rounded cap with a further cushion: **$80 per month**

**Recommended monthly Git LFS spending limit: $80**, set as a product-level budget with stop-on-limit. That is enough for the measured 234.4 GiB payload, a 25 percent storage cushion, and about two full mirror downloads, without leaving the budget unlimited. Raise it later if more versions or more pulls are needed. If the 50 MiB threshold were used instead (355.3 GiB), storage alone would be (355.3 − 10) × $0.07 = **$24.17 per month**, and the same $80 cap would still cover storage with headroom but would leave less room for downloads.

A GitHub Team plan includes 250 GiB of LFS storage and 250 GiB of bandwidth, which would cover the 234.4 GiB storage with no storage overage, while a single full extra pull of 234.4 GiB would use most of the included bandwidth. This document does not recommend buying a plan; it only states the arithmetic.

### 5.4 If the entire unique working set were placed in LFS

The 470.2 GiB unique working set is the size of a full accretive copy, not the required LFS payload. The design keeps ordinary source in the Git-tree rhizome. If every byte were nevertheless stored as LFS:

- Billable storage: 470.2 − 10 = 460.2 × $0.07 = **$32.21 per month**, before any extra versions or downloads.

That is not the recommended configuration.

---

## 6. How to read the two rhizomes against these numbers

- **Git-tree rhizome:** about 0.19 GiB for GbotAR0, about 23 GiB for the Chaucer working tree (of which 4.3 GiB would move to LFS pointers), lean bot remotes under 0.03 GiB together, the 167-app registry as source and grounds, and pointers to everything else.
- **Git LFS rhizome:** 234.4 GiB required at the 100 MiB rule, dominated by the AGNG2 canon (145.7 GiB), the Studio `agng2` tree (54.3 GiB), Sapp0 (25.8 GiB), Chaucer (4.3 GiB), and about 4.0 GiB of other Desktop / AI Applications bulky files, plus the website.
- **Real time:** the existing five-minute hook is the clock; LFS pushes, when later approved, ride that hook and must not re-commit unchanged large files.

Mini remains skipped for LFS smudge until free disk is safely above the standing floor.
