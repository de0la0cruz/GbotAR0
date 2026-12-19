# G0 Public-Live Effectful Course Correction Handoff v3

G0 — OWNER AUTHORITY REVISION AND WRITE_FORWARD COURSE CORRECTION.

The Owner’s objective is actual single-Arm public production: the real AEN runtime, a protected internet-public read surface, the real Netlify portal, the exact wallet-bound application workflow, and a later one-shot real-value effect. The previous report correctly identified unresolved values, but its claim that the listed effect classes lacked Owner authorization is superseded within the bounds below.

## Bind these exact inputs

1. `AGNG_OPAP_Form_Prefill_and_G0_Local_Resolution.v1.json`  
   SHA-256: `c5de7492c2ca791b1e22652d60566727f5a4cbc4de049f0545410be6808d7b4e`
2. `G0_OPAP_Local_Resolution_Handoff.v1.md`  
   SHA-256: `58df3e29bc88910ed17b24d0aa809a0e45cb8f5cac13bab1e31a621e3385059f`
3. `AGNG_OPAP_WRITE_PROTOCOL_Live_Completion_Addendum.v1.json`  
   SHA-256: `383a2d35f97a38f3e33a3e31013199b24c4690130f63e4df588bf343847e807e`
4. `G0_WRITE_PROTOCOL_Live_Completion_Handoff.v2.md`  
   SHA-256: `03d5a02274c56d3c170084e58b20ff218a62c676822ae41fd0479b7c40071024`
5. `AGNG_OWNER_Public_Live_Authorization_and_Field_Resolution.v2.json`  
   SHA-256: `e0dffaf682c5d5cf3016170a84040ff63b060ce956c54fef28a499e7e4bbf0ca`

Reject and request exact bytes if a digest differs. Admit item 5 additively as the controlling Owner authority revision. Do not rewrite the immutable parents. Append a successor form revision and an `OWNER_AUTHORITY_REVISION_ADMITTED` receipt.

## Controlling semantic law

```text
AUTHORITY_GRANTED
!= TARGET_RESOLVED
!= PAYLOAD_FROZEN
!= EFFECT_EXECUTED
!= TERMINAL_VERIFIED
```

The Owner has granted policy-bound authority for the listed effect classes. That removes the generic authorization barrier; it does not permit G0 to invent a hostname, project, wallet, genesis digest, transaction amount, or payment account.

Once an effect is exactly resolved and remains inside this policy, do not ask the Owner to authorize the same class again. Admit the authority revision nonconsumingly, then emit one effect-specific policy-match consumption receipt immediately before that effect’s first external mutation and execute. A login, MFA enrollment, provider payment screen, or exact wallet-signature screen may still require the Owner’s direct interaction because it supplies credentials, terms consent, or transaction-specific confirmation—not because the general objective remains unauthorized.

`OWNER_AUTHORITY_REVISION_ADMITTED` is nonconsuming. It neither executes nor releases any external effect. Every public-ingress, Netlify, Supabase, provider-limit, validator-lifecycle, or economic mutation requires its own append-only `POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT`, bound to the authority packet digest, logical effect ID/class, exact resource refs, opening baseline, payload/manifest/scope digests, predecessors, fenced custody, issuance/consumption time, expiry or standing-policy revision, CAS/idempotency key, and terminal/rollback route. Consume it immediately before the first mutation, never during successor creation. One receipt cannot release another effect; drift invalidates only the affected receipt. Each validator start, stop, restart, reload, or restore is a distinct effect.

Read the dictated “RMB” exclusion as `ARM_B`, consistent with the referenced report. If that was not the intended term, surface one clarification without delaying unaffected work.

## Explicit decisions supplied by the Owner

