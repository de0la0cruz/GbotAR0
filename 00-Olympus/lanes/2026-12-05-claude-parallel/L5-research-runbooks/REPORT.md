# L5 Research Runbooks (2026-12-05)

Research only; nothing on the machine was changed. "Your Google account" is used throughout; no personal data.
Items marked UNCONFIRMED could not be verified on a primary page.

## 1. Own Google OAuth client for rclone (remote `gdrive`)

Background: rclone's docs say the shared client_id "is being retired and will stop working during 2026", so making your own is now required (https://rclone.org/drive/#making-your-own-client-id).

### Testing vs In production
- Testing: only listed test users (up to 100) can authorize. A test user's authorization, including its refresh token, expires 7 days after consent (https://support.google.com/cloud/answer/15549945; https://developers.google.com/identity/protocols/oauth2#expiration). rclone would need `rclone config reconnect` every week.
- In production ("Publish app"): any Google account can authorize and the 7-day expiry no longer applies. The 7-day rule is documented as a Testing-status rule; refresh tokens can still stop working if unused for 6 months or revoked (oauth2 page above).
- The full `drive` scope is a restricted scope. Published without Google verification, the app shows an "unverified app" warning and is capped at 100 users lifetime (support.google.com/cloud/answer/15549945). For one personal user this is harmless: click Advanced, then continue to the app. rclone's docs say verification is usually not required for personal use (<100 users).
- Recommendation: publish, so the token does not die weekly.

### Runbook
1. Open https://console.cloud.google.com/ signed in as your Google account. Create a project (any name, e.g. "rclone-gdrive").
2. APIs & Services > Library > search "Google Drive API" > Enable.
3. APIs & Services > OAuth consent screen (Google Auth Platform). App name: any; support email: your Google account; Audience: External. Add scopes (Docs, Drive, Drive metadata read-only per rclone docs; rclone remote scope `drive` is what actually gets requested).
4. Audience > Test users > Add users > your Google account.
5. Credentials > Create credentials > OAuth client ID > Application type "Desktop app" > Create. Copy the Client ID and Client secret (treat the secret as a password; do not paste it into public repos).
6. Audience > "Publish app" > confirm. If the button is greyed out, rclone docs say add a home page and privacy policy URL under Branding plus an authorized domain.
7. Update the existing remote without recreating it (replace the placeholders):
```
rclone config update gdrive client_id YOUR_CLIENT_ID client_secret YOUR_CLIENT_SECRET
rclone config reconnect gdrive:
```
   `config update` syntax is `rclone config update name [key value]+` (https://rclone.org/commands/rclone_config_update/); `reconnect` "re-authenticates user with remote" (https://rclone.org/commands/rclone_config_reconnect/). A browser opens; choose your Google account, click through the "unverified app" warning, grant Drive access. Alternative per the drive docs: rerun `rclone config`, edit `gdrive`, enter the new id/secret, answer Y to replace the existing token.
8. Confirm:
```
rclone about gdrive:
rclone lsd gdrive:
```
   `about` should print Total/Used/Free with no "shared client_id" notice. Then a small test upload: `rclone copy ./small-test-file gdrive:rclone-test -P`. UNCONFIRMED: the exact wording of the notice (not retrievable without running rclone).
9. Note: the new client has its own quota pool (your project), no longer shared with all rclone users.

## 2. Drive API limits for ~73 GB in 45 zips of up to 10 GB

Source for all figures below: https://developers.google.com/workspace/drive/api/guides/limits (summarized by fetch tool; re-check the page if exactness matters).
- Per project: 1,000,000 quota units/min. Per user per project: 325,000 units/min. Unit costs: read 5, list 100, edit 50, download 200, other 5. No daily request cap if within per-minute quotas.
- Daily upload cap: 750 GB per user per 24 hours across My Drive and shared drives, including copies; hitting it blocks uploads/copies for 24 h (same page; also https://knowledge.workspace.google.com/admin/drive/storage-and-upload-limits-for-google-workspace). A file that crosses the cap is the last to finish. rclone docs call it "750 GiB per day, undocumented" (https://rclone.org/drive/); Google now documents it. Your 73 GB is about 10% of it: not a concern.
- Max single file 5 TB; 10 GB zips are fine.
- Errors (https://developers.google.com/workspace/drive/api/guides/handle-errors):
  - 403 `rateLimitExceeded`: the project's rate limit was reached (varies by request type). Fix: raise quota, batch, retry with exponential backoff. Your error came from rclone's shared client_id being hammered by everyone, which is why your own client fixes it.
  - 403 `userRateLimitExceeded`: the per-user limit, either from the Cloud console or the Drive backend.
  - 403 `dailyLimitExceeded`: an app-owner-set cap such as "Queries per day".
  - 429 `rateLimitExceeded`: too many requests in a window; backoff.
  - 403 `storageQuotaExceeded`: your Drive is full (check free space before 73 GB).
- rclone defaults (https://rclone.org/drive/): `--drive-chunk-size` 8Mi (power of 2 >= 256k; buffered in memory per transfer); `--drive-pacer-min-sleep` 100ms; `--drive-pacer-burst` 100; shared client default 10 transactions/sec. `--tpslimit` default 0 = unlimited; `--tpslimit-burst` default 1 (https://rclone.org/docs/). `--drive-stop-on-upload-limit` makes the 750 GB error fatal (rclone drive page).
- Suggested command (my recommendation, not a documented figure; large chunks cut request count; memory is about chunk-size x transfers):
```
rclone copy /path/to/zips gdrive:Backups --transfers 2 --drive-chunk-size 128M --tpslimit 5 --drive-pacer-min-sleep 200ms --drive-pacer-burst 50 --drive-stop-on-upload-limit --retries 5 --low-level-retries 20 -P --log-file rclone-upload.log
```
  With big files, API call count is tiny, so throttling flags rarely matter once on your own client; bandwidth is the limit.

## 3. Claude Code parallel sub-agents

Source: https://code.claude.com/docs/en/sub-agents (also https://code.claude.com/docs/en/costs).
- Documented: "by default, at least 20" subagents can run at once in a session. At the limit the Agent tool fails with `Concurrent subagent limit reached`. Adjustable with env var `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (any positive whole number; needs v2.1.217+); ultracode sessions are exempt. Resumed subagents and `/subtask` forks can push the count past it. Workflow agents and agent-team teammates follow their own limits. No limit on total subagents over a session.
- Nesting: yes. Subagents can spawn subagents up to three layers below the main conversation by default; change with `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` (1 turns nesting off). Forks cannot spawn forks.
- Background: with defaults, non-`web-fetch` subagents start in the background; background ones have a smaller tool set and their permission prompts surface in the main session.
- Practical limit: plan usage and rate limits. Every subagent sends its own requests on top of the main conversation (costs page: "Subagents and workflows"); on Teams/Enterprise seats usage draws on a rolling 5-hour and weekly allowance; hitting it shows "You've hit your session limit". Agent teams use roughly 7x tokens. The docs give no number tying plan tier to parallel agents (UNCONFIRMED beyond the above).

## Sources
- https://rclone.org/drive/
- https://rclone.org/docs/
- https://rclone.org/commands/rclone_config_update/
- https://rclone.org/commands/rclone_config_reconnect/
- https://developers.google.com/workspace/drive/api/guides/limits
- https://developers.google.com/workspace/drive/api/guides/handle-errors
- https://developers.google.com/identity/protocols/oauth2#expiration
- https://support.google.com/cloud/answer/15549945
- https://knowledge.workspace.google.com/admin/drive/storage-and-upload-limits-for-google-workspace
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/costs
