# PM-PLAYBOOK — Project management for Email & Calendar Operations

How this app should plan, track, and ship, adapted from public practices at Y Combinator startups, OpenAI, Anthropic, and Salesforce. Written 2026-12-04 afternoon, America/Detroit (ET). Public-safe: counts, cadences, and rules only.

This is a playbook for operating the app, not a claim that any of those companies endorse this tree.

## What we take, and from where

### Y Combinator — weekly goals, real progress, ship a v0

YC Startup School teaches founders to set a **weekly goal on one primary metric**, then spend the week on the work most likely to hit it. Adora Cheung: divide a larger target into a weekly chunk; stack-rank ideas by impact on that week's goal; missing one or even two weeks is acceptable only if you know why; if you do not know why, talk to more users rather than spinning. Distinguish **real progress** (work that moves the primary metric — usually talking to people and shipping) from **fake progress** (activity that does not). Keep an idea list, but re-score it weekly so a new idea does not whip the plan mid-week.

Sources:

- [Startup School Week 2 Recap (Seibel, Cheung, Volodarsky) — weekly growth goals](https://www.ycombinator.com/blog/startup-school-week-2-recap-michael-seibel-adora-cheung-and-ilya-volodarsky/)
- [Startup School Week 8 Recap — Cheung on real vs fake progress and weekly re-scoring](https://www.ycombinator.com/blog/startup-school-week-8-recap-adora-cheung-on-prioritizing-your-time-and-kevin-hale-on-evaluating-startup-ideas/)
- [The Art of Shipping Early and Often — ship a "v0", then iterate](https://www.ycombinator.com/blog/tips-ship-early-and-often)
- [Startup School relaunch — weekly company updates that track goals and metrics](https://www.ycombinator.com/blog/startup-school-relaunch/)

David Mack's YC-adjacent shipping note: work toward a **v0**, not a polished v1. The v0 is the least work that lets you ask "what do you think?" Shipping early beats months of untested build. Features can be v0 as well: release the smallest useful slice and learn.

**Adapted here.** The weekly primary metrics are observed counts, not feelings:

1. Non-financial applications actually submitted (Indeed target: about 100/day on days this lane runs).
2. LinkedIn outreach actually approved and sent (target: about 50 personalized messages/day, not spam).
3. Inbox threads from the last 4 days that are drafted or done, not merely queued.
4. Calendar honesty: live meetings have a join path, a T−5 reminder, and no overlaps or December financial leftovers.

A Monday plan names two or three outcomes that move those numbers. A Friday review (append to `execution-log.md` and refresh `CRITICAL-TASK-LIST.md`) records what shipped, what blocked, and why a target was missed. Authored documents are not executed. A draft is not a send. A TUI launch is not a finished application.

### Salesforce — V2MOM (alignment, not a once-a-year review)

Salesforce runs on **V2MOM**: Vision, Values, Methods, Obstacles, Measures. Marc Benioff's five questions: what do you want to achieve; what is important; how do you get it; what is in the way; how do you know you have it. Values, methods, and measures are listed in **priority order**. The corporate V2MOM cascades to teams and individuals; it is a living document, reviewed in ongoing conversations, with a mid-year refresh and quarterly updates rather than a stale annual review.

Sources:

- [What is the Salesforce V2MOM? (Salesforce)](https://www.salesforce.com/blog/how-to-create-alignment-within-your-company/)
- [Trailhead — creating organizational alignment with V2MOM](https://trailhead.salesforce.com/content/learn/modules/manage_the_sfdc_organizational_alignment_v2mom/msfw_oav2m_creating_org_alignment_v2mom)
- [Trailhead — managing to the V2MOM (quarterly updates, mid-year refresh)](https://trailhead.salesforce.com/content/learn/modules/manage_the_sfdc_organizational_alignment_v2mom/msfw_oav2m_managing_to_the_v2mom)

**Adapted V2MOM for this app (2026-12-04):**

| Part | This app |
|---|---|
| **Vision** | Nothing job- or scheduling-related sits unanswered past four days. The calendar is honest. AI and healthcare applications move daily. Financial-industry scheduling is paused through December and restarts in January 2027. |
| **Values** (priority order) | Truth first (observed counts only). Draft before send. Write-forward, zero deletions, no force-push. Privacy by construction. Never idle. AI first, then healthcare / CRO, financial last (held until January). |
| **Methods** (priority order) | Four-day inbox sweep. Authorized Grok TUI apply and quiz lanes on the Studio. Indeed / LinkedIn outreach at the daily targets. Calendar + T−5 + T−60 join-path chase. Local Ollama via `./run.exe`, with one Studio 70B-class test. Ledger in `master-task-list/`. Secret-scan before every commit. Q1 orders fleet work; S1 observes. |
| **Obstacles** | Signed-out or challenged browsers. Approval gates (correct, not a defect). Timed / proctored / AI-disqualifying tests that need a named go-ahead. Box may lack GitHub credentials. Mini disk floor. Experience the files do not support (skip, do not invent). |
| **Measures** | Daily application and approved-message counts vs the 100 / 50 targets. Four-day inbox at zero unanswered. Every live meeting has a join path and a T−5 reminder. `CHECK OK` and `SECRET-SCAN OK` on each commit. Heartbeats seen on hosts — never self-declared GREEN or LIVE. Friday weekly review filed. |

Refresh this V2MOM at the January restart, or sooner if Edgar changes a standing rule.

### OpenAI — weekly updates, a two-week ship lens, an eight-week view, issue hygiene

OpenAI's product operations (as described in Airtable's public case) puts each significant initiative in one tracker, with milestones and **short weekly updates** from the project lead. Those updates feed a rolling **eight-week view** and a tighter **two-week lens** for what is about to ship. Blockers are flagged before someone has to escalate. When a written update disagrees with logged milestones, the mismatch is fixed toward the truth, without blame. Quarterly, teams write short reflections and plans. Separately, OpenAI's public guide on AI-native engineering teams recommends connecting coding agents to the **issue tracker** so tickets can be scoped, tagged, and de-duplicated against the real codebase.

Sources:

- [OpenAI scales product operations with AI-powered Airtable](https://www.airtable.com/customer-stories/openai)
- [Building an AI-native engineering team (OpenAI, PDF)](https://cdn.openai.com/business-guides-and-resources/building-an-ai-native-engineering-team.pdf)

**Adapted here.**

- **Issue tracker:** `master-task-list/master-task-list.json` is the machine source of truth. One item, one owner, one lane, a blocked flag, append-only history. Do not open a parallel unofficial list that the ledger never sees. `CRITICAL-TASK-LIST.md` is the weekly board that summarizes lanes; it does not replace the ledger.
- **Weekly update (Friday, or end of a heavy shift):** what moved the four metrics, what shipped (commits, sends actually approved, applications actually submitted), what is blocked (`[BLOCK:…]` codes), what is in the next two weeks.
- **Two-week lens:** join-path chases, quiz deadlines, outreach batches, and calendar holds inside 14 days.
- **Eight-week view:** the 3–4 week booking horizon already in `SOP.md`, extended in view to eight weeks so January financial restart and later scholarship close dates stay visible without being treated as this week's work.
- **Unblock early:** a worker that finishes steals the next unblocked item (SOP §13). Blocked items stay tagged and are skipped, not sat on.
- **Accuracy over narrative:** if `CRITICAL-TASK-LIST.md` or a log line disagrees with the ledger or with what was observed, fix the write-forward record toward the observation.

### Anthropic — medium-term assumptions, monthly plans, light operational cadence

Anthropic's research/labs product lead has described dropping a rigid **annual OKR** process after usage and adoption assumptions went stale within weeks. The replacement: a short set of **assumptions three to six months out**, plus a **one-month plan** for making progress, while the research mission supplies a longer north star so the team does not only react to whatever shipped last week. A public Forward Deployed Engineering role at Anthropic still mentions team OKRs tied to customer outcomes, plus **standups, retros, and engagement reviews** as the operating cadence — useful as a lightweight ritual set, not as a claim that this app will run a corporate OKR cycle.

Sources:

- [Inside PM at Anthropic (The Skip, interview with Dianne Na Penn)](https://theskip.substack.com/p/inside-pm-at-anthropic)
- [Anthropic Forward Deployed Engineering Manager listing — OKRs, standups, retros](https://job-boards.greenhouse.io/anthropic/jobs/5471721008)

**Adapted here.**

- **Stubborn for 3–6 months (through about mid-2027 planning):** stay in AI and healthcare / clinical work; keep the calendar honest; keep write-forward public-safe git; restart financial-industry outreach only in January 2027 unless Edgar changes the rule.
- **This month (December 2026):** no new financial scheduling; run the TUI apply and quiz lanes; hit outreach targets with approved drafts; land the Studio 70B Ollama test; keep Tue Dec 8 and other non-financial meetings clean.
- **Rituals, kept small:** a short daily standup line in `execution-log.md` when work happened (done, blocked, next); a Friday review; a short retro only when a lane repeatedly misses (what to change in SOP or the board). No three-month annual planning cycle.

## Operating cadence (one page)

| When | Practice | Where it lives |
|---|---|---|
| Start of shift | Four-day inbox sweep; read `CRITICAL-TASK-LIST.md` and the ledger; steal unblocked work. | `PLAYBOOK.md` ECO-1; SOP §1 and §13 |
| Daily | Indeed / LinkedIn targets as authorized; TUI or Ollama lanes never idle; draft cards for anything outward. | `CRITICAL-TASK-LIST.md` |
| Daily (end) | One observed standup line: submitted, drafted, blocked, next. | `execution-log.md` |
| T−60 / T−5 | Join-path chase and reminders. | SOP §5–6, §12 |
| Friday | Weekly review against the four metrics; re-score the idea list; refresh the critical task list. | This file; `CRITICAL-TASK-LIST.md` |
| Two-week lens | Upcoming meetings, quiz windows, outreach batches. | Ledger + calendar |
| Eight-week view | Horizon including the January financial restart and later deadlines. | Ledger + calendar |
| Month end / January restart | Refresh the V2MOM measures and the monthly plan. | This file (dated write-forward) |
| Every commit | Secret-scan, ledger `--check`, path-scoped commit, no force-push. | `MODUS-OPERANDI.md` |

## Issue-tracker rules (shipping hygiene)

1. New work is class `(a)` in the ledger, or class `(b)` if it changes SOP / modus operandi (`DISCERNER.md`).
2. One git writer at a time. GbotQ1 orders fleet lanes; this app still files its own tasks.
3. Statuses: `blocked · awaiting-approval · in-progress · for-review · held · queued · done`. "Done" requires the double ledger and observed evidence.
4. Do not start a second unofficial tracker (a new spreadsheet, a chat-only list) that never reaches `master-task-list/`.
5. Ship the v0 of a lane (a first approved batch, a first successful play, a first verified calendar fix) rather than waiting to "finish all 36 items" before anything lands.

## Sources (full list)

1. [https://www.ycombinator.com/blog/startup-school-week-2-recap-michael-seibel-adora-cheung-and-ilya-volodarsky/](https://www.ycombinator.com/blog/startup-school-week-2-recap-michael-seibel-adora-cheung-and-ilya-volodarsky/)
2. [https://www.ycombinator.com/blog/startup-school-week-8-recap-adora-cheung-on-prioritizing-your-time-and-kevin-hale-on-evaluating-startup-ideas/](https://www.ycombinator.com/blog/startup-school-week-8-recap-adora-cheung-on-prioritizing-your-time-and-kevin-hale-on-evaluating-startup-ideas/)
3. [https://www.ycombinator.com/blog/tips-ship-early-and-often](https://www.ycombinator.com/blog/tips-ship-early-and-often)
4. [https://www.ycombinator.com/blog/startup-school-relaunch/](https://www.ycombinator.com/blog/startup-school-relaunch/)
5. [https://www.salesforce.com/blog/how-to-create-alignment-within-your-company/](https://www.salesforce.com/blog/how-to-create-alignment-within-your-company/)
6. [https://trailhead.salesforce.com/content/learn/modules/manage_the_sfdc_organizational_alignment_v2mom/msfw_oav2m_creating_org_alignment_v2mom](https://trailhead.salesforce.com/content/learn/modules/manage_the_sfdc_organizational_alignment_v2mom/msfw_oav2m_creating_org_alignment_v2mom)
7. [https://trailhead.salesforce.com/content/learn/modules/manage_the_sfdc_organizational_alignment_v2mom/msfw_oav2m_managing_to_the_v2mom](https://trailhead.salesforce.com/content/learn/modules/manage_the_sfdc_organizational_alignment_v2mom/msfw_oav2m_managing_to_the_v2mom)
8. [https://www.airtable.com/customer-stories/openai](https://www.airtable.com/customer-stories/openai)
9. [https://cdn.openai.com/business-guides-and-resources/building-an-ai-native-engineering-team.pdf](https://cdn.openai.com/business-guides-and-resources/building-an-ai-native-engineering-team.pdf)
10. [https://theskip.substack.com/p/inside-pm-at-anthropic](https://theskip.substack.com/p/inside-pm-at-anthropic)
11. [https://job-boards.greenhouse.io/anthropic/jobs/5471721008](https://job-boards.greenhouse.io/anthropic/jobs/5471721008)
