#!/usr/bin/env python3
"""Partition 70b-reading-2026-12-16.md into balanced sections at chunk boundaries.
Each section is a contiguous run of whole 70B chunk readings (split only at '### Chunk' lines)."""
import re, json, os, hashlib, datetime
BASE = os.path.dirname(os.path.abspath(__file__))
SRC = '/workspace/GbotAR0/Chaucer/70b-reading-2026-12-16.md'
N_TARGET = 50
raw = open(SRC, encoding='utf-8').read()
lines = raw.split('\n')
starts = [i for i, l in enumerate(lines) if l.startswith('### Chunk ')]
assert len(starts) == 786, len(starts)
header = '\n'.join(lines[:starts[0]])
chunks = []
file_at = None
cur_file = None
for k, s in enumerate(starts):
    e = starts[k+1] if k+1 < len(starts) else len(lines)
    # file header lines between previous chunk end and this chunk start
    prev_end = starts[k-1] if k else 0
    for l in lines[prev_end:s]:
        if l.startswith('## FILE: '):
            cur_file = l[len('## FILE: '):].strip()
    m = re.match(r'### Chunk (\d+) of (\d+) \((F\d+_C\d+)\)', lines[s])
    body = lines[s:e]
    chunks.append({'id': m.group(3), 'file': cur_file, 'chunk': int(m.group(1)), 'of': int(m.group(2)),
                   'line_start': s+1, 'line_end': e, 'text': '\n'.join(body).rstrip() + '\n',
                   'words': len(' '.join(body).split())})
ids = [c['id'] for c in chunks]
assert len(set(ids)) == 786
total = sum(c['words'] for c in chunks)
# DP: split 786 chunks into N contiguous groups minimizing sum of squared deviation from target
N = N_TARGET
tgt = total / N
pre = [0]
for c in chunks: pre.append(pre[-1] + c['words'])
INF = float('inf')
dp = [[INF]*(len(chunks)+1) for _ in range(N+1)]
bk = [[0]*(len(chunks)+1) for _ in range(N+1)]
dp[0][0] = 0
for g in range(1, N+1):
    for j in range(g, len(chunks)+1):
        for i in range(g-1, j):
            if dp[g-1][i] == INF: continue
            w = pre[j]-pre[i]
            v = dp[g-1][i] + (w-tgt)**2
            if v < dp[g][j]:
                dp[g][j] = v; bk[g][j] = i
bounds = []
j = len(chunks)
for g in range(N, 0, -1):
    i = bk[g][j]; bounds.append((i, j)); j = i
bounds.reverse()
TARGET_WORDS_PER_SECTION = 3500
sections = []
for n, (i, j) in enumerate(bounds, 1):
    sid = 'S%03d' % n
    grp = chunks[i:j]
    parts = []
    lastf = None
    for c in grp:
        if c['file'] != lastf:
            parts.append('\n## FILE: %s\n' % c['file']); lastf = c['file']
        parts.append(c['text'])
    text = ('# Section %s — 70B readings %s .. %s\n' % (sid, grp[0]['id'], grp[-1]['id'])) + ''.join(parts)
    p = os.path.join(BASE, 'sections', sid + '.md')
    open(p, 'w', encoding='utf-8').write(text)
    files = []
    for c in grp:
        if c['file'] not in files: files.append(c['file'])
    sections.append({'id': sid, 'n': n, 'file': 'sections/%s.md' % sid,
        'first_chunk': grp[0]['id'], 'last_chunk': grp[-1]['id'], 'chunk_count': len(grp),
        'chunk_index_start': i+1, 'chunk_index_end': j,
        'line_start': grp[0]['line_start'], 'line_end': grp[-1]['line_end'],
        'source_files': files, 'source_words': sum(c['words'] for c in grp),
        'section_file_words': len(text.split()),
        'sha256': hashlib.sha256(text.encode()).hexdigest(),
        'target_words': TARGET_WORDS_PER_SECTION,
        'assigned': 'forward-grok' if n <= 25 else 'backward-mini'})
man = {'created': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S ET'),
  'source': SRC, 'source_sha256': hashlib.sha256(raw.encode()).hexdigest(),
  'source_words': total, 'source_chunks': 786, 'source_files': len(set(c['file'] for c in chunks)),
  'sections_count': N, 'target_words_per_section': TARGET_WORDS_PER_SECTION,
  'target_total_words': [150000, 200000], 'target_pages': 500,
  'split': {'forward': 'S001..S025 (box Grok Build TUI, ~/.grok/bin/grok)',
            'backward': 'S050..S026 (Mac mini gemma4:12b, ~/relay-work/final-500p-mini-out/)',
            'note': 'Fixed disjoint halves: the Mini cannot see box out/ (no SSH/Tailscale path between box and Mini Ollama), so the meeting point is fixed at S025/S026 instead of dynamic. No overlap, no duplicate work.'},
  'sections': sections}
json.dump(man, open(os.path.join(BASE, 'manifest.json'), 'w'), indent=1)
ws = [s['source_words'] for s in sections]
print('sections', N, 'words min/avg/max', min(ws), sum(ws)//N, max(ws), 'total', sum(ws))
for s in sections: print(s['id'], s['first_chunk'], s['last_chunk'], s['chunk_count'], s['source_words'], len(s['source_files']))
