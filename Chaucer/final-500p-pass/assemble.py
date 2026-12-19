#!/usr/bin/env python3
"""Stitch completed out/SNNN.md in order into COMBINED-500P-SUMMARY-2026-12-18.md.
Mini backward outputs must first be staged into mini-out/ (then copied into out/ if out/ lacks them).
Usage: python3 assemble.py [--force]   (--force writes a partial assembly even if sections are missing)"""
import os, sys, json, shutil, datetime
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'out'); MINI = os.path.join(BASE, 'mini-out')
DEST = os.path.join(BASE, 'COMBINED-500P-SUMMARY-2026-12-18.md')
M = json.load(open(os.path.join(BASE, 'manifest.json')))
def words(p): return len(open(p, encoding='utf-8').read().split())
# stage mini outputs into out/ without overwriting existing non-empty out files (no deletes)
if os.path.isdir(MINI):
    for s in M['sections']:
        mp = os.path.join(MINI, s['id'] + '.md'); op = os.path.join(OUT, s['id'] + '.md')
        if os.path.exists(mp) and words(mp) >= 200 and not (os.path.exists(op) and words(op) >= 200):
            shutil.copy2(mp, op)
            mj = os.path.join(MINI, s['id'] + '.json')
            if os.path.exists(mj): shutil.copy2(mj, os.path.join(OUT, s['id'] + '.json'))
missing = [s['id'] for s in M['sections'] if not (os.path.exists(os.path.join(OUT, s['id'] + '.md')) and words(os.path.join(OUT, s['id'] + '.md')) >= 200)]
if missing and '--force' not in sys.argv:
    print('NOT READY: %d/%d sections missing: %s' % (len(missing), len(M['sections']), ' '.join(missing))); sys.exit(1)
parts = ['# Combined Memory Summary — Final 500-Page Pass (2026-12-18)\n',
         'Assembled %s ET from %d sections. Source: 70B reading of the combined memory bundle (786/786 chunks).\n' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), len(M['sections']) - len(missing)),
         '## Contents\n']
for s in M['sections']:
    p = os.path.join(OUT, s['id'] + '.md')
    if s['id'] in missing: continue
    first = open(p, encoding='utf-8').read().strip().split('\n')[0].lstrip('# ').strip()
    parts.append('- %s' % first)
parts.append('')
total = 0
for s in M['sections']:
    p = os.path.join(OUT, s['id'] + '.md')
    if s['id'] in missing:
        parts.append('\n\n# Section %s — MISSING\n' % s['id']); continue
    t = open(p, encoding='utf-8').read().strip(); total += len(t.split())
    parts.append('\n\n---\n\n' + t)
open(DEST, 'w', encoding='utf-8').write('\n'.join(parts) + '\n')
print('WROTE', DEST, 'sections', len(M['sections']) - len(missing), 'missing', len(missing), 'words', total, 'pages@350w', round(total / 350))