```text
PUBLIC_READ_ACCESS          = OPEN_INTERNET
PUBLIC_MUTATION_ACCESS      = AUTHENTICATED_SERVER_SIDE_ONLY
NATIVE_VALIDATOR_RPC        = LOOPBACK_PRIVATE_ONLY
PUBLIC_GATEWAY_PROFILE      = READ_ONLY_DENY_DEFAULT_V1
PUBLIC_HTTPS_PORT           = 443
EMERGENCY_DISABLE           = G0_OR_OWNER
PORTAL_PLATFORM             = NETLIFY_PRODUCTION
PORTAL_DOMAIN_CLASS         = FREE_NETLIFY_APP_PROVIDER_SUBDOMAIN
PORTAL_TLS                  = PLATFORM_MANAGED
OWNER_PROFILE_LABEL         = AGNG
OWNER_STEP_UP_POLICY_ID     = AGNG_OWNER_STEP_UP_V1
OWNER_STEP_UP_PROFILE_REF   = DISCOVER_EXACT_OPAQUE_SUPABASE_FACTOR_PROFILE_REF
ARM_B                       = NOT_CREATED
NEW_OR_CHANGED_GENESIS      = NOT_AUTHORIZED
PAID_DOMAIN_PURCHASE        = NOT_AUTHORIZED
PRIVATE_KEY_OR_CARD_TO_AGENT= NEVER
```

`OPEN_INTERNET` means any source IP may reach the tiny public read allowlist. It does not make admin, wallet mutation, transaction broadcast, validator control, or economic operations anonymous or public. CIDR allowlisting would restrict access to named IP ranges and would contradict the Owner’s public-read objective.

## First control-plane write

Create one successor OPAP revision that:

1. changes `public_rpc_ip_allowlist_or_open` to `OPEN_INTERNET`;
2. removes `OWNER_IP_RESTRICTED` and the prior Owner-CIDR predicate from the requested unlock;
3. replaces the non-owner-IP denial test with denied-route, denied-method, invalid-query, request-body, response-size, concurrency, and rate-limit probes;
4. extends the TLS-mode enum with `TERMINATE_AT_LOCAL_TAILSCALED_MANAGED_TLS`, identifies `tailscaled` as the TLS ingress component, and records `127.0.0.1:28080` as cleartext loopback-only;
5. raises the effectful ceiling only for the exact classes in the Owner authorization packet;
6. records every report-derived chain value as provisional until source/runtime reconciliation;
7. binds the new packet digest, scope digest, opening baseline, and nonconsuming authority-admission receipt; effect-consumption receipts do not exist until their exact targets are resolved and are consumed immediately before their respective effects.

Do not mutate the accepted parent bytes. Do not report effectful release merely because this successor exists.

## A — Resolve and activate the protected public RPC

### Selected architecture

Prefer this no-paid-domain route if local capability discovery passes:

```text
Internet HTTPS :443
→ exact Tailscale Funnel *.ts.net FQDN
→ TLS termination in local tailscaled
→ http://127.0.0.1:28080 READ_ONLY_DENY_DEFAULT_V1 gateway
→ http://127.0.0.1:27657 native RPC
```

This is real public traffic to the actual running AEN path. It is not a simulated proxy-live environment. It remains a single-host, non-HA ingress and must retain that disclosure.

### Capability and privacy discovery

Before effect:

- verify the installed Tailscale version and macOS variant, current account/tailnet, MagicDNS, HTTPS, Funnel policy, current CLI help, current Funnel configuration, reboot behavior, and provider limits;
- verify the prospective node and tailnet names contain no personal or sensitive material before certificate issuance, because certificate names may enter public certificate-transparency records;
- if Tailscale is absent, install only the current verified macOS-compatible variant. Existing-account login is a credential handoff. Creating a new Tailscale account or accepting new provider terms requires one exact Owner UI consent action; neither is automatic and neither reasks the already-granted public objective;
- if a stronger existing owned stable HTTPS ingress is already configured, prefer it and explain why;
- reject temporary/random development tunnels as the canonical production hostname.

### Exact form values after provisioning

```text
public_rpc_hostname         = exact Funnel or stronger admitted FQDN
public_rpc_tls_mode         = TERMINATE_AT_LOCAL_TAILSCALED_MANAGED_TLS
public_rpc_local_gateway_tls= false (HTTP loopback only at 127.0.0.1:28080)
public_rpc_listen_port      = 443
public_rpc_gateway_profile  = READ_ONLY_DENY_DEFAULT_V1
public_rpc_ip_allowlist_or_open = OPEN_INTERNET
emergency_public_gateway_disable_authority = G0_OR_OWNER
```

Keep only `GET`/`HEAD` for `/health`, `/status`, `/commit`, and `/validators`, using the parent query grammar and zero request bodies. Keep root JSON-RPC POST, WebSocket, transaction/search/query/broadcast, P2P/consensus disclosure, metrics, debug, admin, and unsafe paths denied. Optional endpoints remain the separate nonblocking RPCX successor.

