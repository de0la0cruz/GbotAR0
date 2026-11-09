# P2 execute — Owner plus three white-label operators

Source of truth: this file, in the GbotAR0 app.

`docs/operations/P2_EXECUTE.MANUAL.md`

An iCloud copy is not this source. The frozen package is the law this manual executes. It does not replace it.

Law:

- `p2/agng-p2-chain-w8-pass-blueprint-v1.0.0/docs/OWNER_MANUAL.md`
- `p2/agng-p2-chain-w8-pass-blueprint-v1.0.0/docs/P2_PASS_BLUEPRINT.md`
- `p2/agng-p2-chain-w8-pass-blueprint-v1.0.0/templates/OWNER_DECISION_WORDS.md`
- manifest `688465fde4c144ac34af74e1955fd27c800acf5feea6aae2b14564fde4a3c7f6`

Open them with `gbotar0 p2 open owner|blueprint|words|rfi|evidence|roster`.

P2 is not PASS. Face sends no RFI, purchase, or deploy until you issue the exact O1 words. HOLD on A0 lane-send and triad-fire still means STOP.

## Roster

You need three white-label independents for D2–D4. D1 is you. You admin only D1.

The RFI still goes to at least four candidates so some can decline. Paying an operator later is allowed only under a separate O3 word. Receiving their admin login or private consensus key is not allowed.

Same-operator multicloud or multiregion does not qualify. Four accounts you control do not qualify.

## Discovery slate

Marketing pages only. Not enrollment. Not pre-approved operators.

1. Chorus One — https://chorus.one/white-label-staking
2. Blockdaemon — https://docs.blockdaemon.com/docs/how-to-deploy-a-node — support@blockdaemon.com
3. Figment — https://www.figment.io/products/white-label-staking/
4. P2P.org — https://p2p.org/faq/en/articles/5094277-what-is-p2p-org — Help Center chat on https://p2p.org/

On each site use Contact, Sales, Request a demo, White-glove, or Enterprise. Do not use a self-serve Deploy control that puts your login in charge of the VM.

## Order

These steps are the seven Owner actions. Do not skip ahead.

1. Keep D1 as your own validator. You admin only that one. Issue O1 before any send:

```text
OWNER_AUTHORIZE_P2_FOUR_OPERATOR_RFI_ONLY_NO_PURCHASE_NO_DEPLOY
```

Measured O1 receipt `state/p2/OWNER_DECISION_T2373U_P2_O1_RFI_ONLY.20260924T160400-0400.v1.json` records that word. It allows RFI contact and forbids purchase, accounts, keys, and deploy. It does not send the RFI. Face still sends nothing until you say send.

2. Open the exact RFI: `gbotar0 p2 open rfi`. When you have issued O1, send that same text to each candidate’s official sales or contact channel. Record bytes or export, time, official address, ticket id, and digest. Do not click Subscribe, Create account, Generate key, or Deploy.

3. For every reply, fill one evidence packet: `gbotar0 p2 open evidence`. Reject the reply if they will not run a pinned custom binary, if you would receive root, admin, or keys, or if signer, KMS, or monitoring would be shared across validators.

4. Pick three unrelated legal entities for D2–D4. Issue the selection word only. It buys nothing:

```text
OWNER_SELECT_EXACT_P2_OPERATOR_CANDIDATES_D1_D2_D3_D4_NO_PURCHASE
```

Name the legal entities and the evidence-packet digests in the decision artifact. The blueprint terminal measured after that receipt is `OWNER_SELECTED_P2_FOUR_OPERATOR_CANDIDATES_NO_PURCHASE`. Typing the word is not that receipt.

5. Approve each price and contract separately. One O3 word per provider, bound to that quote digest. If the quote changes, authorize the new digest. Do not stretch the old approval.

6. Preserve exclusive operator administration and signer custody for D2–D4. You do not SSH their box. You do not hold their consensus key. You receive public key, node id, public endpoint, receipts, and read-only health evidence. D1’s own custody does not make D1 an independent operator.

7. Read and seal the exact roster (`gbotar0 p2 open roster`) with the P1 word from `gbotar0 p2 open words`. Then request independent P2 verification with the O6 word. The verifier, not this manual, produces `CHAIN_W8_VALIDATOR_DOMAIN_INDEPENDENCE_GREEN`, and only with an empty miss list.

P3 genesis is a later, separate word. It is invalid before that zero-miss receipt. The current one-validator D1A chain and the preserved three-validator successor are not the four-validator network.

## White-label

They run and admin the node under their account and their signer. You commission, and you usually pay. You do not SSH their box or hold their consensus key.

Self-serve “deploy a node on my Blockdaemon login” is you-admin. That is D1-shaped. It is the wrong shape for D2–D4 unless their white-glove path keeps exclusive operator custody and you never receive root, admin, or the private key.

Self-check before any click: if the next screen asks you to create your cloud or node account and gives you root, stop.

## Stops that stay

- A0 lane-send: HOLD → STOP while Gate4 is blocked.
- triad-fire: HOLD → STOP while the mirror flap is CU_FLAPPING.
- Neither stop is P2 evidence.
- Do not paste keys, seeds, or shard bodies.
- iCloud `AGNG2 P2 Blueprint` is a copy. This app file is the source.
