import {
  Page,
  Section,
  Text,
  Metrics,
  Segmented,
  Rows,
  Table,
  Checklist,
  Divider,
  useState,
} from "grok/canvas";

type HostFilter = "all" | "studio" | "mini" | "air" | "box";
type BacklogFilter = "all" | "next" | "waiting" | "standing";

interface AgentItem {
  id: string;
  name: string;
  hostLabel: string;
  hosts: Exclude<HostFilter, "all">[];
  detail: string;
  meta: string;
  status: { label: string; tone?: "success" | "warning" | "danger" };
}

interface BacklogItem {
  id: string;
  title: string;
  hostLabel: string;
  group: Exclude<BacklogFilter, "all">;
  detail: string;
  meta: string;
  status: { label: string; tone?: "success" | "warning" | "danger" };
}

const ACTIVE_AGENTS: AgentItem[] = [
  {
    id: "lane-b",
    name: "#1 · Dragonair — Lane B · Workbench Studio Zip",
    hostLabel: "Mini → Studio",
    hosts: ["mini", "studio"],
    detail: "Unblocked via SSH and streaming 04 Workbench (36.17 GiB, 175,796 files) straight to Mac Studio with zero temp files on Mini.",
    meta: "36.17 GiB · Stage 3",
    status: { label: "Running", tone: "success" },
  },
  {
    id: "lane-c",
    name: "#2 · Riolu — Lane C · AGNG2 Quarantine",
    hostLabel: "Mini → Studio",
    hosts: ["mini", "studio"],
    detail: "Archiving ~25–30+ GiB of verified stale ag-ng-2 folders to Studio with a full audit log. Active .git (29 GB) and SOURCE (28 GB) protected.",
    meta: "Zero deletions · Stage 3",
    status: { label: "Running", tone: "success" },
  },
  {
    id: "unpark",
    name: "#3 · Metang — aen-production-unpark → Drive",
    hostLabel: "Mini → Studio → Drive",
    hosts: ["mini", "studio"],
    detail: "Dedicated stream-zip of .agng/aen-production-unpark (4.2 GB) to Studio and upload to Google Drive via Studio Chrome within the 70 GB budget.",
    meta: "4.2 GB · Stage 3",
    status: { label: "Running", tone: "success" },
  },
  {
    id: "stage-2",
    name: "#4 · Munchlax — Stage 2 · 6-SOP Four-Host Sync",
    hostLabel: "Studio · Mini · Air · Box",
    hosts: ["studio", "mini", "air", "box"],
    detail: "Finalizing and byte-verifying all 6 SOPs (Parallelism, Sequentialism, WorkStealing, GitArchitecture, Four-Host-Maximization, NativeMCP-BrowserFallback) across all four hosts.",
    meta: "6 SOPs · SHA256",
    status: { label: "Running", tone: "success" },
  },
  {
    id: "git-pat",
    name: "#5 · Zweilous — GbotAR0-Only GitHub PAT & Studio Auth",
    hostLabel: "Studio · Box",
    hosts: ["studio", "box"],
    detail: "Rhizomic git separation: verifying Studio GitHub auth and GbotAR0-only PAT scope. AGNG2 stays a separate repo; its 32 tokens and 62 keys stay strictly quarantined inside AGNG2.",
    meta: "SOP-GitArchitecture",
    status: { label: "Running", tone: "success" },
  },
];

const MAIN_AGENTS_ALLOCATION = [
  [
    "#6 · Togetic — GbotAR0 · Agentastic Relay",
    { text: "Active", tone: "success" as const },
    "Master sequencer & execution owner",
    { text: "5 / 6 (#1–#5)", tone: "success" as const },
    "1 slot open · steals next unblocked tail",
  ],
  [
    "#7 · Porygon2 — GbotQ1 · Queue Manager",
    { text: "Active", tone: "success" as const },
    "Read-only queue planner, tail manager & arbiter",
    "0 file-moving lanes",
    "Arbiter · assigns non-conflicting tail tasks",
  ],
  [
    "#8 · Elekid — GbotS1 · Status Monitor",
    { text: "Active", tone: "success" as const },
    "Strictly read-only live status board & Page observer",
    "0 execution lanes",
    "Excluded · read-only observer",
  ],
];

