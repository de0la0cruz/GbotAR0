#!/bin/bash
cd /workspace/GbotAR0/subagents/20261217-gbotar0-consolidation
xargs -0 -n 500 rg -l --null -uu -a -e 'sk-[A-Za-z0-9_\-]{20,}' -e 'ghp_[A-Za-z0-9]{30,}' -e 'github_pat_[A-Za-z0-9_]{30,}' -e 'xai-[A-Za-z0-9]{20,}' -e 'AKIA[0-9A-Z]{16}' -e '\-\-\-\-\-BEGIN [A-Z ]*PRIVATE KEY' -e 'Bearer [A-Za-z0-9_\-\.=]{20,}' < rg_list.txt > rg_hits.nul 2> rg_errors.txt
echo "rg exit done" 
