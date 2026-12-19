#!/usr/bin/env python3
"""70B reading job (llama3.3:70b on the Mac Studio, Ollama.app 127.0.0.1:11434).
Single pass over the pre-cleaned source chunks; resumable (checkpoint per chunk in out/).
Phase 1: per-chunk reading.  Phase 2: front sections built from the chunk readings.  Phase 3: assemble."""
import os, re, json, time, sys, urllib.request, urllib.error, datetime, subprocess, fcntl
BASE = os.path.expanduser('~/relay-work/memsum')
OUT = os.path.join(BASE, 'out'); FRONT = os.path.join(BASE, 'front')
os.makedirs(OUT, exist_ok=True); os.makedirs(FRONT, exist_ok=True)
URL = 'http://127.0.0.1:11434'
MODEL = 'llama3.3:70b-32k'  # 2026-12-17 07:48 Edgar: read on the loaded 32k model, this job only
HDR = {'Host': 'localhost', 'Content-Type': 'application/json'}
M = json.load(open(os.path.join(BASE, 'manifest.json')))
CHUNKS = M['chunks']
PROG = os.path.join(BASE, 'progress.json')
STATS = os.path.join(BASE, 'stats.json')

def now(): return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
def log(msg):
    line = '[%s] %s' % (now(), msg)
    print(line, flush=True)
    with open(os.path.join(BASE, 'run.log'), 'a') as f: f.write(line + '\n')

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

# ---- 2026-12-17 reliability patch -------------------------------------------------
# * Calls are strictly serialized: a process-wide flock (one run70b at a time) plus an
#   in-process lock around every HTTP call.
# * Before every call the Ollama /api/ps state must show llama3.3:70b loaded, no OTHER 70B
#   loaded, and no other request in flight on the 70B. Otherwise pause and re-check.
# * Empty / near-empty output, missing eval_count, or an error body = failure. 3 tries with
#   backoff 30 s, 2 min, 5 min; after the last try the item stays pending (nothing written).
# * "Compute error" / out-of-memory => pause 10 min and log.
# * This script never loads, unloads or swaps a model.
import threading
_CALL_LOCK = threading.Lock()
_LOCK_FH = None
BACKOFFS = [30, 120, 300]          # waits after failed try 1, 2, 3
TRIES = 3
MIN_WORDS = 20                    # near-empty threshold (real readings so far: >= 295 words)
OOM_PAUSE = 600
OLLAMA_LOG = os.path.expanduser('~/.ollama/logs/server.log')
GUARD_POLL = 60
NUM_CTX = 32768             # legacy default; the live call uses the loaded runner's own context
# 2026-12-17 09:24 Edgar option A: use WHICHEVER of these 70Bs is currently loaded, with its exact context.
ALLOWED_70B = ('llama3.3:70b', 'llama3.3:70b-32k')
ACTIVE = {'model': None, 'ctx': None}
MAX_PROMPT_TOKENS = 28000   # 32k context guard for prompts (est.)
DISK_FLOOR_GIB = 8
PLACEHOLDER = '_(empty model output)_'

class CallFailed(Exception):
    pass