const MAIN_AGENT_TASK_LISTS = [
  {
    lead: "#6 · Togetic",
    title: "GbotAR0 · Own Task List",
    detail: "1) Complete Stage 3 lanes (#1 Dragonair Workbench zip, #2 Riolu AGNG2 quarantine, #3 Metang unpark→Drive, #4 Munchlax 6-SOP sync, #5 Zweilous GbotAR0 PAT). 2) Build GbotS1 sub-app & full dump in GbotAR0 git tree. 3) Resolve 4 owner-review items once Edgar decides.",
    meta: "Main-agent-first",
    status: { label: "Active", tone: "success" as const },
  },
  {
    lead: "#7 · Porygon2",
    title: "GbotQ1 · Own Task List",
    detail: "1) Track incoming tasks across every chat in Edgar's sidebar. 2) Maintain backed-up task tails under the 4–6 cap (45 aspirational). 3) Arbitrate SOP-WorkStealing handoffs & overflow to the 4 universal sub-agents.",
    meta: "Queue planner",
    status: { label: "Active", tone: "success" as const },
  },
  {
    lead: "#8 · Elekid",
    title: "GbotS1 · Own Task List",
    detail: "1) Post live status board updates in chat on every GbotAR0/GbotQ1 relay. 2) Keep Agents & Backlog and Mac Mini & Studio Parallel Jobs Library Pages current. 3) Remain strictly read-only across all hosts.",
    meta: "Read-only observer",
    status: { label: "Active", tone: "success" as const },
  },
];

const ALLOCATION_RULES = [
  {
    lead: "Rule 1",
    title: "Main Agents Active with Visible Task Lists",
    detail: "GbotAR0 (#6 Togetic), GbotQ1 (#7 Porygon2), and GbotS1 (#8 Elekid) are each shown Active in chat with their own visible task list.",
    meta: "Standing",
    status: { label: "Active", tone: "success" as const },
  },
  {
    lead: "Rule 2",
    title: "Main-Agent-First Execution",
    detail: "Before any work is delegated to sub-agents, the main agent of each chat must attempt the work itself first.",
    meta: "Standing",
    status: { label: "Enforced", tone: "success" as const },
  },
  {
    lead: "Rule 3",
    title: "Universal 4-Sub-Agent Overflow Pool",
    detail: "Extraneous or backlogged work exceeding a main agent's capacity hands off to 4 universal sub-agents (to be named/created) serving across all chats globally rather than being chat-specific.",
    meta: "4 universal slots",
    status: { label: "Pending creation", tone: "warning" as const },
  },
];

const HOSTS = [
  {
    lead: "Mac Studio",
    title: "M5 Ultra · 30 CPU / 64 GPU · 96 GiB RAM",
    detail: "Canonical GbotAR0 host, archive staging target, heavy jobs, and authenticated browser checks.",
    meta: "816 GiB free",
    status: { label: "Healthy", tone: "success" as const },
  },
  {
    lead: "Mac Mini",
    title: "M4 Pro · 12 CPU / 16 GPU · 24 GiB RAM",
    detail: "Source offload host, RSS handling, and Desktop mirror. Passwordless SSH to Studio verified over 192.168.1.156.",
    meta: "1.6 GiB free",
    status: { label: "Below 5 GB floor", tone: "warning" as const },
  },
  {
    lead: "MacBook Air",
    title: "M1 · 8 CPU / 8 GPU · 8 GiB RAM",
    detail: "Light work, backup host, and real-time GbotAR0 mirror target.",
    meta: "29 GiB free",
    status: { label: "Healthy", tone: "success" as const },
  },
  {
    lead: "Box",
    title: "Linux · 8 vCPU · 15 GiB RAM",
    detail: "Canonical GbotAR0 mirror, lightweight scripting, and agent coordination.",
    meta: "42 GiB free",
    status: { label: "Healthy", tone: "success" as const },
  },
];

