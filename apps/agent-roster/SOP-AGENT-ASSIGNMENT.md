# SOP-AGENT-ASSIGNMENT

**Draft for GbotAR0 review. Written 2026-12-03 10:05 PM America/Detroit (EST) by GbotF1 · Fotos into `/workspace/fotos-fam-handoff/`. Amended 2026-12-03 10:09 PM America/Detroit (EST) (superseded). Amended 2026-12-04 7:20 AM America/Detroit (EST): Edgar correction — Mac/Agentastic lanes are not bots and are not on the roster. Amended 2026-12-04 7:29 AM America/Detroit (EST): short display names applied; roster is the 11 Grok Bot chat bots holding 18 seats across Master Teams 1-3; further seats stay open until Edgar defines them.**

Authority: Edgar de la Cruz, standing rules plus tonight's priority order (Master Team 2, 9:50 PM America/Detroit) and the assignment request (Master Team 1, 9:44 PM America/Detroit). Companions: `SOP-WorkStealing.md`, `SOP-Parallelism.md`, `SOP-Sequentialism.md`, `SOP-GitArchitecture.md`, `SOP-EdgarAIAppsWebsite-ModusOperandi.md`. Where an older list conflicts with tonight's four-tier order, tonight's order wins. Operating mode: write-forward only.

This SOP does not mark any work GREEN or LIVE. Allowed status words are VALID, "heartbeat seen", pending, asleep, running, queued, held, blocked-on-Edgar, idle, unknown, and retired.

## 1. Purpose

Keep every confirmed Grok Bot agent on a named critical task with a backup, so work continues without idle gaps, without two writers on the same path, and without publishing private material. The machine-readable register is `master-critical-tasks.json` in this folder. Agent snapshots are in `agents-status.json`.

The roster is **only** the Grok Bot chat bots that sit in the app's three Master Team rooms. Confirmed bots: **11**, holding **18 seats** across Master Teams 1, 2, and 3. Further seats stay open until Edgar defines them. Do not invent names to fill them. The retired Purchase Bot is listed with no team and is not one of the 11.

Mac/Agentastic lanes (C0, G0, A0, C1, C2, A1, A2, A3, G1, G4, and their M-* or A-* aliases) are **not bots** and must not appear on the roster, as backups, or as task owners. They are host-side Agentastic panes, not Grok Bot chat bots.

The 11 confirmed bots (plus the retired Purchase Bot), with their rooms, are:

- **GbotAR0 · Relay** — Master Team 1, Master Team 2, Master Team 3
- **GbotR1 · REGEX** — Master Team 1, Master Team 3
- **GbotL1 · Latest** — Master Team 1
- **GbotQ1 · Queue** — Master Team 2, Master Team 3
- **GbotS1 · Status** — Master Team 2, Master Team 3
- **GbotE1 · Email** — Master Team 2
- **GbotM1 · AGNG2** — Master Team 1, Master Team 2
- **GbotV1 · Voice** — Master Team 2
- **GbotX1 · Pornotheologist** — Master Team 1
- **GbotF1 · Fotos** — Master Team 1, Master Team 3
- **AI-Computer Purchase Bot** — retired; not a member of the three rooms
- **GbotC1 · the private seat** — Master Team 3; all other details stay private

Master Team 1/2/3 and the "Latest in AI, Agentastic Relay, REGEX" chat are rooms, not bots.

## 2. Priority order (Edgar, 2026-12-03 9:50 PM America/Detroit)

| Tier | What comes first | Until |
|---|---|---|
| 1 | Copy every app verbatim into `Edgar's AI Applications` on every host and iCloud. GbotAR0 finishes on its computer first, then the three Macs. `claude-backend.json` files stay in git and are committed on a schedule (Studio is the single writer for those snapshots after the hook fix in `c7acaff`). | Folder exists on each host with a percent-complete number. Nothing deleted to get there. |
| 2 | The edgaraiapps.com site: merge the rhizome `.md` list → `build-registry.py` → group facets and `/topology` → attach the domain → end-to-end check → Cloudflare Access. A sleeping host shows "asleep", never a made-up heartbeat. | Domain loads; four host cards say "heartbeat seen" or "asleep"; private apps stay hidden until Access is owner-only. |
| 3 | Getting posting back up. GbotV1 · Voice gets the Studio Chrome. Aphorism reels run on GbotAR0's computer. Bluesky resumes from its last memo. Directory sign-ins stay in 1:1 chats. | Posting may start only after tiers 1 and 2, and only with Edgar's explicit OK for each send or publish. |
| 4 | Voice-memo catch-up, last. Mini packs for memo 159 and up are copied to the Studio. Memos 141–145 may run alongside at low priority. | After posting is back up. |

Paused until tiers 1 and 2 are done: DataAnnotation. No scheduling on Dec 11–13 or Dec 24–27.

Older open items in `apps/master-task-list/` and the Chaucer-formulation register remain on those lists. They are not all restated here. They stay queued behind these four tiers unless GbotAR0 promotes one.

## 3. Hard rules (existing, restated)

