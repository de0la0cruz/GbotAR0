# Co-Joint Addendum — Dedicated xAI API Credential and Three-Model Broker

## Status

Submit this addendum together with:

`OpenAI_Codex_Steering_Prompt_AGNG_Grok_Build_Green_Book_Key_Pen_Bootstrap.v1.md`

Neither document is currently in flight. Read them as one package. If wording conflicts, this addendum controls only provider-credential creation, custody, and cross-model invocation. The parent prompt continues to control Grok onboarding, authority, worktrees, `📗 → 🔑 → 🖊️`, and one-writer custody.

## 1. Non-equivalence of the two “keys”

Maintain an absolute distinction:

- `XAI_API_KEY` is a secret provider credential used to authenticate requests to xAI.
- `🔑` is a nonsecret delegated operational-authority receipt in the collaboration protocol.

Creating, storing, or validating `XAI_API_KEY` does not emit, satisfy, or imply `🔑`. Grok may receive the emoji `🔑` only after accepted `📗` evidence under the parent prompt. The API credential never grants file-writing authority; only an atomic `🖊️` lease does.

## 2. Create one dedicated xAI credential

At the next safe atomic boundary, use the already-authenticated xAI Console in Safari to create one new API key dedicated to the local three-model broker.

Use a clear name such as:

`AGNG-LOCAL-TRIAD-BROKER-<YYYYMMDD>`

Before creation:

1. Confirm the correct xAI account and team.
2. Confirm that this is the official xAI API Keys page.
3. Inspect any available key scopes or ACLs.
4. Select only model-inference permissions required for the broker.
5. Exclude management, billing, team administration, key creation/rotation, and unrelated services wherever xAI supports that separation.
6. Do not create a Management API key.
7. Do not purchase credits, enable automatic top-ups, enable invoiced billing, or modify the SuperGrok subscription.

The Owner has pre-authorized creation of this one dedicated inference key; no new policy decision is required. Codex may navigate and prepare the form. If clicking “Create API Key” would place the full secret inside a model-observed browser frame, hand control to the Owner for that final click and immediate secret placement. That is a narrow secret-handling handoff, not a request for renewed authorization. If xAI requires a purchase or billing change before the key can make requests, do not perform it; report `XAI_API_BILLING_NOT_READY` while preserving subscription-backed Grok Build OAuth operation.

## 3. Secret capture and custody

The raw xAI secret must never be visible to Codex, Claude, Grok, their chats, their prompts, their context windows, the repository, Git, the blockchain, logs, telemetry, screenshots, shell history, process listings, test fixtures, crash reports, or audit records.

Because xAI displays the full secret only when it is created, move it immediately into the existing local secret-custody mechanism. Prefer:

1. the project’s already-ratified local credential broker or secret manager; otherwise
2. macOS Keychain, imported through a local no-echo, no-log secret-entry path.

If the current automation cannot create and transfer the secret without exposing it to model vision, a model transcript, or a command log, stop only at a narrow manual creation-and-placement gate:

```text
XAI_SECRET_CREATION_AND_PLACEMENT_REQUIRED
Destination: <Keychain service/account or approved broker slot>
Owner action: click Create, then paste the newly displayed secret into the local no-echo field
Repository work may continue: YES
```

Do not ask the Owner to paste the secret into Codex, Claude, Grok, a shell command, a chat, a source file, or an ordinary `.env` file.

After secure placement:

- clear any clipboard containing the secret;
- close the one-time key display;
- verify that no secret-bearing screenshot or transcript was retained;
- preserve only the xAI key ID, name, creation time, team, permitted scope, redacted suffix, secret reference, and rotation/revocation status.

Do not store the raw key or a reversible encoding of it in the repository. Do not put the raw key or its plaintext-equivalent in any ledger commitment.

## 4. One credential holder; three capability consumers

Do not give all three models literal visibility into one another’s API keys.

Instead, the local broker is the sole holder of each provider secret. Codex, Claude, and Grok receive only:

