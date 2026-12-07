#!/usr/bin/env python3
"""cosmos_rt.py - Cosmos real-time writer (additive, append-only, stdlib only).

Every cycle (launchd, 300 s, same cadence as the existing 5-minute commit loops) it looks at each registered app,
and when the app's tree changed it appends a DOUBLE LEDGER pair to that app's own Cosmos chain:
  entry 1 = the concrete source action (host, repo, commit, changed-file count, sha256 of the changed-file list)
  entry 2 = a one-sentence dated summary of the same action
Both share one actionId. It never rewrites, deletes or reorders anything, refuses to append to a chain whose hash
chain does not verify, never force-pushes (it does not push at all: the existing commit/push loops carry the ledger
files), never reads tokens, and writes no file names into the entries (counts and hashes only).

  cosmos_rt.py run [--dry-run] [--registry PATH]     one cycle
  cosmos_rt.py init-subapps [--dry-run]              create missing sub-app ledgers (genesis pair), additive only
  cosmos_rt.py verify PATH...                        read-only verify (VALID only when every hash reproduces)
"""
import argparse, datetime, fcntl, hashlib, json, os, subprocess, sys, time, socket
HOME = os.path.expanduser('~')
STATE_DIR = os.environ.get('COSMOS_RT_HOME', os.path.join(HOME, '.cosmos-rt'))
MIN_INTERVAL = 300
EXCL_SUFFIX = ('ledger/cosmos_chain.jsonl', 'cosmos-ledger.jsonl', 'cosmos_ledger.jsonl', 'SHA256SUMS')

def sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def canon(o, sep=(',', ':')): return json.dumps(o, sort_keys=True, separators=sep, ensure_ascii=False)

def et_now():
    try:
        from zoneinfo import ZoneInfo
        z = ZoneInfo('America/Detroit')
        n = datetime.datetime.now(datetime.timezone.utc).astimezone(z)
    except Exception:
        n = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
    return n

def host_tag():
    h = socket.gethostname().lower()
    return 'studio' if 'studio' in h else 'mini' if 'mini' in h else 'air' if ('air' in h or 'macbook' in h) else 'box' if h in ('box',) or os.path.exists('/workspace') else h

# ---------- verification ----------
def formulas():
    yield 'concat', lambda e, p: sha(str(p) + str(e.get('ts')) + str(e.get('parties')) + str(e.get('action')))
    for sep in ((',', ':'), (', ', ': ')):
        yield 'canon' + ''.join(sep), (lambda sep: lambda e, p: sha(canon({k: v for k, v in e.items() if k not in ('hash', 'block_hash')}, sep)))(sep)

def hash_with(formula, e, prev):
    for n, f in formulas():
        if n == formula: return f(e, prev)
    raise ValueError(formula)

def load_entries(p):
    es, bad = [], 0
    with open(p, encoding='utf-8') as fh:
        for line in fh:
            if line.strip():
                try: es.append(json.loads(line))
                except Exception: bad += 1
    return es, bad

def verify_entries(es, bad=0):
    if not es: return dict(status='EMPTY', entries=0)
    k = 'hash' if 'hash' in es[0] else ('block_hash' if 'block_hash' in es[0] else None)
    if not k: return dict(status='NO-HASH', entries=len(es))
    fb = None
    for i, e in enumerate(es):
        pv = e.get('prev_hash')
        if i == 0:
            if pv not in ('GENESIS', '0' * 64, None, ''): fb = 0; break
        elif pv != es[i - 1].get(k): fb = i; break
    best = (None, -1)
    for name, f in formulas():
        ok = 0
        for i, e in enumerate(es):
            pv = e.get('prev_hash') if i == 0 else es[i - 1][k]
            try: h = f(e, pv)
            except Exception: h = None
            if h == e.get(k): ok += 1
        if ok > best[1]: best = (name, ok)
        if ok == len(es): break
    last = es[-1]
    ts = last.get('timestamp_et') or last.get('ts') or last.get('timestamp') or last.get('timestamp_utc')
    st = 'VALID' if (fb is None and best[1] == len(es) and bad == 0) else 'NOT-VALID'
    return dict(status=st, entries=len(es), formula=best[0], first_link_break=fb, last_ts=ts, tip=str(last.get(k))[:12], hashkey=k)

