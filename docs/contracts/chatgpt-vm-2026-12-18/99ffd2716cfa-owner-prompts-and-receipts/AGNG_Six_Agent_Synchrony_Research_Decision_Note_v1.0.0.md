# AG:NG Six-Agent Synchrony — research and decision note v1.0.0

## Decision

Do not create Sector 13 and do not install a second coordination stack. The present system already contains the necessary primitives:

- Sector 9: host-local Redis Streams, compact capsules, A2A tasking, one-shot Agentastic wakes and provider-invocation limits;
- Sector 10: resource-scoped computer-use custody and conflict serialization;
- Sector 11: exact Mini/Air counterpart routing, signed compressed cross-host spools, constrained SSH, Git refs/bundles and durable recovery;
- Sector 12: deterministic, structural and semantic retrieval;
- Agentastic.dev: isolated worktrees, persistent local/remote sessions, native Claude/Codex sessions, Grok Build through Agent Client Protocol, and a system-wide JSON `dev` control surface.

The leverage gap is therefore procedural: critical-path decomposition, exact session identity, capacity-aware dispatch, delta-only state, and uniform adoption across the six active roots. The two supplied prompts add that discipline without another daemon or state authority.

```text
                         Owner / existing AEN gates
                                    |
                  Mini canonical authority and integration
                    /               |                \
              MINI/A0           MINI/C0           MINI/G0
                 |                  |                  |
       exact counterpart   exact counterpart   exact counterpart
       signed capsules     signed capsules     signed capsules
                 |                  |                  |
               AIR/A0            AIR/C0            AIR/G0
          audit compute      code/test compute     ops/test compute

  Agentastic = isolated execution/session control
  Sector 9/11 = durable task and result transport
  Sector 10 = singleton-resource custody
  Sector 12 = retrieval
  AEN = sole canonical authority/ledger
```

The Air worktrees are disposable computation surfaces, not replicas of canonical authority. The Mini counterpart verifies and applies; Air never publishes or approves.

## Named applications

| Candidate | What the primary project actually provides | Fit for six-agent synchronization | Decision |
|---|---|---|---|
| OpenSearch | Distributed search/analytics, normally deployed as a substantial service or Docker workload | Duplicates Sector 12 search and adds another indexed state plane | Do not install |
| “Cleark” | No authoritative GitHub project could be identified from the exact spelling | Unknown software cannot be safely admitted | Require exact URL; do not guess “Clerk” |
| Chainguard | Minimal/distroless container images, SBOMs and supply-chain hardening | Useful only after a container runtime/workload is selected; not orchestration | Conditional future container hardening |
| Mem0 | Agent memory extraction and retrieval using an LLM, embeddings and a vector store | Competes with Sector 12 and risks turning generated memory into a second truth plane | Do not install |
| Meticulous | Recorded-interaction replay and visual/functional end-to-end testing for web apps | Potentially useful for a specific Fieldbook/browser QA lane, not coordination | Separate later evaluation |
| Port | Internal developer portal, catalog, scorecards and automation | High platform overhead and duplicates local operational views | Do not install |
| Roboflow | Local/hosted computer-vision inference and visual workflows | Relevant only to an explicit vision task under Sector 10 | Separate later evaluation |

## Alternatives considered

1. **Agentastic native capabilities — adopt now.** Current documentation exposes isolated worktrees, persistent remote sessions, structured provider transports and `dev --json` status/send operations. These are already closest to the six running sessions and avoid another bridge.
2. **Git worktrees and bundles — adopt now.** Worktrees isolate concurrent modifications on each host. Bundles transfer Git objects with prerequisite verification without a shared writable tree or live server-side push.
3. **Existing Redis Streams and Sector 11 spools — reuse.** Redis consumer groups already provide durable host-local work distribution; Sector 11 already owns secure cross-host transport. Do not expose Redis across hosts.
4. **NATS JetStream — technically strong, presently duplicative.** Durable consumers, replay, key/value and object storage would be useful in a greenfield system, but here NATS would become a second queue/state fabric with reconciliation burden.
5. **Temporal, Nomad, Ray or Dask — defer.** These solve durable business workflows, cluster scheduling or distributed Python compute. They do not transparently pool vendor-agent inference, and their operational cost is unjustified for two Macs and six bounded sessions.
6. **Syncthing or a network-mounted worktree — reject for canonical source.** File synchronization does not serialize Git indexes or custody and conflicts with the explicit no-shared-writable-worktree rule.
7. **General Agentastic Remote SSH using the Sector 11 relay key — reject.** Agentastic remote workspaces can be useful, but the forced-command relay credential must remain constrained. Any general remote workspace needs a separate, explicitly reviewed non-admin identity.

## Efficiency policy

- Compute moves; authority does not.
- Dispatch DAG nodes, not conversations.
- Send hashes, paths, patches/bundles and citations, not repeated corpus text.
- Wake on verified work, never to remain “active.”
- Track one exact counterpart per root and preserve Sector 9 WIP limits.
- Measure wall time, queue delay, bytes, provider calls, retries, conflicts and owner interventions before claiming acceleration.
- An optimized run may install nothing. Reusing a verified primitive is preferable to adding a fashionable service.

## Primary sources

- [Agentastic provider transports](https://www.agentastic.dev/docs/features/providers)
- [Agentastic system-wide dev CLI](https://www.agentastic.dev/docs/reference/dev-system)
- [Agentastic Git worktrees](https://www.agentastic.dev/docs/how-to/git-worktrees)
- [Agentastic release notes](https://www.agentastic.dev/whats-new)
- [Codex AGENTS.md discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Git worktree](https://git-scm.com/docs/git-worktree)
- [Git bundle](https://git-scm.com/docs/git-bundle)
- [OpenSearch installation](https://docs.opensearch.org/latest/install-and-configure/)
- [Chainguard Containers](https://edu.chainguard.dev/chainguard/containers/overview/)
- [Mem0](https://github.com/mem0ai/mem0)
- [Meticulous SDK](https://github.com/alwaysmeticulous/meticulous-sdk)
- [Port](https://github.com/port-labs)
- [Roboflow Inference](https://github.com/roboflow/inference)
- [NATS JetStream](https://docs.nats.io/concepts/jetstream)
- [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)

