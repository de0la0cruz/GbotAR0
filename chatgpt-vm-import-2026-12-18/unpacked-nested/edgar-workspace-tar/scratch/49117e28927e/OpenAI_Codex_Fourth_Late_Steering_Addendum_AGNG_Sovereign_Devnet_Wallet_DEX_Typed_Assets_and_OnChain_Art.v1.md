# OpenAI Codex fourth late-binding steering addendum: AGNG sovereign PoS devnet, wallet, typed assets, decentralized exchange, genesis allocation, and native on-chain art

Addendum identity: `agng-sovereign-devnet-wallet-dex-native-assets-steering-v1`

Date: 2026-07-18

Application: `• AntiGod_:_NotGod •` (`AG:NG`) Corpus Architect / Regular Exchange

Existing private ledgers: User Output Ledger (`UOL`) and Owner Change Ledger (`OCL`)

Economic network governed by this addendum: AGNG Economic Network (`AEN`)

Instruction class: late-arriving, narrow-supersession, completion-oriented implementation and commit instruction

Execution timing: read immediately; reconcile without interrupting the active Phase 6B/ledger task; implement at its first recoverable file-safe checkpoint in the same repository through an isolated dependent worktree or nonconflicting branch

Production posture: build and commit a real, runnable local devnet implementation marked `DEVNET / NO EXTERNAL VALUE INTENDED`; do not launch a public testnet, mainnet, public token, real-value market, bridge, hosted wallet, or custodial service

---

## 0. How this addendum enters the queued instruction stack

Read this addendum only after, and together with, these four instructions in this exact order:

1. `OpenAI_Codex_Prompt_AGNG_Sacred_Input_Derivative_Artifact_Dual_Ledger_Parallel_Integration.v1.md`
   - audited SHA-256: `de5f746685e821ccc0e8dd999974497448b66a559f0efb583a1cb87133f6af4c`
2. `OpenAI_Codex_Late_Steering_Addendum_AGNG_Derivative_Rhizomic_Index_Library.v1.md`
   - audited SHA-256: `7adb580596bb917b34448cef21e868df7a2ad07f27649e6387ffae5b2d0500cc`
3. `OpenAI_Codex_Second_Late_Steering_Addendum_AGNG_STARK_and_Architecture_Completion.v1.md`
   - audited SHA-256: `8fb73cf16b8d33905cb71a55f480f4c9705043c37eb732a537f8c97be2892251`
4. `OpenAI_Codex_Third_Late_Steering_Addendum_AGNG_PoS_and_Tokenomics_Architecture.v1.md`
   - audited SHA-256: `08e9a80aafc3d767d195cb7ef8e9bf7243c1656e05ae680856eb45f8e23f02f3`

The audited stack contains 5,554 lines, 40,182 whitespace-delimited words, and 304,655 bytes. Do not substitute similarly named revisions without reporting their checksums and producing a semantic delta.

This is not a replacement architecture and not permission to restart completed work. It is a late steering package whose job is to convert a set of capabilities that the third addendum merely reserved into a committed, runnable, local-devnet implementation. Reuse every correct repository fact, ADR, schema, test, contract, migration, security control, and implementation already present. Implement only missing deltas.

If the queued work has not started, integrate this before its implementation plan freezes. If it is in discovery, add the requirements to the same discovery and file-ownership map. If it is writing code, finish the current atomic operation, checkpoint it, and integrate this at the next conflict-free boundary. If it has already committed, create a dependent additive commit series. Never cancel, duplicate, rebase away, or silently overwrite the queued work.

### 0.1 What the audit establishes

The four earlier instructions do **not** guarantee that the following exist as committed implementation:

- a sovereign AGNG proof-of-stake node;
- a one-command one-validator local chain;
- a node-deployer package for later operators;
- an in-application wallet creation and wallet-management interface;
- an external-wallet connector;
- a user fungible-token factory;
- a decentralized-exchange/AMM implementation and interface;
- a native, fully on-chain art object whose complete content is consensus available;
- a transaction model that makes it impossible to spend an art object as a fee;
- a mandatory nonzero, transparently classified founder/originator genesis allocation;
- a separately classified genesis-validator bootstrap stake;
- adversarial enforcement that no nonnative token can obtain consensus or protocol-governance power;
- commit-level evidence that all of these are real rather than prose, flags, mocks, or schemas.

The third addendum deliberately made most economic paths architecture reservations and kept executable flags false. This addendum therefore creates a **local-development exception only** and a stricter completion contract. Production flags and legal gates remain fail closed.

### 0.2 Completion meaning

For this addendum, `implemented` means all of the following:

1. real, non-mock, maintainable local-devnet source is present in the actual repository;
2. the local devnet node starts and finalizes blocks;
3. the application exposes working wallet, asset, on-chain art, and exchange paths against that devnet;
4. tests execute the real paths rather than mocks alone;
5. the implementation is documented and recoverable;
6. secrets and test keys are not committed;
7. all inherited privacy and no-bridge regressions pass;
8. the changes are committed in an auditable Git series;
9. the final report gives commit SHAs, manifests, checksums, commands, and evidence;
10. every file created or modified for AEN is committed. Required AEN work may not remain staged, modified, or untracked. Preexisting unrelated user changes may remain only when recorded in the baseline ledger, byte-identical after this task, outside the AEN file-ownership map, and explicitly listed; they do not create an AEN dirty-worktree exception.

An ADR, interface, placeholder, disabled production flag, generated type, diagram, or passing mock test is not by itself implementation.

No prompt can factually guarantee a future execution result. Codex must not state that these features are committed until it has produced and verified the commits. This addendum makes that evidence the completion gate.

### 0.3 Requirement-closure matrix

Codex must maintain this matrix in its execution ledger and replace `PENDING` only with repository evidence:

| Owner requirement | Required committed result | Minimum completion evidence |
|---|---|---|
| Sovereign proof of stake | Real AEN node using maintained native-token PoS | finalized blocks, staking/slashing state transitions, source/version manifest |
| One active local node | `AGNG_SINGLE_OPERATOR_NON_BFT_DEVNET` | one-command clean bootstrap, health/finality, restart/restore |
| Future node deployers | versioned deployer package and `local-four` test profile | clean second-node join, genesis/state agreement, operator runbook |
| Wallet creation | built-in self-custodial devnet wallet through an isolated signer | create/backup/restore/send E2E; secret-boundary canary tests |
| External wallet | standard compatible connector without owner custody | connect, chain-ID check, direct human signature, disconnect E2E |
| Native token | canonical AGNG denomination and one EVM-visible representation | native manifest, dual-chain identity, balance/supply reconciliation |
| User-created tokens | fixed/capped official factory and `Create Token` UI | real creation/transfer/trade tests; native-authority bypass tests |
| Decentralized exchange | local on-chain AMM/router plus UI | real pool/liquidity/swap state, invariant/fuzz tests, no custody |
| Unique-art exchange | `ArtifactExchangeV0` fixed-price path | list/cancel/buy tests naming exact artifact and payment identity |
| Fully on-chain art | consensus-native `AGNGOnChainArtifact` | offline-after-sync reconstruction of all canonical bytes and metadata |
| Ordinals/Taproot lessons | typed artifact ownership, opaque commit/reveal, tagged/versioned commitments | artifact-never-fee property tests; no satoshi/UTXO overlay |
| Founder/originator allocation | nonzero transparent founder class, distinct validator bootstrap stake | allocation reconciliation, owner-wallet handoff, lock/vote tests |
| Native-only security/governance | nonnative value cannot become direct consensus/protocol authority | module/precompile/message bypass fuzz matrix |
| Transaction burn | every included user transaction burns 100% of native base fee | successful/reverted SDK/EVM block-level supply-delta tests |
| dApp capacity | narrow public interfaces and one sandboxed local example dApp | read plus human-signed test action; host/private capability denial |
| STARK continuity | precise inherited STARK statements only | verifier/program/version binding and quantum-nonclaim tests |
| Privacy/ledger separation | no AEN link to Sacred Input, UOL, OCL, or private DRIL data | cross-domain schema, bundle, database, network, and regression scans |
| Actual commitment | all required source/UI/tests/docs in atomic commits | final SHAs, clean AEN status, fresh-checkout full verification |

`PENDING`, `PARTIAL`, `BLOCKED`, and `VERIFIED_COMMITTED` are the only allowed states. `VERIFIED_COMMITTED` requires the evidence named above; it cannot be inferred from an ADR, mock, screenshot, generated type, or uncommitted worktree.

---

## 1. Narrow supersession and non-supersession

### 1.1 What this addendum narrowly supersedes

For the AEN local-devnet implementation only, this addendum supersedes earlier statements that:

- economic work is only an architecture reservation;
- Path A, an application token settled by an existing Ethereum network, is the presumptive product recommendation;
- only a minimal AGNG and one-of-one contract interface may exist locally;
- wallet routes, RPC clients, node deployers, token deployment, art minting, marketplace, or liquidity must remain entirely nonexecuting;
- official commercial-art content should default to an off-chain presentation pointer;
- a local internal exchange prototype is prohibited;
- user-created tokens, a native PoS devnet, and a built-in wallet are deferred in their entirety.

The new owner decision is:

> The AGNG product target is a separately bounded sovereign proof-of-stake economic network. Its first executable form is a `DEVNET / NO EXTERNAL VALUE INTENDED`, one-validator local development chain connected to the existing application. It must include a self-custodial wallet surface, typed user assets, fully on-chain art, and a local decentralized exchange. This is a bootstrap implementation, not a production launch, production-readiness claim, value guarantee, or decentralization claim.

### 1.2 What this addendum does not supersede

Nothing here weakens:

- Sacred Input (`S0`) protections;
- Private Raw Output (`S1`) protections;
- Publication Artifact (`S2`) consent and sanitization;
- the separation of `UOL`, `OCL`, and `AEN`;
- the prohibition on input hashes, input embeddings, input-derived tags, or input commitments;
- the independent mix/anonymity boundary;
- the prohibition on linking a private artifact, user, account, session, device, IP, or ingress event to a wallet;
- the prohibition on making private UOL receipts transferable;
- owner sovereignty over the canonical Regular Exchange;
- the noncanonical status, cohort/privacy thresholds, and owner approval gates of the Derivative Rhizomic Index Library (`DRIL`);
- the rule that market price, token ownership, trading volume, staking, or economic popularity cannot alter the Regular Exchange or promote a DRIL candidate;
- the separate genesis, keys, RPC, storage, contracts, queues, and authority domains of UOL and OCL;
- the no-state-bridge rule between UOL and OCL;
- the prohibition on an economic bridge into Sacred Input, private output, private archives, UOL, OCL, or DRIL internals;
- the rule that a commitment proves only a specified state transition or inclusion, not autobiographical truth, authorship, therapeutic efficacy, philosophical correctness, or historical occurrence of a lived experience;
- the ZK-STARK scope and nonclaims except where this addendum adds further cryptographic-coverage precision;
- legal, tax, sanctions, health-privacy, IP, custody, broker/exchange, and real-value launch gates;
- no public deployment, public testnet, faucet funding, mainnet, sale, airdrop, bridge, leverage, lending, custody, or external user funds without a later explicit owner checkpoint.

### 1.3 Three networks remain three networks

Maintain these as different security and data domains:

| Domain | Purpose | Consensus | Economic status | May contain |
|---|---|---|---|---|
| UOL | batched commitments to sanitized, consented derivative artifacts | inherited private QBFT/PoA | noncommercial | batch commitments and status only |
| OCL | owner software/ontology/release provenance | inherited private QBFT/PoA | noncommercial | signed release commitments only |
| AEN | AGNG native staking, public typed assets, on-chain public art, and exchange | sovereign PoS target; one-validator local devnet first | devnet/no external value intended in this addendum | public economic state only |

Do not migrate UOL or OCL onto AEN. Do not reuse UOL/OCL validator keys, accounts, contracts, chain IDs, databases, queues, receipts, or archive identifiers. Do not use AEN wallet addresses as Cloud Member identities.

---

## 2. Terminological and historical corrections Codex must preserve

### 2.1 Proof of stake

Use `proof of stake`, not `proof of staking`.

Besu QBFT is permissioned proof of authority. It does not become proof of stake because an account locks a token or because approved validators own tokens. UOL and OCL remain accurately labeled private QBFT/PoA ledgers.

The AEN may be called proof of stake only when a maintained consensus/runtime implementation actually demonstrates:

- native-token bonding;
- validator-set selection by bonded native stake;
- block proposal and voting;
- greater-than-two-thirds voting-power commits/finality under the selected engine;
- delegation and undelegation where enabled;
- activation and exit;
- liveness handling;
- double-sign evidence;
- protocol-defined jailing and slashing;
- supply/reward accounting;
- deterministic replay from genesis.

### 2.2 One node

One validator on one Mac is a useful bootstrap and developer environment. Name it exactly:

`AGNG_SINGLE_OPERATOR_NON_BFT_DEVNET`

It does **not** provide Byzantine fault tolerance, independent finality, censorship resistance, validator decentralization, economic independence, or decentralized permanence. A validator process, container, AI agent, worker, or VM controlled by the same owner and failure domain is not an independent validator operator.

Multiple implementation agents improve build throughput. They are not blockchain nodes, stake holders, archival replicas, voters, fault domains, or evidence of decentralization.

### 2.3 Taproot, Ordinals, and tokens

Taproot comprises:

- BIP 340 Schnorr signatures over secp256k1;
- BIP 341 SegWit v1 key-path and Merkleized script-path spending;
- BIP 342 Tapscript semantics and versioning hooks.

Taproot did not create Ordinals, BRC-20, Runes, or consensus-native Bitcoin tokens.

Ordinal theory is an application/indexer convention that assigns serial identities to satoshis and tracks them through ordered transaction inputs and outputs. Inscriptions use Taproot script-path witness data through commit/reveal and no-op envelopes. BRC-20 is an experimental off-chain balance convention interpreted from inscriptions. These are not models for AGNG consensus ownership.

The Bitcoin failure to avoid is precise: an inscription and ordinary BTC coexist in a normal UTXO; a wallet without ordinal-aware coin selection can spend the inscription-bearing satoshi to another output or to fees. AGNG must make that class of accident impossible at consensus level, not merely unlikely in one wallet UI.

### 2.4 Founder allocation

Being first does not mathematically require a founder allocation, guarantee fairness, guarantee future value, or guarantee that the founder will forever hold more than later users. Treat founder allocation as an intentional and legally sensitive genesis policy.

Do not describe Bitcoin as a formal founder premine precedent. Satoshi mined under the public proof-of-work rules; Bitcoin's design uses issuance to reward block production. Ethereum's disclosed sale/genesis/endowment structure is a closer precedent for an explicit classified initial allocation. Historical precedent supports disclosure and reproducibility, not automatic fairness or a specific AGNG percentage.

### 2.5 Unique on-chain art