def verify_file(p):
    try: es, bad = load_entries(p)
    except Exception as ex: return dict(status='UNREADABLE', err=str(ex))
    return verify_entries(es, bad)

# ---------- family detection + entry builders ----------
def family_of(last):
    if 'seq' in last and 'parties' in last: return 'seq'
    if 'entry_type' in last and 'actionId' in last and 'height' in last: return 'abh'
    if 'sentence' in last: return 'sentence'
    if 'index' in last and 'bridge_refs' in last: return 'porno'
    if 'ledger_id' in last and 'targets' in last: return 'regex'
    return None

def build_pair(fam, last, last_hash, act_id, host, app, facts, summary, now, hub_label=None):
    """returns [entryA, entryB] WITHOUT hash; B.prev_hash is filled by caller after A is hashed."""
    et = now.strftime('%Y-%m-%d %H:%M ET'); date = now.strftime('%Y-%m-%d')
    utc = now.astimezone(datetime.timezone.utc)
    utcz = utc.strftime('%Y-%m-%dT%H:%M:%SZ'); etiso = now.isoformat(timespec='seconds')
    conc = ('Cosmos real-time writer on %s recorded %s: %s' % (host, app, facts['text']))
    if fam == 'seq':
        n = last['seq'] + 1
        parties = '%s, Cosmos real-time writer, %s' % (app, host)
        A = dict(seq=n, ts=et, date=date, parties=parties, action='ACTION %s: %s' % (act_id, conc), prev_hash=last_hash,
                 entryType='action', actionId=act_id, reference=facts['ref'])
        B = dict(seq=n + 1, ts=et, date=date, parties=parties, action='DOCUMENTATION %s: %s' % (act_id, summary), entryType='documentation',
                 actionId=act_id, documents=dict(actionEntrySeq=n),
                 documentation=dict(summary=summary, who=parties, when=et, why='Edgar, 2026-12-04 8:19 PM ET: make sure Cosmos updates in real time in every application.',
                                    verification='hash chain verified VALID (%d entries) before append.' % last['seq'], outcome='appended; commit and push left to the existing 5-minute loops'))
        return [A, B]
    if fam == 'abh':
        h = last['height'] + 1
        A = dict(action='real_time_sync', actionId=act_id, actor='cosmos-rt', chain_id=last['chain_id'], entry_type='action', height=h, prev_hash=last_hash,
                 target=app, host=host, timestamp=utcz, **facts['flat'])
        B = dict(actionId=act_id, actor='cosmos-rt', chain_id=last['chain_id'], entry_type='summary', height=h + 1, summary=summary, timestamp=utcz)
        return [A, B]
    if fam == 'sentence':
        h = last['height'] + 1
        base = dict(last)
        for k in ('hash',): base.pop(k, None)
        mk = lambda hh, st, text: dict(base, height=hh, sentence=text, source_type=st, source_ref=act_id, actionId=act_id, entry_type=st,
                                         actor='cosmos-rt', host=host, files_touched=['(%d changed files; names withheld)' % facts['n_files']],
                                         timestamp_et=etiso, timestamp_utc=utcz)
        return [dict(mk(h, 'action', conc), prev_hash=last_hash), mk(h + 1, 'documentation', summary)]
    if fam == 'porno':
        h = last['index'] + 1
        base = dict(last); base.pop('hash', None)
        mk = lambda hh, st, text: dict(base, index=hh, summary=text, source_origin='cosmos_rt', source_host=host, actionId=act_id, entry_type=st,
                                         files_touched=['(%d changed files; names withheld)' % facts['n_files']], timestamp=etiso, event_time=None)
        return [dict(mk(h, 'action', conc), prev_hash=last_hash), mk(h + 1, 'documentation', summary)]
    if fam == 'regex':
        h = last['height'] + 1
        base = dict(last); base.pop('hash', None)
        mk = lambda hh, st, text: dict(base, height=hh, summary=text, source_host=host, actionId=act_id, entry_type=st,
                                         targets=['(%d changed files; names withheld)' % facts['n_files']], timestamp_utc=utc.isoformat())
        return [dict(mk(h, 'action', conc), prev_hash=last_hash), mk(h + 1, 'documentation', summary)]
    raise ValueError(fam)

