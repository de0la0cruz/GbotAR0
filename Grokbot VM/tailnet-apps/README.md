# Tailnet connect apps (GbotAR0)

Written 2026-12-17 about 1:35 PM ET by Relay (GbotAR0) for Edgar de la Cruz, after his 1:28 PM ET voice request: "make it two-way… every person that's on the tailnet is interconnected with each other and they have a playable button… from the mini to the studio or the studio to the air or the iPhone 16 to the mini… interconnect it into individual app folders."

Everything here is box files only. No Mac, iPhone, Tailscale setting, serve/funnel, key, account, iCloud or ssh config was changed. No server was started and no port was opened.

## Open it
Open `index.html` in any browser. It works offline from the file system; no server is needed.

## What's here
- `index.html`: pick a "from" and a "to" device and press **Go**; a grid of device folders; a matrix of all 72 from→to pairs (9 devices × 8 others).
- `reference.html`: every device with its Tailscale node, MagicDNS name, IP, OS, status and notes.
- One folder per device, each with `index.html` (a Back/Next step-through in the same style as `../instructions/index.html`) and `README.md`:
  - `mac-studio/`: Mac Studio, node `edgars-mac-studio`, 100.82.160.85
  - `mac-mini/`: Mac mini, node `edgars-mac-mini`, 100.127.206.115
  - `macbook-air/`: MacBook Air, node `agng-aen-rpc`, 100.85.12.105
  - `iphone-12-pro-max/`: iPhone 12 Pro Max, node `iphone-12-pro-max-1`, 100.100.75.117
  - `iphone172/`: iPhone, node `iphone172`, 100.88.173.89 (model not identified)
  - `iphone194/`: iPhone, node `iphone194`, 100.83.89.96 (model not identified)
  - `grokbot-vm/`: Grokbot VM (Relay), node `grokbot-user-399293833`, 100.107.207.70
  - `grok-bot-vm-old/`: node `grok-bot-vm-399293833`, 100.121.226.123 (offline, last seen about 5 days ago)
  - `muse/`: node `muse`, 100.67.76.37 (role not identified)
- `channel/index.html`: the two-way message/file channel, with Taildrop steps for all 72 directed pairs.
- `messages/MESSAGES-TEMPLATE.md`: the shared message log pattern (`MESSAGES-<from>-to-<to>.md`, one line per message: `YYYY-MM-DD HH:MM ET | from | to | message`).

## Buttons
For each other device, a device folder shows:
- **Target is a Mac (Studio, mini, Air):**
  - "Go to X: Screen Sharing" → `vnc://<node>.tail9ff217.ts.net` (requires Screen Sharing on target; not verified)
  - "Go to X: Terminal (SSH)" → `ssh://edgardelacruz@<node>.tail9ff217.ts.net` (requires Remote Login on target; not verified)
  - "Go to X: Ollama" → `http://<node>.tail9ff217.ts.net:11434/`
  - Studio only: "Go to Mac Studio: LLM dashboard" → `http://edgars-mac-studio.tail9ff217.ts.net:8797/`
- **Target is an iPhone, a VM or muse:** only "Message / send a file to X". iPhones don't accept Screen Sharing or SSH, and no SSH answered on the VMs or muse.
- Every target also gets "Message / send a file to X", which opens that pair in the channel page.
- On iPhone folders, the page notes that vnc:// needs a VNC app and ssh:// needs an SSH app. On Linux/muse folders, it notes that the links need a browser handler, or use `ssh` in a terminal.

## Verified (1:30 PM ET, Dec 17, 2026)
- `tailscale status` (plain and JSON) was read on the Mini and the Air. It gave all 9 nodes, their IPs, MagicDNS names, OS and online state. The Studio's Grok Bot connection was temporarily unreachable, so it wasn't read there.
- **The MacBook Air's Tailscale node is `agng-aen-rpc`**, MagicDNS `agng-aen-rpc.tail9ff217.ts.net`. This is confirmed: the Air reports itself as that node, and a Dec 15 health file agrees.
- From the Mini and the Air, SSH (port 22) and Screen Sharing (port 5900, RFB 003.889 banner) answered on all three Macs. The launchd jobs for sshd and screensharing were loaded on the Mini and the Air.
- Ollama `:11434` answered on the Studio (70B models), the Mini (gemma4:12b, qwen2.5-coder:7b) and the Air (qwen2.5:3b, bonsai-2:9b).
- The LLM dashboard `:8797` answered on the Studio only.
- No SSH answered on grokbot-user-399293833, muse, or the offline grok-bot-vm node.
- The HTML pages were rendered in headless Chrome on the box. The scripts pass a syntax check and the internal links resolve.

## Not verified
- No vnc:// or ssh:// button has been clicked end to end on any device, so the buttons say "not verified".
- Which iPhone is "iPhone 16": there is no node with that name. iphone172 and iphone194 are unidentified models.
- Taildrop delivery between devices. Nothing was sent.
- Whether MagicDNS names resolve on the iPhones. If a name fails, use the IP from the reference page.

## Two-way communication channel (built, no listeners)
Taildrop plus a shared message log file. From a Mac or Linux device: `tailscale file cp <file> <target-node>:`. On an iPhone: the Tailscale app or the iOS share sheet. To reply, the other side sends a file back. This uses Tailscale's existing feature only.

## Proposal: live chat (needs Edgar's OK; not built)
A live, instant chat between devices would need a small chat service listening on the network. Options, each needing Edgar's explicit OK because they add a listener or change Tailscale settings:
1. A tiny chat web app on one host (for example the Studio) bound to **127.0.0.1 only**, reached from other devices through an SSH tunnel (`ssh -L`) to that host. No new tailnet port, but it needs Remote Login and someone to run the tunnel.
2. The same chat app bound to the host's Tailscale IP, so every device opens `http://<node>.tail9ff217.ts.net:<port>/`. This opens a non-localhost port.
3. Tailscale serve in front of a localhost chat app. This changes serve settings, which Edgar's standing rules currently forbid.

Until Edgar picks one, the Taildrop + message log channel is the working two-way option.
