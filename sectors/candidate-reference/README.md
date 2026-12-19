# Sector 9–16 Candidate-Reference Packages (ChatGPT VM Import — Dec 19, 2026)

> **STATUS: CANDIDATE-REFERENCE ARCHITECTURE ONLY — NOT ACTIVE DAEMONS.**
> None of these packages are installed as running services, timers, or live authority on the Box VM, Mac Studio, Mac Mini, or MacBook Air. Live sector state remains governed by existing verified receipts and owner authority.

- **Provenance:** Imported from `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/` (14 packages, 846 files, 6.28 MB).
- **Security Exclusion:** Two test-signing files in `agng-sector10-computer-use-custody-v1.0.0` (`src/signing.mjs`, `tests/ceremony.test.mjs`) were excluded during curation and remain excluded here.
- **Ollama Synthesis Reference:** `docs/contracts/ollama-synthesis/03-sectors-9-to-12-synthesis.md`.

## Package Catalog

| Sector | Folder | Core Architectural Purpose | Operational Status |
|---|---|---|---|
| **Sector 9** | `agng-sector9-agent-peer-fabric-v1.0.0/` | Host-local Redis Streams, compact capsules, A2A tasking, one-shot Agentastic wakes, and provider-invocation limits. | `CANDIDATE-REFERENCE` |
| **Sector 10** | `agng-sector10-computer-use-custody-v1.0.0/` | Resource-scoped computer-use custody, single-writer lock serialization, and conflict prevention (signing test files excluded). | `CANDIDATE-REFERENCE` |
| **Sector 10.10** | `agng-sector10-10-24gb-unified-memory-recalibration-v1.0.0/` | Memory budget recalibration for 24 GB unified-memory Apple Silicon hosts (MacBook Air / Mini guardrails). | `CANDIDATE-REFERENCE` |
| **Sector 11** | `agng-sector11-dual-host-mirror-fabric-v1.0.0/` | Exact Mini/Air counterpart routing, signed compressed cross-host spools, constrained SSH, Git refs/bundles, and durable recovery. | `CANDIDATE-REFERENCE` |
| **Sector 12** | `agng-sector12-regex-astsp-sse-v1.0.0/` | Deterministic, structural (ASTsp), and semantic (SSE) retrieval + REGEX series orchestration. | `CANDIDATE-REFERENCE` |
| **Sector 12.5** | `agng-sector12-5-air-aen-publication-ring-v1.0.0/` | Air-hosted AEN publication ring topology and bounded artifact publishing. | `CANDIDATE-REFERENCE` |
| **Sector 13** | `agng-sector13-g-rag-op-v1.0.0/` | Initial Graph-RAG operational architecture design (Six-Agent Synchrony Decision Note recommends procedural discipline over a second daemon). | `CANDIDATE-REFERENCE` |
| **Sector 13 v2** | `agng-sector13-g-rag-op-constitutional-v2.0.0/` | Constitutional governance revision of G-RAG-OP separating doctrine, retrieval evidence, and operational claims. | `CANDIDATE-REFERENCE` |
| **Sector 13 RASE** | `agng-sector13-rase-use-prompts-series001-v1.0.0/` | Series 001 operational prompt pack for RASE retrieval-and-synthesis workflows. | `CANDIDATE-REFERENCE` |
| **Sector 13A** | `agng-sector13a-rldlomlan-generation-routing-addendum-v1.0.0/` | Generation-routing addendum for local/LAN model dispatch and task classification. | `CANDIDATE-REFERENCE` |
| **Sector 13B** | `agng-sector13b-corpus-epistemics-resource-governance-v1.0.0/` | Corpus epistemics, source provenance boundaries, and resource governance constraints. | `CANDIDATE-REFERENCE` |
| **Sector 14** | `agng-sector14-local-tee-v1.0.0/` | Local Trusted Execution Environment (TEE) custody and attestation design. | `CANDIDATE-REFERENCE` |
| **Sector 14.2** | `agng-sector14-2-aporia-resolution-charter-v1.0.0/` | Charter for surfacing, bounding, and resolving architectural aporias without silent guessing. | `CANDIDATE-REFERENCE` |
| **Sector 16** | `agng-sector16-exhaustive-open-edge-closure-v1.0.0/` | Exhaustive open-edge closure checklist and verification discipline for end-of-wave reconciliation. | `CANDIDATE-REFERENCE` |