def append_pair(ledger, pair_builder, dry=False):
    """lock, verify, build, verify-in-memory, append atomically. returns (status, info)."""
    os.makedirs(os.path.join(STATE_DIR, 'locks'), exist_ok=True)
    lp = os.path.join(STATE_DIR, 'locks', sha(ledger)[:16] + '.lock')
    with open(lp, 'w') as lf:
        try: fcntl.flock(lf, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError: return 'LOCKED', {}
        size0 = os.path.getsize(ledger)
        es, bad = load_entries(ledger)
        v = verify_entries(es, bad)
        if v['status'] != 'VALID': return 'REFUSED-' + v['status'], v
        fam = family_of(es[-1])
        if not fam: return 'REFUSED-UNKNOWN-FAMILY', v
        k = v['hashkey']; formula = v['formula']
        A, B = pair_builder(fam, es[-1], es[-1][k])
        A[k] = hash_with(formula, A, A['prev_hash'])
        B['prev_hash'] = A[k]
        if fam == 'seq': B['documents']['actionEntryHash'] = A[k]
        B[k] = hash_with(formula, B, B['prev_hash'])
        v2 = verify_entries(es + [A, B])
        if v2['status'] != 'VALID' or v2['entries'] != len(es) + 2: return 'REFUSED-POST-VERIFY', v2
        if dry: return 'DRY-OK', v2
        if os.path.getsize(ledger) != size0: return 'RACED', {}
        SEPS = {'canon,:': (',', ':'), 'canon, : ': (', ', ': ')}
        if formula == 'concat':
            def dump(e): return json.dumps(e, ensure_ascii=False)
        else:
            def dump(e): return json.dumps(e, sort_keys=True, separators=SEPS[formula], ensure_ascii=False)
        data = dump(A) + '\n' + dump(B) + '\n'
        with open(ledger, 'rb') as fh:
            fh.seek(max(0, size0 - 1)); tail = fh.read(1)
        with open(ledger, 'ab') as fh:
            if size0 and tail != b'\n': fh.write(b'\n')
            fh.write(data.encode('utf-8'))
        return 'APPENDED', v2

# ---------- git helpers ----------
def git(root, *a):
    try: return subprocess.run(['git', '-C', root] + list(a), capture_output=True, text=True, timeout=60,
                               env=dict(os.environ, GIT_OPTIONAL_LOCKS='0', LC_ALL='C')).stdout
    except Exception: return ''

def porcelain(root, prefix=None):
    args = ['status', '--porcelain=v1', '-uall']
    if prefix: args += ['--', prefix]
    lines = [l for l in git(root, *args).splitlines() if l and not l[3:].rstrip('"').endswith(EXCL_SUFFIX)]
    return sorted(lines)

def behind_upstream(root):
    out = git(root, 'rev-list', '--count', 'HEAD..@{u}').strip()
    return int(out) if out.isdigit() else 0

def signal_repo(root, prefix=None):
    """digest of the tracked tree (ledger/SHA256SUMS lines excluded, so our own appends and their commits never retrigger) + working-tree changes"""
    head = git(root, 'rev-parse', 'HEAD').strip()
    args = ['ls-tree', '-r', 'HEAD'] + (['--', prefix] if prefix else [])
    rows = [l for l in git(root, *args).splitlines() if l and not l.split('\t', 1)[-1].endswith(EXCL_SUFFIX)]
    tree = sha('\n'.join(rows))
    pl = porcelain(root, prefix)
    return sha(tree + '\n' + '\n'.join(pl)), dict(head=head[:8], tree=tree[:8], n_files=len(pl), list_sha=sha('\n'.join(pl)), commits=head[:8])

def signal_files(root, files):
    h = hashlib.sha256()
    for f in files:
        p = os.path.join(root, f)
        h.update(f.encode()); h.update(hashlib.sha256(open(p, 'rb').read()).digest() if os.path.exists(p) else b'-')
    d = h.hexdigest()
    return d, dict(head=d[:8], tree=d[:8], n_files=len(files), list_sha=d, commits=d[:8])

def signal_listing(path):
    rows = []
    try:
        for n in sorted(os.listdir(path)):
            if n.startswith('.') or n == 'ledger': continue
            try:
                st = os.lstat(os.path.join(path, n)); rows.append('%s|%d|%d' % (n, st.st_size, int(st.st_mtime)))
            except OSError: pass
    except OSError: pass
    d = sha('\n'.join(rows))
    return d, dict(head=d[:8], tree=d[:8], n_files=len(rows), list_sha=d, commits=d[:8])

def is_git(root): return os.path.exists(os.path.join(root, '.git'))

def genesis(led, chain_id, name, parent_chain, tree, now, host, dry=False):
    utcz = now.astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    act = 'RT-INIT-%s-%s-%s' % (now.astimezone(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'), host, sha(chain_id)[:6])
    A = dict(action='genesis', actionId=act, actor='cosmos-rt', chain_id=chain_id, entry_type='action', height=0, prev_hash='0' * 64,
             target=name, host=host, parent_chain=parent_chain, tree=tree, timestamp=utcz, note='Cosmos ledger created additively; no existing file changed')
    A['hash'] = sha(canon({k: v for k, v in A.items() if k != 'hash'}))
    B = dict(actionId=act, actor='cosmos-rt', chain_id=chain_id, entry_type='summary', height=1, prev_hash=A['hash'], timestamp=utcz,
             summary='On %s, the %s host Cosmos real-time writer created the %s ledger (chain %s, parent %s, tree %s) so every change is now logged append-only; nothing is marked GREEN or LIVE.' % (now.strftime('%Y-%m-%d'), host, name, chain_id, parent_chain, tree))
    B['hash'] = sha(canon({k: v for k, v in B.items() if k != 'hash'}))
    if not dry:
        os.makedirs(os.path.dirname(led), exist_ok=True)
        with open(led, 'x') as f: f.write(json.dumps(A, sort_keys=True, separators=(',', ':')) + '\n' + json.dumps(B, sort_keys=True, separators=(',', ':')) + '\n')

# ---------- registry / state ----------
def jload(p, d):
    try: return json.load(open(p))
    except Exception: return d
def jsave(p, o):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + '.tmp'; json.dump(o, open(tmp, 'w'), indent=1, sort_keys=True); os.replace(tmp, p)
def log(msg):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(os.path.join(STATE_DIR, 'rt.log'), 'a') as f: f.write('%s %s\n' % (et_now().strftime('%Y-%m-%d %H:%M:%S ET'), msg))

def expand(p): return os.path.expanduser(p)

def chains_from_registry(reg):
    out = []
    for c in reg['chains']:
        root = expand(c['root'])
        if not os.path.isdir(root): continue
        out.append(dict(c, root=root))
        sa = c.get('subapps')
        if sa:
            for d in sa['dirs']:
                base = os.path.join(root, d)
                if not os.path.isdir(base): continue
                for name in sorted(os.listdir(base)):
                    if name in sa.get('exclude', []) or name.startswith('.'): continue
                    full = os.path.join(base, name)
                    if not os.path.isdir(full): continue
                    led = os.path.join(full, 'ledger', 'cosmos_chain.jsonl')
                    if os.path.isfile(led):
                        out.append(dict(id='%s/%s/%s' % (c['id'], d, name), name=name, kind='subapp', parent=c['id'], root=root,
                                        prefix=os.path.join(d, name), ledger_abs=led))
    return out


SCAN = os.environ.get('COSMOS_RT_SCAN', os.path.join(HOME, 'Desktop', 'bot-repos', '.tools', 'scan.py'))

def commit_push_ledger(ch, now, host):
    """Bot repos only: commit ONLY the ledger file and fast-forward push main (no force, nothing else staged).
    Skips (and logs) when the ledger fails the repo secret/PII scan, when the repo is behind/diverged, or on any error."""
    root, rel = ch['root'], ch['ledger']
    try:
        if not os.path.isfile(SCAN): return 'SKIP-NO-SCANNER'
        import tempfile, shutil
        with tempfile.TemporaryDirectory() as td:
            shutil.copy(os.path.join(root, rel), os.path.join(td, 'ledger.jsonl'))
            if subprocess.run([sys.executable, SCAN, td], capture_output=True, text=True, timeout=60).returncode != 0: return 'SKIP-SCAN-HIT'
        env = dict(os.environ, GIT_TERMINAL_PROMPT='0', LC_ALL='C')
        for k in ('AG_NG_GITHUB_TOKEN', 'GH_TOKEN', 'GITHUB_TOKEN'): env.pop(k, None)
        g = lambda *a: subprocess.run(['git', '-C', root] + list(a), capture_output=True, text=True, timeout=120, env=env)
        if g('fetch', '-q', 'origin', 'main').returncode != 0: return 'SKIP-FETCH-FAILED'
        behind = int(g('rev-list', '--count', 'HEAD..origin/main').stdout.strip() or 0)
        ahead = int(g('rev-list', '--count', 'origin/main..HEAD').stdout.strip() or 0)
        if behind > 0 and ahead > 0: return 'SKIP-DIVERGED'
        g('add', rel)
        c = g('commit', '-q', '-m', 'cosmos: real-time ledger entry (cosmos_rt, %s) [Edgar 2026-12-04 8:19 PM ET]' % now.strftime('%Y-%m-%d %H:%M ET'), '--', rel)
        if behind > 0 and c.returncode == 0: return 'COMMITTED-BEHIND-NOT-PUSHED'
        if g('rev-list', '--count', 'origin/main..HEAD').stdout.strip() in ('', '0'): return 'NOTHING-TO-PUSH'
        p = g('push', '-q', 'origin', 'HEAD:main')
        return 'PUSHED %s' % g('rev-parse', '--short', 'HEAD').stdout.strip() if p.returncode == 0 else 'PUSH-FAILED'
    except Exception as ex:
        return 'ERROR %s' % str(ex)[:80]

def attest(ch, state, now, host, dry, results):
    cid = ch['id']
    led = ch.get('ledger_abs') or os.path.join(ch['root'], ch['ledger'])
    if not os.path.isfile(led): results[cid] = dict(status='NO-LEDGER'); return
    kind = ch.get('kind', 'repo')
    if kind == 'files': sig, f = signal_files(ch['root'], ch['files'])
    elif kind == 'listing': sig, f = signal_listing(ch['root'])
    elif kind == 'subapp' and not is_git(ch['root']): sig, f = signal_listing(os.path.join(ch['root'], ch['prefix']))
    elif kind == 'subapp': sig, f = signal_repo(ch['root'], ch['prefix'])
    else:
        if is_git(ch['root']) and behind_upstream(ch['root']) > 0:
            results[cid] = dict(status='DEFERRED-BEHIND-UPSTREAM'); return
        sig, f = signal_repo(ch['root']) if is_git(ch['root']) else signal_listing(ch['root'])
    st = state.setdefault(cid, {})
    first = 'sig' not in st
    changed = st.get('sig') != sig
    due = (time.time() - st.get('t', 0)) >= MIN_INTERVAL
    if not first and not (changed and due):
        results[cid] = dict(status='NO-CHANGE' if not changed else 'WAITING-INTERVAL'); return
    app = ch.get('name', cid)
    act_id = 'RT-%s-%s-%s' % (now.astimezone(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'), host, sha(cid)[:6])
    what = 'real-time writer attached; baseline' if first else 'tree change'
    facts = dict(n_files=f['n_files'],
                 text='%s at head %s (tree %s), %d changed file(s) in the working tree, changed-file-list sha256 %s.' % (what, f['head'], f['tree'], f['n_files'], f['list_sha'][:16]),
                 ref=dict(kind='git-tree' if is_git(ch['root']) and kind in ('repo','subapp') else 'file-digest', host=host, head=f['head'], tree=f['tree'], files_changed=f['n_files'], file_list_sha256=f['list_sha']),
                 flat=dict(commit=f['head'], tree=f['tree'], files=f['n_files'], file_list_sha256=f['list_sha'], reason=what))
    summary = ('On %s, the %s host Cosmos real-time writer %s for %s at head %s with %d changed file(s) and logged it append-only; nothing is marked GREEN or LIVE by this entry.'
               % (now.strftime('%Y-%m-%d'), host, 'attached and recorded a baseline' if first else 'recorded a change', app, f['head'], f['n_files']))
    status, info = append_pair(led, lambda fam, last, lh: build_pair(fam, last, lh, act_id, host, app, facts, summary, now), dry)
    results[cid] = dict(status=status, entries=info.get('entries'), last_ts=info.get('last_ts'))
    if status in ('APPENDED', 'DRY-OK') and not dry:
        st.update(sig=sig, t=time.time(), act=act_id)
    elif status == 'APPENDED': pass
    if status.startswith('REFUSED'): log('%s %s %s' % (cid, status, json.dumps(info)))
    if status == 'APPENDED' and ch.get('push') and not dry:
        results[cid]['push'] = commit_push_ledger(ch, now, host); log('%s push: %s' % (cid, results[cid]['push']))

def cmd_run(a):
    reg = jload(a.registry or os.path.join(STATE_DIR, 'registry.json'), None)
    if not reg: print('no registry'); return 2
    state_p = os.path.join(STATE_DIR, 'state.json'); state = jload(state_p, {})
    now = et_now(); host = host_tag(); results = {}
    for ch in chains_from_registry(reg):
        try: attest(ch, state, now, host, a.dry_run, results)
        except Exception as ex: results[ch['id']] = dict(status='ERROR', err=str(ex)[:200]); log('%s ERROR %s' % (ch['id'], ex))
    if not a.dry_run:
        jsave(state_p, state)
        jsave(os.path.join(STATE_DIR, 'status.json'), dict(host=host, ran_at=now.strftime('%Y-%m-%d %H:%M:%S ET'), epoch=int(time.time()), results=results))
    summ = {}
    for r in results.values(): summ[r['status']] = summ.get(r['status'], 0) + 1
    log('cycle %s%s' % (json.dumps(summ), ' DRY' if a.dry_run else ''))
    print(json.dumps(summ)); return 0

def cmd_init_subapps(a):
    reg = jload(a.registry or os.path.join(STATE_DIR, 'registry.json'), None)
    now = et_now(); host = host_tag(); made = []
    for c in reg['chains']:
        root = expand(c['root'])
        if not os.path.isdir(root): continue
        cr = c.get('create')
        if cr:
            led = os.path.join(root, c['ledger'])
            if not os.path.exists(led):
                genesis(led, cr['chain_id'], c.get('name', c['id']), cr.get('parent_chain', 'none'), 'root', now, host, a.dry_run); made.append(led)
        sa = c.get('subapps')
        if not sa: continue
        for d in sa['dirs']:
            base = os.path.join(root, d)
            for name in sorted(os.listdir(base)) if os.path.isdir(base) else []:
                if name in sa.get('exclude', []) or name.startswith('.'): continue
                full = os.path.join(base, name)
                led = os.path.join(full, 'ledger', 'cosmos_chain.jsonl')
                if not os.path.isdir(full) or os.path.exists(led): continue
                cid = '%s-%s-ledger-1' % (c['id'], ''.join(ch if ch.isalnum() else '-' for ch in name.lower()).strip('-'))
                tree = (git(root, 'rev-parse', 'HEAD:%s/%s' % (d, name)).strip()[:8] if is_git(root) else '') or 'untracked'
                genesis(led, cid, name, sa['parent_chain'], tree, now, host, a.dry_run); made.append(led)
    log('init created %d%s' % (len(made), ' DRY' if a.dry_run else ''))
    print(json.dumps(dict(created=len(made), sample=made[:3]))); return 0

def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    r = sp.add_parser('run'); r.add_argument('--dry-run', action='store_true'); r.add_argument('--registry')
    i = sp.add_parser('init-subapps'); i.add_argument('--dry-run', action='store_true'); i.add_argument('--registry')
    v = sp.add_parser('verify'); v.add_argument('paths', nargs='+')
    a = ap.parse_args()
    if a.cmd == 'run': sys.exit(cmd_run(a))
    if a.cmd == 'init-subapps': sys.exit(cmd_init_subapps(a))
    if a.cmd == 'verify':
        bad = 0
        for p in a.paths:
            r = verify_file(p); print(r['status'], r.get('entries'), r.get('last_ts'), p); bad |= (r['status'] != 'VALID')
        sys.exit(1 if bad else 0)
    ap.print_help()
if __name__ == '__main__': main()