A unique transferable on-chain artifact is NFT-like technically and may be treated as a digital collectible legally even if the interface calls it an `artifact`, `inscription`, or `testament`. Do not claim that fully on-chain bytes make it categorically not an NFT.

The user requirement is narrower and technically important:

> The official AGNG art primitive must not be a token whose essential art is merely a mutable web-domain, Dropbox, HTTP, IPFS, Arweave, or other off-chain URL. Its complete canonical content and normative metadata must be reconstructable from chain data alone.

---

## 3. Default sovereign stack decision

### 3.1 Preferred implementation

Unless the actual queued repository has already committed a different maintained sovereign PoS/EVM stack that satisfies every invariant below, use:

- Cosmos SDK for the application state machine;
- CometBFT for BFT consensus;
- Cosmos EVM for EVM JSON-RPC and Solidity compatibility;
- the Cosmos staking, slashing, distribution, governance, bank, mint/fee, genesis, and upgrade modules only as explicitly selected;
- a custom, narrowly scoped AGNG native-artifact module where EVM contract storage alone cannot meet consensus-native typed-artifact requirements cleanly;
- Solidity contracts for the local DEX and, where safe, user-token templates;
- Foundry for contract tests if consistent with the repository;
- the existing repository's pnpm/TypeScript/Next.js conventions for application integration.

Record exact upstream versions, commits, checksums, licenses, support status, and known security advisories. Cosmos EVM is a v0.x/pre-1.0 component and has had security advisories; treat this as a build-blocking audit fact. Pin a reviewed supported release, disable every unneeded module/precompile, and do not expose real value until independent review.

Disable IBC, external bridge precompiles, cross-chain transfers, public RPC, and any module not required for the local devnet. The previous no-bridge invariant remains absolute for this deliverable.

Commit and verify a machine-readable compiled-module allowlist, transaction-message allowlist, static-precompile address/bytecode allowlist, dynamic-precompile/token-pair allowlist, and module-account permission table. Do not inherit an example chain's `DefaultStaticPrecompiles` or equivalent defaults. Disable IBC transfer, ICS-20, ICS-02, vesting precompiles, arbitrary ERC-20/native token-pair registration, and every module/precompile not explicitly needed. Disable `x/authz` and `x/feegrant` in AEN v1 unless a dedicated ADR and adversarial tests prove that every permitted grant/fee path preserves founder locks, native-only protocol authority, direct human signing, and universal native base-fee burn. When disabled, tests must prove rejection rather than imply availability.

### 3.2 Alternative stack

Codex may retain another already-selected maintained sovereign PoS stack only if an ADR proves that it supplies:

- actual native-token PoS rather than stake-gated PoA;
- a reproducible one-validator local mode;
- validator bonding, delegation if selected, exit, liveness, jailing, and slashing;
- deterministic finality and state replay;
- native asset and governance separation;
- EVM or equivalent contract support sufficient for the required DEX and STARK verifier;
- wallet tooling;
- exact license/security/support parity or superiority;
- equal isolation from UOL/OCL;
- an operator path from one local node to independently operated validators.

Do not invent a consensus protocol. Do not merge Bitcoin Core, Ethereum clients, Solana/Agave, Besu QBFT, and CometBFT code. Reuse maintained upstream components through configuration, modules, contracts, and narrow adapters.

### 3.3 AEN identity

Reserve and document distinct development identity:

```text
network_name = AGNG Economic Network Devnet
network_class = AGNG_SINGLE_OPERATOR_NON_BFT_DEVNET
cosmos_chain_id = agng-devnet-1       # or a collision-checked equivalent
evm_chain_id = collision-checked numeric DEVNET-only value
caip2_cosmos_id = cosmos:<resolved-cosmos-chain-reference>
caip2_evm_id = eip155:<resolved-evm-chain-id>
bech32_account_prefix = versioned AGNG prefix
bech32_validator_prefix = versioned AGNG validator prefix
evm_address_mapping = explicit reviewed Cosmos-EVM mapping/version
display_denom = AGNG
base_denom = versioned 18-decimal devnet denomination
base_denom_exponent = 18
native_asset_id = immutable genesis constant
external_value_intended = false
redemption_promise = false
public_network = false
bridge_enabled = false
```

Create one machine-readable `NativeAssetManifest` and one `NetworkIdentityManifest` that bind the Cosmos transaction domain, EVM transaction domain, CAIP-2 identities, 18-decimal denom metadata, address mapping, native asset identity, staking bond denomination, governance deposit/vote calculator, fee market, distribution/mint handlers, bank/EVM representation, precompile allowlist, and wallet derivation scheme. Abort startup if any configured identity differs. Use an 18-decimal devnet base denomination compatible with Cosmos EVM; do not enable `x/precisebank` unless a later ADR demonstrates a concrete requirement and re-proves every supply invariant.

Cosmos SDK messages use the Cosmos string chain ID, account number, and sequence domain. EVM transactions and EIP-712 typed data use the numeric EIP-155 chain ID and nonce/domain separator. Do not collapse them into one untyped `chain_id`. Configure and pin `eth_secp256k1`, Ethereum BIP-44 coin type/path semantics where required by the selected Cosmos EVM release, and the Bech32-to-`0x` conversion. Add same-mnemonic/address-parity test vectors across the CLI, built-in wallet, and MetaMask-compatible path. Document and test whether native staking/governance uses reviewed Cosmos EVM precompiles or a separate Cosmos signer. Wallet sends, staking, and governance must all resolve to the same intended native owner balance under the selected mapping.

Use one exact canonical native bank/ERC-20 representation. If the pinned Cosmos EVM version already supplies a canonical native representation/wrapper, do not deploy a duplicate WAGNG contract. Pin a fixed precompile allowlist; disable ICS-20/ICS-02 and unneeded token-pair/dynamic precompiles.

Do not select or publish the production chain IDs, production supply, production decimals, production genesis time, production validator keys, production RPC endpoints, or mainnet branding in this task. The devnet constants must be visibly namespaced `TEST_ONLY` or `DEVNET`.

### 3.4 Cost truth

The one-node local devnet should use existing owner hardware and open-source software and should not incur a recurring hosting charge merely to prove local functionality.

The inherited `$20` one-time and `$5/month` cloud allowance does not credibly fund a public sovereign PoS network with independently operated validators, archival replication, public RPC, indexer, monitoring, backups, security response, and meaningful availability. Do not hide those costs in Netlify/Supabase estimates or count owner-controlled same-host processes as cost-free independent infrastructure. Before public testnet or mainnet, produce a new itemized cost model and obtain an explicit owner budget checkpoint. This does not block the committed local implementation.

---

## 4. Native-AGNG-only consensus and protocol governance

### 4.1 Consensus asset invariant

Exactly one native asset may secure AEN consensus: the canonical genesis-defined AGNG base denomination.

Only canonical native AGNG may:

- form validator self-bond;
- be delegated to validators;
- determine validator voting power;
- select or rank active validators;
- be exposed to consensus slashing;
- fund protocol-governance deposits;
- determine protocol-governance voting power where token voting is enabled;
- authorize consensus/runtime upgrades through the approved governance path;
- pay native gas in the initial implementation;
- receive protocol consensus issuance.

The check must use immutable asset identity/module denomination, never ticker, name, icon, metadata, price, contract interface, or a registry label.

This is a protected invariant of each released protocol version, not an ordinary mutable parameter. Any proposed upgrade that changes native asset identity, staking denomination, gas denomination, governance-weight source, module mint authority, or the nonnative-authority exclusion is a `CONSTITUTIONAL_MONETARY_MIGRATION`, requiring a separate signed manifest, long activation delay, full invariant suite, explicit owner/security review, validator/client opt-in, and new release identity. Ordinary AEN governance cannot change it. Social consensus can still fork software; do not claim the rule is metaphysically or eternally unchangeable.

### 4.2 Nonnative assets have zero protocol authority

None of the following may obtain consensus or AEN protocol-governance power:

- user-created fungible tokens;
- a token named or symbolized `AGNG`;
- wrapped AGNG (`WAGNG`);
- LP tokens;
- staking receipts;
- liquid-staking derivatives;
- artifact tokens;
- fractional or edition tokens;
- bridged representations;
- synthetic assets;
- oracle-valued collateral;
- DEX pool shares;
- a token with a higher price, market cap, supply, holder count, or liquidity than AGNG;
- a token temporarily acquired through a flash loan or same-block swap;
- a token controlled by the founder, owner, treasury, or a popular user.

Value may exceed native AGNG value. Protocol authority may not.

No exchange rate, oracle, AMM spot price, market cap, locked-value figure, social score, AI score, creator reputation, or DRIL recurrence measure may convert a nonnative asset into validator or protocol-governance weight.

This guarantees zero **direct protocol authority** for nonnative assets; it cannot guarantee that their holders will never sell value for native AGNG, bribe/corrupt validators, buy validator businesses, or coordinate off protocol. Do not promise that AGNG will always outrank every other asset economically. Model residual economic capture through activation/unbonding delays, bonded-power concentration metrics, delegation caps or alerts, bribery/collusion scenarios, validator-affiliation disclosure, and incident/social-recovery procedures.

### 4.3 Governance boundaries

AEN protocol governance may govern only the defined economic network surface: supported module parameters, validator rules, upgrades, treasury actions, and other enumerated AEN matters.

AEN token governance must never govern:

- the canonical Regular Exchange;
- ontology or terminology admission;
- UOL or OCL;
- Sacred Input policy;
- owner Dropbox/OpenAI credentials;
- the local owner station;
- owner-authentication policy;
- DRIL canonical promotion;
- the private archive;
- user mental-health content;
- application-owner editorial judgment.

Owner sovereignty over the Regular Exchange does not grant arbitrary monetary mint, seizure, freeze, repricing, validator, or DEX powers. Keep the ontology-owner role, treasury role, genesis-founder role, validator-operator role, governance role, oracle role, relayer role, and wallet-holder role technically separate.

Configure the pinned Cosmos `x/gov` version with the staking-based voting-power calculator (for example, `NewDefaultCalculateVoteResultsAndVotingPower(stakingKeeper)` or its exact pinned-version equivalent), forbid alternative calculators in this release, and denominate governance deposits only in canonical native AGNG. Enumerate the exact message types governance may execute; deny arbitrary module authority, per-artifact mutation, native-identity changes, and unreviewed precompile calls.

Codex must document the pinned `x/gov` version's actual tally time and voting-power semantics; stock behavior must not be described as a proposal-start snapshot if it is not. For AEN v1, require a defined pre-vote/proposal-start bonded-power snapshot plus a minimum native-bond activation age. If the pinned SDK does not supply those semantics, implement and audit an explicit governance-power snapshot/eligibility module or keep public governance disabled and report the missing protection as a public-network blocker. Proposal deposits, quorum, supermajority thresholds where appropriate, timelocks, execution delays, replay protection, and emergency-power expiry remain required. Same-block transfer, WAGNG borrow, unwrap, swap, delegation, authz grant, or other temporary acquisition must not create proposal, quorum, or voting power. Consensus validator activation/unbonding remains governed by the selected staking module. Test WAGNG flash borrow→unwrap→delegate/vote, borrowed-native, same-block, delegated-power, wrapped-asset, precompile, `authz`, and symbol-confusion attacks.

Before any public/BFT/decentralization claim, report founder, treasury, team, and other affiliated economic ownership separately from their bonded voting power. Affiliated bonded power at or above one-third can halt CometBFT finality; at or above two-thirds can control commits. If those thresholds are not independently bounded, label the network centrally controlled regardless of total token distribution.

### 4.4 PoS functions required locally

The one-validator devnet must execute the real selected stack's:

- genesis validator creation;
- native AGNG self-delegation;
- block production;
- voting/commit finality;
- reward or explicitly configured zero-reward accounting;
- delegation and undelegation using `DEVNET / NO EXTERNAL VALUE INTENDED` test accounts;
- unbonding period under a shortened, clearly devnet-only configuration;
- validator exit/jailing;
- downtime tracking;
- double-sign evidence/slashing in a disposable adversarial test environment;
- supply reconciliation before and after fees, issuance, and slashing;
- protocol-governance proposal/vote path using native AGNG only.

Do not fake these with application database rows. They must be chain state transitions.

---

## 5. Node source, bootstrap, and deployer package

### 5.1 Required local profile

Implement a repository-native local profile that starts AEN on the owner's Mac with one active validator. Map commands to existing conventions, but expose equivalents of:

```text
pnpm aen:devnet        # idempotent init-if-needed + start + finality health check
pnpm aen:build          # or make/build equivalent
pnpm aen:devnet:init
pnpm aen:devnet:up
pnpm aen:devnet:status
pnpm aen:devnet:logs
pnpm aen:devnet:stop
pnpm aen:devnet:backup
pnpm aen:devnet:restore
pnpm aen:devnet:verify
```

An explicitly destructive `reset` command may exist for disposable devnet data only. It must require confirmation or a clearly named `--devnet`/`--force-devnet` guard and must never target UOL/OCL, the application Postgres database, Dropbox, the Regular Exchange, or production-like chain data.

The one-command path must work from the repository's documented canonical installed state. It must generate missing role-separated devnet keys, materialize the resolved instance genesis, start the node, wait for health, and verify at least one finalized block. Re-running it against the same initialized instance must not destroy or silently replace state.

### 5.2 Reproducibility

Deliver:

