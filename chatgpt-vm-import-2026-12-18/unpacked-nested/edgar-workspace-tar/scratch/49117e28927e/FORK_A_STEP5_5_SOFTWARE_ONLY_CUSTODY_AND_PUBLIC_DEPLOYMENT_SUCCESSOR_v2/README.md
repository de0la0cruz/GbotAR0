# Fork A Step 5.5 software-only custody successor

This package is the Direct Owner's semantic and execution successor to
`FORK_A_STEP5_TO_PUBLIC_DEPLOYMENT_EXECUTION_AUTHORIZATION_v1` beginning at
Step 5.5. The v1 package remains immutable historical evidence. This package
replaces only the v1 hardware-wallet and hardware-backed-custody requirements;
all other safety, lineage, validator-independence, provider, canary, rollback,
and evidence requirements remain in force unless an exact v2 field says
otherwise.

The required custody topology is now:

`OWNER_ACCEPTED_ENCRYPTED_SOFTWARE_ONLY_CUSTODY_WITH_POLICY_QUORUM`

No Ledger, Ledger Live, USB/HID signer, hardware wallet, Secure Enclave signing
predicate, biometric signature confirmation, device touch, or purchase of a
dedicated signing device is permitted or required. Encountering one is a
repair condition, not an external ceremony and not a reason to wait.

The default wallet is the AGNG application's Cosmos SDK-compatible software
keyring/signing implementation. `file` or `pass` is selected for an unattended
or headless service; `test` and `memory` are forbidden. MetaMask is not selected
unless the implementation proves an admitted EVM JSON-RPC surface or an audited
AGNG-compatible Snap. Sparrow is ineligible because it is a Bitcoin wallet.

This owner decision knowingly accepts the additional host-compromise risk of
software-only signing. The evidence must state that risk truthfully; it may not
claim hardware equivalence, true on-chain multisig, independent fault domains,
or cold storage unless each is actually present.

## Mandatory read and execution order

1. `README.md`
2. `OWNER_EXECUTIVE_OVERRIDE_SOFTWARE_ONLY_CUSTODY.v2.md`
3. `RESEARCH_AND_WALLET_COMPATIBILITY_DECISION.v2.md`
4. `STEP5_5_TO_PUBLIC_LIVE_SOFTWARE_ONLY_WAVES.v2.md`
5. `FORK_A_STEP5_5_SOFTWARE_ONLY_MACHINE_ORDER.v2.json`
6. `V1_TO_V2_SUPERSESSION_MAP.v2.json`
7. `V1_HARDWARE_REFERENCE_INVENTORY.v2.json`
8. every schema and template in lexical order
9. `PASTE_THIS_TO_LOCAL_AI_SOFTWARE_ONLY_STEP5_5.v2.md`
10. the pinned v1 package and the live repository's actual Steps 1–4 records

Run:

```sh
node bin/verify-package.mjs
```

Then paste the prompt file to the local executing AI. It must continue from the
first unmet predicate; it must not redo green work merely because the package
starts at Step 5.5.

## Exact outcomes

The software custody gate is green only when a strict
`FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_EVIDENCE` validates, all five key-backed
addresses equal the accepted Step-1/genesis addresses, no secret has entered
source/log/evidence/chat, restart and recovery tests pass, and the prohibited
hardware reference/effect count is zero.

Validator independence remains a separate gate. This package does not turn
multiple processes on one machine into independent validators and does not
weaken the admitted `BFT_FAULT_TOLERANCE >= 1` rule.

The only authorized value effect is still the existing exact `1 aagng` canary,
and only after both software custody and validator independence are green.
