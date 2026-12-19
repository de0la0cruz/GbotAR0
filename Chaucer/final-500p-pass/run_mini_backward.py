#!/usr/bin/env python3
"""Backward final-500p synthesis worker for the Mac mini (gemma4:12b via local Ollama http://127.0.0.1:11434).
Self-contained: lives in ~/relay-work/final-500p-mini-out/ with sections/ and manifest.json beside it;
writes SNNN.md + SNNN.json into that folder. Works BACKWARD from S050 down to S026 (its fixed half).
Skips any SNNN.md already non-empty. Never loads/unloads/restarts models: it first checks /api/ps and
only calls gemma4:12b if it is already loaded; it keeps the loaded context (num_ctx 4096) unchanged,
so each ~8.5k-word section is processed as consecutive windows of whole chunk readings and the
window syntheses are joined in order. Stdlib only (Python 3.9 compatible)."""
import os, sys, json, time, fcntl, datetime, re, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(BASE, 'sections')
OUT = BASE
LOG = os.path.join(BASE, 'backward.log')
OLLAMA = 'http://127.0.0.1:11434'
MODEL = 'gemma4:12b'
START, END = 50, 26
WINDOW_WORDS = 1250
MIN_WORDS = 800
TRIES = 3
BACKOFF = [30, 120, 300]

def redact(t):
    for rx, rep in [
      (re.compile(r'\b(sk|pk|rk)-[A-Za-z0-9_\-]{16,}'), '[REDACTED]'),
      (re.compile(r'\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}'), '[REDACTED]'),
      (re.compile(r'\bgithub_pat_[A-Za-z0-9_]{20,}'), '[REDACTED]'),
      (re.compile(r'\bxox[abprs]-[A-Za-z0-9\-]{10,}'), '[REDACTED]'),
      (re.compile(r'\bAKIA[0-9A-Z]{16}\b'), '[REDACTED]'),
      (re.compile(r'(?i)\b(bearer)\s+[A-Za-z0-9._\-~+/=]{16,}'), r'\1 [REDACTED]'),
      (re.compile(r'(?i)lionel'), '[child]')]:
        t = rx.sub(rep, t)
    return t

def now(): return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
def log(msg):
    line = '[%s] %s' % (now(), msg)
    print(line, flush=True)
    with open(LOG, 'a') as f: f.write(line + '\n')

def get(path):
    with urllib.request.urlopen(OLLAMA + path, timeout=10) as r:
        return json.load(r)

def model_loaded():
    try:
        ps = get('/api/ps')
        return any(m.get('name') == MODEL for m in ps.get('models', []))
    except Exception as e:
        log('api/ps error: %s' % e); return False

def chat(system, user, num_predict):
    body = {'model': MODEL, 'stream': False, 'think': False, 'keep_alive': -1,
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
            'options': {'num_predict': num_predict, 'temperature': 0.3}}
    req = urllib.request.Request(OLLAMA + '/api/chat', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=1800) as r:
        d = json.load(r)
    return d, time.time() - t0

SYS = ("You are a meticulous editor writing part of a publication-grade synthesis of Edgar de la Cruz's combined "
       "memory bundle (agent logs, handovers, decisions, conversations). Work only from the source text given. "
       "Output Markdown only, no preamble, no meta commentary.")

def windows(text):
    lines = text.split('\n')
    blocks, cur = [], []
    for l in lines:
        if (l.startswith('### Chunk ') or l.startswith('## FILE: ') or l.startswith('# Section ')) and cur:
            blocks.append('\n'.join(cur)); cur = []
        cur.append(l)
    if cur: blocks.append('\n'.join(cur))
    wins, cur, cw = [], [], 0
    for b in blocks:
        bw = len(b.split())
        if cur and cw + bw > WINDOW_WORDS:
            wins.append('\n'.join(cur)); cur, cw = [], 0
        cur.append(b); cw += bw
    if cur: wins.append('\n'.join(cur))
    return wins

def done(sid):
    p = os.path.join(OUT, sid + '.md')
    if not os.path.exists(p): return False
    t = open(p, encoding='utf-8').read().strip()
    return bool(t) and len(t.split()) >= 200

