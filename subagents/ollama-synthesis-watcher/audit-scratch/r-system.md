<!-- watcher audit call: host=air http://100.85.12.105:11434 model=qwen2.5:3b elapsed=143.2s prompt_tokens=494 completion_tokens=128 at=2026-12-19 10:24:47 EST -->

- Use a dedicated machine for critical tasks like audits to avoid resource contention.
- Ensure all connections are fully configured and accessible, especially for systems like the synthesizer that cap outputs.
- Always verify synthetic outputs against original source files to catch potential inaccuracies.
- Implement robust error handling and logging for background processes to prevent them from being orphaned.
- Monitor and manage background processes carefully to avoid resource exhaustion, such as the kernel OOM killer's intervention.
- Plan and ensure all planned outputs are completed before the audit ends to maintain audit integrity.
- Use separate processes for background tasks to prevent them from interfering with the main audit workflow.