def acquire_run_lock():
    global _LOCK_FH
    _LOCK_FH = open(os.path.join(BASE, 'run70b.lock'), 'a+')
    try:
        fcntl.flock(_LOCK_FH, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        log('ABORT: another run70b.py instance holds run70b.lock; refusing to run a second caller')
        sys.exit(3)
    _LOCK_FH.seek(0); _LOCK_FH.truncate(); _LOCK_FH.write('%d\n' % os.getpid()); _LOCK_FH.flush()

def ps_models():
    req = urllib.request.Request(URL + '/api/ps', headers={'Host': 'localhost'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get('models', [])

def loaded_models():
    try:
        return [m['name'] for m in ps_models()]
    except Exception:
        return []

def _runner_ports():
    ports = []
    try:
        out = subprocess.check_output(['ps', '-axo', 'command'], text=True)
    except Exception:
        return ports
    for line in out.splitlines():
        if 'llama-server' in line and '--port' in line:
            parts = line.split()
            try:
                ports.append(parts[parts.index('--port') + 1])
            except Exception:
                pass
    return ports

def _established_runner_conns(port):
    try:
        out = subprocess.check_output(['lsof', '-nP', '-iTCP:' + str(port)], text=True, stderr=subprocess.DEVNULL)
    except Exception:
        return 0
    return sum(1 for l in out.splitlines() if 'ESTABLISHED' in l)

def _log_activity_since(t_from):
    """True if the runner log shows slot/processing activity after t_from (best effort)."""
    try:
        size = os.path.getsize(OLLAMA_LOG)
        with open(OLLAMA_LOG, 'rb') as f:
            f.seek(max(0, size - 200000))
            tail = f.read().decode('utf-8', 'replace').splitlines()
    except Exception:
        return False
    stamp = datetime.datetime.fromtimestamp(t_from).strftime('%Y-%m-%dT%H:%M:%S')
    for l in tail:
        m = re.search(r'time=(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})', l)
        if not m or m.group(1) <= stamp:
            continue
        if re.search(r'slot (launch_slot|print_timing)|processing task|starting runner|loading model', l):
            return True
    return False

def other_request_active():
    for port in _runner_ports():
        if _established_runner_conns(port) > 0:
            return 'connection open to runner port %s' % port
    if _log_activity_since(time.time() - 20):
        return 'runner activity in server.log within the last 20 s'
    return None

def disk_free_gib():
    try:
        st = os.statvfs('/System/Volumes/Data')
        return st.f_bavail * st.f_frsize / (1024.0 ** 3)
    except Exception:
        return 999.0

def est_tokens(text):
    # conservative: ~1 token per 3 chars, and at least 1.5 tokens per word
    w = len(text.split())
    return int(max(len(text) / 3.0, w * 1.5)) + 64

def guard_before_call():
    warned = None
    while True:
        reason = None
        try:
            ms = ps_models()
        except Exception as e:
            ms = None; reason = 'cannot read /api/ps: %s' % e
        if ms is not None:
            names = [m.get('name', '') for m in ms]
            tgt = [m for m in ms if m.get('name') in ALLOWED_70B]
            unknown = [n for n in names if '70b' in n.lower() and n not in ALLOWED_70B]
            if unknown:
                reason = 'an unexpected 70B is loaded (%s); waiting' % ', '.join(unknown)
            elif len(tgt) > 1:
                reason = 'more than one 70B is loaded (%s); waiting' % ', '.join(m.get('name') for m in tgt)
            elif not tgt:
                reason = 'no 70B is loaded (loaded: %s); not loading anything' % names
            elif int(tgt[0].get('context_length') or 0) <= 0:
                reason = '%s loaded but context_length unknown; waiting' % tgt[0].get('name')
            elif disk_free_gib() < DISK_FLOOR_GIB:
                log('STOP: free disk %.1f GiB is below the %d GiB floor; stopping the job' % (disk_free_gib(), DISK_FLOOR_GIB))
                sys.exit(5)
            else:
                busy = other_request_active()
                if busy:
                    reason = 'another request is active on the 70B: %s' % busy
                else:
                    nm = tgt[0].get('name'); cx = int(tgt[0].get('context_length'))
                    if (nm, cx) != (ACTIVE['model'], ACTIVE['ctx']):
                        log('MODEL SELECT: using loaded %s at num_ctx %d' % (nm, cx))
                    ACTIVE['model'], ACTIVE['ctx'] = nm, cx
        if reason is None:
            if warned:
                log('GUARD: clear; continuing')
            return
        if reason != warned:
            log('GUARD PAUSE: %s. Re-checking every %d s.' % (reason, GUARD_POLL)); warned = reason
        time.sleep(GUARD_POLL)

OOM_RX = re.compile(r'compute error|out of memory|insufficient memory|outofmemory|failed to allocate|\boom\b', re.I)

def _is_oom(text):
    return bool(text and OOM_RX.search(str(text)))

def _validate(resp):
    if not isinstance(resp, dict):
        return False, 'response is not a JSON object'
    if resp.get('error'):
        return False, 'error body: %s' % str(resp.get('error'))[:300]
    content = ((resp.get('message') or {}).get('content') or '').strip()
    if resp.get('eval_count') is None:
        return False, 'response without eval_count'
    if not content:
        return False, 'empty output'
    if len(content.split()) < MIN_WORDS or content == PLACEHOLDER:
        return False, 'near-empty output (%d words)' % len(content.split())
    if resp.get('done') is False:
        return False, 'done=false'
    return True, ''

def call(system, user, num_predict):
    """One serialized call with validation and retries. Returns the response dict, or None if
    all tries failed (caller must leave the item pending)."""
    est = est_tokens(system) + est_tokens(user) + num_predict
    if est > 32768 - 512:
        log('PROMPT TOO LARGE for the 32k context: est %d tokens (incl. num_predict %d); not sent, item left pending' % (est, num_predict))
        return None
    if est_tokens(system) + est_tokens(user) > MAX_PROMPT_TOKENS:
        log('PROMPT OVER %d tokens: est %d; not sent, item left pending' % (MAX_PROMPT_TOKENS, est_tokens(system) + est_tokens(user)))
        return None
    with _CALL_LOCK:
        for attempt in range(1, TRIES + 1):
            guard_before_call()
            body = {'model': ACTIVE['model'], 'stream': False, 'think': False, 'keep_alive': -1,
                    'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
                    'options': {'temperature': 0.2, 'num_predict': num_predict, 'num_ctx': ACTIVE['ctx']}}
            data = json.dumps(body).encode()
            why = None; oom = False
            try:
                req = urllib.request.Request(URL + '/api/chat', data=data, headers=HDR, method='POST')
                t0 = time.time()
                with urllib.request.urlopen(req, timeout=1800) as r:
                    resp = json.load(r)
                resp['_wall'] = time.time() - t0
                ok, why = _validate(resp)
                if ok:
                    if attempt > 1:
                        log('call succeeded on try %d' % attempt)
                    return resp
                oom = _is_oom(json.dumps(resp)[:2000])
            except urllib.error.HTTPError as e:
                try:
                    detail = e.read().decode('utf-8', 'replace')[:500]
                except Exception:
                    detail = ''
                why = 'HTTP %s %s' % (e.code, detail)
                oom = _is_oom(why)
            except Exception as e:
                why = 'call exception: %s' % e
                oom = _is_oom(why)
            log('FAILED try %d/%d: %s' % (attempt, TRIES, why))
            if oom:
                log('OOM/COMPUTE ERROR detected: pausing %d min before continuing' % (OOM_PAUSE // 60))
                time.sleep(OOM_PAUSE)
            log('backoff %d s' % BACKOFFS[attempt - 1])
            time.sleep(BACKOFFS[attempt - 1])
        log('GAVE UP after %d tries; item left pending' % TRIES)
        return None

def load_stats():
    if os.path.exists(STATS): return json.load(open(STATS))
    return {'prompt_eval_total': 0, 'eval_total': 0, 'calls': 0, 'gen_seconds': 0.0, 'prompt_seconds': 0.0, 'started': now()}
def save_stats(s):
    json.dump(s, open(STATS + '.tmp', 'w'), indent=1); os.replace(STATS + '.tmp', STATS)

SYS_CHUNK = ("You are llama3.3:70b acting as a careful records reader for Edgar de la Cruz. You read excerpts of his "
  "durable memory files, SOPs and agent-lane handover transcripts and write dense, faithful structured summaries. "
  "Rules: Do NOT invent anything; use only what is in the excerpt. Quote exact values (dates, times, paths, IDs, hashes, "
  "counts, ports, model names) as written. Keep every privacy mask exactly as written (for example [child], [judge]); never "
  "expand a placeholder into a name. Never write secrets, keys or tokens. Skip boilerplate, repeated tool noise and JSON "
  "syntax. Write in English Markdown.")

def chunk_prompt(c, text):
    return ("""Summarize the excerpt below thoroughly and densely, up to about 600 words (use the full length when the excerpt has enough substance; do not pad).
Use these headings, omitting any that have nothing in the excerpt:
### Durable memory facts and rules
### SOP steps and procedures
### Decisions (with dates and times as written)
### People and roles (keep masks such as [child])
### Hosts, paths and IDs
### Call and conversation summaries
### Open items, blockers and holds
### Notable events

SOURCE FILE: %s
CHUNK %d of %d (id %s)

<<<EXCERPT
%s
EXCERPT>>>
""" % (c['path'], c['chunk'], c['of'], c['id'], text))

def _real_reading(cid):
    """A chunk counts as done only if its .md has real text (not the placeholder, not near-empty)
    and its .json records an eval_count."""
    p = os.path.join(OUT, cid + '.md')
    if not os.path.exists(p):
        return False
    try:
        t = open(p, encoding='utf-8').read().strip()
    except Exception:
        return False
    if not t or t == PLACEHOLDER or len(t.split()) < MIN_WORDS:
        return False
    try:
        meta = json.load(open(os.path.join(OUT, cid + '.json')))
    except Exception:
        return False
    return bool(meta.get('eval_count'))

def done_ids():
    return set(f[:-3] for f in os.listdir(OUT) if f.endswith('.md') and _real_reading(f[:-3]))

def write_progress(phase, extra=None):
    d = done_ids()
    n = sum(1 for c in CHUNKS if c['id'] in d)
    st = load_stats()
    p = {'phase': phase, 'updated': now(), 'pid': os.getpid(), 'chunks_total': len(CHUNKS), 'chunks_done': n,
         'percent': round(100.0 * n / len(CHUNKS), 2), 'prompt_eval_total': st['prompt_eval_total'], 'eval_total': st['eval_total']}
    if extra: p.update(extra)
    json.dump(p, open(PROG + '.tmp', 'w'), indent=1); os.replace(PROG + '.tmp', PROG)
    return p

def assemble_reading():
    parts = ['# 70B READING (llama3.3:70b, Mac Studio, 2026-12-16)\n',
             'Per-chunk reading by llama3.3:70b (Q4_K_M, Ollama.app on the Mac Studio) of Edgar\'s original source files, in source order. '
             'Each chunk is about 9-10k tokens of pre-cleaned source text. Byte-identical duplicate files were skipped: ' +
             ', '.join(os.path.basename(d['path']) + ' (= ' + os.path.basename(d['duplicate_of']) + ')' for d in M['skipped_duplicates']) + '.\n']
    d = done_ids(); cur = None
    for c in CHUNKS:
        if c['file_idx'] != cur:
            cur = c['file_idx']
            parts.append('\n## FILE: %s\n' % c['path'])
        parts.append('\n### Chunk %d of %d (%s)\n' % (c['chunk'], c['of'], c['id']))
        if c['id'] in d:
            parts.append(open(os.path.join(OUT, c['id'] + '.md')).read().strip() + '\n')
        else:
            parts.append('_(pending)_\n')
    tmp = os.path.join(BASE, '70b-reading-2026-12-16.md.tmp')
    open(tmp, 'w').write('\n'.join(parts))
    os.replace(tmp, os.path.join(BASE, '70b-reading-2026-12-16.md'))

def phase1():
    st = load_stats()
    d = done_ids()
    todo = [c for c in CHUNKS if c['id'] not in d]
    log('PHASE 1 reading: %d chunks total, %d done, %d to do' % (len(CHUNKS), len(CHUNKS) - len(todo), len(todo)))
    t_start = time.time(); n_run = 0
    pending_failed = []
    for c in todo:
        text = open(os.path.join(BASE, 'chunks', c['id'] + '.txt'), encoding='utf-8').read()
        resp = call(SYS_CHUNK, chunk_prompt(c, text), 1300)
        if resp is None:
            pending_failed.append(c['id'])
            log('%s left PENDING (no valid output after %d tries); nothing written' % (c['id'], TRIES))
            write_progress('reading', {'pending_failed': list(pending_failed)})
            if len(pending_failed) >= MAX_PENDING_FAILS:
                log('STOP: %d chunks failed; stopping phase 1 so the GPU is not hammered' % len(pending_failed))
                break
            continue
        content = redact((resp.get('message') or {}).get('content', '').strip())
        tmp = os.path.join(OUT, c['id'] + '.md.tmp')
        open(tmp, 'w').write(content + '\n'); os.replace(tmp, os.path.join(OUT, c['id'] + '.md'))
        meta = {k: resp.get(k) for k in ('prompt_eval_count', 'eval_count', 'prompt_eval_duration', 'eval_duration', 'total_duration', 'done_reason')}
        meta['wall'] = resp['_wall']; meta['at'] = now(); meta['words'] = len(content.split())
        meta['model'] = resp.get('model') or ACTIVE['model']; meta['num_ctx'] = ACTIVE['ctx']
        json.dump(meta, open(os.path.join(OUT, c['id'] + '.json'), 'w'))
        st['prompt_eval_total'] += resp.get('prompt_eval_count') or 0
        st['eval_total'] += resp.get('eval_count') or 0
        st['calls'] += 1
        st['gen_seconds'] += (resp.get('eval_duration') or 0) / 1e9
        st['prompt_seconds'] += (resp.get('prompt_eval_duration') or 0) / 1e9
        save_stats(st)
        n_run += 1
        p = write_progress('reading')
        avg = (time.time() - t_start) / n_run
        left = p['chunks_total'] - p['chunks_done']
        eta = datetime.datetime.now() + datetime.timedelta(seconds=avg * left)
        log('%s %s chunk %d/%d | done %d/%d (%.1f%%) | in %s out %s tok, %d words, %.0fs | avg %.0fs/chunk | ETA reading ~%s' % (
            c['id'], os.path.basename(c['path']), c['chunk'], c['of'], p['chunks_done'], p['chunks_total'], p['percent'],
            meta['prompt_eval_count'], meta['eval_count'], meta['words'], resp['_wall'], avg, eta.strftime('%a %H:%M')))
        if n_run % 5 == 0 or left == 0:
            assemble_reading()
    assemble_reading()

# ---------------- Phase 2: front sections from the readings ----------------
def words(t): return len(t.split())

def reading_for(ids):
    out = []
    cur = None
    for c in CHUNKS:
        if c['id'] not in ids: continue
        if c['path'] != cur:
            cur = c['path']; out.append('\n## FILE: %s\n' % cur)
        out.append('\n### Chunk %d of %d\n' % (c['chunk'], c['of']))
        out.append(open(os.path.join(OUT, c['id'] + '.md')).read().strip() + '\n')
    return '\n'.join(out)

def batches(maxwords=5000):
    res = []; cur = []; w = 0
    for c in CHUNKS:
        cw = words(open(os.path.join(OUT, c['id'] + '.md')).read())
        if cur and w + cw > maxwords:
            res.append(cur); cur = []; w = 0
        cur.append(c['id']); w += cw
    if cur: res.append(cur)
    return res

SYS_RED = ("You are llama3.3:70b consolidating your own earlier chunk-by-chunk readings of Edgar de la Cruz's memory, SOP and "
  "agent-lane handover files. Use only what is in the readings given. Do not invent anything; quote exact dates, times, paths and IDs. "
  "Keep privacy masks such as [child] exactly. Never write secrets. English Markdown.")

def front_call(name, system, user, num_predict):
    fp = os.path.join(FRONT, name + '.md')
    if os.path.exists(fp):
        old = open(fp, encoding='utf-8').read().strip()
        if old and old != PLACEHOLDER and len(old.split()) >= MIN_WORDS:
            return old
        log('front %s exists but is empty/near-empty; regenerating' % name)
    resp = call(system, user, num_predict)
    if resp is None:
        raise CallFailed('front %s: no valid output after %d tries; left pending' % (name, TRIES))
    content = redact((resp.get('message') or {}).get('content', '').strip())
    open(fp + '.tmp', 'w').write(content + '\n'); os.replace(fp + '.tmp', fp)
    st = load_stats(); st['prompt_eval_total'] += resp.get('prompt_eval_count') or 0; st['eval_total'] += resp.get('eval_count') or 0; st['calls'] += 1; save_stats(st)
    json.dump({k: resp.get(k) for k in ('prompt_eval_count', 'eval_count', 'done_reason')}, open(os.path.join(FRONT, name + '.json'), 'w'))
    log('front %s done: in %s out %s tok, %d words' % (name, resp.get('prompt_eval_count'), resp.get('eval_count'), words(content)))
    return content

def phase2():
    log('PHASE 2 front sections')
    write_progress('front sections')
    bs = batches()
    notes = []
    for i, b in enumerate(bs, 1):
        txt = reading_for(set(b))
        u = ("""Below are your chunk readings for part %d of %d of the corpus (source order).
Extract, as compact bullet notes with exact dates/times where given:
A. Standing rules and durable decisions (who set them, when)
B. Timeline events (date, time, what happened, which lane/host)
C. Lanes and agents: name/ID, role, host, what it worked on, status
D. Hosts and key paths
E. Open items and holds
Keep it under about 900 words.

%s
""" % (i, len(bs), txt))
        notes.append('#### Part %d of %d\n' % (i, len(bs)) + front_call('notes_%02d' % i, SYS_RED, u, 1500))
        write_progress('front sections', {'front_parts_done': i, 'front_parts_total': len(bs)})
    allnotes = '\n\n'.join(notes)
    # group notes for second-level consolidation if large
    def consolidate(kind, instr, num_predict):
        if words(allnotes) <= 7000:
            return front_call(kind, SYS_RED, instr + '\n\nNOTES FROM ALL PARTS:\n' + allnotes, num_predict)
        groups = []; cur = []; w = 0
        for n in notes:
            if cur and w + words(n) > 6000: groups.append(cur); cur = []; w = 0
            cur.append(n); w += words(n)
        if cur: groups.append(cur)
        outs = []
        for gi, g in enumerate(groups, 1):
            outs.append(front_call('%s_g%02d' % (kind, gi), SYS_RED, instr + ' (This is group %d of %d of the notes; cover only this group.)\n\nNOTES:\n' % (gi, len(groups)) + '\n\n'.join(g), num_predict))
        merged = '\n\n'.join(outs)
        if len(groups) > 1 and words(merged) > 7000:
            return merged  # too big for one more merge; keep grouped output in order
        if len(groups) > 1:
            return front_call(kind + '_merged', SYS_RED, instr + ' Merge the grouped drafts below into one, in chronological/source order, removing exact duplicates but keeping every distinct item.\n\n' + merged, num_predict * 2)
        return merged
    overview = front_call('overview', SYS_RED, "Write an executive overview (about 1,200-1,800 words) of the whole corpus from the notes below: what the corpus contains, the main workstreams, the hosts and models, the lanes and their roles, the major decisions and the current state and open holds. Use headings and bullets.\n\nNOTES FROM ALL PARTS:\n" + (allnotes if words(allnotes) <= 7000 else '\n\n'.join(notes[:max(1, int(len(notes) * 7000 / max(1, words(allnotes))))])), 2800)
    rules = consolidate('rules', "Produce ONE consolidated list of standing rules, durable preferences and standing holds found in the notes, grouped by topic (posting, agents/lanes, hosts/models/mesh, privacy/masking, git, family, other). One bullet per distinct rule, with the date/time it was set when given. Keep every distinct rule.", 4000)
    timeline = consolidate('timeline', "Produce ONE chronological timeline of events from the notes, one bullet per event: '- <date> <time ET if given> - <lane/host> - <event>'. Keep every distinct dated event.", 4000)
    lanes = consolidate('lanes', "Produce ONE index of lanes/agents from the notes: for each lane or agent (e.g. C0, G0, A0, C1, C2, E1, F1, L1, M1, Q1, R1/REGEX, S1, V1, X1, Relay/GbotAR0 and any others), give its role, host, main tasks, key files/paths and latest status/holds.", 3500)
    front = ('# Combined memory summary - 2026-12-16\n\n'
             'Built from the 70B reading (llama3.3:70b, Mac Studio) of the original sources: MEMORY-SOP-GOD-IS-ALIVE-2026-12-09.md, '
             'relay-memory-dump-2026-12-11.md and the handover-20261216 files. Front sections were written by the same 70B from its chunk readings.\n\n'
             '## Executive overview\n\n' + overview + '\n\n## Consolidated standing rules\n\n' + rules +
             '\n\n## Timeline\n\n' + timeline + '\n\n## Index of lanes\n\n' + lanes + '\n\n')
    open(os.path.join(BASE, 'front-sections.md'), 'w').write(front)
    return front

def phase3():
    subprocess.check_call([sys.executable, os.path.join(BASE, 'finish.py')])

MAX_PENDING_FAILS = 3

def main():
    acquire_run_lock()
    log('START pid %d tty %s (patched 2026-12-17: validated output, retries, serialized calls, GPU guard)' % (os.getpid(), os.ttyname(0) if os.isatty(0) else 'none'))
    phase1()
    missing = [c['id'] for c in CHUNKS if c['id'] not in done_ids()]
    if missing:
        write_progress('reading-incomplete', {'chunks_pending': len(missing)})
        assemble_reading()
        log('NOT COMPLETE: %d chunks still pending (%s ...); front sections not built, not marking complete' % (len(missing), ', '.join(missing[:5])))
        sys.exit(2)
    try:
        phase2()
    except CallFailed as e:
        write_progress('front sections-incomplete')
        log('NOT COMPLETE: %s' % e)
        sys.exit(2)
    empty_front = [f for f in os.listdir(FRONT) if f.endswith('.md') and len(open(os.path.join(FRONT, f), encoding='utf-8').read().split()) < MIN_WORDS]
    if empty_front:
        write_progress('front sections-incomplete')
        log('NOT COMPLETE: empty front files %s' % empty_front)
        sys.exit(2)
    phase3()
    write_progress('complete')
    log('ALL DONE')

if __name__ == '__main__':
    main()
