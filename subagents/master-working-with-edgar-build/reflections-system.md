# How to Work with the System — reflections (2026-12-19)
- The Mac Studio connection drops often. Check `listMachines` before retrying, and make launch steps idempotent so a retry does not start a second session.
- Claude Code TUI shows folder-trust and bypass-permissions prompts even with `--dangerously-skip-permissions`. Check the tmux pane right after launch.
- Studio Ollama has one slot. Codex (`llama3.3:70b` at 128K) and Relay's warm keeper (`llama3.3:70b-32k`) evict each other. Share the loaded allowed runner and never evict another client's model.
- Long monitoring runs hit background timeouts. Keep polling read-only and pick up from the logs (map.log, pipeline.log, reduce.log, fleet.log).
- Copy results back with copyToBox and verify bytes, lines and SHA-256 against the source.