- actual AGNG node/application source and module wiring in the repository;
- genesis builder and configuration generator;
- node binary/container build target;
- versioned node-deployer bundle;
- pinned upstream framework source/dependencies sufficient to rebuild the node;
- deterministic build instructions;
- exact compiler/runtime/toolchain versions;
- lockfiles and module sums;
- container definitions if containers are used;
- SBOM;
- license inventory;
- dependency/advisory report;
- committed genesis template/allocation-vector hash and human-readable template manifest;
- per-initialization resolved instance genesis JSON, instance genesis SHA-256, and dual chain-ID record;
- module/contract bytecode hashes;
- node binary/image checksum;
- configuration schema;
- upgrade and rollback procedure;
- snapshot/export/import procedure;
- atomic preservation of the latest validator signing state (`priv_validator_state.json` or the pinned stack's equivalent);
- clean-machine bootstrap test.

Never commit a live mnemonic, private key, validator key, node key, treasury key, founder key, oracle key, or password. Devnet keys must be generated at initialization, stored outside Git, and clearly disposable.

Restore must compare the latest signed height/round/step and refuse stale validator-signing state; restoring older chain data with a newer-safe signer state requires a documented procedure. Never clone one validator private key onto two live processes. A stale/cloned signer can double-sign and be slashed.

Do not demand one hard-coded genesis hash while also generating random keys. Commit a deterministic `GENESIS_TEMPLATE_HASH`. Initialization generates role-separated keys, resolves symbolic founder/validator/treasury/test-user roles to public addresses, materializes the instance genesis from the template plus explicit public inputs, and emits a signed/checksummed `INSTANCE_GENESIS_MANIFEST` and `INSTANCE_GENESIS_HASH`. The same template and same explicit public inputs must reproduce the same instance bytes; separate fresh random initializations may have different instance hashes. Every joining/restoring node must use and verify the exact selected instance genesis. CI may use public non-secret deterministic test vectors that are forbidden as operational keys.

### 5.3 Network exposure

For `local-one`:

- bind RPC, REST, gRPC, metrics, and administrative endpoints to loopback by default;
- do not expose validator RPC through Netlify, Supabase, the Phase 6B bridge, a public tunnel, or router port-forwarding;
- use unique chain ID and replay protection;
- deny unsafe/admin RPC unless a local operator explicitly activates it;
- place node and application calls behind a narrow typed adapter;
- redact secrets and transaction signing material from logs;
- display `Single-operator development network — not decentralized` in the UI.

### 5.4 Future node-deployer profiles

Provide code and documentation for:

1. `local-one`: one validator, loopback-only, disposable, no BFT claim;
2. `local-four`: four validator processes for integration/fault tests, still one physical/operator failure domain unless actually separated;
3. `public-testnet`: configuration template only in this task; requires at least four meaningfully independent operators before BFT/decentralization claims;
4. `mainnet`: documentation placeholder and explicit blocked state only.

The deployer kit for a future operator must cover:

- binary/image and genesis verification;
- node and validator key separation;
- sentry/peer/seed layout;
- P2P join procedure;
- state sync/snapshot verification;
- validator registration and native-AGNG bond;
- slashing protection and double-sign prevention;
- key backup and recovery;
- monitoring and alerting;
- upgrade coordination;
- firewall and RPC exposure;
- unbonding/exit;
- incident and rollback procedures.

Automate a test in which a fresh second node joins from published artifacts, reconstructs state, and agrees on the same chain/genesis/state identity. Do not count it as an independent production validator if it runs on the same Mac.

Run intentional double-sign/jailing/slashing adversarial tests only in a disposable `local-four` instance; checkpoint/reset it afterward. Do not intentionally double-sign or jail the sole persisted `local-one` validator, which could halt the chain. `local-one` may test configuration, evidence parsing, and accounting without compromising its live signing state.

For protocol upgrades, an `x/upgrade` governance plan schedules the height but does not install executable code. Require a signed/checksummed binary and SBOM, a matching preinstalled upgrade handler and migration, validator/operator coordination, and explicit rollback/halt instructions. Disable unverified Cosmovisor auto-download. Test both graceful halt when the matching handler binary is absent and successful state-preserving migration when it is present.

---

## 6. Genesis allocation and founder/originator treatment

### 6.1 Mandatory allocation classes

The genesis schema must include separate, nonoverlapping allocation classes:

```text
FOUNDER_ORIGINATOR_ALLOCATION
GENESIS_VALIDATOR_BOOTSTRAP_STAKE
PROTOCOL_TREASURY_ALLOCATION
COMMUNITY_ECOSYSTEM_ALLOCATION
FUTURE_VALIDATOR_AND_SECURITY_ALLOCATION
DEVELOPER_CONTRIBUTOR_ALLOCATION
DEVNET_LIQUIDITY_FIXTURE              # devnet only; zero/unset for production
```

`FOUNDER_ORIGINATOR_ALLOCATION` must be nonzero in the eventual production allocation manifest unless the owner later explicitly reverses this decision. It compensates disclosed origination, labor, risk, intellectual contribution, and early network formation. It must not be described as mathematically necessary, proof of truth, guaranteed fair, guaranteed valuable, or a right to perpetual control.

`GENESIS_VALIDATOR_BOOTSTRAP_STAKE` is a different class. It is bonded to initialize the validator and remains subject to PoS rules. Do not hide founder compensation inside validator stake or call the founder allocation itself security expenditure.

### 6.2 Numbers and owner checkpoint

Do not invent a mainnet percentage silently. Implement the allocation mechanism and require an exact, signed, owner-approved production manifest before any public network can initialize.

For the local devnet, create a deterministic-allocation-vector `AGNG_DEVNET_GENESIS_ALLOCATION_V0` fixture with visibly test-only amounts. The resolved addresses and instance genesis are produced as described in Section 5.2. The fixture must exercise every allocation class and lock/release path, but it is not a recommendation for production percentages.

Before mainnet parameters can be filled, present simulations for at least:

- conservative founder allocation with long vesting;
- moderate founder allocation with long vesting;
- higher founder allocation with stricter governance/staking concentration controls;
- no liquid founder allocation at launch, with vesting-only units;
- separate bootstrap-validator stake funded by treasury versus founder.

The owner must select exact supply, percentages, addresses, vesting, cliff, voting treatment, staking treatment, and redistribution policy. Fail closed while any production field is unset.

### 6.3 Required manifests

Create:

- `GENESIS_ALLOCATION.schema.json`;
- devnet `GENESIS_ALLOCATION.json`;
- human-readable `GENESIS_ALLOCATION.md`;
- checksum/signature manifest;
- allocation reconciliation test;
- vesting schedule test;
- concentration report;
- genesis account/vesting contract list;
- module-account permission list.

Every entry must state:

- canonical address or module account;
- amount and percentage;
- allocation class;
- purpose;
- liquid, locked, vested, bonded, or treasury status;
- cliff and vesting schedule;
- staking eligibility;
- protocol-governance eligibility;
- transfer restrictions;
- signer/control model;
- conflict disclosure;
- source decision and version.

All entries must sum exactly to genesis supply. No hidden reserve, undocumented module mint authority, stealth founder wallet, arbitrary post-genesis owner mint, or unaccounted dust is allowed.

Define separately and reconcile:

```text
authorized_genesis_amount
minted_genesis_supply
burned_at_genesis
post_genesis_total_supply
```

Unissued future capacity is not supply and must not appear in an `unallocated` balance bucket. If `burned_at_genesis` is nonzero, state whether those units were ever minted and ensure they are excluded from post-burn account/module balances and circulating supply. Actual account, module, escrow, vesting/release, treasury, liquidity-fixture, and bonded balances must reconcile exactly to the applicable minted/post-burn total.

### 6.4 Founder and treasury controls

- Use separate founder, treasury, validator operator, validator consensus, and developer hot-wallet keys.
- Treasury control must be multisignature or equivalent before public use.
- Before public testnet or any value, founder, treasury, upgrade, emergency, oracle, and deployment authorities must have named threshold policies, independently controlled hardware signers, signer recovery/rotation, timelocks where appropriate, loss/compromise procedures, and periodic access tests. Multiple keys held by one person, one Mac, one password manager, or one cloud account are not independent custody or an independent multisignature security domain.
- Production founder/team units require an explicit cliff and linear vesting unless a later signed owner decision and legal review state otherwise.
- Hold locked founder units in a nondelegatable, nonvoting release module/escrow, or an equivalently audited restricted-account implementation, until units vest and are released. Do not assume an ordinary Cosmos `x/auth/vesting` account enforces this policy: standard vesting accounts may permit delegation and voting while tokens remain locked.
- Test native Cosmos messages, EVM staking/governance precompiles, delegation, redelegation, governance deposits/votes, and indirect routes before and after release; if `authz`/`feegrant` are disabled in v1, prove their messages and precompile/module routes reject rather than silently omitting them from the test matrix.
- Disclose whether released units can vote or stake under the approved constitution; locked units default to neither.
- Publish concentration, self-bond, voting-power, issuance-compounding, and dilution simulations.
- Support later founder redistribution or sale only under normal transparent transfer rules and applicable legal/tax controls.
- Do not guarantee that the founder remains the largest holder.
- Do not give founder tokens a hidden multiplier, superior denomination, fee exemption, slashing exemption, or nonpublic governance path.

The founder may have an intentionally advantaged initial allocation. The protocol must disclose the advantage and its rationale rather than naturalize it as inevitable.

Devnet initialization must generate or accept role-separated founder, validator-consensus, validator-operator, treasury, deployer, and test-user public addresses. The owner wallet must control or explicitly connect to the devnet founder address without sharing that key with the validator. The Genesis & Supply UI must show the founder's liquid, locked, released, bonded, and delegated components separately, and an E2E test must prove that the first owner wallet receives the disclosed founder fixture while validator bootstrap stake belongs to the separately classified validator role.

---

## 7. Wallet implementation and application interface

### 7.1 Required wallet surfaces

Implement both:

1. a built-in self-custodial wallet path suitable for the `DEVNET / NO EXTERNAL VALUE INTENDED` local network; and
2. a standard external-wallet connection path for future compatible EVM wallets and hardware signers.

Do not implement a hosted wallet. The owner service, Netlify layer, Supabase layer, local application backend, worker, AI agent, UOL/OCL node, analytics system, and support tooling must never receive or persist a user's seed phrase or private key.

### 7.2 Separate owner and cloud-member custody models

**Local owner wallet**

- keys remain on the owner's Mac;
- use macOS Keychain-protected encrypted storage, a narrowly reviewed encrypted local keystore, or an audited external/hardware wallet consistent with the selected secp256k1 signature scheme;
- if Keychain or a local keystore is selected, isolate key custody in a separate least-privilege signer process or wallet extension. The Next.js process, API routes, application backend, BullMQ worker, AI process, node process, and browser UI receive only public addresses, simulations, unsigned typed payloads, and signed transaction bytes. The signer exposes a narrow authenticated local interface such as `getPublicAddress`, `simulate`, `requestHumanConfirmedSign`, `lock`, and `status`; it never returns seed/private-key bytes;
- do not claim Secure-Enclave-backed secp256k1 signing unless the exact hardware/OS path is capability-tested and documented; ordinary Secure Enclave APIs do not by themselves guarantee native Cosmos/EVM secp256k1 signing;
- validator consensus keys remain separate from the owner spending wallet;
- treasury and founder keys remain separate from the validator operator key;
- signing occurs locally;
- the AI may prepare and explain an unsigned transaction and open a bounded wallet-confirmation request. It never performs the cryptographic signature, never holds delegated general signing authority, and never receives key bytes—even after human approval. Only the isolated wallet/signer signs after a direct human confirmation in the wallet surface.

**Cloud member wallet**

- prefer an injected/external EIP-1193/EIP-6963-compatible wallet or audited hardware-wallet path;
- if built-in creation is offered, generation, encryption, unlock, signing, and recovery happen in the client boundary only;
- use a CSPRNG and reviewed key derivation/keystore standard compatible with the selected chain;
- store only encrypted key material in isolated client storage;
- derive the encryption key from an explicit user secret and platform-supported cryptographic primitive;
- never upload encrypted vaults automatically to owner infrastructure unless a separately designed user-controlled encrypted backup has no owner decryption path;
- never use account login credentials as a silent custodial wallet-recovery key;
- disclose browser/XSS/supply-chain limitations;
- use a separate AEN origin, bundle, service worker, storage namespace, CSP, and analytics policy from Sacred/anonymous publication paths.

The wallet ADR must name and pin the exact keystore format, memory-hard KDF and parameters, per-vault salt, AEAD cipher, nonce-generation rule, integrity/version fields, failed-unlock rate limit, auto-lock interval, clipboard policy, backup format, migration path, and key-rotation/recovery procedure. It must prohibit server-side rendering or serialization of unlocked state, third-party scripts/analytics/session replay on the wallet origin, and wallet secrets in service-worker caches. Apply a strict script/connect/frame CSP and dependency integrity controls. State honestly that JavaScript cannot guarantee immediate physical-memory erasure; minimize plaintext lifetime and lock on inactivity, visibility change, logout, and process/browser close. Security tests must use runtime-generated canary secrets, assert that no canary crosses any process/network/log boundary, and never print the canaries.

For a production-facing built-in browser wallet, require a dedicated security review. Until that gate passes, label it `DEVNET WALLET` and make external/hardware wallets the recommended future production path.

Because this deliverable keeps AEN RPC bound to loopback, the deployed Phase 6B cloud build must hide or hard-disable wallet creation, signing, token creation, art publication, staking, governance, and Exchange transaction controls. It may display only explicitly exported, non-sensitive static development documentation. Do not tunnel loopback RPC through the cloud bridge. Member transaction UI becomes eligible only after a separately approved public RPC/indexer/operator architecture exists.

### 7.3 Wallet user interface

Add an AEN/Blockchain area to the local owner application with at least:

- `Network`;
- `Wallet`;
- `Assets`;
- `On-Chain Art`;
- `Exchange`;
- `Staking`;
- `Governance`;
- `Genesis & Supply`;
- `Security & Diagnostics`.

The cloud-member interface receives only member-safe versions of Wallet, Assets, On-Chain Art, and Exchange. It receives no validator keys, genesis mutation, owner treasury controls, module administration, UOL/OCL state, Regular Exchange mutation, Dropbox control, OpenAI credentials, or local infrastructure controls.

Wallet flows must include:

- create;
- connect external wallet;
- import/restore;
- lock/unlock;
- recovery-backup confirmation;
- receive address and QR where safe;
- watch-only address;
- native AGNG balance;
- user-token balances identified by canonical asset/contract identity;
- on-chain art holdings;
- DEX LP positions;
- send native AGNG;
- send user token;
- send exact art object;
- transaction history;
- pending/finalized/failed status;
- native staking/delegation/undelegation in devnet;
- governance proposal and vote in devnet;
- allowance review and revoke;
- network and chain-ID warning;
- explicit devnet/non-value badge.

### 7.4 Typed transaction review

Never ask a user to sign an unexplained byte string when a typed representation is available. Use the signer and serialization native to the action: an EIP-155 transaction envelope for EVM state-changing transactions; EIP-712 for supported typed messages, permits, and off-chain orders; and the pinned Cosmos SDK protobuf `SignDoc`/sign mode for Cosmos messages. Do not use EIP-1193 `personal_sign` as a substitute for unsupported Cosmos staking or governance signing. Use the numeric EIP-155 chain ID in EVM domains and the Cosmos string chain ID/account-number/sequence in Cosmos sign documents.

Before signature, display:

- network name and chain ID;
- signer address;
- recipient/contract address with checksum;
- transaction action type;
- canonical asset identity, not symbol alone;
- amount and decimals;
- exact `artifact_id` for art;
- native AGNG gas estimate;
- maximum fee and priority component if applicable;
- current nonce;
- deadline/expiry;
- DEX slippage and minimum received;
- approval target, scope, and amount;
- simulation result bound to the queried block/height and state identity;
- typed before/after balance deltas;
- postconditions;
- whether the action is reversible;
- irreversible on-chain-publication warning for art.

Refuse signing when:

- chain ID mismatches;
- address checksum/format fails;
- simulation fails;
- the simulated result differs from the displayed result;
- a contract/template hash is unrecognized in an official path;
- the user lacks gas;
- allowance is broader than the chosen action without an additional warning;
- an art transfer would occur without the exact art ID appearing in the user-approved typed action;
- any nonnative asset is proposed as a native fee;
- a transaction reaches a UOL/OCL/private endpoint;
- the content/publication privacy gate has not passed.

Because concurrent state, mempool ordering, and MEV can change execution after preview, do not promise universal byte-for-byte simulation/execution equality. Bind the preview to block/height, chain IDs, nonce/sequence, deadline, fee cap, min-out/max-in, exact asset IDs, and consensus-validated postconditions; re-simulate immediately before signing where feasible. Exact simulated/executed equality is required in isolated deterministic tests, while runtime safety is enforced by the signed bounds and consensus postconditions.

### 7.5 Key and signing invariants

- Seed phrases and private keys never enter server requests, logs, traces, analytics, crash reports, databases, browser telemetry, support exports, screenshots, Git, Dropbox, model prompts, or AI context.
- The AI may draft, simulate, explain, and compare unsigned transactions and request that the wallet display one for human review. It may never sign, hold any signing key, invoke an unattended signer, approve its own transaction, or transform a prior approval into a broader authority.
- An agentic transaction path requires explicit asset/action/recipient/spend/fee/time bounds, simulation, and user signature for each authority grant.
- Never reuse validator consensus keys as wallet keys.
- Never reuse founder/treasury keys as contract deployer hot keys in production.
- Test backup and restore from a clean profile.
- Provide hardware-wallet and multisignature extension points without pretending they are implemented when absent.
- Include cryptographic-domain separation, nonce protection, replay protection, and key-rotation runbooks.

---

## 8. Consensus-native typed asset model

### 8.1 Asset classes

Represent at least these different classes:

```text
NativeAGNG
WrappedNativeAGNG          # DEX adapter only
UserFungibleAsset
AGNGOnChainArtifact
ArtifactEdition            # optional local implementation if time permits; not fractions
LiquidityPositionToken
```

Every asset has a canonical identity including network/chain ID, namespace/type, and immutable identifier. A ticker or display name is never sufficient.

`NontransferableAuditReceipt` is not an AEN asset class. It is a forbidden cross-network/private type marker. AEN mint, token, art, metadata, tag, and transaction schemas must reject UOL/OCL receipt IDs, hashes, commitments, batch IDs, archive IDs, and any private-ledger namespace.

### 8.2 Native AGNG

`NativeAGNG` is a protocol-native bank/staking denomination established at genesis. It is not an ERC-20 contract pretending to be native stake. It is the only initial gas, staking, slashing, consensus-reward, and AEN protocol-governance asset.

### 8.3 Wrapped native AGNG

The stack-selection ADR must choose exactly one canonical EVM-compatible representation of native AGNG:

1. the pinned Cosmos EVM release's audited canonical native/WERC20 representation, if it provides one bank balance with an ERC-20 interface; or
2. if that feature is disabled, one separately audited canonical `WAGNG` escrow adapter.

Never enable both, never register a second canonical pair, and never infer the chosen model from a symbol. If the Cosmos EVM native representation is selected, use its source-level invariants and do not create a separate wrapped supply.

Only if the separate escrow-wrapper model is selected, enforce:

```text
WAGNG_total_supply == protocol_tracked_native_AGNG_liabilities
canonical_native_AGNG_escrow_backing >= protocol_tracked_native_AGNG_liabilities
```

`WAGNG` must:

- be redeemable one-to-one under deterministic rules;
- use module-level escrow or equivalently reviewed tracked accounting rather than equating liabilities to an EVM contract's raw native balance;
- treat any forced/unexpected native transfer as non-minting surplus that cannot alter WAGNG supply, consensus power, or user entitlement;
- prohibit admin/rescue withdrawals that would reduce backing below liabilities;
- have no discretionary mint;
- have no fee-on-transfer, rebase, blacklist, or arbitrary hook;
- have zero consensus and protocol-governance weight until unwrapped into canonical native AGNG and bonded/voted through the real protocol path;
- never be accepted directly as validator bond, slashing collateral, governance deposit, or native gas;
- be distinguished unmistakably in the wallet.

For either model, the `NativeAssetManifest` must state the canonical representation/precompile/contract address, deny duplicate registration, and reconcile Cosmos bank state with EVM-visible state on every tested transition.

### 8.4 User fungible-token factory

Implement an official, local-devnet user-token factory using reviewed, allowlisted, immutable templates. Do not allow arbitrary user bytecode to inherit official status.

Initial templates:

1. fixed supply;
2. capped supply with explicit mint authority;
3. capped supply with time-locked/vesting distribution;

Each created token records:

- chain ID;
- canonical contract/module asset ID;
- creator address;
- template ID and bytecode hash;
- name and symbol as nonauthoritative display fields;
- decimals;
- initial supply;
- maximum supply;
- mint policy and authority;
- burn policy;
- pause/freeze policy, preferably absent by default;
- admin/upgrade status;
- creation transaction/height;
- metadata and rights version;
- supply and holder reconciliation state;
- consensus/governance authority = `NONE`.

Canonical token identity is the network/chain namespace plus immutable module/contract asset ID; metadata is display-only. Bound every metadata field by bytes and Unicode scalar count, normalize with one pinned Unicode normalization form, preserve the signed/raw value where auditably necessary, and render it only through escaped text components. Reject control/bidi-confusion characters outside an explicit safe policy, executable SVG/script, `javascript:`/`data:` URLs, remote image code, HTML, and metadata that impersonates the canonical native name, symbol, logo, denomination, or verified badge. The wallet must surface homograph and fake-AGNG warnings and must never select an asset by ticker alone.

The factory must be technically unable to:

- mint native AGNG;
- change the native AGNG asset ID;
- modify genesis supply;
- alter validator voting power;
- create protocol-governance voting power;
- replace the gas denomination;
- grant module mint/burn authority;
- masquerade as canonical AGNG through symbol/name collision;
- call UOL/OCL/private archive paths;
- register a token as Regular Exchange evidence.

Enforce the exclusion below every call surface, not only in the factory UI. In the selected runtime, inventory and either remove, disable, or constrain every bank mint/burn permission, `x/mint` authority, token-factory/denom-creation module, token-pair registration path, dynamic precompile, EVM precompile, governance-executed message, `authz`, `feegrant`, module-to-module call, and upgrade handler that could bypass the official template or native-only rules. Only the named native issuance controller may alter native AGNG supply, and only under the versioned monetary constitution. Build route-level tests for Cosmos messages, EVM calls, precompiles, module APIs, governance execution, `authz`, `feegrant`, malicious contracts, and upgrades.

Reject or isolate fee-on-transfer, rebasing, callback/hook, proxy-upgradeable, blocklist, transfer-tax, hidden-mint, or nonstandard-balance tokens from the official DEX v1. If arbitrary EVM deployment is later enabled, display such assets as unverified and keep them outside official pools until reviewed.

### 8.5 Token transferability and applications

User-created tokens may be transferred between AEN addresses and traded against native-wrapper or other approved user tokens on the local DEX. They may have market value on a future network. They receive no protocol authority from that value.

Preserve an EVM-compatible public contract/API surface so future independent applications can compose with public AEN assets. In this task:

- publish interfaces and local SDK types;
- keep arbitrary third-party application registration disabled;
- keep public RPC disabled;
- keep external bridge deployment disabled;
- prohibit apps from invoking owner-host resources;
- prohibit apps from loading into Sacred/anonymous origins;
- require user signing for value movement.

Include one deliberately small, sandboxed local example dApp proving composability: it may read public AEN state, construct a bounded unsigned test transaction, and ask the wallet to show it for direct human confirmation. It must have no owner-admin, filesystem, shell, Dropbox, OpenAI, Regular Exchange, Sacred Input, UOL/OCL, signer, or unrestricted network capability. It is demonstration code under the devnet profile, not an app-store or arbitrary-code-hosting system.

---

## 9. Native fully on-chain art: `AGNGOnChainArtifact`

### 9.1 Model

Do not implement Bitcoin ordinal-satoshi tracking. Implement a first-class, consensus-enforced art object with an immutable `artifact_id` and explicit ownership.

An artifact record must bind:

```text
artifact_id
chain_id
creator_public_address
current_owner
commit_transaction_or_operation
reveal_or_publish_transaction_or_operation
creation_height
monotonic_display_serial            # display only; not ownership
canonical_content_root
canonical_content_length
canonical_content_encoding
canonical_mime_type
canonical_ordered_native_chunk_ids_and_indices
canonical_serialization_and_hash_suite_version
renderer_profile_and_version
on_chain_dependency_roots
rights_manifest_root_and_full_bytes
publication_policy_version
public_publication_attestation
controlled_public_tags              # optional, low-cardinality, approved
content_safety_status
transfer_policy
burn_or_retirement_policy = DISABLED_V1
schema_version
```

Ownership must be consensus state. An indexer is a derived cache and can be deleted/rebuilt deterministically from genesis. Indexer disagreement cannot change ownership.

`public_publication_attestation` must be a schema-constrained public object containing only the applicable policy/schema versions, coarse admissibility status, signer role/key ID, and signature. It must contain no raw or private input/output; no hash or embedding of them; no UOL/OCL receipt; no user, session, device, IP, provider-request, sanitizer-transcript, classifier score, or stable private identifier. AI/privacy/safety scanners run client-side or in the separately authorized off-chain publication boundary. Consensus validates deterministic schema and signature only; it never calls an AI model or treats a probabilistic classifier as truth. Subsequent moderation is an append-only status transition separate from immutable canonical content.

The chunk manifest must specify the exact ordered native chunk IDs and indices, canonical serialization, compression algorithm and parameters, content hash algorithm/version, tagged-root domain, total uncompressed length, chunk count, and duplicate/missing-chunk rejection. The word `ref` must not authorize a generic external locator.

### 9.2 Complete on-chain availability

The official artifact is valid only if a clean archival node, bootstrapped from genesis or a verified content-complete AEN snapshot and synchronized solely from local AEN peers/preloaded blocks while internet, object-store, and external-indexer access are disabled, can reconstruct:

- every canonical artwork byte;
- every normative metadata byte;
- every rights-manifest byte;
- every required dependency byte;
- the canonical renderer input;
- the exact content root.

Reject an official artifact whose essential content depends on:

- `http:` or `https:`;
- IPFS;
- Arweave;
- Dropbox;
- Google Drive;
- mutable DNS/domain content;
- owner object storage;
- a mutable API;
- a browser extension;
- a user device remaining online;
- an off-chain indexer being trusted as source of truth.

Cross-art reuse may reference only an immutable AEN-native content object such as `agng-content://<content_root>` whose complete canonical bytes already exist in AEN consensus/archival data. It may not redirect to mutable content.

Do not call a content hash alone `fully on-chain`. Normative art, metadata, rights, and dependency chunks must live in immutable AEN application state covered by the AppHash/state root, or in an explicitly named consensus-committed permanent data-availability store that is included completely in content-aware state-sync snapshots. Prunable calldata, events, historical transaction bodies, an indexer, or an external archive alone cannot satisfy the requirement. Define chunk refcounts/ordering, state inclusion proofs, pruning exclusions, full-replay reconstruction, content-complete snapshot format/checksum, restore, and state-sync rules. Compare AppHash at the same height after full replay, snapshot restore, and second-node sync.

### 9.3 Content types and rendering

Start with a narrow allowlist such as:

- UTF-8 plain text;
- constrained SVG;
- selected raster image formats with deterministic decoding;
- a reviewed deterministic generative-art manifest whose code and dependencies are themselves on-chain.

Do not enable arbitrary HTML/JavaScript by default. If HTML/SVG/generative content is supported:

- render in a sandboxed iframe or separate renderer process;
- set strict CSP beginning with `default-src 'none'`;
- prohibit network, cookies, local storage, clipboard, popups, downloads, navigation, camera, microphone, geolocation, MIDI, USB, Bluetooth, filesystem, device sensors, owner-app APIs, and wallet APIs;
- prohibit remote fonts and external resources;
- provide deterministic, read-only access only to verified on-chain dependency bytes;
- cap CPU, memory, execution time, dependency depth, recursive references, compressed size, decompressed size, and output dimensions;
- validators never render content as part of consensus;
- prevent MIME confusion, parser differential, XML entity, decompression bomb, and recursive dependency attacks.

Distinguish canonical source/manifest bytes from canonical rendered output. A browser name/version does not make pixels deterministic. If a generative work claims render-canonical output, either:

- execute it in an audited deterministic VM/runtime with pinned program bytes, fonts, color profiles, seeds, numeric semantics, resource limits, independent implementation test vectors, and canonical output hash; or
- store an agreed canonical raster/output representation on-chain in addition to the source.

Otherwise state that only the source and manifest bytes are canonical and visual rendering may vary. Render active content on a separate origin/process; browser sandbox and CSP are defense in depth, not the only egress boundary.

### 9.4 Storage economics

Do not import Bitcoin SegWit's witness discount as a pricing rule for permanent art. Charge a dedicated, visible storage/data-availability fee based on canonical bytes and replication burden.

Define and benchmark:

- per-artifact maximum canonical bytes;
- per-chunk maximum;
- per-block art-data maximum;
- rolling bandwidth/state-growth limits;
- compression algorithms and canonical parameters;
- decompressed-size limit;
- archival retention class;
- minimum independent archival replicas required before any permanence claim;
- fee/deposit per canonical byte;
- modeled archival-security and retention budget;
- abandoned commit handling;
- state pruning versus archival-node obligations;
- snapshot and state-sync behavior;
- chain-growth and fresh-sync time under low/expected/high art volume.

A one-node devnet proves functional reconstruction only. It does not prove decentralized permanence. A one-time byte fee funds the declared admission/replication operation under a versioned policy; it is not a perpetual-storage guarantee. Model how continuing archival storage, operator incentives, snapshots, and replacement replicas are funded, and bound block growth before making any long-term availability claim.

### 9.5 Commit/reveal and front-running

Borrow the property of commit/reveal without using an unexecuted Taproot script envelope.

Implement a native typed sequence:

```text
sealed_commitment = H(
  domain || chain_id || creator || content_root || manifest_root ||
  schema_version || high_entropy_nonce
)

COMMIT_ARTIFACT(sealed_commitment, creator, expiry, deposit)
STAGE_ARTIFACT_CHUNK(sealed_commitment, ordered_chunk_index, exact_chunk_bytes)
FINALIZE_REVEAL_ARTIFACT(exact_manifest, commitment_nonce)
```

The commit must not disclose the content root or manifest root before reveal. Staging supports content larger than a single transaction without making partial content an artifact. Bound staging bytes, chunks, duration, account concurrency, deposits, and gas. Partial staged data must never create an official artifact, owner asset, dependency target, public index entry, or DEX/listing object. Deterministically garbage-collect expired/abandoned staging state and specify restart, reorg, cancellation, and deposit treatment.

Use block heights/epochs, not wall-clock time, for consensus expiry. CometBFT finality is deterministic after commit; do not describe ordinary post-commit Ethereum-style reorgs. Test pre-commit competing proposals/forks, rejected mempool messages, included reverts, restart, replay, abandoned staging, and same-height AppHash consistency.

Finalization recomputes the canonical ordered content/root and binds exactly to the prior domain-separated sealed commitment, chain IDs, creator, roots, schema, high-entropy nonce, and expiry height. Define duplicate-content and replay behavior. The commitment and staged chunks do not mint the artifact. A stage/finalization rejected before inclusion creates no chain state/fee/sequence effect. An included stage/finalization that reverts must create no artifact or unauthorized protected-asset/module change, while the runtime may still apply its explicitly documented native gas/base-fee charge and sender nonce/sequence semantics.

### 9.6 Publication and rights boundary

Only a separately sanitized, deliberately declassified, rights-attested `PUBLIC_MARKET_PUBLISHABLE` artifact may enter this path.

Never auto-mint:

- Sacred Input;
- Private Raw Output;
- an owner-visible-only artifact;
- a UOL receipt;
- a private Dropbox synthesis;
- a mental-health disclosure merely because it was generated;
- an artifact containing unconsenting third-party information;
- any artifact without an explicit irreversible-publication preview and approval.

Require in the implemented publication pipeline:

- local privacy scan;
- PII/rare-event/quote-overlap scan;
- rights and publicity attestation;
- controlled-content safety scan;
- complete content preview;
- storage-fee quote;
- permanent/public warning;
- explicit user signature;
- confirmation that bytes/status are immutable within the retained instance history, while explicitly disclosing that the owner can erase/reset/fork a single-node devnet and that loss of every replica destroys availability;
- default denial for material involving minors or a third party's sensitive, health, sexual, location, or identifying data unless a separately reviewed legal-authority/consent pathway explicitly authorizes publication;
- a heightened separate confirmation for the user's own grief, trauma, health, sexuality, or other highly sensitive context after it passes the applicable policy gate.

Scanners and sanitizers reduce risk; they do not guarantee anonymity, de-identification, rights, consent, or lawful publication.

Before any public-content profile exists, create and obtain review of an immutable-content incident plan covering child sexual abuse material, nonconsensual intimate material, copyright/publicity claims, unlawful personal data and erasure requests, malware/executable payloads, sanctions, court orders, validator/operator liability, reporter safety, false-positive appeals, and chain-fork/state-migration limits. The plan must distinguish what can be blocked before finalization, hidden only at an optional index/UI layer, status-noted after finalization, cryptographically made unavailable only where off-chain keys exist, or not removed from already replicated on-chain state. Do not promise deletion of consensus-replicated bytes. This plan is a blocker for public user publication, not for synthetic local fixtures.

For this deliverable, connect AEN minting only to synthetic fixtures or owner-created non-sensitive test art. Hard-disable live Chat, S2, Dropbox, private-output, owner-visible-only artifact, and real user mental-health export into AEN. Implement and test the consent/sanitization interface with synthetic data, but do not exercise immutable publication on real sensitive content until a later public-content/legal gate explicitly authorizes it.

The original rights manifest's complete normative bytes must be on-chain and immutable for the official artifact. Later corrections, licenses, disputes, or notices are append-only, separately signed and versioned records that do not rewrite the original. Token transfer changes current owner only; it cannot silently rewrite content, rights, or status. Any ownership-dependent license effect must be explicit in the immutable original manifest. Token transfer does not silently transfer copyright. State exactly what ownership, display, commercial use, derivative use, resale, and attribution rights do and do not transfer.

### 9.7 Artifact transfer and burn safety

An artifact may move only through an explicit typed operation naming its exact ID:

```text
TRANSFER_ARTIFACT(artifact_id, to, nonce, chain_id, expiry,
                  consensus_validated_postconditions)
```

Consensus derives the current owner from state, authenticates the authorized signer, and rejects a caller who is not the owner or a narrowly approved operator. Never trust a caller-supplied `from`. Reject malformed, zero, reserved, or wrong-network recipients. The postconditions are consensus-validated transaction fields, not only wallet simulation assertions, so a third-party client cannot bypass them. For contract recipients, require a reviewed receiver handshake or two-step claimable transfer with timeout/recovery so art cannot be irretrievably sent to a contract that cannot return it.

Fee charging may debit only native AGNG. It must be consensus-impossible for a fee, coin selection algorithm, ordinary token transfer, DEX swap, allowance, staking operation, ordinary governance message, or malformed message to consume, transfer, burn, retire, or alter an artifact.

Burn/retirement is disabled in v1. If a later separately approved version enables retirement, it requires a native two-step state machine:

```text
REQUEST_RETIRE_ARTIFACT(exact_artifact_id)
  -> on-chain timelock and cancel window
CONFIRM_RETIRE_ARTIFACT(exact_artifact_id, retirement_request_id)
```

It must also require:

- the same authenticated owner at request and confirmation;
- a wallet warning in addition to, not instead of, the consensus state machine;
- immutable status history;
- no claim that historical bytes disappear;
- no implicit fallback on malformed data.

No single transaction or UI confirmation alone may retire an artifact.

Ordinary AEN governance receives no direct per-artifact mutation, seizure, transfer, or retirement message. A future software upgrade can change code/state and therefore cannot be described as mathematically incapable of altering artifacts; any migration must be separately versioned/audited, preserve historical content commitments and ownership provenance, and disclose any state transformation before activation.

Distinguish failure stages. A transaction rejected during nonincluded precheck/mempool validation creates no chain state, fee, or sequence effect. An included transaction that reverts rejects without any unauthorized protected-asset or module-state delta but consumes its specified native AGNG gas/base fee and advances sender nonce/sequence under the selected runtime. The UI and tests must state this precisely. In every case the artifact remains untouched. There is no Runes-like `cenotaph` behavior that implicitly burns assets.

### 9.8 What the chain proves

The chain may prove that specified bytes were validly committed, revealed, minted, held, transferred, or status-changed at a chain position under a named protocol version.

It does not prove:

- that a described event happened in life;
- that the minter authored the underlying lived experience;
- that a statement is true;
- that a work is original;
- that copyright was validly owned absent the legal instrument;
- that a person healed;
- that an artifact has monetary, philosophical, clinical, or moral value.

Use `native on-chain artifact capability`, not `Bitcoin Ordinal support`, in code and completion claims. An optional monotonic display serial has no ownership or fee semantics.

---

## 10. Taproot and adjacent Bitcoin-ecosystem properties to borrow, weaknesses to reject

### 10.1 Borrow as reviewed properties, with accurate provenance

From BIP 340–342 Taproot specifically, where compatible with the selected AEN stack, adopt the design properties of:

- domain-separated/tagged hashes;
- canonical signing serialization;
- nonmalleable signatures;
- batch verification where the selected signature scheme safely supports it;
- reviewed multisignature/threshold-signature protocols;
- Merkleized authorization policies that disclose only the exercised branch;
- an efficient normal/key path and explicit policy/script path where applicable;
- versioned signature and script/execution upgrade hooks.

From the broader Bitcoin/Ethereum/application ecosystem—not from BIP 340–342 themselves—also use where appropriate:

- a native artifact commit/reveal construction against front-running, recognizing that inscription commit/reveal is an application pattern rather than a Taproot consensus feature;
- explicit chain ID and replay protection;
- address checksums and typed signing.

Do not directly transplant BIP 340 algorithms to another curve or signature system; BIP 340 itself warns that adaptation is not straightforward. Use the selected stack's maintained cryptography.

### 10.2 Reject as AGNG design patterns

Do not adopt:

- ordinal serial numbers as consensus ownership;
- implicit FIFO input/output assignment;
- satpoints;
- art cohabiting with fee currency in an undifferentiated UTXO;
- indexer-defined asset truth;
- BRC-20 JSON replay as balance state;
- Runes pointer/default-output allocation;
- implicit burns on malformed metadata;
- no-op script envelopes for storage;
- witness-discounted permanent data;
- mutable web-style content dependencies;
- one transaction per hidden/private user exchange;
- Taproot Assets' off-chain proof/universe storage model as the official fully on-chain art model.

### 10.3 Quantum-resistance correction

BIP 340 Schnorr/secp256k1 is not post-quantum. A ZK-STARK proof does not make these quantum-resistant:

- wallet signatures;
- recovery seeds;
- validator consensus keys;
- node identity keys;
- treasury/founder multisignatures;
- DEX/admin signatures;
- TLS;
- software-update signatures;
- archive encryption.

Preserve signature agility and create a separate classical/PQ hybrid migration ADR covering address/key versioning, validator rotation, wallet recovery, transaction format, old-output migration, governance activation, and cryptographic inventory. Until an audited end-to-end PQ path exists, claim only that a selected STARK proof system has transparent/hash-based proof properties under its stated assumptions—not that AGNG as a whole is quantum resistant.

---

## 11. Local decentralized exchange

### 11.1 Required implementation

Implement a real `DEVNET / NO EXTERNAL VALUE INTENDED` automated market maker and router with an application interface. It is a decentralized exchange in the limited technical sense that swaps and pool accounting are executed by deterministic on-chain contracts and users retain custody. A one-validator owner-operated devnet is not a decentralized network; label the distinction.

The first local DEX must support:

- `canonical EVM-visible native AGNG representation <-> approved UserFungibleAsset` pools, using either the selected WERC20-style one-balance interface or the separately selected WAGNG escrow wrapper, never both;
- `approved UserFungibleAsset <-> approved UserFungibleAsset` pools;
- exact-input swaps;
- exact-output swaps only if the selected reviewed implementation safely supports them; otherwise the UI, interfaces, tests, and acceptance report must say `UNSUPPORTED_IN_V1` rather than emulate them unsafely;
- permissionless local-dev pool creation only among the canonical native EVM representation and tokens emitted by exact allowlisted immutable factory-template bytecode hashes;
- add liquidity;
- remove liquidity;
- LP position/balance display;
- reserve and price-impact display;
- protocol and LP fee display;
- minimum received / maximum spent;
- deadline/expiry;
- allowance approval and revoke;
- transaction simulation;
- deterministic event indexing;
- wallet integration.

Arbitrary EVM contracts may exist on the local chain if the selected runtime permits them, but they are unverified and cannot enter the official v1 pool factory, router, registry, or UI. Official admission is enforced by canonical asset/template identity, never symbol.

Also implement a separate, minimal `ArtifactExchangeV0` local-devnet path for unique `AGNGOnChainArtifact` objects. Do not force unique art into a fungible AMM. Support seller-signed fixed-price listing/cancel and atomic purchase naming the exact artifact ID, seller, payment asset, price, expiry height, nonce, optional buyer restriction, fees, and consensus-validated postconditions. Use a reviewed receiver/claim mechanism and no owner custody or hidden withdrawal. Keep auctions, fractions, royalties, bundles, bids, external settlement, and real value disabled.

No owner service may custody swap assets or user keys. The UI is an interface to user-signed on-chain transactions.

### 11.2 Initial market model

Prefer the smallest reviewed constant-product AMM sufficient to prove the capability:

```text
x * y >= k_after_fee_adjustment
```

Do not add concentrated liquidity, fungible limit orders, off-chain order matching, perpetuals, leverage, lending, liquidation, MEV auctions, cross-chain routing, fiat, stablecoin promises, or managed market making in this task. Set any AMM protocol-fee switch off by default. Use non-upgradeable v1 contracts, or enumerate and timelock every narrowly necessary upgrade authority; no owner rescue/withdraw role may extract user/pool assets.

Reuse maintained audited components only after:

- exact upstream commit/release pinning;
- SPDX/file-level license inventory;
- repository-license compatibility review;
- dependency and vulnerability scan;
- bytecode/source provenance;
- local static analysis;
- unit/property/fuzz/invariant tests;
- documented divergences.

OpenZeppelin contracts may supply narrow standard building blocks subject to version review. Uniswap code has version-specific GPL/BUSL/file-level licensing history; do not copy-paste it without a license decision. A clean independent research AMM may be implemented only behind the `local_devnet / NO EXTERNAL VALUE INTENDED` profile and must be labeled unaudited. It cannot satisfy a public/testnet/real-value production-readiness gate. If no license-compatible reviewed component exists, record that as a blocker for every public/real-value path rather than weakening review to turn the local gate green.

### 11.3 DEX safety requirements

The interface must display:

- exact canonical asset IDs/contracts;
- verified/unverified state;
- token decimals;
- pool reserves;
- input and estimated output;
- fee;
- slippage tolerance;
- minimum received or maximum spent;
- price impact;
- approval amount and target;
- route;
- transaction deadline;
- native AGNG gas;
- MEV/sandwich warning;
- low-liquidity warning;
- devnet/non-value warning;
- simulation result.

The contracts/router must address:

- reentrancy;
- callback tokens;
- fee-on-transfer tokens;
- rebasing tokens;
- false return values;
- decimals mismatch;
- overflow/underflow;
- rounding and dust;
- reserve desynchronization;
- skim/sync behavior;
- malicious token contracts;
- duplicate/fake symbols;
- minimum-liquidity handling;
- first-liquidity-provider manipulation;
- oracle manipulation;
- flash-loan governance attacks;
- sandwich/front-running exposure;
- deadline bypass;
- slippage bypass;
- approval phishing;
- hidden admin withdrawal;
- upgrade/proxy risk;
- denial of service.

AMM spot price must never feed consensus, validator selection, protocol governance, slashing, Regular Exchange evidence, DRIL promotion, clinical/mental-health classification, or automated owner decisions.

### 11.4 External DEX and bridge boundary

A sovereign local AGNG asset cannot trade on Ethereum or Solana merely because the app has a DEX interface. External-chain trade requires a representation and bridge or an independent issuance/settlement design. That remains out of scope and disabled.

For this implementation, `other tokens` means AEN-native user-created tokens or official local-devnet representations whose supply is fully accounted on AEN. Do not deploy an Ethereum/Solana bridge, wrapped external token, cross-chain pool, public market, or public liquidity.

### 11.5 Local canonical event indexer

Implement a local event/block indexer for Wallet, Assets, On-Chain Art, Staking, Governance, Artifact Exchange, and DEX history. It must record a canonical height, block hash, AppHash/state identity, transaction/event position, and schema-version cursor; ingest idempotently; restart safely; reindex from genesis or a verified complete snapshot; and expose honest degraded mode when unavailable. It must not use third-party RPC, analytics, trackers, or market-data services. A cache/indexer may fail without changing consensus ownership, balances, or pool state.

---

## 12. Issuance, fees, burns, staking, and supply accounting

### 12.1 Monetary constitution

Extend the third addendum's versioned `EconomicParameters` into executable devnet code. Keep production values unset.

The native-supply equation is:

```text
native_agng_net_supply_change = native_agng_protocol_issuance
                              - native_agng_base_fee_burn
                              - native_agng_slashing_burn
                              - explicit_native_agng_burn
                              - other_named_native_agng_protocol_burns
```

Never subtract a user-token, LP-token, wrapped-interface, or art retirement from native AGNG supply. Maintain a separate conservation equation for every nonnative asset and, if a separate escrow wrapper is selected, a liability/backing equation rather than double-counting wrapped units as new supply. No rule may promise net deflation. Report issuance and every burn category separately.

### 12.2 Devnet behavior

Implement and test:

- bounded native AGNG issuance or an explicitly zero-issuance devnet epoch mode;
- validator/delegator reward distribution;
- validator commission;
- a dynamic or fixed devnet base fee;
- a nonzero native-AGNG base fee for every included user-executed Cosmos and EVM transaction, whether execution succeeds or reverts;
- a 100% burn of the native base-fee component in the committed devnet monetary constitution;
- priority/validator fee treatment;
- byte-proportional on-chain-art storage fee;
- double-sign and downtime penalties;
- slashing burn/distribution;
- explicit native-AGNG burn and per-asset user-token burns accounted separately;
- treasury and module-account flows;
- total/circulating/staked/locked/vested/treasury/burned reconciliation.

Define transaction stages precisely. A transaction rejected before inclusion by stateless/stateful precheck or mempool admission produces no fee, nonce/sequence, or chain-state change. Once included, both a successful execution and an execution revert consume measured gas, charge the native AGNG base fee, burn 100% of that base-fee component, route any separate priority fee exactly as specified, and advance the applicable nonce/sequence; unauthorized protected-asset/module state still rolls back. Enumerate any consensus-internal system messages that cannot pay fees—such as evidence handling or BeginBlock/EndBlock equivalents—in one closed allowlist. No user-callable route, governance message, precompile, `authz`, `feegrant`, contract, token creation, staking, art, or DEX transaction may silently bypass the rule.

Do not infer burning from the phrase `EIP-1559 compatible`. Inspect the exact pinned Cosmos EVM/Cosmos SDK source and configuration. Name the actual `x/feemarket` or replacement handler, ante/post execution decorators, fee-collector and module accounts, base-fee destination, 100% burn mechanism, priority-fee destination, refund behavior, and block-level supply transition. Add a differential test that compares documentation/configuration to observed balances and total supply after successful and reverted Cosmos and EVM transactions. Fail the build if they disagree. If the selected release cannot apply this invariant to every included user transaction without an unaudited consensus fork, stop and report that divergence rather than silently substituting distribution or a fractional burn.

### 12.3 No fee ambiguity

Name separately:

- native gas base fee;
- priority fee;
- validator commission;
- consensus issuance;
- DEX LP fee;
- DEX protocol fee, if any;
- art data/storage fee;
- creator payment/royalty, if any;
- slashing penalty;
- application fee.

Do not call all of them `staking fees` or hide them behind one amount.

### 12.4 Creator/user rewards remain disabled for real value

The local devnet may simulate a creator reward source for accounting tests only. It must identify whether the units come from a preallocated devnet treasury, bounded issuance, or protocol fees. There is no reward for disclosing grief, trauma, health, diagnosis, crisis, or private life. No private or owner-visible-only artifact earns a market token.

Public creator rewards, airdrops, sale, yield, liquidity mining, staking return marketing, and real-value fee distribution remain blocked pending the earlier legal/economic owner checkpoint.

---

## 13. ZK-STARK integration after the economic expansion

Preserve the second and third addenda's STARK architecture. Extend its statements only to the new public AEN data where useful.

A STARK proof may attest a precisely specified deterministic claim such as:

- a token-factory instance used an approved template hash;
- a token supply transition respected the cap;
- a DEX batch respected a stated arithmetic invariant;
- a native-artifact content root corresponds to a specified canonical chunk vector;
- a genesis allocation vector reconciles to a stated total.

Any existing DRIL aggregate/privacy proof remains exclusively in the preexisting DRIL proof domain, verifier registry, worker, data store, and release process. Do not copy a DRIL proof, public input, candidate identifier, cohort commitment, verifier key, or result into AEN merely because both systems use STARKs.

A STARK proof must not attest or be described as proving:

- lived experience;
- truth;
- authorship;
- copyright;
- identity;
- consent beyond the exact signed attestation checked;
- absence of all sensitive information;
- philosophical canon;
- clinical validity;
- token value;
- market fairness;
- PoS consensus itself;
- whole-system quantum resistance.

Keep prover inputs, proof statements, verifier keys, program hashes, and versioning explicit. Benchmark proof generation and verification. Do not put raw Sacred Input, private output, private archive data, wallet secrets, or identity linkages into witness material.

---

## 14. Regular Exchange and DRIL boundary after tokens and markets exist

The AEN may produce public facts: artifact IDs, public art bytes, creator-declared public tags, token IDs, template hashes, supply, transfers, pools, and aggregate market activity. Those are economic/public-chain facts, not automatically philosophical evidence.

The only admissible path toward the derivative index is:

```text
PUBLIC_MARKET_PUBLISHABLE artifact
  -> owner-approved privacy-safe annotation
  -> economic features removed from evidentiary weighting
  -> DRIL quarantine candidate
  -> cohort/privacy/provenance checks
  -> owner-approved noncanonical DRIL snapshot
```

Price, market cap, supply, volume, velocity, holder count, founder ownership, staking, validator status, DEX liquidity, trading frequency, and creator reward may be recorded in a separate market-observation layer. None may:

- raise evidence weight;
- create a canonical term;
- bypass source requirements;
- bypass privacy cohorts;
- infer a raw prompt;
- promote a DRIL candidate;
- modify regex terms;
- alter the canonical Regular Exchange;
- become a transcendental node.

If AI glossarizes public artifact terms, it sees only the deliberately public artifact and approved metadata. It produces a candidate in the existing DRIL workflow; it does not update canon or trade.

No wallet address, token balance, transaction path, pool position, validator identity, or economic identifier may be inserted into the semantic corpus or joined to a private artifact record.

---

## 15. Application architecture and trust boundaries

### 15.1 Local owner application

The local owner application remains the administrative and computational station. Add AEN controls for:

- local node lifecycle and health;
- chain/genesis checksum;
- validator status;
- supply and allocation dashboard;
- owner wallet connection;
- contract/module deployment manifests;
- a complete `Create Token` flow covering template selection, canonical asset identity, metadata validation, supply/cap/mint/burn/admin policy review, simulation, direct wallet confirmation, creation, and indexed result;
- art/template registry and a complete art publication flow covering client preparation, privacy/rights confirmation, opaque commitment, bounded staging/chunk progress, finalization, ownership, transfer/claim, and retirement status;
- the selected native-EVM representation flow: if a one-balance WERC20-style interface is selected, show that identity without a false wrap action; if a separate WAGNG escrow is selected, provide explicit wrap/unwrap simulation and reconciliation;
- DEX status;
- pool creation, add/remove liquidity, exact-input swap, optional manifest-gated exact-output swap, allowance review/revoke, and ArtifactExchange fixed-price list/cancel/buy flows;
- security/advisory status;
- feature flags;
- backup/restore;
- logs without secrets;
- test evidence;
- no-bridge diagnostics.

Do not give the browser raw filesystem access or direct validator-key access. Use a narrow local service adapter with typed operations and explicit authorization.

### 15.2 Cloud member portal

The cloud member portal may display public AEN data and submit user-signed transactions to a permitted public RPC only in a later public-network phase. In this local-devnet release, executable wallet, token, art, staking, governance, AMM, ArtifactExchange, and RPC routes exist only on a loopback/local-development origin under `AGNG_AEN_PROFILE=local_devnet`. The deployed Netlify/cloud-member build must hide or hard-disable them and show only a noninteractive `AEN public network not launched` status. It must not ship an active wallet/RPC connector, localhost or private-network target, RPC credential, signer path, service worker, or Phase 6B bridge proxy for AEN.

Do not tunnel the validator RPC through the Phase 6B cloud bridge to satisfy a demo. No cloud browser is expected to reach the owner's loopback node. A future public member surface needs separately operated public RPC/indexer infrastructure and a new threat, cost, privacy, operator, and legal checkpoint.

### 15.3 Isolation from Sacred processing

Wallet, DEX, token, art-chain, and RPC code must not load into Sacred Local Mode, Direct Provider Mode, anonymous publication relay, mix, UOL/OCL verifier, or DRIL analysis workers unless a narrowly typed public-art export action explicitly invokes the separate AEN boundary.

Use separate:

- origins/routes where practical;
- CSP;
- service workers;
- browser storage;
- cookies;
- account/session identifiers;
- logs;
- databases/schemas;
- queues;
- RPC clients;
- credentials;
- signing keys;
- analytics policy, preferably none.

The public-art export must generate a new post-declassification object. It cannot preserve a private identifier.

---

## 16. Feature flags and runtime profiles

Create one canonical typed profile registry; do not create an independently configurable Boolean matrix. `AGNG_AEN_PROFILE` is the sole operator-selected enum in this binary:

```text
AGNG_AEN_PROFILE=disabled | local_devnet
```

`AGNG_AEN_ARCHITECTURE_ENABLED=true` is a build-capability marker, not runtime authorization. All subordinate capabilities are derived, read-only profile facts. The effective registry may expose them for diagnostics:

```text
AGNG_AEN_ARCHITECTURE_ENABLED=true              # build marker

AGNG_DEVNET_ENABLED=<derived>
AGNG_SINGLE_NODE_DEVNET_ENABLED=<derived>
AGNG_DEVNET_WALLET_UI_ENABLED=<derived>
AGNG_DEVNET_EXTERNAL_WALLET_CONNECT_ENABLED=<derived>
AGNG_DEVNET_NATIVE_POS_ENABLED=<derived>
AGNG_DEVNET_STAKING_UI_ENABLED=<derived>
AGNG_DEVNET_GOVERNANCE_UI_ENABLED=<derived>
AGNG_DEVNET_TOKEN_FACTORY_ENABLED=<derived>
AGNG_DEVNET_ONCHAIN_ART_ENABLED=<derived>
AGNG_DEVNET_DEX_ENABLED=<derived>
AGNG_DEVNET_ARTIFACT_EXCHANGE_ENABLED=<derived>
AGNG_DEVNET_STARK_ECONOMIC_PROOFS_ENABLED=<derived>
AGNG_DEVNET_EXACT_OUTPUT_SWAP_ENABLED=<derived-from-deployment-manifest>
AGNG_DEVNET_NATIVE_EVM_REPRESENTATION=<derived: WERC20_INTERFACE | WAGNG_ESCROW>

AGNG_REAL_VALUE_ENABLED=false
AGNG_PUBLIC_TESTNET_ENABLED=false
AGNG_MAINNET_ENABLED=false
AGNG_PUBLIC_RPC_ENABLED=false
AGNG_PUBLIC_MARKETPLACE_ENABLED=false
AGNG_EXTERNAL_BRIDGE_ENABLED=false
AGNG_CUSTODY_ENABLED=false
AGNG_HOSTED_WALLET_ENABLED=false
AGNG_FIAT_RAILS_ENABLED=false
AGNG_EXTERNAL_LIQUIDITY_ENABLED=false
AGNG_PUBLIC_TOKEN_SALE_ENABLED=false
AGNG_AIRDROP_ENABLED=false
AGNG_FRACTIONALIZATION_ENABLED=false
AGNG_LEVERAGE_ENABLED=false
AGNG_LENDING_ENABLED=false
AGNG_DERIVATIVES_ENABLED=false
AGNG_THIRD_PARTY_CONTRACT_REGISTRATION_ENABLED=false
```

Create a migration/precedence matrix for prior aliases, including the third addendum's `AGNG_ECONOMIC_ARCHITECTURE_RESERVED`, `AGNG_NATIVE_POS_ENABLED`, `AGNG_TOKEN_DEPLOYMENT_ENABLED`, `AGNG_MARKETPLACE_ENABLED`, and `AGNG_LIQUIDITY_ENABLED`. Production/global aliases remain false and cannot veto or accidentally activate derived local-devnet routes. An unknown profile, independently supplied subordinate override, contradictory alias, or any true public/mainnet/real-value/bridge/custody/hosted-wallet/external-liquidity flag must terminate startup before routes, jobs, RPC clients, or signers initialize.

`exact_output_supported` and `native_evm_representation` are signed deployment-manifest capabilities, not independent environment switches. The manifest, runtime registry, router ABI, wallet UI, documentation, and test selection must agree. If exact output is false, exact-output routes and controls are absent and completion is not blocked. If true, `maxIn`, deadline, fee/rounding behavior, simulation, and invariant/fuzz tests are mandatory. Never emulate exact output with an unbounded exact-input transaction.

Default `AGNG_AEN_PROFILE=disabled` in ordinary startup. The explicit `AGNG_AEN_PROFILE=local_devnet` path verifies:

- loopback RPC;
- devnet chain ID;
- devnet genesis checksum;
- no real-value configuration;
- test-only keys/accounts;
- public/network flags false;
- UOL/OCL endpoints excluded;
- legal warning acknowledged;
- destructive reset limited to devnet.

Flags are not the security boundary. Enforce route guards, loopback socket binding, dual chain-ID checks, instance-genesis hash, module/precompile allowlist, endpoint isolation, key-domain separation, and no-bridge schema validation. Test every profile/legacy-alias combination.

The committed implementation must be exercised in `local_devnet`. It need not auto-start with the owner application.

---

## 17. Parallel-agent execution plan

Use parallel implementation agents where the Codex environment supports them. A sensible initial division is four workstreams:

1. sovereign node/genesis/PoS/operator tooling;
2. wallet/origin/UI/key security;
3. typed token factory/on-chain artifact module/renderer;
4. DEX/contracts/economic invariants/integration tests.

Up to 12–15 agents may be used if actual runtime limits permit and each receives a bounded file-ownership scope, isolated worktree or branch, explicit dependency contract, and merge gate. Do not create agents merely to satisfy a number. Do not let agents concurrently edit the same migration, lockfile, contract, or generated artifact without coordination.

Each agent must report:

- confirmed repository facts;
- files owned;
- assumptions;
- upstream versions/licenses;
- tests run;
- unresolved risks;
- commit/diff produced.

An integration agent must run cross-workstream adversarial tests before any commit is called complete.

Again: AI agents are implementation workers, not validators or independent consensus participants.

---

## 18. Required ADRs and manifests

Create or update, without duplicating already adequate ADRs:

1. `ADR-AGNG-AEN-01` — sovereign PoS target and maintained stack selection;
2. `ADR-AGNG-AEN-02` — UOL/OCL/AEN separation and no economic privacy bridge;
3. `ADR-AGNG-AEN-03` — one-node bootstrap and truthful decentralization claims;
4. `ADR-AGNG-AEN-04` — native AGNG identity and native-only consensus/governance;
5. `ADR-AGNG-AEN-05` — genesis allocation, founder treatment, vesting, and concentration;
6. `ADR-AGNG-AEN-06` — validator/delegator, issuance, fees, burn, slashing, and exit;
7. `ADR-AGNG-AEN-07` — wallet custody, key domains, signing, and recovery;
8. `ADR-AGNG-AEN-08` — user-token templates and protocol-authority exclusion;
9. `ADR-AGNG-AEN-09` — wrapped native AGNG and supply conservation;
10. `ADR-AGNG-AEN-10` — native on-chain artifact and complete data availability;
11. `ADR-AGNG-AEN-11` — Taproot property adoption and ordinal-mechanics rejection;
12. `ADR-AGNG-AEN-12` — renderer sandbox and permanent-content risk;
13. `ADR-AGNG-AEN-13` — local DEX model, licensing, MEV, and oracle nonuse;
14. `ADR-AGNG-AEN-14` — STARK economic/art statements and cryptographic coverage;
15. `ADR-AGNG-AEN-15` — post-quantum cryptographic agility, without overclaim;
16. `ADR-AGNG-AEN-16` — public testnet/mainnet/operator/legal gates;
17. `ADR-AGNG-AEN-17` — application origins, Cloud Portal limits, and public RPC future;
18. `ADR-AGNG-AEN-18` — contract/module upgrade, emergency, and rollback authority.

Each ADR must state confirmed facts, decision, alternatives, rejected alternatives, privacy impact, security impact, economic impact, legal dependency, operational cost, migration, rollback, unresolved choices, and which earlier clause it narrowly supersedes.

Required machine-readable manifests:

- network/chain manifest;
- genesis allocation manifest;
- economic parameters manifest;
- module/precompile allowlist;
- contract/template deployment manifest;
- native asset identity manifest;
- on-chain-art schema/renderer manifest;
- DEX deployment manifest;
- feature-flag/profile manifest;
- dependency/license/SBOM manifest;
- test-attestation manifest;
- backup/restore manifest;
- release/commit manifest for OCL recording.

---

## 19. Implementation sequence

### Stage A0 — Receive and reconcile without collision

- Verify the four prerequisite document hashes.
- Inspect branch, worktrees, running agents/processes, migrations, lockfiles, and queued task state.
- Map exact clauses narrowly superseded by this addendum.
- Reuse existing work.
- Establish file ownership and safe checkpoint.
- Capture baseline tests and existing failures.
- Create a recoverable snapshot/commit if needed.
- Do not modify the active worktree while another agent owns it.

### Stage A1 — Select and pin the sovereign devnet stack

- Complete the stack/security/license ADR.
- Prefer Cosmos SDK + CometBFT + Cosmos EVM unless an already-selected stack passes the full equivalence gate.
- Pin exact supported versions.
- Inventory advisories.
- Disable IBC/bridge/unneeded precompiles.
- Add devnet-only chain identity.
- Add reproducible build/SBOM.

### Stage A2 — Implement node, PoS, and genesis

- Implement the one-validator local chain.
- Implement native AGNG bank/staking/gas identity.
- Implement staking, delegation, unbonding, liveness, jailing, slashing, governance, issuance/fees/burn.
- Add deterministic devnet genesis allocation including nonzero founder fixture and separate validator stake.
- Add node lifecycle and deployer tooling.
- Pass clean-machine startup, block finality, restart, backup/restore, and second-node join.

### Stage A3 — Implement wallet and origin isolation

- Add local self-custodial devnet wallet.
- Add external-wallet connector.
- Add key security and typed transaction review.
- Add wallet UI and tests.
- Prove secrets never reach app/server/log/AI.

### Stage A4 — Implement typed assets and on-chain art

- Add official user-token factory.
- Add canonical WAGNG adapter if needed.
- Add native on-chain artifact model, storage, commit/reveal, renderer, rights manifest, explicit transfer/burn semantics.
- Add content/resource safety and complete offline reconstruction.
- Add asset indexer as deterministic cache only.

### Stage A5 — Implement local DEX

- Add reviewed constant-product AMM/router and local deployment.
- Add wallet-integrated Exchange UI.
- Add liquidity/swap/allowance/slippage/MEV safety.
- Keep public and real-value flags false.

### Stage A6 — Integrate application and owner controls

- Add AEN/Blockchain local owner area and member-safe routes.
- Add node/chain/supply/genesis/validator/assets/art/DEX diagnostics.
- Preserve all other application functionality.
- Do not expose loopback RPC through cloud.

### Stage A7 — Adversarial verification

- Run the complete matrix in Section 20.
- Run existing Phase 6B, Phase 7, corpus, chat, synthesis, Dropbox, OpenAI, UOL/OCL, DRIL, STARK, privacy, and ontology regressions.
- Run license/SBOM/advisory review.
- Run optimized builds and E2E flows.
- Record benchmarks.

### Stage A8 — Commit and report

- Commit the implementation in reviewable atomic commits.
- Do not push, merge, or deploy publicly unless separately instructed.
- Produce commit SHAs and `git show --stat` evidence.
- Record OCL-compatible release manifest without deploying it to a public chain.
- Report any block honestly.
- Verify committed `HEAD` from a fresh isolated worktree/checkout rather than relying only on the implementation worktree. Run the frozen install, build, complete tests, manifest verification, secret scan, and critical local-chain smoke against committed bytes.
- Require `git diff --check`, no AEN-scoped output from `git status --porcelain`, no AEN files from `git ls-files --others --exclude-standard`, and a baseline-to-`HEAD` file/checksum manifest. Runtime keys, mnemonics, keystores, node/validator state, caches, databases, and secret-bearing deployment broadcasts remain ignored; nonsecret deployment/genesis manifests are sanitized before commit.

---

## 20. Build-blocking tests and invariants

### 20.1 Node and PoS

Fail if:

- a clean machine cannot build/start the one-node devnet from documented inputs;
- genesis checksum differs;
- blocks do not finalize;
- state differs after restart/restore;
- the second node cannot join/reconstruct;
- one-node mode is called decentralized or BFT;
- same-host processes or AI agents are counted as independent validators;
- validator activation/bond/exit/unbond/liveness/slashing is represented only in the app database;
- a validator key is committed or reused as a wallet key;
- an unsafe RPC binds publicly by default;
- UOL/OCL keys/endpoints appear in AEN configuration.

### 20.2 Native-only consensus and governance

Property/fuzz every attempt by:

- fake-`AGNG` symbol token;
- user token with huge supply;
- user token with greater simulated market cap;
- WAGNG;
- LP token;
- artifact;
- edition;
- receipt;
- bridged/synthetic placeholder;
- flash-acquired token;
- oracle-valued token;
- founder-created nonnative token;
- malicious contract;

to bond, delegate, vote, meet quorum, control a validator, pay native gas, slash, change a protocol parameter, authorize an upgrade, or receive native issuance. Every path must yield zero authority or reject.

Exercise these attempts through direct Cosmos messages, EVM calls, nested contract-to-precompile calls, governance-executed messages, `authz`/`feegrant` attempts, dynamic token-pair registration, fake-denomination bank coins, the selected WERC20/WAGNG path, malicious user ERC-20s, module-account impersonation, and upgrade migrations. At startup and after an upgrade, compare the effective module/message/precompile/token-pair/module-account permissions to the committed allowlists. A metadata field saying `authority=NONE` is not evidence; the actual state transition must reject.

### 20.3 Genesis and supply

- Allocation entries sum exactly to genesis supply.
- Founder and validator-bootstrap classes are distinct.
- Founder allocation is nonzero in the schema/production requirement and exercised by the test fixture.
- Production numbers fail closed while unset.
- Vesting/cliff rules cannot be bypassed.
- Hidden/module accounts are fully enumerated.
- No arbitrary owner/post-genesis mint exists.
- Issuance and burns reconcile for every block/epoch test.
- If WAGNG escrow is the selected representation, its supply equals tracked locked native-AGNG liabilities and backing remains sufficient; if WERC20-style one-balance representation is selected, no separate WAGNG supply exists.
- Wrapped/LP/user tokens never enter native-supply accounting.
- Founder stake/vote concentration is reported, not mislabeled.
- Every included Cosmos/EVM user transaction class pays a positive native base fee and burns 100% of its base-fee component, including included reverts; a pre-inclusion rejection pays and burns nothing.
- Staking, governance, token creation, art commit/stage/finalize/transfer, AMM, ArtifactExchange, direct EVM, and direct Cosmos paths cannot bypass the burn.
- Alternative fee denominations and zero-base-fee user transactions reject.
- Observed fee-collector/module balances and block-level native supply deltas match the pinned source/configuration and native-only accounting equation.

### 20.4 Wallet

- Key generation uses CSPRNG.
- Seed/private key does not appear in server/network/log/trace/analytics/database/crash/Git/AI scans.
- Create, backup, lock, restore, import, watch-only, send, receive, and history work.
- Wrong chain ID refuses signing.
- Replay/nonce misuse fails.
- Address validation/checksum works.
- Typed transaction and exact asset identity display work.
- Simulation and executed state delta match.
- Fee/max-fee/post-balance preview works.
- Approval scope and revoke work.
- AI cannot sign or extract keys.
- Backend, worker, bridge, node, and AI attempts to read, decrypt, export, or request raw signer material fail.
- Signer IPC rejects a request without a current direct-human authorization bound to the exact dual chain IDs, action, canonical asset IDs, recipient, amount, nonce/sequence, deadline, fee cap, and postconditions.
- Runtime-generated canary keys never appear in SSR output, server requests, logs, traces, persistence, crash output, support exports, screenshots, or AI context; tests never print the canaries.
- Tests distinguish the AI requesting review of an unsigned transaction from the wallet/signer performing the cryptographic signature.
- External wallet disconnect clears session state without deleting the external wallet.
- Sacred/anonymous routes do not load wallet/RPC bundles.
- `Create Token`, selected native-representation/wrap behavior, complete art commit/stage/finalize, ArtifactExchange, and DEX wallet flows execute against real devnet state.

### 20.5 User tokens

- Fixed/capped mint rules hold.
- Supply cap cannot overflow or be bypassed.
- Creator/admin authority is explicit.
- Symbol collision cannot masquerade as native AGNG.
- Official factory cannot invoke native mint/module authority.
- Unsupported fee-on-transfer/rebase/hook token is rejected from official pool path.
- Transfer, allowance, burn, vesting, and holder/supply reconciliation work.
- Index deletion/rebuild produces identical derived token history.

### 20.6 Artifact-never-fee invariant

Property/fuzz these invariants across every transaction/action:

```text
fee_debit_affects_only_native_agng_balance

if transaction does not explicitly name artifact X in an authorized
TRANSFER_ARTIFACT or explicit BURN/RETIRE_ARTIFACT action,
then owner(X), status(X), content(X), and rights(X) remain unchanged

invalid or malformed asset action => zero unauthorized protected-asset/module
delta, apart from the runtime's explicitly specified native gas/fee and
sender nonce/sequence effects
```

Also prove:

- token sends cannot move art;
- DEX swaps cannot move art;
- staking cannot move art;
- governance cannot move art;
- insufficient gas cannot consume art;
- wallet coin/fee selection cannot select art;
- v1 rejects every art burn/retirement route; if a later version enables retirement, the native request/timelock/cancel/confirm state machine is mandatory and a UI confirmation alone is insufficient;
- postconditions reject unexpected deltas.

### 20.7 Fully on-chain art

- After a clean archival node obtains the complete chain/state through local peers or a content-complete verified snapshot, disconnect external networks and prove that it reconstructs every canonical byte and normative metadata without HTTP or any non-chain content service.
- HTTP/IPFS/Arweave/Dropbox/domain dependencies are rejected.
- `agng-content` dependencies resolve only to already-on-chain immutable roots.
- Renderer produces zero network egress.
- CSP and sandbox controls pass.
- Complete content hash/root matches after restart, restore, reindex, and second-node sync.
- MIME confusion, malformed chunk ordering, missing chunks, duplicate chunks, oversized content, decompression bomb, recursion cycle/depth, parser differential, and resource-exhaustion fuzz tests fail closed.
- Commit/reveal mismatch, front-running, replay, expiry, abandonment, and reorg tests behave deterministically.
- Partial reveal creates no artifact.
- On-chain publication requires consent/rights/privacy confirmations.
- No private/UOL artifact can enter the mint path by identifier reuse.
- A display serial has no ownership semantics.
- Tests and UI do not claim truth/authorship/value proof.

### 20.8 DEX

- Constant-product/reserve invariant holds under property/fuzz tests.
- Exact-input arithmetic, fees, rounding, and dust always reconcile. Exact-output/`maxIn` tests are build-blocking only when the signed deployment manifest says `exact_output_supported=true`; manifest, router ABI, UI, docs, and tests must agree.
- Slippage/min-out/max-in/deadline cannot be bypassed.
- Reentrancy and callback attacks fail.
- Unsupported malicious/fee-on-transfer/rebase tokens fail closed.
- Approval phishing and unlimited approval receive warnings/guards.
- Price impact and low-liquidity warnings appear.
- No hidden admin withdrawal exists.
- LP supply/reserve accounting reconciles.
- If WAGNG escrow is selected, wrap/unwrap liability/backing invariants hold; if the audited WERC20-style one-balance representation is selected, no duplicate wrapper exists and native/EVM-visible balances reconcile without an artificial wrap.
- ArtifactExchange fixed-price list/cancel/buy enforces exact artifact ID, owner/seller, payment asset, amount, nonce, expiry, optional buyer, fees, receiver/claim safety, and postconditions without owner custody.
- DEX/oracle price cannot affect consensus, governance, DRIL, or Regular Exchange.
- No external bridge or real-value endpoint is invoked.

### 20.9 Privacy, ledger, and application regression

- No AEN wallet address or transaction ID joins to S0/S1/private S2/UOL records.
- No private identifier crosses into AEN.
- No AEN route can read UOL/OCL state or keys.
- No UOL/OCL contract can move AEN value.
- No AEN market signal weights DRIL/canon.
- Existing Dropbox/OpenAI/corpus/chat/synthesis/output writing remains unchanged except for intentional integration seams.
- Existing CSRF/auth/source authorization protections still pass.
- Existing Phase 6B owner/cloud boundary still passes.
- Existing ontology hashes and corrections remain unchanged.
- The deployed cloud production bundle contains no active localhost/private RPC target, signer path, AEN transaction route, wallet service worker, or Phase 6B AEN proxy. Transaction routes fail closed as unavailable; CSP, CORS, and Private-Network-Access tests prevent cloud-to-loopback calls.
- Cloud and local wallet origins share no service worker, cookie, storage, account, analytics, or correlation identifier, and the Phase 6B bridge cannot relay AEN JSON-RPC.

### 20.10 STARK and cryptography

- STARK statement binds exact program/verifier/version/public inputs.
- No raw/private input enters a witness.
- A valid proof cannot be relabeled truth/authorship/value/consensus proof.
- STARK verifier cannot confer governance or mint authority beyond its exact schema.
- Tests reject system-wide quantum-resistance language.
- Signature-agility inventory covers wallet, validator, node, treasury, update, TLS, and archive keys.

### 20.11 Operations and recovery

- Backup/restore preserves chain and app integration.
- Node restart does not duplicate transactions.
- Versioned upgrade simulation preserves state.
- Rollback procedure is documented and tested where reversible.
- Clean-room build reproduces checksums or explains deterministic exceptions.
- No devnet reset can target UOL/OCL/Postgres/Dropbox.
- No secret appears in committed history or generated evidence.
- Every permanence claim is scoped to the retained AEN instance and available replicas; reset/fork/total-replica-loss behavior is tested and never described as irreversible global permanence.

---

## 21. Git and delivery contract

Use reviewable atomic commits, adjusted to repository reality. A preferred series is:

1. `docs(aen): reconcile sovereign devnet steering and ADRs`
2. `feat(aen-node): add reproducible PoS devnet and genesis allocation`
3. `feat(aen-wallet): add isolated self-custodial devnet wallet interface`
4. `feat(aen-assets): add native asset guards, token factory, and on-chain artifacts`
5. `feat(aen-dex): add no-external-value local AMM and exchange interface`
6. `test(aen): add consensus, wallet, asset, DEX, privacy, and recovery gates`
7. `docs(aen): add operator, security, allocation, and handoff evidence`

If existing commit structure makes another grouping safer, preserve equivalent reviewability.

Do not report `COMPLETE` if any required feature is only:

- prose;
- ADR;
- schema;
- generated type;
- disabled stub;
- mock adapter;
- unexercised contract;
- UI without a real chain call;
- chain code without app UI;
- uncommitted diff;
- test skipped due to missing dependency;
- same-host simulation mislabeled production.

If any required AEN feature is uncommitted, status is `BLOCKED_INCOMPLETE`. Safe partial commits may be reported as partial progress, never as completion. Do not amend, squash, rebase away, or rewrite the active queued task's history, and do not include unrelated user changes in AEN commits.

The final response must provide:

- actual repository path;
- branch/worktree;
- baseline SHA and final committed `HEAD` SHA;
- baseline commit and final commit SHAs;
- atomic commit list;
- `git status --short` result;
- clean AEN-scoped status and any byte-verified unchanged unrelated-dirt ledger;
- fresh-checkout verification commands and results;
- `git show --stat` summaries;
- exact files/modules added;
- exact upstream versions/licenses/checksums;
- chain ID and genesis hash;
- contract/module deployment addresses/IDs for devnet;
- allocation manifest hash;
- native asset identity;
- commands to build/start/stop/status/backup/restore;
- how to open and use the wallet/asset/art/exchange UI;
- test counts and named critical tests;
- E2E/Playwright evidence;
- node/finality/restart/second-node evidence;
- secret scan result;
- SBOM/advisory result;
- exact disabled production flags;
- known risks;
- blockers and owner decisions remaining before public testnet/mainnet.

If blocked, commit safe verified work where appropriate, use `STATUS: BLOCKED_INCOMPLETE`, name the exact blocker and smallest owner action, and do not manufacture a green completion report.

---

## 22. External-state and legal gates

This instruction authorizes local repository changes, `DEVNET / NO EXTERNAL VALUE INTENDED` chain execution, local test transactions, and commits in the isolated branch/worktree. It does not authorize:

- a public chain;
- publicly reachable RPC;
- public explorer;
- faucet use;
- purchase of gas/tokens;
- real or redeemable value;
- founder sale;
- public token distribution;
- DEX liquidity with value;
- custody;
- hosted wallet;
- staking as a service;
- exchange/broker operation;
- fiat conversion;
- external bridge;
- public marketing as an investment;
- immutable publication of real user mental-health content;
- deployment cost outside the existing owner-approved budget.

Before any of those, obtain current jurisdiction-specific review of securities/commodities, exchange/broker/dealer/ATS, money transmission, sanctions, tax/reporting, consumer protection, health-data, privacy, publicity, copyright, custody, staking, and market-manipulation obligations.

Do not infer that a DEX UI is unregulated because contracts are decentralized. Do not infer that an on-chain artifact is legally harmless because it is art. Do not infer that a founder allocation is fair because it is disclosed. Do not infer that self-custody removes every operator obligation.

---

## 23. Stop conditions

Stop and report rather than weakening requirements if:

- the active queued work cannot be checkpointed without collision;
- the actual repository differs materially from the assumed stack and cannot support an isolated AEN;
- the selected sovereign stack is abandoned, unsupported, license-incompatible, or has an unresolved critical advisory relevant to enabled modules;
- implementing real PoS would require falsely relabeling QBFT;
- one-node mode is required to be marketed as decentralized;
- a wallet path requires owner custody or key exfiltration;
- the only DEX path requires real funds/public deployment;
- the only token model lets nonnative assets affect consensus/governance;
- the only art model uses off-chain URLs as essential content;
- art can be consumed as fees or moved implicitly;
- on-chain publication would include private/sensitive user content without irreversible consent;
- Taproot/Ordinals claims cannot be corrected;
- a founder allocation must be hidden or production percentages selected without owner approval;
- a STARK claim would misstate quantum coverage;
- UOL/OCL/Sacred/DRIL separation cannot be preserved;
- a public bridge or RPC exposure is required;
- tests cannot exercise real chain state;
- secrets are present in Git or evidence.

---

## 24. Acceptance criteria

This addendum is complete only when all are true:

1. The four prerequisite instructions and hashes are reconciled.
2. UOL/OCL remain private QBFT/PoA ledgers and behaviorally intact.
3. AEN is a separately configured sovereign PoS devnet.
4. The one-validator local chain starts from documented source and finalizes blocks.
5. The UI labels it non-BFT and non-decentralized.
6. A fresh second node can join and reconstruct state from published local artifacts.
7. Native AGNG alone secures consensus and AEN protocol governance.
8. Every nonnative/wrapped/LP/art/user token has zero consensus/governance power.
9. The genesis manifest includes a nonzero founder/originator class and separate validator bootstrap stake.
10. All devnet allocations reconcile and vesting works; production numbers remain owner-gated.
11. The application has working create/connect/restore/send/receive wallet paths against the devnet.
12. No wallet secret reaches owner/server/log/AI infrastructure.
13. The user-token factory creates transferable fixed/capped devnet assets.
14. User tokens cannot mint or impersonate native AGNG.
15. The app has a working local DEX with real on-chain `DEVNET / NO EXTERNAL VALUE INTENDED` swaps and liquidity operations.
16. DEX prices have no consensus, governance, DRIL, or canonical effect.
17. `AGNGOnChainArtifact` stores complete canonical art and normative metadata on-chain.
18. A fresh offline archival node reconstructs the art without HTTP/IPFS/Arweave/Dropbox/domain dependencies.
19. An artifact can move only through an exact typed artifact action and can never become a fee.
20. Taproot properties are adopted selectively; ordinal-satoshi mechanics are not copied.
21. No claim says Taproot created native Bitcoin tokens.
22. STARK scope remains precise and no whole-system quantum-resistance claim is made.
23. Sacred Input, private output, UOL, OCL, and DRIL cannot be linked to AEN wallets/transactions.
24. Existing application and ontology regression suites pass.
25. Source, manifests, runbooks, tests, and UI are committed—not only scaffolded.
26. Atomic commit SHAs, baseline-to-`HEAD` manifest, fresh-checkout verification, and clean AEN-scoped worktree evidence are reported; no required AEN change remains staged, modified, or untracked.
27. Production/public/real-value/custody/bridge flags remain false.
28. No public deployment or external spending occurred.

---

## 25. Primary technical and regulatory references

Reverify current versions and advisories at execution time. Prefer these primary sources:

### Sovereign PoS and EVM

- Cosmos EVM overview: `https://docs.cosmos.network/evm/latest/documentation/overview`
- Cosmos SDK running a node: `https://docs.cosmos.network/sdk/latest/node/run-node`
- Cosmos SDK staking module: `https://docs.cosmos.network/sdk/latest/modules/staking/README`
- Cosmos SDK slashing module: `https://docs.cosmos.network/sdk/latest/modules/slashing/README`
- Cosmos SDK governance module: `https://docs.cosmos.network/sdk/latest/modules/gov/README`
- Cosmos single-node and localnet examples: `https://docs.cosmos.network/sdk/latest/tutorials/example/05-run-and-test`
- Cosmos SDK repository/license: `https://github.com/cosmos/cosmos-sdk`
- CometBFT repository/specifications: `https://github.com/cometbft/cometbft`
- Cosmos EVM repository/advisories: `https://github.com/cosmos/evm`
- Cosmos EVM ICS-20 precompile security advisory: `https://github.com/cosmos/evm/security/advisories/GHSA-54gx-3cgr-7mfm`
- Cosmos EVM native precompiles: `https://docs.cosmos.network/evm/latest/documentation/smart-contracts/precompiles/overview`
- Cosmos EVM WERC20/native representation: `https://docs.cosmos.network/evm/latest/documentation/smart-contracts/precompiles/werc20`
- Cosmos EVM fee-market module: `https://docs.cosmos.network/evm/latest/documentation/cosmos-sdk/modules/feemarket`
- Cosmos EVM replay/signing concepts: `https://docs.cosmos.network/evm/latest/documentation/concepts/transactions`
- Cosmos SDK BaseApp transaction lifecycle: `https://docs.cosmos.network/sdk/latest/learn/advanced/baseapp`
- Cosmos SDK upgrade module: `https://docs.cosmos.network/sdk/latest/build/modules/upgrade/README`
- CometBFT consensus specification: `https://docs.cometbft.com/v0.38/spec/consensus/consensus`

### Ethereum PoS, fees, genesis economics, and signing

- Ethereum proof of stake: `https://ethereum.org/developers/docs/consensus-mechanisms/pos/`
- Ethereum rewards and penalties: `https://ethereum.org/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/`
- Ethereum whitepaper and original allocation description: `https://ethereum.org/whitepaper/`
- Archived Ethereum sale tooling/terms implementation: `https://github.com/ethereum/pyethsaletool`
- EIP-155 replay protection: `https://eips.ethereum.org/EIPS/eip-155`
- EIP-1559 fee market/base-fee burn: `https://eips.ethereum.org/EIPS/eip-1559`
- EIP-712 typed structured signing: `https://eips.ethereum.org/EIPS/eip-712`
- EIP-1193 wallet provider API: `https://eips.ethereum.org/EIPS/eip-1193`
- EIP-6963 multi-injected-provider discovery: `https://eips.ethereum.org/EIPS/eip-6963`
- EIP-6780 `SELFDESTRUCT` semantics: `https://eips.ethereum.org/EIPS/eip-6780`

### Bitcoin, Taproot, Ordinals, and on-chain art lessons

- Bitcoin whitepaper: `https://bitcoin.org/bitcoin.pdf`
- BIP 340 Schnorr signatures: `https://bips.dev/340/`
- BIP 341 Taproot: `https://bips.dev/341/`
- BIP 342 Tapscript: `https://bips.dev/342/`
- BIP 141 SegWit weight rules: `https://bips.dev/141/`
- Canonical Bitcoin BIP sources: `https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki`, `https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki`, `https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki`, and `https://github.com/bitcoin/bips/blob/master/bip-0141.mediawiki`
- BIP 327 MuSig2, relevant only to future multisignature evaluation: `https://github.com/bitcoin/bips/blob/master/bip-0327.mediawiki`
- BIP 360, a **draft** proposal relevant only to future post-quantum migration research: `https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki`
- Ordinals inscriptions: `https://docs.ordinals.com/inscriptions.html`
- Ordinals wallet/collecting safety: `https://docs.ordinals.com/guides/collecting.html`
- Ordinal theory FAQ/tracking: `https://docs.ordinals.com/faq.html`
- Runes specification: `https://docs.ordinals.com/runes/specification.html`
- `ord` reference implementation: `https://github.com/ordinals/ord` — Codex must record the exact reviewed commit; do not silently track `master`.
- Original BRC-20 experiment: `https://domo-2.gitbook.io/brc-20-experiment`
- Taproot Assets architecture, as a contrast rather than the AGNG art model: `https://docs.lightning.engineering/the-lightning-network/taproot-assets/taproot-assets-protocol`

### Contract, token, and DEX components

- OpenZeppelin Contracts: `https://github.com/OpenZeppelin/openzeppelin-contracts`
- OpenZeppelin ERC-721 safe-transfer reference: `https://docs.openzeppelin.com/contracts/5.x/api/token/erc721`
- Uniswap v2 core and license: `https://github.com/Uniswap/v2-core`
- W3C Content Security Policy Level 3: `https://www.w3.org/TR/CSP3/`
- WHATWG sandboxed iframe flags: `https://html.spec.whatwg.org/multipage/iframe-embed-object.html#attr-iframe-sandbox`

### Current legal/operational gates

- SEC 2026 crypto-asset interpretation/press release: `https://www.sec.gov/newsroom/press-releases/2026-30-sec-clarifies-application-federal-securities-laws-crypto-assets`
- SEC Commission interpretation release 33-11412: `https://www.sec.gov/rule-release/33-11412`
- FinCEN virtual-currency administrator/exchanger guidance: `https://www.fincen.gov/resources/statutes-regulations/guidance/application-fincens-regulations-persons-administering`
- IRS Form 1099-DA instructions: `https://www.irs.gov/instructions/i1099da`
- FTC Health Breach Notification Rule update: `https://www.ftc.gov/news-events/news/press-releases/2024/04/ftc-finalizes-changes-health-breach-notification-rule`

These references inform implementation and claims. They are not a substitute for a qualified code audit or legal advice.

---

## 26. Final instruction to Codex

First, state the exact queued-work state in which this addendum arrived. Verify the four prerequisite hashes, identify the narrow supersessions, and explain the safe integration checkpoint. Then continue the existing work rather than restarting it.

At the first file-safe checkpoint, implement and commit the missing AEN foundation as real local software:

```text
maintained sovereign PoS runtime
  -> one-validator non-BFT local AGNG devnet
  -> transparent devnet genesis and founder/validator allocation classes
  -> native-AGNG-only stake, gas, slashing, and protocol governance
  -> self-custodial wallet and external-wallet interface
  -> official user-token factory with zero protocol authority
  -> native fully on-chain art whose bytes reconstruct from chain alone
  -> artifact-never-fee consensus invariant
  -> DEVNET / NO EXTERNAL VALUE INTENDED local AMM/DEX and wallet-integrated exchange UI
  -> STARK statements only where precisely defined
  -> isolated public/economic state with no Sacred/UOL/OCL/DRIL bridge
  -> adversarial tests, runbooks, manifests, and atomic Git commits
```

Do not replace the operational AG:NG application. Do not disturb the canonical Regular Exchange. Do not financialize private grief or hidden user disclosure. Do not call one Mac decentralized. Do not call QBFT proof of stake. Do not call an output proof of a person's life. Do not store link-only art as if it were fully on-chain. Do not let any user-created asset, wrapped asset, LP token, price, or market cap purchase consensus or protocol-governance power. Do not let an artwork become gas.

Deliver the runnable, committed local foundation. Leave public network activation, production allocation numbers, real value, external liquidity, public token distribution, custody, bridges, and mainnet for a later explicit owner decision after security, economic, operator, privacy, and legal gates are satisfied.