Add hard response ceilings:

```text
/health      4096 bytes
/status     65536 bytes
/validators 65536 bytes
/commit    262144 bytes
```

Source-inspect `/status`; if it discloses internal listener, moniker, peer, filesystem, or other unnecessary operational data, publish a bounded sanitized facade rather than transparent pass-through.

Enforce `60 requests/minute` globally and `8` upstream requests concurrently at all times, plus a `5-second` timeout, zero body, response ceilings, and WebSocket off. Verified original-client-IP provenance permits additive per-IP limits (`60 RPM`, four connections, and the parent path caps); it never replaces the global limits. Never trust arbitrary `X-Forwarded-For`. If a PROXY-protocol route is used, the local listener must explicitly support and authenticate that protocol boundary. Any increase to a global control requires a current load-and-abuse receipt.

Probe certificate validity, hostname match, renewal/restart persistence, and the exact disable path against the Funnel FQDN. Do not probe or configure the loopback gateway as though it terminates TLS.

For CORS:

- if browser JavaScript on the final Netlify portal calls the separate RPC origin directly, set the sole origin to the exact final portal HTTPS origin, credentials omitted, methods `GET, HEAD`, and `Vary: Origin`;
- if the portal uses a same-origin server-side facade, retain `NONE`;
- never use `*` and never treat CORS as authorization.

Do not port-forward the router while Funnel is viable. If a direct route is selected, expose only public TCP 443 to the protected gateway. Native `27657` and local gateway `28080` must remain loopback-only and externally negative. Bind and canary the exact narrow disable command before declaring the route live.

## B — Resolve or create the Netlify production portal

Read-only inventory the authenticated Netlify account, teams, linked site state, repository linkage, production deploys, and provider-generated domains.

1. If one existing site matches the repository/application lineage, bind that exact site ID, team, site name, production deploy ID, and `*.netlify.app` FQDN.
2. If no matching site exists, this authority revision expressly supersedes the prior no-new-cloud-project flag only for one persistent free Netlify site under the already authenticated Owner account. Generate one creation correlation/idempotency key, try one name at a time, and after every result—including timeout—re-inventory by site ID, name, and correlation key. Do not try another name until the prior attempt is definitively proven not created; an ambiguous result parks the site-creation cone. The preference order is:
   - `agng`
   - `agng-aen`
   - `agng-fieldbook`
   - `agng-aen-<first8-source-tree-digest>`
3. Do not create multiple sites merely to obtain a preferred name. Do not use an anonymous temporary deploy. Do not create a new Netlify account or team, and do not purchase a domain or paid add-on.
4. Bind:

```text
portal_domain       = exact <site-name>.netlify.app
portal_https_origin = https://<site-name>.netlify.app
deploy_target       = netlify:<exact-site-name>, with exact site ID in evidence
portal_tls_mode     = PLATFORM_MANAGED
portal_environment  = PRODUCTION
```

Build from the exact admitted source tree. Bind build command, output directory, dependency lock, artifact digest, environment-name manifest, site ID, and deploy ID. Never expose server secrets through `VITE_`, `PUBLIC_`, browser bundles, logs, or deploy metadata. Deploy production and externally probe the exact origin. For an existing site, bind the prior atomic deploy rollback reference. For a newly created site with no prior deploy, rollback means atomically unpublish or disable production access while retaining the same site and site ID; never create a replacement. Prevent automatic publish from overwriting a deliberate rollback or unpublish.

Netlify supplies the portal hostname and HTTPS. It does not itself make the Mac loopback RPC reachable. Supabase’s project URL is the Auth/Data/Storage/API origin; it is neither the portal domain nor a tunnel to the local node.

## C — Write back chain identity and establish AGNG step-up

Do not write report values directly into authoritative fields. Reconcile and then write them in one source/runtime-bound successor:

- exact full 64-hex SHA-256 of the manifest-bound genesis bytes;
- chain ID from source, aend home, genesis, and private `/status` network;
- `cosmos:agng-aen-devnet-1` only after the exact `agng-aen-devnet-1` chain ID and full genesis match;
- HRP `agng` only after codec/config plus valid-address and wrong-HRP tests;
- exact native account codec, key type, and address format;
- actual native listener owner and exact loopback origin, with `27657` retained only if manifest, process, listener, and private runtime agree;
- EVM enabled state; if enabled, verify private `eth_chainId = 462001` (`0x70cb1`), bind `eip155:462001`, and prove the native/EVM address mapping. Otherwise mark all EVM identifiers not applicable.

