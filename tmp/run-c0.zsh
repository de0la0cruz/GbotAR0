#!/bin/zsh
cd /Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2 || exit 1
exec /Users/edgardelacruz/.local/bin/codex resume --disable daemon_auto_start $(tr -d "\n" < /Users/edgardelacruz/Desktop/GbotAR0/tmp/sid-c0.txt)
