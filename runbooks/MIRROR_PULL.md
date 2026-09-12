# Runbook — box mirror pull (sharded)

1. Mini: `gbotar0 update ship` (or the 15-min tick). Writes `~/Desktop/GbotAR0-shard.tgz`.
2. CopyToBox that shard → `/workspace/mirrors/gbotar0-shard.tgz`  
   (Fails when Mini Grok Bot desktop app is offline — wait for Mini-online; do not write from box.)
3. Box: `gbotar0 update apply /workspace/mirrors/gbotar0-shard.tgz`  
   Old box: extract `APPLY.py` from the pack and run it with `--dest /home/box/GbotAR0`.
4. Box: `gbotar0 version` must equal Mini `update_card.version`.
5. `gbotar0 doctor` — `MIRROR_STALE` means box `app.json` is behind Mini.

Cold box only (no tree yet): Mini `gbotar0 mirror-export --full` → CopyToBox `GbotAR0-mirror.tgz` → extract once, then shards after that.

Standing routine `gbotar0-mini-mirror-pull` remains **paused** (Owner 2026-09-02). Do not auto-resume it. `update ship` + CopyToBox + `update apply` is the lever.