The truncated `a92d1613…` string is not a genesis identity. Preserve it only as a rejected provisional observation.

The substring `devnet` is not automatically unsafe and is not automatically production. Because a new genesis remains prohibited, real value may proceed only if the retained exact genesis passes the production-fitness audit: no leaked development signer, unsafe allocations, incompatible chain identity, duplicate signer, or unrecoverable state. The later wallet display must show and bind this exact chain and full genesis. If fitness fails, return the single irreducible genesis blocker; permission cannot make a faulty genesis safe.

Use `AGNG` as the human-facing Owner profile label and `AGNG_OWNER_STEP_UP_V1` as the machine policy ID. Neither is a discovered authenticator/profile reference or authentication proof. Keep `owner_admin_step_up_profile_ref` null until discovery separately binds the exact opaque Supabase project, Owner subject, factor ref/type, `verified` factor status, and current-session receipt. Implement with:

```text
verified current Supabase Auth session
+ server-verified AAL2
+ fresh existing TOTP or stronger admitted factor verification within 120 seconds
+ single-use step-up receipt
+ fresh wallet signature over the exact operation digest
```

If no compliant factor exists, present the Owner a secure Supabase MFA enrollment and recovery flow. Before any TOTP QR/secret, recovery code, password, or MFA input appears, enter `OWNER_SECURE_IDENTITY_MODE`: pause all agent browser-control, screen, DOM, OCR, screenshot, clipboard, keystroke, recording, and logging observation. The Owner acts directly in the official UI; resume only after sensitive surfaces and clipboard are cleared, and retain only opaque factor metadata and sanitized receipts. This is an identity action, not a new policy-authorization question. AAL2 alone does not prove freshness; enforce the 120-second operation-bound step-up separately.

Client-supplied roles remain rejected. Derive Owner, tenant, operation, asset, and exposure authorization server-side. The authoritative application mutation allowlist remains empty/fail-closed now. Only a successor revision may replace it with exact immutable operation IDs after source inventory, negative tests, the Supabase terminal, and an effect-specific policy-match receipt; the activation canary must bind that exact list digest.

## Supabase effectful authorization and security terminal

Correlate exactly one existing Supabase project. This packet authorizes versioned, tested migrations; exact grants; RLS; Storage policy changes; Security Advisor remediation; staged publishable/secret-key migration; and Netlify production secret-reference configuration on that project. It does not authorize creating a second replacement project.

Before applying:

- bind database backup/PITR posture and a separate Storage object recovery manifest;
- freeze migration SQL and rollback/forward-repair route;
- inventory exposed schemas, tables, grants, RLS, views, functions, `SECURITY DEFINER`, execute grants, buckets, Storage policies, key types, and key placement;
- run the migration and auth/storage matrix on an isolated target.

Apply with one canonical database custodian. Require:

- explicit least-privilege grants and RLS independently;
- ownership/tenant predicates, plus `USING` and `WITH CHECK` where applicable;
- AAL2 restrictions for privileged operations;
- no authorization from user-editable metadata;
- security-invoker or unexposed/revoked views;
- no unreviewed `SECURITY DEFINER` or public function execution;
- private archive bucket and operation-specific object policies;
- content-addressed immutable archive writes without upsert unless the exact INSERT/SELECT/UPDATE policy set is justified and tested;
- ordinary user and archive operations use a publishable key plus a server-verified user JWT and remain on the RLS path;
- named secret-key/service-role clients are reserved for exact privileged operations only after independent Owner/AAL2/fresh-step-up/wallet/operation-digest checks; never use their RLS bypass for ordinary user writes;
- a server-created Storage object has an immutable application ownership/tenant record, or is written through the user-JWT path; never assume automatic `owner_id` for secret-key writes and never directly mutate the `storage` schema;
- old-key revocation only after all consumers are verified on the successor key.

