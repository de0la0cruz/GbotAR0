#!/bin/zsh
cd /Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2 || exit 1
exec /Users/edgardelacruz/.local/bin/claude --resume $(tr -d "\n" < /Users/edgardelacruz/Desktop/GbotAR0/tmp/sid-a0.txt)