- a provider capability handle;
- the local broker route or tool name;
- allowed operations;
- redacted credential metadata;
- health and availability state;
- request/response receipts stripped of secrets and sensitive content.

For xAI, use a handle such as:

`provider://xai/agng-local-triad`

Claude and Codex may know that this handle resolves to a healthy xAI inference capability. They must not be able to retrieve or print the underlying key.

Apply the same rule to existing OpenAI and Anthropic credentials. This addendum does not authorize creating, copying, rotating, exporting, or redistributing those credentials. It authorizes use only through their existing approved provider handles.

## 5. Broker architecture

Reuse the existing deterministic broker if it can support a third provider. Extend it minimally rather than creating a competing orchestration system.

The broker must:

1. run locally;
2. bind only to a Unix-domain socket or authenticated loopback interface;
3. accept an explicit caller identity: `CODEX`, `CLAUDE`, or `GROK`;
4. map an allowed provider handle to a secret internally;
5. enforce per-caller and per-task policy;
6. redact authorization headers, credentials, and private data;
7. return structured, correlation-ID-bound results;
8. maintain concise audit receipts without prompt secrets or raw sensitive content;
9. enforce timeouts, bounded retries, rate limits, and spend limits;
10. support immediate disablement and rotation by key ID;
11. never expose a general “read secret” operation.

The broker is a communications capability, not a writer. All filesystem effects remain governed by the existing `🔑`/`🖊️` lease controller. A model response cannot modify a file unless that model presently holds the applicable atomic `🖊️`.

Use ACP, MCP, or the project’s existing tool bridge according to the actual supported surfaces. Do not claim that a desktop or browser UI can call another provider merely because all three applications run on the same Mac. Demonstrate each route with backend evidence.

## 6. Keep Grok Build OAuth and xAI API routing separate

Continue using subscription-backed browser OAuth for the ordinary Grok Build CLI session unless there is a documented reason to change it.

Keep the new `XAI_API_KEY` inside the broker. Do not place it in a global shell profile, a project file, Grok’s per-model configuration, or any location that would silently override the active OAuth session. Direct xAI API use may be metered separately from the SuperGrok subscription.

The new API key exists so Codex and Claude can invoke the xAI model through the broker and so authorized tri-model communication can be automated. It is not necessary to replace the already-working Grok Build authentication path.

## 7. Minimal three-way connectivity proof

After secret custody and broker configuration, run only the smallest non-writing verification:

1. Codex invokes the xAI provider handle with a random one-use nonce.
2. Claude independently invokes the same handle with a different nonce.
3. Grok confirms receipt through its execution channel.
4. Where existing OpenAI and Anthropic provider handles already permit it, Grok invokes one minimal nonce-bound request to each through the broker.
5. Confirm that no request reveals any provider secret.
6. Confirm that all receipts identify caller, provider, task, correlation ID, status, latency bucket, and metering bucket without storing sensitive prompt content.

Do not create application edits, duplicate tests, or shadow work merely to prove connectivity.

Required result:

```text
TRI_MODEL_API_BROKER_READY
xAI credential: <key ID/redacted suffix>
xAI secret location: <nonsecret broker/Keychain reference>
Raw secret exposed to models: NO
Codex → xAI: <PASS|BLOCKED>
Claude → xAI: <PASS|BLOCKED>
Grok → OpenAI handle: <PASS|NOT CURRENTLY AUTHORIZED|BLOCKED>
Grok → Anthropic handle: <PASS|NOT CURRENTLY AUTHORIZED|BLOCKED>
Shared worktree changed: NO
Emoji 🔑 emitted by this operation: NO
Emoji 🖊️ emitted by this operation: NO
```

Only after this credential layer is ready should the parent prompt continue with Grok’s `📗`, independent operational `🔑`, and atomic `🖊️` sequence. Credential readiness must not be mistaken for calibration, operational authority, writing authority, `🔒`/`🔓` progress, or `🤝`.
