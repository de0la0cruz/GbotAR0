#!/usr/bin/env python3
"""Grok Build TUI re-read runner (box). Processes pending chunks in REVERSE manifest order.
Uses the same SYS_CHUNK + chunk_prompt as the Studio run70b.py. Writes out/<id>.md + .json.
Skips chunks already filled on the Studio (studio-done.txt, refreshed by the coordinator) and
chunks already done locally. Stops when it meets the Studio's forward progress.
Lock file prevents a second instance. 3 tries per chunk on empty/failed output."""
import os, sys, json, time, fcntl, subprocess, datetime, re

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, 'src')
OUT = os.path.join(BASE, 'out'); os.makedirs(OUT, exist_ok=True)
PROMPTS = os.path.join(BASE, 'prompts'); os.makedirs(PROMPTS, exist_ok=True)
GROK = os.environ.get('GROK_BIN', os.path.expanduser('~/.grok/bin/grok'))
LOG = os.path.join(BASE, 'runner.log')
STUDIO_DONE = os.path.join(BASE, 'studio-done.txt')
MIN_WORDS = 20
TRIES = 3
BACKOFF = [30, 120, 300]

ns = {}
src = open(os.path.join(SRC, 'run70b.py'), encoding='utf-8').read()
# take prompt definitions and redact() from the Studio script without executing its main flow
for name in ('redact', 'SYS_CHUNK', 'chunk_prompt'):
    pass
ra = src.index('def redact(t):')
rb = src.index('# ---- 2026-12-17 reliability patch')
ns['re'] = re
exec(compile(src[ra:rb], 'run70b-redact', 'exec'), ns)
# SYS_CHUNK / chunk_prompt are defined after the patch marker; pull them by regex-free slicing
a = src.index('SYS_CHUNK = ')
b = src.index('def _real_reading')
exec(compile(src[a:b], 'run70b-prompts', 'exec'), ns)
redact, SYS_CHUNK, chunk_prompt = ns['redact'], ns['SYS_CHUNK'], ns['chunk_prompt']
M = json.load(open(os.path.join(SRC, 'manifest.json')))
CHUNKS = M['chunks']

def now(): return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
def log(msg):
    line = '[%s] %s' % (now(), msg)
    print(line, flush=True)
    with open(LOG, 'a') as f: f.write(line + '\n')

def studio_done():
    try:
        return set(l.strip() for l in open(STUDIO_DONE) if l.strip())
    except FileNotFoundError:
        return set()

def local_done(cid):
    p = os.path.join(OUT, cid + '.md')
    if not os.path.exists(p): return False
    t = open(p, encoding='utf-8').read().strip()
    return bool(t) and len(t.split()) >= MIN_WORDS

def grok_call(system, user, cid, attempt):
    pf = os.path.join(PROMPTS, '%s.prompt.txt' % cid)
    open(pf, 'w', encoding='utf-8').write(user)
    cmd = [GROK, '--prompt-file', pf, '--system-prompt', system, '--verbatim', '--max-turns', '1',
           '--disable-web-search', '--no-subagents', '--no-memory', '--output-format', 'plain',
           '--cwd', os.path.join(BASE, 'work')]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=1800, stdin=subprocess.DEVNULL)
    return p.returncode, p.stdout.strip(), p.stderr.strip(), time.time() - t0

def main():
    os.makedirs(os.path.join(BASE, 'work'), exist_ok=True)
    lock = open(os.path.join(BASE, 'runner.lock'), 'a+')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print('another runner holds the lock'); sys.exit(3)
    log('START pid %d grok=%s' % (os.getpid(), GROK))
    order = list(reversed(CHUNKS))
    n_ok = 0; t_start = time.time()
    for c in order:
        cid = c['id']
        sd = studio_done()
        if cid in sd:
            log('%s already filled on the Studio; the two ends have met. Stopping.' % cid)
            break
        if local_done(cid):
            continue
        text = open(os.path.join(SRC, 'chunks', cid + '.txt'), encoding='utf-8').read()
        user = chunk_prompt(c, text)
        ok = False
        for attempt in range(1, TRIES + 1):
            try:
                rc, out, err, wall = grok_call(SYS_CHUNK, user, cid, attempt)
            except Exception as e:
                rc, out, err, wall = -1, '', str(e), 0.0
            content = redact(out)
            if rc == 0 and len(content.split()) >= MIN_WORDS:
                ok = True; break
            log('%s try %d/%d failed rc=%s words=%d err=%s' % (cid, attempt, TRIES, rc, len(content.split()), err[:200].replace('\n', ' ')))
            if len(content.split()) < MIN_WORDS and 'Not signed in' in (out + err):
                log('Grok Build is not signed in; stopping.'); sys.exit(4)
            if attempt < TRIES: time.sleep(BACKOFF[attempt - 1])
        if not ok:
            log('%s left pending after %d tries' % (cid, TRIES)); continue
        if cid in studio_done():
            log('%s was filled on the Studio meanwhile; keeping local copy only, stopping.' % cid)
            open(os.path.join(OUT, cid + '.late.md'), 'w').write(content + '\n')
            break
        tmp = os.path.join(OUT, cid + '.md.tmp')
        open(tmp, 'w', encoding='utf-8').write(content + '\n'); os.replace(tmp, os.path.join(OUT, cid + '.md'))
        meta = {'model': 'grok-build-tui', 'at': now(), 'started_epoch': time.time() - wall, 'wall': round(wall, 2),
                'words': len(content.split()), 'attempt': attempt, 'source': c['path'], 'chunk': c['chunk'], 'of': c['of']}
        json.dump(meta, open(os.path.join(OUT, cid + '.json'), 'w'))
        n_ok += 1
        avg = (time.time() - t_start) / n_ok
        log('%s done: %d words, %.0fs | grok done this run %d | avg %.0fs/chunk' % (cid, meta['words'], wall, n_ok, avg))
    log('END')

if __name__ == '__main__':
    main()
