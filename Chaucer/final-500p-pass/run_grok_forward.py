#!/usr/bin/env python3
"""Forward final-500p synthesis runner (box, Grok Build TUI ~/.grok/bin/grok).
Works FORWARD from S001 upward through its assigned range (default S001..S025; --all = every section,
used as fallback if the Mini backward worker is unavailable). Skips any out/SNNN.md already non-empty.
Stops at the end of its range (the fixed meeting point with the backward worker).
Detached: nohup python3 run_grok_forward.py > logs/forward.nohup.log 2>&1 < /dev/null &
3 tries per section with backoff; lock prevents a second forward instance."""
import os, sys, json, time, fcntl, subprocess, datetime, re, argparse

BASE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(BASE, 'sections')
OUT = os.path.join(BASE, 'out'); os.makedirs(OUT, exist_ok=True)
PROMPTS = os.path.join(BASE, 'prompts'); os.makedirs(PROMPTS, exist_ok=True)
WORK = os.path.join(BASE, 'work'); os.makedirs(WORK, exist_ok=True)
GROK = os.environ.get('GROK_BIN', os.path.expanduser('~/.grok/bin/grok'))
LOG = os.path.join(BASE, 'logs', 'forward.log')
MIN_WORDS = 1200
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

SYS = ("You are a meticulous senior editor writing one section of a publication-grade, ~500-page synthesis of "
       "Edgar de la Cruz's combined memory bundle (agent logs, handovers, decisions, conversations). "
       "You work only from the source text you are given. Do not use any tools, do not browse, do not read or write files. "
       "Reply with the finished Markdown section only.")

def prompt(s, n_total, text):
    files = ', '.join(os.path.basename(f) for f in s['source_files'])
    return f"""Write section {s['id']} (section {s['n']} of {n_total}) of the final combined memory summary.

Source: the 70B per-chunk readings {s['first_chunk']} through {s['last_chunk']} ({s['chunk_count']} chunks; source files: {files}).

Requirements:
- Target length: about {s['target_words']} words (acceptable 2800-4200). Be thorough and structured; no fluff, no filler, no repetition, no meta commentary about the task.
- Begin with a heading line: "# Section {s['id']}: <short descriptive title>"
- Then a 1-paragraph overview of what this section covers.
- Then organize by theme/topic with ### subheadings, in source order where chronology matters.
- Preserve key facts, exact dates and times (as written, ET), names and roles of people, agent lane names, hosts, paths, IDs, decisions, standing rules/SOPs, Edgar's own words or voice where quoted, open items, blockers and holds.
- Use Markdown tables or bullet lists for decisions, open items and inventories where they help.
- End with "### Open items and carries-forward" listing unresolved items in this section.
- Never invent facts that are not in the source. Keep secrets redacted.

===== SOURCE READINGS START =====
{text}
===== SOURCE READINGS END =====
"""

def now(): return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
def log(msg):
    line = '[%s] %s' % (now(), msg)
    print(line, flush=True)
    with open(LOG, 'a') as f: f.write(line + '\n')

def done(sid, minw=200):
    p = os.path.join(OUT, sid + '.md')
    if not os.path.exists(p): return False
    t = open(p, encoding='utf-8').read().strip()
    return bool(t) and len(t.split()) >= minw

def grok_call(user, sid):
    pf = os.path.join(PROMPTS, '%s.prompt.txt' % sid)
    open(pf, 'w', encoding='utf-8').write(user)
    cmd = [GROK, '--prompt-file', pf, '--system-prompt', SYS, '--verbatim', '--max-turns', '1',
           '--disable-web-search', '--no-subagents', '--no-memory', '--output-format', 'plain', '--cwd', WORK]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=3600, stdin=subprocess.DEVNULL)
    return p.returncode, p.stdout.strip(), p.stderr.strip(), time.time() - t0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--start', type=int, default=1)
    ap.add_argument('--end', type=int, default=25)
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    M = json.load(open(os.path.join(BASE, 'manifest.json')))
    secs = M['sections']
    end = len(secs) if a.all else a.end
    lock = open(os.path.join(BASE, 'forward.lock'), 'a+')
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print('another forward runner holds the lock'); sys.exit(3)
    log('START forward pid %d grok=%s range S%03d..S%03d' % (os.getpid(), GROK, a.start, end))
    n_ok = 0; t_start = time.time()
    for s in secs:
        if s['n'] < a.start or s['n'] > end: continue
        sid = s['id']
        if done(sid):
            log('%s already written; skip' % sid); continue
        text = open(os.path.join(BASE, s['file']), encoding='utf-8').read()
        user = prompt(s, len(secs), text)
        ok = False
        for attempt in range(1, TRIES + 1):
            try: rc, out, err, wall = grok_call(user, sid)
            except Exception as e: rc, out, err, wall = -1, '', str(e), 0.0
            content = redact(out)
            if rc == 0 and len(content.split()) >= MIN_WORDS:
                ok = True; break
            log('%s try %d/%d failed rc=%s words=%d err=%s' % (sid, attempt, TRIES, rc, len(content.split()), (err or out)[:300].replace('\n', ' ')))
            if 'Not signed in' in (out + err):
                log('Grok Build is not signed in; stopping.'); sys.exit(4)
            if attempt < TRIES: time.sleep(BACKOFF[attempt - 1])
        if not ok:
            log('%s left pending after %d tries' % (sid, TRIES)); continue
        # strip accidental code fences
        if content.startswith('```'):
            content = re.sub(r'^```[a-zA-Z]*\n', '', content); content = re.sub(r'\n```\s*$', '', content)
        tmp = os.path.join(OUT, sid + '.md.tmp')
        open(tmp, 'w', encoding='utf-8').write(content.strip() + '\n'); os.replace(tmp, os.path.join(OUT, sid + '.md'))
        meta = {'model': 'grok-build-tui', 'worker': 'forward', 'at': now(), 'wall': round(wall, 2),
                'words': len(content.split()), 'attempt': attempt, 'first_chunk': s['first_chunk'], 'last_chunk': s['last_chunk']}
        json.dump(meta, open(os.path.join(OUT, sid + '.json'), 'w'), indent=1)
        n_ok += 1
        log('%s done: %d words, %.0fs | done this run %d | avg %.0fs/section' % (sid, meta['words'], wall, n_ok, (time.time()-t_start)/n_ok))
    log('END forward')

if __name__ == '__main__':
    main()
