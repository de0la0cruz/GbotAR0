# How to Work with the System — ollama-synthesis-watcher

_LLM draft: Air Ollama qwen2.5:3b, 10:24 AM ET. Cloud steering then corrected and extended it (raw draft kept at `audit-scratch/r-system.md`)._

## LLM draft (verbatim)


- Use a dedicated machine for critical tasks like audits to avoid resource contention.
- Ensure all connections are fully configured and accessible, especially for systems like the synthesizer that cap outputs.
- Always verify synthetic outputs against original source files to catch potential inaccuracies.
- Implement robust error handling and logging for background processes to prevent them from being orphaned.
- Monitor and manage background processes carefully to avoid resource exhaustion, such as the kernel OOM killer's intervention.
- Plan and ensure all planned outputs are completed before the audit ends to maintain audit integrity.
- Use separate processes for background tasks to prevent them from interfering with the main audit workflow.

## Steering corrections and additions (checked against this session)

- **Studio endpoint:** `http://100.82.160.85:11434`. It answered at 10:24 AM ET (models `llama3.3:70b`, `-32k`, `-omb-64k`, papa-sancho tags) but was unreachable before that and again by 10:27 AM ET. A 70B audit call at 10:25 AM ET was dropped with no response. `100.89.146.97:11434` did not answer.
- **Air endpoint:** `http://100.85.12.105:11434` (`qwen2.5:3b`) was the reliable local host for watcher calls.
- **Box VM:** `http://127.0.0.1:11434` was killed by the OOM killer at 10:09:22 AM ET, together with the synthesizer, and came back around 10:16 AM ET. Do not restart shared services casually while memory is tight. The box `qwen2.5:3b` gave a nonsense answer to a long audit prompt.
- **Output caps:** the synthesizer's `num_predict` of 1100 (and 1000) cut 01, 02 and 05 off mid-sentence and left fences unclosed. Check `eval_count` against the cap, and check for unclosed fences.
- **Small models copy and pad:** qwen 3B/0.5B copied source tables, repeated one package's mechanism or read order across others, and the 0.5B model rewrote dialogue with invented lines. Always diff synthesis output against its sources.
- **Audit models hallucinate too:** check every model finding against the disk before reporting it.
- **Background jobs:** start pollers and long calls detached (`setsid nohup ... &`). Jobs started without that were lost when the tool call ended, and the OOM event killed others.
- **Consistency checks:** compare counts across INDEX, README and the manifest; check that linked files exist; confirm excluded key files are still absent outside `unpacked*`.