def main():
    lock = open(os.path.join(BASE, 'backward.lock'), 'a+')
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print('another backward worker holds the lock'); sys.exit(3)
    M = json.load(open(os.path.join(BASE, 'manifest.json')))
    secs = {s['n']: s for s in M['sections']}
    log('START backward pid %d model=%s range S%03d..S%03d' % (os.getpid(), MODEL, START, END))
    n_ok = 0; t_start = time.time()
    for n in range(START, END - 1, -1):
        s = secs[n]; sid = s['id']
        if done(sid):
            log('%s already written; skip' % sid); continue
        text = open(os.path.join(SEC, sid + '.md'), encoding='utf-8').read()
        wins = windows(text)
        per = max(350, int(s['target_words'] / len(wins)))
        parts = []; stats = []; failed = False
        wdir = os.path.join(BASE, 'windows'); os.makedirs(wdir, exist_ok=True)
        for wi, w in enumerate(wins, 1):
            wp = os.path.join(wdir, '%s.w%02d.md' % (sid, wi))
            if os.path.exists(wp) and len(open(wp, encoding='utf-8').read().split()) >= 150:
                parts.append(open(wp, encoding='utf-8').read().strip()); continue
            if wi == 1:
                head = ('Begin with the heading line "# Section %s: <short descriptive title>" and a 1-paragraph overview.' % sid)
            else:
                head = 'Continue the section: do not repeat the section title; use ### subheadings.'
            tail = ''
            if wi == len(wins):
                tail = ' End with "### Open items and carries-forward" listing unresolved items in this part of the source.'
            user = ("Write part %d of %d of section %s (source 70B readings %s..%s) of the final combined memory summary.\n"
                    "%s%s\n"
                    "Target about %d words for this part (it may run up to ~%d). Be thorough and structured, no fluff or repetition. "
                    "Organize by theme with ### subheadings. Preserve key facts, exact dates and times as written (ET), people and roles, "
                    "agent lane names, hosts, paths, IDs, decisions, standing rules/SOPs, Edgar's own words where quoted, open items, blockers and holds. "
                    "Never invent facts not in the source.\n\n===== SOURCE READINGS START =====\n%s\n===== SOURCE READINGS END =====\n"
                    % (wi, len(wins), sid, s['first_chunk'], s['last_chunk'], head, tail, per, int(per * 1.4), w))
            ok = False
            for attempt in range(1, TRIES + 1):
                waited = 0
                while not model_loaded():
                    if waited == 0: log('%s w%02d: %s not loaded/reachable; waiting (will not load it myself)' % (sid, wi, MODEL))
                    time.sleep(60); waited += 60
                    if waited >= 3600: log('gave up waiting for model'); sys.exit(5)
                try:
                    d, wall = chat(SYS, user, num_predict=min(1500, int(per * 1.9) + 200))
                    out = (d.get('message') or {}).get('content', '').strip()
                    err = ''
                except Exception as e:
                    d, wall, out, err = {}, 0.0, '', str(e)
                out = redact(out)
                if len(out.split()) >= 150:
                    ok = True; break
                log('%s w%02d try %d/%d failed words=%d err=%s' % (sid, wi, attempt, TRIES, len(out.split()), err[:200]))
                if attempt < TRIES: time.sleep(BACKOFF[attempt - 1])
            if not ok:
                failed = True; break
            open(wp, 'w', encoding='utf-8').write(out + '\n')
            parts.append(out)
            stats.append({'window': wi, 'words': len(out.split()), 'wall': round(wall, 1),
                          'prompt_eval_count': d.get('prompt_eval_count'), 'eval_count': d.get('eval_count'), 'done_reason': d.get('done_reason')})
            log('%s w%02d/%02d done: %d words, %.0fs (prompt %s tok, eval %s tok, %s)' % (sid, wi, len(wins), len(out.split()), wall, d.get('prompt_eval_count'), d.get('eval_count'), d.get('done_reason')))
        if failed:
            log('%s left pending (window failed)' % sid); continue
        content = '\n\n'.join(parts).strip()
        if len(content.split()) < MIN_WORDS:
            log('%s too short (%d words); left pending' % (sid, len(content.split()))); continue
        tmp = os.path.join(OUT, sid + '.md.tmp')
        open(tmp, 'w', encoding='utf-8').write(content + '\n'); os.replace(tmp, os.path.join(OUT, sid + '.md'))
        meta = {'model': MODEL, 'worker': 'backward-mini', 'at': now(), 'words': len(content.split()),
                'windows': len(wins), 'window_stats': stats, 'first_chunk': s['first_chunk'], 'last_chunk': s['last_chunk']}
        json.dump(meta, open(os.path.join(OUT, sid + '.json'), 'w'), indent=1)
        n_ok += 1
        log('%s done: %d words, %d windows | done this run %d | avg %.0fs/section' % (sid, meta['words'], len(wins), n_ok, (time.time() - t_start) / n_ok))
    log('END backward')

if __name__ == '__main__':
    main()
