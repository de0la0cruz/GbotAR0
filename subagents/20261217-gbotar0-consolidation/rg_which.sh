#!/bin/bash
declare -A P=([sk]='sk-[A-Za-z0-9_\-]{20,}' [ghp]='ghp_[A-Za-z0-9]{30,}' [ghpat]='github_pat_[A-Za-z0-9_]{30,}' [xai]='xai-[A-Za-z0-9]{20,}' [akia]='AKIA[0-9A-Z]{16}' [privkey]='\-\-\-\-\-BEGIN [A-Z ]*PRIVATE KEY' [bearer]='Bearer [A-Za-z0-9_\-\.=]{20,}')
: > rg_which.tsv
while IFS= read -r f; do
  m=""
  for k in "${!P[@]}"; do rg -q -a -e "${P[$k]}" -- "$f" && m="$m,$k"; done
  printf '%s\t%s\n' "${m#,}" "$f" >> rg_which.tsv
done < rg_hits.txt
echo done
