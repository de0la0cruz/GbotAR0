# ChatGPT VM Operational Runbooks & Codex Steering Prompts (Dec 19, 2026)

Integrated from `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/` (**542 files, 3.48 MB**). Reference runbooks and steering prompts — none install background timers or daemons automatically.

## 1. PEACH Inbox Watchers
- `AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1/` — Initial root-agnostic inbox watcher pattern with SHA-256 receipt sidecars.
- `AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1_1/` — v1.1 hardening for referential inbox polling.
- `AGNG_ROOT_DESCENDANT_PEACH_INBOX_WATCHER_v1_2/` — Root + descendant inbox watcher for parent/child agent relay receipts.

## 2. Three-Root Handshake & Custody Repair (`CUR0_THREE_ROOT_*`)
- `CUR0_THREE_ROOT_HANDSHAKE_PEACH_ACTIVATION_v3/` — Three-root handshake and PEACH activation protocol.
- `CUR0_THREE_ROOT_DUAL_ENDPOINT_HANDSHAKE_CUSTODY_REPAIR_v4/` — Dual-endpoint handshake custody repair and reconciliation.

## 3. Fork A Deployment & Software Custody Sequence (`FORK_A_*`)
- `FORK_A_SEVEN_ADDRESS_AUTOMATION_WORK_ORDER_v1/` — Step-2 account profile and seven public Bech32 address workflow.
- `FORK_A_STEP1_DIRECT_EXECUTION_AUTHORIZATION_v2/` — Direct execution authorization (removing hardware-custody pre-block).
- `FORK_A_STEP3_STEP4_EXECUTABLE_FREEZE_AND_OWNER_ACCEPTANCE_v1/` — Executable value-profile freeze and owner acceptance.
- `FORK_A_STEP5_TO_PUBLIC_DEPLOYMENT_EXECUTION_AUTHORIZATION_v1/` — Step 5 production deployment execution authorization.
- `FORK_A_STEP5_5_SOFTWARE_ONLY_CUSTODY_AND_PUBLIC_DEPLOYMENT_SUCCESSOR_v2/` — Step 5.5 software-only custody successor.
- `FORK_A_POST_DEPLOYMENT_SOFTWARE_CUSTODY_ASSURANCE_v3/` — Post-deployment software-custody assurance after verified green deploy.

## 4. Codex Steering Prompts (`codex-steering-prompts/` — 24 files)
- **Bootstrap & Architecture:** `HELP_BOOTSTRAP_SHARED_STEERING_PROMPT.v3.md`, `OpenAI_Codex_Steering_Prompt_AGNG_Grok_Build_Green_Book_Key_Pen_Bootstrap.v1.md`, `OpenAI_Codex_Final_Steering_AGNG_Self_Reductive_Code_Envelope.v3.md`, `OpenAI_Codex_Cojoint_Addendum_AGNG_xAI_API_Credential_Broker.v1.md`
- **Phase 6B & Phase 7 (Portal, Artifact Studio, Hotfixes):** `...Phase6B_Hybrid_Local_Owner_Cloud_Member_Portal.v1.md`, `...Phase6B_Stage1_to_Live_Activation.v1.md`, `...Phase7_Agentic_Artifact_Studio.v1.md`, `...Phase7_Live_Agentic_Artifact_Studio.v2.md`, `...Phase7_1_CSRF_Corpus17_Chat_Hotfix.v1.md`, `...Phase7_3_Grounded_Chat_Failure_Hotfix.v1.md`
- **Recovery, Antibody & RCA:** `...Interphase_Halt_Recovery_Antibody_and_Owner_Full_Live_Console.v1.md`, `...Recursive_Recovery_Covenant_and_iCloud_Local_Root_Decoupling.v1.md`, `...Recovery_Learning_RCA_Action_and_Practice_Index.v1.md`, `...Antibody_Acceleration_and_Blockchain_Return.v1.md`, `...Adaptive_Fault_Throttle.v2.md`
- **Corpus, Dual Ledger & Rhizome:** `...Sacred_Input_Derivative_Artifact_Dual_Ledger_Parallel_Integration.v1.md`, `...Derivative_Rhizomic_Index_Library.v1.md`, `...Seed_Terminology_Only_Integration.v1.md`, `...Proof_of_Resonance_28_Source_Corpus_and_Scalability.v2.md`
- **Blockchain, STARK, PoS & Devnet:** `...Three_Deployment_Live_Ratchet_and_Blockchain_Integration.v1.md`, `...STARK_and_Architecture_Completion.v1.md`, `...PoS_and_Tokenomics_Architecture.v1.md`, `...Sovereign_Devnet_Wallet_DEX_Typed_Assets_and_OnChain_Art.v1.md`, `...Proof_of_Resonance_Consensus_and_Economic_Staking_Separation.v1.md`
