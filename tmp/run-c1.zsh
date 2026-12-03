#!/bin/zsh
cd /Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2 || exit 1
exec /Users/edgardelacruz/.local/bin/codex resume --disable daemon_auto_start -c 'mcp_servers.aen-c1.env.AEN_CHILD_ID=""' -c 'mcp_servers.aen-c1.env.AEN_LANE_PANES=/Users/edgardelacruz/Desktop/GbotAR0/state/router/LANE_PANES.C1-as-C0.json' $(tr -d "\n" < /Users/edgardelacruz/Desktop/GbotAR0/tmp/sid-c1.txt)
