import {
  Page,
  Section,
  Text,
  Metrics,
  Segmented,
  Table,
  Status,
  Properties,
  Callout,
  useState,
} from "grok/canvas";

type Filter = "all" | "running" | "holding" | "done";

interface JobRow {
  id: string;
  name: string;
  bucket: "running" | "holding" | "done";
  statusLabel: string;
  tone: "accent" | "warning" | "success" | "neutral";
  target: string;
  scope: string;
  constraints: string;
}

const JOBS: JobRow[] = [
  {
    id: "1",
    name: "Step 1 · Publishing Split",
    bucket: "done",
    statusLabel: "Verified · Symlink OK needed",
    tone: "success",
    target: "Mac Mini / 07 Gallery / Publishing",
    scope: "publishing: 0.12 GB (runnable) + aphorisms real extras: 43.98 GiB (28,820 media files + manifest)",
    constraints: "Byte-verified, zero deletions; holding at Gate 1→2 for OK to re-point 2 Desktop symlinks",
  },
  {
    id: "p1",
    name: "Priority 1 · SOP-Parallelism & SOP-Sequentialism Docs",
    bucket: "done",
    statusLabel: "Done & SHA256-verified",
    tone: "success",
    target: "Mac Mini ~/Desktop/GbotAR0/ + box /workspace/GbotAR0/",
    scope: "SOP-Parallelism.md (14,285 B) & SOP-Sequentialism.md (15,318 B) — identical on Mini & box",
    constraints: "Gate passed → Priority 2 started immediately",
  },
  {
    id: "p2",
    name: "Priority 2 · Standing-Instruction Chat Archive",
    bucket: "running",
    statusLabel: "Running now",
    tone: "accent",
    target: "Mac Mini ~/Desktop/GbotAR0/ + box /workspace/GbotAR0/",
    scope: "Amended recency-weighted standing-instruction chat archive (.md), newest first",
    constraints: "Must complete & verify before Priority 3 (4-host GbotAR0 replication)",
  },
  {
    id: "p3",
    name: "Priority 3 · GbotAR0 Folder Replication (Studio, Air, Box)",
    bucket: "holding",
    statusLabel: "Queued behind Priority 2",
    tone: "warning",
    target: "Studio Desktop, Air Desktop, Linux Box /workspace",
    scope: "Check/create GbotAR0 on each host & copy SOP-Parallelism, SOP-Sequentialism, and recency-weighted chat archive .md",
    constraints: "Mini originals untouched; runs immediately after Priority 1 & Priority 2 verify",
  },
  {
    id: "2",
    name: "Lane A · Gallery Extras → Studio → Google Drive",
    bucket: "running",
    statusLabel: "Running (SSH gate for stream)",
    tone: "accent",
    target: "Mac Studio → Google Drive / 07 Gallery",
    scope: "44 GB aphorisms real extras (130 MB publishing untouched); Studio Chrome quota check + upload within 70 GB Drive budget",
    constraints: "Zero Mini deletions until verified | Tail: Drive upload verification, re-point Desktop symlinks (Aphorism Reel & grokbot_publish_20261109)",
  },
  {
    id: "3",
    name: "Lane B · Workbench Zip on Mac Studio",
    bucket: "holding",
    statusLabel: "Blocked · Needs SSH key OK",
    tone: "warning",
    target: "Mac Studio / Mini-Offload-Archives",
    scope: "04 Workbench (36.17 GiB, 175,796 files untouched on Mini)",
    constraints: "Awaiting Mini→Studio SSH key approval | Tail: Studio archive verification, Mini cleanup approval",
  },
  {
    id: "4",
    name: "Lane C · AGNG2 Quarantine + Audit Log",
    bucket: "running",
    statusLabel: "Running (SSH gate for stream)",
    tone: "accent",
    target: "Mac Studio / Mini-Offload-Archives + chat log",
    scope: "Verified stale ag-ng-2 folders (~25 to 30+ GB) + full audit log; active .git & SOURCE untouched",
    constraints: "Zero Mini deletions | Tail: full audit log review in chat, aen-production-unpark (4.2 GiB) confirmation",
  },
  {
    id: "d",
    name: "Lane D · 4-Host Cleanup Sweep (Mini, Studio, Air, Box)",
    bucket: "running",
    statusLabel: "Auditing (writes held on SSH)",
    tone: "accent",
    target: "Mac Mini, Mac Studio, MacBook Air, Linux Box → Drive",
    scope: "Check every Desktop for GbotAR0 & Aphorism Reel/Publishing; skeleton-only kept; media/caches/backups to Drive within 70 GB budget (26 GB headroom after Lane A)",
    constraints: "Read-only disk-space audit running; cleanup writes held behind Mini→Studio SSH key approval | Tail: per-host cleanup approvals",
  },
  {
    id: "git",
    name: "Standing Rule · GbotAR0 Git-Tree & Auto-Push",
    bucket: "running",
    statusLabel: "Running now",
    tone: "accent",
    target: "Mac Mini ~/Desktop/GbotAR0 → GitHub + both SOPs",
    scope: "Append git-tree rule to both SOPs; init, commit, and push ~/Desktop/GbotAR0 (including sub-apps) to GitHub",
    constraints: "Every prompt or significant action commits and pushes going forward",
  },
  {
    id: "e",
    name: "Lane E · Podcast (Weekly AI Updates)",
    bucket: "running",
    statusLabel: "Verifying live status",
    tone: "accent",
    target: "Apple Podcasts, Spotify for Creators, YouTube Podcasts",
    scope: "Verify Apple Show ID 6841965866 (Weekly), Spotify 2WcO2iGvIJS27vUGMrDZpq, YouTube Ep 1 public, video-only rule",
    constraints: "Studio for browser checks, Mini for RSS | Tail: per-platform verification receipts",
  },
  {
    id: "apps",
    name: "Four-Host Maximization & Modular GbotAR0 Sub-Apps",
    bucket: "running",
    statusLabel: "Dispatched (running)",
    tone: "accent",
    target: "GbotAR0/apps/ + Library Page (GbotAR0 Apps Directory)",
    scope: "SOP-Four-Host-Maximization.md, 7 modular sub-apps under GbotAR0/apps/, and GbotAR0 Apps Directory Page",
    constraints: "Canonical GbotAR0 on Studio + Box, mirrored in real time to Mini + Air",
  },
  {
    id: "sec",
    name: "Security & Git Hygiene Audit (Head of Queue)",
    bucket: "holding",
    statusLabel: "Queued at head of tail",
    tone: "warning",
    target: "Mac Studio, Mac Mini, GitHub",
    scope: "32 leaked tokens + 62 private keys rotation audit, Studio GitHub sign-in, Mini 2-commit pull before 62-change push",
    constraints: "Queued at head of GbotQ1 tail",
  },
  {
    id: "5",
    name: "Observers · GbotS1 Status Monitor, GbotQ1 Queue Manager & Page",
    bucket: "running",
    statusLabel: "Active (read-only)",
    tone: "success",
    target: "GbotS1, GbotQ1, Grok Bot Library Page",
    scope: "Live status board, backed-up task tails (cap 4–6 active; 45 aspirational), and this Page updated in place",
    constraints: "Never modifies files; synced with master sequencer write-forward gates",
  },
];