Any Supabase-to-Netlify key transfer requires `OWNER_SECURE_SECRET_HANDOFF`. Pause all agent/browser-control/screen/DOM/OCR/screenshot/clipboard/keystroke/recording/logging observation before a secret appears. The Owner enters or transfers the value directly between official provider UIs, or an independently verified non-observable secret-manager injection path performs the transfer. Secret values must never appear in argv, shell history, process output, environment dumps, Git, logs, capsules, or the ledger. Resume only after sensitive surfaces and clipboard are cleared; admit only opaque key ID/version/fingerprint and sanitized consumer-test receipts. If no such path exists, park the key migration and do not revoke the current key.

Run positive and negative tests for anonymous, authenticated non-owner, owner AAL1, owner AAL2 but stale step-up, wrong wallet, wrong origin, wrong chain, replayed nonce, expired challenge, and exact valid operation. No product mutation opens until this terminal passes.

## E — Provider inventory, two bounded windows, and secure payment action

Inventory only the exact provider accounts/projects the application actually uses: OpenAI, Anthropic, xAI, Netlify, Supabase, and any admitted ingress provider. Record only opaque account/project references, credit state, billing mode, native hard/soft/prepaid capability, usage-observation route and lag, and candidate subcap. Do not assume consumer subscriptions constitute API credit.

The Owner reports that every currently relevant provider account/project backing an API key is already prefunded by at least USD 10.00. Treat that as a provisional discovery lead, not a balance receipt: credit is associated with a provider billing account/project/org, not with the secret key bytes. Verify each exact relevant opaque provider ref, fresh available balance, expiry, restrictions, and worst-case workload cost without reading or emitting API-key values. This report authorizes no new charge.

If current verified credits cover the declared worst-case product canary and observation window, emit the exact `BUDGET_1_CREDITS_SUFFICIENT_PROVEN_NOT_REQUIRED` receipt and do not charge merely because the Owner is willing.

If a shortfall exists, prepare one provider packet under this policy:

```text
WINDOW_1_DURATION              = 28 days
WINDOW_2_START                 = WINDOW_1_END
WINDOW_2_DURATION              = 28 days
PER_WINDOW_NEW_CASH_CAP        = USD 20.00 inclusive of taxes/fees
TWO_WINDOW_LIFETIME_CAP        = USD 40.00 inclusive of taxes/fees
AUTHORIZED_ADDITIONAL_WINDOWS  = 1
AUTO_RELOAD_MAXIMUM_EVENTS     = 1
THIRD_OR_INDEFINITE_WINDOW     = PROHIBITED
```

Provider subcaps must sum to no more than `$20.00` in each window. Before every metered request, atomically reserve its declared worst-case cost against both provider and aggregate caps. Reconcile only against provider-confirmed actual cost. An ambiguous result keeps the maximum reservation and blocks retry.

Represent any two-window/reload release in a separate `PROVIDER_BUDGET_AUTHORITY_RECEIPT_V2`, created only after exact discovery and any secure Owner provider-UI action. It must bind the authority-packet digest; exact provider/team/account/project refs; each provider subcap; exact W1/W2 start and end timestamps with `W2.start = W1.end` and each duration exactly 28 days; $20-per-window and $40-lifetime ceilings inclusive of taxes/fees; reload provider, trigger balance and exact amount; `max_events=1`; auto-disable time; provider hard/prepaid-cap and local-controller receipts; accepted/consumed timestamps; receipt digest; and one-shot configuration ID. A `BUDGET_NOT_REQUIRED` terminal releases no billing, limit, or reload mutation.

Configure an auto-reload only if the exact provider offers a hard or prepaid cap and the local aggregate controller makes it impossible to exceed the active `$20` window or `$40` lifetime ceiling. Disable postpaid overage and account fallback. Automatically disable reload at Window 2 end. If the provider cannot enforce these predicates, keep native auto-reload disabled and use the fail-closed local controller.

When payment is necessary, issue one top-level `OWNER_SECURE_PROVIDER_ACTION_REQUIRED` containing provider, opaque project reference, verified official billing origin, exact minimum purchase or reload, subcap, active window, lifetime exposure, taxes/fees treatment, and released service. Pause every agent screen, browser-control, DOM, screenshot, OCR, clipboard, keystroke, and recording capability before the payment surface appears. The Owner enters payment details directly. Resume only when the sensitive fields are gone and verify a sanitized provider receipt independently.

Never request or receive card PAN, expiry, CVV/CVC, PIN, bank credentials, billing password, MFA code, API key, cookie, token, or billing-address payload. Owner completion is a trigger to verify, not proof.