const BACKLOG: BacklogItem[] = [
  {
    id: "lane-a-tail",
    title: "Lane A · Gallery 44 GB Stream & Drive Quota",
    hostLabel: "Mini → Studio → Drive",
    group: "waiting",
    detail: "Streaming at 0.07–0.17 MB/s over 802.11n Wi-Fi (Thunderbolt/Ethernet cable recommended). Drive quota tab open in Studio Chrome (script access blocked).",
    meta: "For review · 44 GB",
    status: { label: "Waiting", tone: "warning" },
  },
  {
    id: "pod-receipts",
    title: "Lane E · Podcast RSS Video Fix & Ongoing Posting",
    hostLabel: "Studio · Mini · Air · Box",
    group: "waiting",
    detail: "Ep 1 LIVE on Apple, Spotify & YouTube; RSS still encloses MP3 despite live 94.5 MB MP4. Needs OK to update feed.xml + Apple Connect re-login on Studio (Item 13).",
    meta: "For review · Item 13",
    status: { label: "Waiting", tone: "warning" },
  },
  {
    id: "site-deploy",
    title: "edgardelacruz.com DNS & Host Choice",
    hostLabel: "Box · Web",
    group: "waiting",
    detail: "Updated locally (/workspace/edgardelacruz-site-20261202.zip); blocked on NXDOMAIN (Porkbun) and host choice (Cloudflare Pages, Vercel, or Shopify).",
    meta: "For review",
    status: { label: "Waiting", tone: "warning" },
  },
  {
    id: "mini-git-cleanup",
    title: "Mini Git Cleanup & Reconcile",
    hostLabel: "Mac Mini",
    group: "waiting",
    detail: "5.09 GiB leftover .git/objects/pack/tmp_pack_erMuoq pack file + reconciling local main (3 commits behind). Zero deletions until approved.",
    meta: "For review · 5.09 GiB",
    status: { label: "Waiting", tone: "warning" },
  },
  {
    id: "cleanup-ok",
    title: "Lane D · Per-Host Cleanup & Air Local Reclaim",
    hostLabel: "Studio · Mini · Air · Box",
    group: "next",
    detail: "4-host disk audit complete: Air is 93% full with 15–25+ GB local reclaim; 20–22 GB offload fits 26 GB Drive headroom. Zero deletions until verified.",
    meta: "26 GB headroom",
    status: { label: "Next up" },
  },
  {
    id: "governance",
    title: "Per-Prompt Git-Tree & Rhizomic SOP Governance",
    hostLabel: "All Hosts",
    group: "standing",
    detail: "Every prompt or significant action routes to its modular sub-app, commits and pushes GbotAR0 (strictly separate from AGNG2), and updates SOPs and master records.",
    meta: "Standing rule",
    status: { label: "Standing" },
  },
];

const COMPLETED = [
  {
    text: "SOP-Four-Host-Maximization + 7 sub-app READMEs + new GbotAR0 Apps Directory Page",
    done: true,
    meta: "All Hosts",
  },
  {
    text: "SOP-Parallelism, SOP-Sequentialism & SOP-WorkStealing pushed to GbotAR0 GitHub (43e28c51)",
    done: true,
    meta: "GitHub",
  },
  {
    text: "All 5 canonical GbotAR0 files SHA256-matched across Studio, Mini, Air, and Box",
    done: true,
    meta: "4 Hosts",
  },
  {
    text: "Four-host disk audit complete (Air 93% full, 15–25+ GB local reclaim; 20–22 GB fits 26 GB Drive headroom)",
    done: true,
    meta: "4 Hosts",
  },
  {
    text: "Step 1 · Publishing Split (130.4 MB runnable + 43.98 GiB extras) & both Desktop symlinks re-pointed and verified",
    done: true,
    meta: "Mac Mini",
  },
  {
    text: "Dedicated passwordless Mini→Studio SSH key installed and verified over 192.168.1.156",
    done: true,
    meta: "Mini → Studio",
  },
];

