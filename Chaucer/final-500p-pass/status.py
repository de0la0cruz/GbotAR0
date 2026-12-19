#!/usr/bin/env python3
import os, json
BASE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(BASE, 'manifest.json')))
def w(p): return len(open(p, encoding='utf-8').read().split()) if os.path.exists(p) else 0
f = b = 0; tw = 0
for s in M['sections']:
    a = w(os.path.join(BASE, 'out', s['id'] + '.md')); m = w(os.path.join(BASE, 'mini-out', s['id'] + '.md'))
    if a >= 200 or m >= 200:
        tw += max(a, m)
        if s['assigned'] == 'forward-grok': f += 1
        else: b += 1
print('forward %d/25, backward %d/25, total %d/50, words %d' % (f, b, f + b, tw))
