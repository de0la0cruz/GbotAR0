# Direct Owner executive override: software-only custody

Owner: Edgar de la Cruz  
Effective scope: Fork A / `AGNG_AEN_VALUE_V1` / `agng-aen-value-1`  
Effective point: Step 5.5 and every later consumer of the production-custody gate

## 1. Decision

I revoke the v1 requirement that production custody be hardware-backed and I
forbid any Ledger, Ledger Live, dedicated hardware wallet, USB/HID signing
device, Secure Enclave signing requirement, biometric signature ceremony,
physical device touch, or purchase of signing hardware in this execution path.

This is not a waiver of custody controls. It replaces the hardware predicate
with an exact software-only custody law. The local AI is authorized to discover,
implement, migrate, configure, test, recover, start, monitor, and use the
software signer on my behalf, subject to the limits below.

For this contract, **software-only** means that key generation, encrypted
storage, approval, signature production, and recovery are performed by ordinary
software on Owner-controlled general-purpose computers. No dedicated signing
device or hardware-backed key/non-exportability claim is required or permitted.

## 2. Owner risk acceptance

I understand and accept that an unattended software signer can be reached by a
sufficiently privileged compromise of its host. The system must minimize that
risk through encryption at rest, process and path isolation, least privilege,
closed signing policy, bounded amounts, rate limits, idempotency, replay
protection, audit trails, tested recovery, and independent software approval
principals. It must not describe those controls as equivalent to a hardware
wallet, cold storage, or independent physical custody.

## 3. Authorized default

The default is to retain the exact five existing key-backed Step-1 addresses and
promote their current `OWNER_BOUND_ISOLATED_LOCAL_SIGNER` lineage into a hardened
software production signer without exporting plaintext key material.

The selected keyring backend must be a persistent encrypted software backend
compatible with the actual AGNG binary. For a headless service, prefer Cosmos
SDK `pass` or `file`. `test`, `memory`, plaintext JSON, source-controlled
keystores, browser local storage, and an unencrypted environment variable are
forbidden. An OS credential service may be used only as a software secret
source when it does not introduce Secure Enclave, biometric, device-touch, or
other hardware ceremony semantics.

The unlock material must reach the signer through a non-logging, least-privilege
runtime channel such as a private file descriptor, FIFO, process credential
file, or a software credential agent. It must never be printed, committed,
placed in a public provider, included in evidence, or pasted into an AI chat.

## 4. Honest quorum modes

The fast-path topology is
`SOFTWARE_ENCRYPTED_SINGLE_CHAIN_KEY_WITH_POLICY_APPROVAL_QUORUM`. The chain
signature threshold is one because the already accepted addresses are ordinary
secp256k1 accounts. A separate policy broker must obtain the configured software
approval threshold before releasing an exact signing intent. This is not an
on-chain multisig and must never be labeled one.

A true Cosmos software multisig is optional. If selected, it must use only
software signers. Because a multisig public key normally yields a different
account address, every changed allocation address requires a superseding Step 1,
new Step-3 freeze, and new Step-4 acceptance before any transaction. The AI may
perform that repeat under this authority, but the default is the address-
preserving fast path.

## 5. Autonomous authority

Without another routine Owner trigger, the executing AI may:

- inspect the existing public records, binary, key aliases, keyring metadata,
  filesystem permissions, process/service definitions, and public addresses;
- perform an in-process or pipe-mediated keyring migration that never emits
  plaintext secrets;
- create software-only approval principals, policy, recovery bundles, services,
  tests, evidence, manifests, and successor status records;
- generate replacement software keys if and only if the accepted keys are
  actually unavailable, then automatically repeat Steps 1, 3, and 4 for the new
  public addresses before proceeding;
- sign non-broadcast challenge bytes and verify all five public keys;
- install/start/restart the signer broker, blockchain, local application,
  outbound bridge, Supabase migrations, and Netlify application under the
  surviving v1 authorization;
- execute the single exact `1 aagng` canary only after every required green gate;
- roll back application/provider changes, freeze signing, quarantine unknown
  outcomes, and resume automatically from a green checkpoint.

This authorization is permission to carry out technical acts, not permission to
fabricate evidence, consent, signatures, provider acceptance, validator
independence, or a green result.

## 6. Non-negotiable invariants

- Secrets in repository, public bundle, logs, evidence, prompts, or chat: zero.
- Dedicated hardware signer dependency/effect count: zero.
- Five key-backed public addresses equal accepted genesis unless Steps 1, 3,
  and 4 are superseded in that order.
- Module account addresses remain deterministic and have no private keys.
- D1A/value-profile mixing: forbidden.
- Validator RPC public exposure: forbidden.
- Unknown transaction outcome: quarantine and reconcile; never retry blindly.
- Mint, burn, arbitrary transfer, third-party custody, exchange listing, and
  public unrestricted mutation: not created by this contract.

## 7. Hardware-reference handling

When active code, schema, work order, or a generated blocker requires Ledger,
Ledger Live, a hardware wallet, `--ledger`, USB/HID signing, Secure Enclave
signing, biometric signing, or a device touch, the AI must emit
`PROHIBITED_HARDWARE_DEPENDENCY_FOUND`, replace the dependency with the exact
software-only branch, run regression tests, and continue. It must not stop with
`AWAITING_HARDWARE`, ask me to acquire a device, or mark the hardware predicate
as true.

## 8. Remaining true external dependencies

Provider OAuth/MFA/CAPTCHA/terms, an unapproved paid purchase, or acceptance by
a genuinely independent validator operator may still be a narrowly recorded
external dependency. A hardware-wallet action is never such a dependency under
this contract.

## 9. Supersession

This document supersedes, from Step 5.5 forward, every v1 phrase or machine
predicate requiring `hardwareBackedOrIndependentMultisig`,
`independentMultisigOrHardwareClaim`, hardware confirmation, hardware touch, or
the topology label
`INDEPENDENT_VALIDATOR_PRODUCTION_WITH_HARDWARE_OR_MULTISIG_CUSTODY_AND_OUTBOUND_BRIDGE`.

The replacement topology is
`INDEPENDENT_VALIDATOR_PRODUCTION_WITH_OWNER_ACCEPTED_SOFTWARE_ONLY_CUSTODY_AND_OUTBOUND_BRIDGE`.

All non-conflicting v1 authority boundaries remain exact.