## D — One exact real-value effect

The Owner’s present message authorizes preparation and eventual execution of the one-shot effect, but denomination, amount, source, destination, fee, and exposure do not yet exist as facts. Do not invent them and do not confuse the `$20` provider budget with an on-chain denomination.

When source and wallet UI discovery make the effect exact, present one top-level `OWNER_ONCHAIN_TRANSACTION_ACTION_REQUIRED` showing:

- exact Cosmos chain ID, full genesis digest, and EVM identity if used;
- exact asset denomination and base-unit exponent;
- exact base-unit amount;
- source and destination public addresses;
- fee cap, total exposure cap, memo, account/sequence, timeout, and logical-effect ID;
- expected state and balance changes;
- packet digest and expiry;
- the statement that `productionParametersApproved` will become true only for these exact verified terms.

Generate the effect/idempotency ID after every other field is exact and before freezing the packet. The Owner’s fresh step-up and wallet signature over the exact transaction is the transaction-specific authorization. Do not ask a second generic “may we go live?” question.

The exact public transaction terms may be displayed and reviewed first. Before wallet unlock, MFA, hardware-wallet PIN, recovery flow, or signing input, enter `OWNER_EXCLUSIVE_WALLET_MODE`: pause every agent/browser-control/screen/DOM/OCR/screenshot/clipboard/keystroke/recording/logging capability. Automated confirm/sign, seed import, private-key export, password/MFA/PIN capture, and recovery-secret observation are prohibited. The Owner acts directly; resume only after all credential surfaces and clipboard content are cleared. Return only public address, exact signed bytes or public signature, transaction hash, and sanitized receipt. If signing cannot occur outside an agent-observed surface, block only the value cone.

Submit the exact signed bytes once. A timeout or unknown response may still have committed: query transaction hash, logical-effect record, account sequence, committed state, and balance before doing anything else. Retransmit identical signed bytes only after proof they did not commit and remain valid. Any changed sequence, fee, timeout, amount, destination, memo, chain, or genesis creates new bytes and requires a fresh wallet display/signature. Compensation is a separate exact Owner effect. Never blind-resend.

## Validator service authority normalization

This packet authorizes installation/loading of the exact admitted supervisor unit and start, graceful stop, restart, or reload of the same manifest-bound aend binary, configuration, durable home, data, genesis, validator identity, and last-sign state.

`SERVICE_RESET` means restart/reload. It does not mean `unsafe_reset_all`, data deletion, genesis replacement, height reset, or private-validator-state reset. A recovery restore is authorized only from an exact verified checkpoint with the old signer fenced and one signer operational. Never run two signer instances, restore stale last-sign state, or erase acknowledged history.

Terminal service proof requires same chain/genesis, one signer, healthy supervisor, monotonic commits, application hash, and post-restart history recovery.

## WRITE_FORWARD execution order

Run independent cones concurrently with one custodian per mutable target:

1. admit this authority revision nonconsumingly and write the successor OPAP scope;
2. reconcile and write Section C authoritative chain fields;
3. inventory Netlify, Supabase, providers, Tailscale capability, service supervisor, and exact production baselines;
4. prepare the product operation allowlist, Supabase migration/security matrix, AGNG step-up flow, provider reservation controller, and ingress candidate on isolated surfaces;
5. apply/start/restart the exact validator service as needed and verify private runtime/recovery;
6. provision the exact public HTTPS ingress, bind Section A, and pass external positive/negative/disable/restart probes;
7. link or idempotently create exactly one Netlify site under the rule above, deploy the production portal, bind Section B, and keep mutations closed;
8. apply and verify the exact Supabase/step-up/security cut;
9. resolve and verify provider credits first; before any metered product request, require either `BUDGET_1_CREDITS_SUFFICIENT_PROVEN_NOT_REQUIRED` or a fully funded/capped `BUDGET_6` with worst-case reservation active; charge/configure only if a verified shortfall exists and only after the secure Owner provider action;
10. consume the exact product-effect receipt, activate only the frozen source-derived mutation-operation list, and run one nonsensitive wallet→chat→parable→private archive→AEN commitment→readback canary; no provider request may run before step 9’s terminal receipt and reservation;
11. materialize the exact Section D wallet screen and execute the one-shot effect after signature;
12. complete bounded antibody audit and advance the existing LIVE/PRODUCT/BUDGET/VALUE axes.

