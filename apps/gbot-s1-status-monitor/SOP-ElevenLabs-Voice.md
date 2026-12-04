# SOP — ElevenLabs Creator Voice (All Videos & Podcasts)

**Effective:** 2026-12-03 (Edgar de la Cruz standing directive, group room, 7:42 PM America/Detroit)  
**Lane:** GbotS1 · Status Monitor (`apps/gbot-s1-status-monitor/`)  
**Hub canonical (reference only):** `SOP-ElevenLabs-Voice-Standard.md` and `00-Olympus/sops/SOP-ElevenLabs-Voice-Standard.md` in the GbotAR0 hub.

## Standing Rule

From 2026-12-03 onward, **all videos and podcasts** use **ElevenLabs AI** voices:

- **Provider & tier:** ElevenLabs AI — Edgar's **Creator**-level subscription.
- **Execution route:** Generate voice audio through **Chrome** (signed-in ElevenLabs web studio). Do not invent a CLI/API shortcut that stores credentials in this tree.
- **Voice selection:** Use **female** or **male** voices in **French** or **English**, as specified per project, video, or episode.
- **Scope:** All videos and podcasts moving forward, on all four hosts (Mac Studio, Mac Mini, MacBook Air, Linux box).

## GbotS1 observer duty

GbotS1 is a strictly read-only observer. This SOP is the lane-local record of the standing voice standard so status boards, Library Pages, and `s1: verify` / parity checks can treat ElevenLabs Creator (Chrome, FR/EN, female or male as specified) as the required voice path for video and podcast work. GbotS1 does not generate, post, or overwrite media.

## Guardrails

- Write-forward only; zero deletions.
- **Zero secrets:** never store or commit ElevenLabs credentials, cookies, session tokens, or API keys in this app or any Git tree.
- Sign-in or 2FA for the ElevenLabs Chrome session happens in a 1:1 chat with Edgar, never in a group room and never via a device-code login on a shared machine.
- This file lives only under `apps/gbot-s1-status-monitor/`. It does not rewrite hub SOP, modus operandi, or Master Task List files.

## Integration in this app

- `app.manifest.json` — `sops` array entry `SOP-ElevenLabs-Voice` and the `voiceSop` block.
- `README.md` — standing-rule pointer.
- `playcard.json` — `voiceSop` block (schema `gbotar0.playcard/v1`).
