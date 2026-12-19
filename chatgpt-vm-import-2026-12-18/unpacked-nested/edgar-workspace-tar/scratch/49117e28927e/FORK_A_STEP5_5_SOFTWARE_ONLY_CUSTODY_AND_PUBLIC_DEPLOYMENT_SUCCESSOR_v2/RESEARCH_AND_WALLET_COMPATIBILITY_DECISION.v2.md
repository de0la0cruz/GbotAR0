# Research and wallet compatibility decision

Research checked: 2026-08-11. Primary vendor/project documentation controls over
wallet popularity or name recognition.

## Findings

### Cosmos SDK native keyring: selected

The Cosmos SDK documents persistent `os`, `file`, and `pass` keyring backends.
It describes `file` as an encrypted keyring in the application configuration
directory and `pass` as GPG-encrypted files managed through `pass`/`gpg-agent`.
It recommends `file` or `pass` for headless environments. It also states that
`test` is unencrypted and production-inappropriate and that `memory` is
ephemeral and production-inappropriate.

Source: https://docs.cosmos.network/sdk/latest/node/keyring

The same ecosystem documents software multisig accounts and their threshold,
ordered partial-signature, assembly, and broadcast flow. This confirms that
software-only multisig is technically available, while also showing why it is a
different account identity from an existing single-key account.

Source: https://docs.cosmos.network/sdk/v0.47/user/run-node/multisig-guide

Decision: use the actual AGNG binary/library's keyring and transaction codec.
Select persistent encrypted `pass` or `file` for an unattended service unless
repository tests prove a more suitable software-only backend. Never infer
compatibility from BIP44 coin type alone.

### Ledger Wallet / Ledger Live: prohibited and inapplicable

Ledger's own documentation says its application requires a paired Ledger
hardware signer for self-custody and sends transactions to that device for
verification and signing.

Source: https://www.ledger.com/coin/wallet/bitcoin

Decision: Ledger cannot implement this Owner's software-only requirement. Remove
the dependency rather than waiting for hardware.

### Sparrow: rejected

Sparrow's official site describes it as a Bitcoin wallet using Bitcoin Core,
Electrum, UTXOs, and PSBT. AGNG is an account-based Cosmos SDK-style application
with its own `agng` address codec and transaction surface.

Source: https://www.sparrowwallet.com/

Decision: Sparrow must not hold or sign AGNG accounts.

### MetaMask: conditional, not the default

MetaMask says non-EVM networks are accessed through Snaps and notes that such
Snaps are generally not built by MetaMask. It also says MetaMask does not verify
custom networks.

Sources:

- https://support.metamask.io/configure/networks/how-to-use-non-evm-networks/
- https://support.metamask.io/configure/networks/verifying-custom-network-information/

Decision: an `eth_secp256k1` key and coin type 60 do not establish an Ethereum
JSON-RPC transaction surface. Do not use MetaMask unless AGNG exposes and tests
an admitted EVM JSON-RPC interface or an audited AGNG/Cosmos Snap that produces
the exact chain-native sign bytes and `agng` address. If that proof later exists,
MetaMask may be a user interface but not the autonomous production signer by
default.

## Security interpretation

Software-only signing deliberately trades hardware isolation for autonomy. The
replacement controls are defense in depth, not magic equivalence:

- encrypted persistent storage;
- least-privilege signer process and filesystem identity;
- exact allowlisted message/amount/destination/chain/sequence/expiry policy;
- software approval threshold before key access;
- no public inbound signing API;
- replay and idempotency protection;
- bounded canary and rate/amount ceilings;
- offline encrypted recovery material and isolated restore test;
- complete audit records containing public metadata and hashes only;
- immediate freeze on unknown outcome or policy mismatch.

True on-chain software multisig is stronger against a single key compromise but
changes the account address and therefore cannot be silently substituted into
the accepted genesis. The address-preserving fast path must truthfully record
`chainSignatureThreshold = 1` and `onChainMultisig = false`.