export default function App() {
  const [hostFilter, setHostFilter] = useState<HostFilter>("all");
  const [backlogFilter, setBacklogFilter] = useState<BacklogFilter>("all");

  const visibleAgents =
    hostFilter === "all"
      ? ACTIVE_AGENTS
      : ACTIVE_AGENTS.filter((a: AgentItem) => a.hosts.includes(hostFilter));

  const visibleBacklog =
    backlogFilter === "all"
      ? BACKLOG
      : BACKLOG.filter((b: BacklogItem) => b.group === backlogFilter);

  return (
    <Page
      title="Agents & Backlog"
      summary="Cross-chat task allocation across the enforced 4–6 workstream cap (45 aspirational pool), main-agent-first standing rules, universal 4-sub-agent overflow pool, and queued backlog. Status as of Dec 2, 2026, 9:35 AM ET."
      width="wide"
    >
      <Section heading="Snapshot">
        <Text>
          Incoming tasks from every chat in Edgar's sidebar route through GbotQ1 into the global execution pool (4–6 concurrent cap; 45 aspirational pool). Five Stage 3 lanes are active under GbotAR0 with one slot open, four reports cleared, and four items await review.
        </Text>
        <Metrics
          metrics={[
            { value: "5 / 6", label: "Global Pool Active", detail: "4–6 cap · 45 aspirational" },
            { value: "1", label: "Idle Execution Slot", detail: "Ready for SOP-WorkStealing" },
            { value: "4", label: "Hosts Online", detail: "Studio · Mini · Air · Box" },
            { value: "70 GB", label: "Drive Budget", detail: "48.2 GB allocated · 21.8 GB free" },
          ]}
        />
      </Section>

      <Section heading="Task Allocation & Main Agents Roster">
        <Text>
          Cross-chat global pool tracking across all sidebar chats: each main agent is Active with its own visible task list, attempts work itself first, and routes overflow to a universal 4-sub-agent pool.
        </Text>
        <Table
          columns={[
            "Main Agent",
            "Chat Status",
            "Role",
            "Active Lanes",
            "Idle / SOP-WorkStealing",
          ]}
          rows={MAIN_AGENTS_ALLOCATION}
        />
        <Rows rows={MAIN_AGENT_TASK_LISTS} />
        <Rows rows={ALLOCATION_RULES} />
      </Section>

      <Divider />

      <Section
        heading="Active Agents"
        actions={
          <Segmented<HostFilter>
            value={hostFilter}
            onChange={(v: HostFilter) => setHostFilter(v)}
            options={[
              { value: "all", label: "All", count: ACTIVE_AGENTS.length },
              { value: "studio", label: "Studio" },
              { value: "mini", label: "Mini" },
              { value: "air", label: "Air" },
              { value: "box", label: "Box" },
            ]}
          />
        }
      >
        <Rows
          rows={visibleAgents.map((a: AgentItem) => ({
            lead: a.hostLabel,
            title: a.name,
            detail: a.detail,
            meta: a.meta,
            status: a.status,
          }))}
        />
      </Section>

      <Divider />

      <Section heading="Hosts">
        <Rows rows={HOSTS} />
      </Section>

      <Divider />

      <Section
        heading="Backlog"
        actions={
          <Segmented<BacklogFilter>
            value={backlogFilter}
            onChange={(v: BacklogFilter) => setBacklogFilter(v)}
            options={[
              { value: "all", label: "All", count: BACKLOG.length },
              { value: "next", label: "Next up", count: BACKLOG.filter((b: BacklogItem) => b.group === "next").length },
              { value: "waiting", label: "Waiting", count: BACKLOG.filter((b: BacklogItem) => b.group === "waiting").length },
              { value: "standing", label: "Standing", count: BACKLOG.filter((b: BacklogItem) => b.group === "standing").length },
            ]}
          />
        }
      >
        <Rows
          rows={visibleBacklog.map((b: BacklogItem) => ({
            lead: b.hostLabel,
            title: b.title,
            detail: b.detail,
            meta: b.meta,
            status: b.status,
          }))}
        />
      </Section>

      <Section heading="Verified Complete" caption="Status as of Dec 2, 2026, 9:35 AM ET">
        <Checklist items={COMPLETED} />
      </Section>
    </Page>
  );
}