export default function App() {
  const [filter, setFilter] = useState<Filter>("all");

  const visibleJobs =
    filter === "all" ? JOBS : JOBS.filter((j: JobRow) => j.bucket === filter);

  return (
    <Page
      title="Mac Mini & Studio Parallel Jobs"
      summary="5-lane SOP-Parallelism, modular GbotAR0 sub-apps, and sequential write-forward tracker across Mac Studio, Mac Mini, MacBook Air, and Linux Box as of Dec 2, 2026 at 9:13 AM ET."
      width="wide"
    >
      <Section heading="Overview">
        <Text>
          Updated as of 9:13 AM ET: the Complete Master Task List (all 7 sections) is posted, new standing rules are saved (per-prompt governance, modular sub-apps inside GbotAR0, canonical GbotAR0 on Studio + Box mirrored to Mini + Air), the Four-Host Maximization SOP and 7 modular sub-apps are dispatched, and the 32-token / 62-key rotation and GitHub sync audit is queued at the head of GbotQ1's tail. Pending owner approvals: Mini→Studio SSH key authorization, 2 Desktop symlinks, and aen-production-unpark (4.2 GiB).
        </Text>
        <Metrics
          metrics={[
            { value: "5", label: "Active Lanes", detail: "Lanes A, B (SSH), C, D, E" },
            { value: "70 GB", label: "Drive Budget", detail: "44 GB Lane A · 26 GB headroom" },
            { value: "1.6 GiB", label: "Mac Mini Free", detail: "Below 5 GB floor", tone: "warning" },
            { value: "816 GiB", label: "Mac Studio Free", detail: "Archive staging target", tone: "success" },
          ]}
        />
      </Section>

      <Section
        heading="Active Jobs"
        actions={
          <Segmented<Filter>
            value={filter}
            onChange={(v: Filter) => setFilter(v)}
            options={[
              { value: "all", label: "All", count: JOBS.length },
              { value: "running", label: "In progress", count: JOBS.filter((j: JobRow) => j.bucket === "running").length },
              { value: "holding", label: "Holding", count: JOBS.filter((j: JobRow) => j.bucket === "holding").length },
            ]}
          />
        }
      >
        <Table
          columns={["Job", "Status", "Target", "Scope", "Key Constraints"]}
          rows={visibleJobs.map((j: JobRow) => [
            j.name,
            <Status key={j.id} tone={j.tone}>{j.statusLabel}</Status>,
            j.target,
            j.scope,
            j.constraints,
          ])}
        />
      </Section>

      <Section heading="Environment & Constraints">
        <Properties
          items={[
            { label: "Last updated", value: "Dec 2, 2026, 9:21 AM ET (Stage 2 COMPLETE: all 6 SOPs + EXTERNAL-REPOS.md SHA256-verified across all 4 hosts)" },
            { label: "Hosts & free disk", value: "Studio M5 Ultra (816 GiB free) · Mini M4 Pro (1.6 GiB free) · Air M1 (29 GiB free) · Box (42 GiB free)" },
            { label: "Workstream cap", value: "4–6 active workstreams (45 aspirational) · SOP-WorkStealing enabled" },
            { label: "SOP-WorkStealing", value: "Idle agents may steal non-conflicting tail tasks (respecting 4–6 cap & single-writer sequencing); every steal logged in GbotQ1 (task, source, destination)" },
            { label: "SOP-GitArchitecture", value: "Rhizomic separation: GbotAR0 (hub) & AGNG2 are separate GitHub repos (no merged history); 32 leaked tokens & 62 private keys stay quarantined strictly inside AGNG2; new PATs scoped to GbotAR0 only" },
            { label: "SOP-NativeMCP-BrowserFallback", value: "Route to hosts with native app/MCP connections first; use Chrome or Safari as standard workaround where no native MCP exists" },
            { label: "Canonical GbotAR0", value: "Mac Studio + Linux Box, mirrored in real time to Mac Mini + MacBook Air" },
            { label: "Approvals & blockers", value: <Status tone="success">Mini→Studio SSH VERIFIED LIVE · Both Desktop symlinks re-pointed · aen-production-unpark dedicated zip→Drive launched · edgardelacruz.com update launched</Status> },
            { label: "Google Drive budget", value: "70 GB total across 4 hosts (44 GB Lane A + 26 GB remaining headroom)" },
            { label: "Execution mode", value: <Status tone="accent">SOP-Parallelism (3 disjoint paths) + SOP-Sequentialism (gated write-forward)</Status> },
            { label: "Google Drive MCP", value: <Status tone="success">Connected (Google-drive & Google Drive)</Status> },
            { label: "Google Drive for Desktop (Mini)", value: "Not running since Nov 24; unsafe for 48 GB on Mini — stage via Mac Studio" },
            { label: "Deletion policy", value: "Zero deletions on Mac Mini until every archive and upload is verified" },
            { label: "Sequence lock", value: "Job 4 (Publishing split) must complete before Job 1 compresses and uploads 07 Gallery" },
          ]}
        />
        <Callout lead="How this tracker stays current" tone="info">
          Chat messages cannot be edited in place or pinned, so this Page is the single status card in your Library that I update in place whenever any job progresses, finishes, or hits a blocker.
        </Callout>
      </Section>
    </Page>
  );
}
