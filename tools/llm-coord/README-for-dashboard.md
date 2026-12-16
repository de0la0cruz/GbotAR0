# llm-coord files for the steering dashboard

The coordination loop (LaunchAgent com.gbotar0.llm-coord) writes, on the Studio:

- `~/relay-work/llm-coord/state/status.json` — current snapshot, rewritten atomically several times per cycle. Key fields: `state` (health|planning|working|summarizing|idle|waiting…|paused), `cycle`, `updated`, `next_cycle_at`, `anomalies[]`, `current_plan`, `last_cycle`, and `models.<key>` = {host, model, role, loaded, current_job, last_job, last_result, last_ok, last_latency_s, via, ts} for keys coordinator, gemma, coder, bonsai, boxqwen.
- `~/relay-work/llm-coord/state/coord-YYYYMMDD.jsonl` — append-only activity, one JSON per line with `ts` (ISO, local offset) and `kind`. Most useful kinds: `job` {worker, model, host, job, prompt, ok, via, latency_s, text, error}, `plan`, `cycle_end` {duration_s, summary, workers, anomalies}, `health` {facts}.
- `~/relay-work/llm-coord/queue/*.json` pending tasks, `queue/done/*.json` results.

Bridge calls the loop makes also appear in the bridge's own llm-calls JSONL, since workers route through model_generate.