Do not create a multi-day private soak, repeated corroboration, awareness barrier, idle model watcher, or a second audit of unchanged evidence. CUR0 audits only the risk-bearing frozen cuts. CUR1 quality control is nonblocking. G3 may refocus but cannot create a second command path. C0 and A0 execute only under exact fenced pens. G0 remains the sole canonical integrator and authority consumer.

## Fail-closed branches

- No exact or privacy-safe public hostname: park only ingress and return one exact provider/login prerequisite; continue portal, chain, security, and product preparation.
- Tailscale capability or limit mismatch: do not improvise a temporary tunnel; surface one exact alternative-ingress candidate.
- Netlify match found: reuse it. No match: create exactly one site under the idempotent naming rule. Ambiguous creation result: re-inventory and park without trying another name. Conflicting matches: quarantine selection and do not deploy. Existing-site failure restores the prior deploy; new-site failure unpublishes the same site without replacement.
- No matching Supabase project: do not create a replacement from this packet; surface one exact project/region/plan/data-migration decision.
- Retained genesis fails production fitness: block only real value and public-value claims; do not create a new genesis.
- Provider credits sufficient: no charge. Shortfall: secure Owner action. Ambiguous charge: reserve maximum and do not retry.
- Secret/MFA/wallet input cannot be isolated from agent observation: park only that credential-dependent cone; never weaken the ceremony or reveal the value.
- Unknown transaction result: close value route, reconcile, and never blind-resend.
- Public gateway problem: disable Funnel/gateway while keeping sound private consensus alive.
- Portal/auth problem: keep portal read-only or unavailable while keeping sound chain and protected reads alive.

## Dissemination

After admission, send C0, A0, CUR0, CUR1, and G3 an exact-digest read-and-bind directive. Their acknowledgements are asynchronous and nonblocking. Send role-specific projections, not financial, secret, wallet, or full-context payloads.

## Required terminal response

Return:

- parent, authority packet, successor form, and this handoff digests;
- nonconsuming `OWNER_AUTHORITY_REVISION_ADMITTED` receipt, plus one `POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT` for every effect actually executed and none for merely prepared/waiting effects;
- exact Section A hostname/TLS/open-internet/gateway and external probe receipt, or one exact ingress blocker;
- exact Section B Netlify site name, site ID, `*.netlify.app` domain, HTTPS origin, deploy ID/digest, creation correlation key if newly created, and either prior-deploy rollback or same-site unpublish receipt;
- full authoritative Section C chain/genesis/HRP/address/EVM/private-listener binding and evidence;
- `AGNG_OWNER_STEP_UP_V1` policy ID plus separately discovered opaque project/subject/profile/factor refs, verified factor state, current session, AAL2/freshness/replay test receipts;
- Supabase project, migration, grants, RLS, Storage, function/view, key-placement, advisor, and auth test receipts;
- validator service install/start/restart/recovery receipts;
- provider inventory, verified prefunding receipt per relevant account/project, and either `CREDITS_SUFFICIENT_NO_CHARGE` or the exact secure Owner billing-action packet plus `PROVIDER_BUDGET_AUTHORITY_RECEIPT_V2` after completion;
- exact Section D wallet-action packet or the exact still-unresolved factual fields;
- current noncomposite LIVE, PRODUCT, RPCX, BUDGET, and VALUE states;
- next minimum WRITE_FORWARD effect;
- `PUBLIC_POLICY_AUTHORITY_GRANTED = true`;
- `EXACT_PUBLIC_TARGETS_BOUND = true | false`;
- `BASE_PUBLIC_LIVE = true | false`;
- `FUNCTIONAL_PRODUCT_ACTIVE = true | false`;
- `PRODUCTION_PARAMETERS_APPROVED = true | false`, with exact predicate evidence;
- `NO_ARM_B = true`;
- `NO_NEW_GENESIS = true`;
- `NO_PAID_DOMAIN_PURCHASE = true`;
- `NO_PRIVATE_WALLET_OR_CARD_MATERIAL_ENTERED_AGENT_CONTEXT = true`;
- `NO_BLIND_RETRY_OR_DESTRUCTIVE_VALIDATOR_RESET = true`.