1. **Zero deletions.** Never delete, move-over, or force-push to "clean up." Offload and quarantine are write-forward. Mini cleanup after an upload waits for a verified copy and Edgar's deletion approval.
2. **One writer per file (and per git tree path).** `~/Desktop/GbotAR0/.git` has one writer at a time. Each lane writes only inside its own folder until GbotAR0, the single hub writer, merges. If two agents would touch the same path, the second stops and reports to GbotQ1.
3. **Sign-ins only in 1:1 chats.** Group rooms cannot complete Cloudflare, Apple, Spotify, YouTube, ElevenLabs, or other account sign-ins. Ask Edgar to continue in that agent's 1:1 chat. Do not start a device-code or browser sign-in for someone else to finish in a room.
4. **Never send or publish without Edgar's OK.** That includes Messages, email, social posts, podcast submissions, and domain or Access changes that go live. Drafts and receipts are fine.
5. **No PII in public files.** No family names, contacts, case details, credentials, or personal email addresses in public repos, `/topology`, or this handoff. Private family and legal material stays out of the public registry completely, not even by name, until Cloudflare Access is verified owner-only. AGNG2 stays pointer-only (name and pointer flag, no corpus paths or secrets).
6. **Never claim GREEN or LIVE.** A ledger may be VALID. A host card may say "heartbeat seen" or "asleep". Work not yet verified on the real domain is pending.
7. **Capacity.** 4–6 real concurrent workstreams (45 is only the aspirational pool). Mini free-disk floor is 5 GB; halt git writes on the Mini if free space falls under 1 GiB. Read-only work may run in parallel when paths and hosts do not overlap (SOP-Parallelism). Verification gates and delete-after-upload steps stay in write-forward order (SOP-Sequentialism).

## 4. Work-stealing rule

When an agent is idle, it may take a **non-conflicting** task from the **tail** of a busy agent's list, never from the middle of a run, and never a task that has already started.

Before the steal:

1. List the idle agent's current target paths (reads and writes) and hosts.
2. List the tail task's target paths and hosts.
3. Refuse the steal if any path overlaps, is an ancestor or descendant of another, or would put a second writer on any path, including `~/Desktop/GbotAR0/.git`.
4. Refuse the steal if the task sits behind an unpassed verification gate, or if it is a delete-after-upload step whose upload is not verified.
5. Refuse the steal if it would push the active count over the 4–6 cap, or if the host is not ready (for example a new large writer on the Mini at or below the 5 GB floor).
6. Read-only tasks may be stolen if they pass steps 3 and 5. GbotQ1 never invents a job to fill time; it only moves a task that already exists in a tail.

**Every steal, and every refused steal, is logged with GbotQ1 before the stolen task starts.** A steal with no log entry is void: stop, log, then restart under this SOP. Each log entry carries: task id and title, source agent, destination agent, date and time in America/Detroit, target paths and hosts, the verification result, and the active workstream count against the 4–6 cap. Deliver a copy of the entry to GbotS1, not to the main chat.

Stolen tasks keep their place in sequential order and their priority tier. Stealing changes who does the work, not the order of gates.

## 5. Roles

| Role | Agent | Duty |
|---|---|---|
| Lead and hub writer | GbotAR0 · Relay | Assigns and merges, is the single writer of the GbotAR0 repo, pushes after review, holds the domain and Access work. |
| Queue | GbotQ1 · Queue | Owns `QUEUE_STATE.md`, the steal log, the 4–6 cap, and the held private-app section. Read-only planner; does not modify other lanes' files. |
| Status | GbotS1 · Status | Read-only observer. Shows one row per confirmed agent and one row per host with percent-complete. Missed heartbeat = "asleep". Does not modify, move, zip, or delete files. |
| Lane owners | The confirmed agents in `agents-status.json` | Work only in their own folders and the targets named on their tasks. Details for GbotC1 · the private seat stay private. |

Backups are listed per task in `master-critical-tasks.json`. A backup may take the task only under the work-stealing rule, or when the primary is held or asleep and GbotQ1 logs the handoff.

## 6. Private and public split

- The public site and public repos may name public apps and may show host heartbeats and non-private agent status, once Edgar answers whether the agent board itself is public or Access-only (open question from GbotS1).
- GbotF1 · Fotos's public repo stays pointer-safe: family photos, names, and contacts stay in the private copy.
- One private family app, GbotC1 · the private seat, and the 30 `private-app-NN` apps stay in the held section of the queue until Cloudflare Access is verified owner-only. They stay out of the public registry and `/topology` completely, not even by name, except where a public pointer for GbotF1 · Fotos is already agreed.
- The GbotE1 · Email schedule page is Access-only unless Edgar later says it is public.
- Sign-in for Access, and the domain purchase, wait on Edgar in a 1:1 chat with GbotAR0. Do not put account addresses in public files.

## 7. How to use the task register

`master-critical-tasks.json` is the tally of critical-path work from `QUEUE_STATE.md` (as of the 10:05 PM America/Detroit read of `/workspace/GbotAR0/apps/gbotq1-queue-manager/QUEUE_STATE.md`), the GbotAR0 master task lists, `edgars-ai-applications/rhizome-sections/`, and tonight's Master Team 1/2/3 transcripts. Each task has: id, title, priority_tier (1–4), primary_agent, backup_agent, state (`running`, `queued`, `held`, or `blocked-on-Edgar`), blocked_on, and target_paths_or_hosts.

States on bots (`agents-status.json`) are `running`, `idle`, `held`, `asleep`, or `retired`. Where nothing is known, use `unknown`. Each bot has a `rooms` field naming its Master Team rooms. GbotC1 · the private seat has `"private"` in every detail field except `name` and `rooms`. AI-Computer Purchase Bot is retired. Mac/Agentastic lanes are not on this roster.

When a task changes, GbotQ1 updates the queue, GbotS1 updates the board, and GbotAR0 updates the committed copies after review. This draft is not the committed copy.

---

*End of SOP-AGENT-ASSIGNMENT draft. Effective only after GbotAR0 review. Companions: SOP-WorkStealing, SOP-Parallelism, SOP-Sequentialism.*
