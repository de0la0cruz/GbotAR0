#!/usr/bin/env python3
import os, hashlib, subprocess, json
from datetime import datetime
from pathlib import Path

home = Path.home()
gb = home / 'Desktop/GbotAR0'
wt = home / 'Desktop/openai-codex-execution-prompt-ag-ng-2'

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return (r.stdout or '').rstrip(), (r.stderr or '').rstrip(), r.returncode

def sha16(p):
    p = Path(p)
    try:
        h = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        st = p.stat()
        return h, st.st_size, datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
    except Exception as e:
        return None, None, str(e)

def ls_newest(dirpath, n=12):
    p = Path(dirpath)
    if not p.exists():
        return ['MISSING ' + str(dirpath)]
    files = []
    try:
        ents = list(p.iterdir())
    except Exception as e:
        return ['ERR ' + str(dirpath) + ': ' + str(e)]
    for f in ents:
        if f.is_file():
            try:
                st = f.stat()
                files.append((st.st_mtime, str(f), st.st_size))
            except Exception:
                pass
    files.sort(reverse=True)
    out = []
    for mt, path, sz in files[:n]:
        out.append(datetime.fromtimestamp(mt).strftime('%Y-%m-%d %H:%M:%S') + ' ' + str(sz) + ' ' + path)
    return out or ['EMPTY']

print('=== HOST ===')
out, err, rc = sh("date '+%Y-%m-%d %H:%M:%S %Z'; hostname; scutil --get LocalHostName; scutil --get ComputerName; scutil --get HostName || true")
print(out)
if err:
    print('ERR', err)

print('\n=== RECEIPTS newest ===')
print('\n'.join(ls_newest(gb / 'receipts', 15)))
print('-- CAPP0-named --')
capp0 = []
rp = gb / 'receipts'
if rp.exists():
    for f in rp.rglob('*'):
        if f.is_file() and 'CAPP0' in f.name.upper():
            try:
                capp0.append((f.stat().st_mtime, str(f)))
            except Exception:
                pass
capp0.sort(reverse=True)
for mt, path in capp0[:8]:
    h,s,t = sha16(path)
    print(f'{t} sha16={h} size={s} {path}')

print('\n=== CAPSULE ===')
for base in [gb, wt]:
    p = base / 'state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json'
    if p.exists():
        h,s,t = sha16(p)
        print(f'path={p} mtime={t} size={s} sha16={h}')
        print(p.read_text()[:400])

print('\n=== IR messages newest ===')
for d in [gb/'state/ir/messages', wt/'state/ir/messages']:
    if d.exists():
        print(f'-- {d} --')
        print('\n'.join(ls_newest(d, 6)))

print('\n=== HOP FILES targeted ===')
names = ['FROM_GROK_BOT.txt', 'FROM_CURSOR.txt', 'FROM_GROK.txt']
hop_paths = []
for base in [gb, wt]:
    for name in names:
        for p in [base/'inbox-outbox'/name, base/'state/inbox-outbox'/name, base/name]:
            if p.exists():
                hop_paths.append(p)
        for d in [base/'inbox-outbox', base/'state']:
            if d.exists():
                for p in d.rglob(name):
                    try:
                        if len(p.relative_to(base).parts) <= 6:
                            hop_paths.append(p)
                    except Exception:
                        hop_paths.append(p)
seen=set()
for p in hop_paths:
    sp=str(p)
    if sp in seen: continue
    seen.add(sp)
    h,s,t = sha16(p)
    print(f'HOP {p} mtime={t} size={s} sha16={h}')

print('\n=== inbox-outbox newest ===')
for d in [gb/'inbox-outbox', wt/'inbox-outbox', gb/'state/inbox-outbox', wt/'state/inbox-outbox']:
    if d.exists():
        print(f'-- {d} --')
        print('\n'.join(ls_newest(d, 8)))

print('\n=== user-bridge find ===')
out, err, _ = sh("find ~/Desktop/GbotAR0 ~/Desktop/openai-codex-execution-prompt-ag-ng-2 -maxdepth 4 \\( -iname '*user-bridge*' -o -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' \\) 2>/dev/null | head -80")
print(out or '(none)')

print('\n=== state/bridge ===')
for d in [gb/'state/bridge', wt/'state/bridge']:
    if d.exists():
        print(f'-- {d} --')
        for f in sorted(d.iterdir()):
            if f.is_file():
                h,s,t = sha16(f)
                print(f'  {t} sha16={h} size={s} {f.name}')

print('\n=== WORKTREE ===')
out, _, _ = sh("git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 rev-parse --abbrev-ref HEAD && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 log -5 --format='%h %ci %s' && echo '---STATUS---' && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 status -sb && echo '---AHEAD---' && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 rev-list --left-right --count origin/cursor/agng3z-c0-g0-reoffer-claim-plan-8765...HEAD 2>/dev/null || true")
print(out)

print('\n=== Agentastic ===')
out, _, _ = sh("ps -p 659 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 659 not found'; pgrep -lf Agentastic | head -20")
print(out)
pj = home / 'Library/Application Support/Agentastic.dev/instances/primary.json'
h,s,t = sha16(pj)
print(f'primary.json mtime={t} size={s} sha16={h}')
if pj.exists():
    print(pj.read_text()[:400])

app = home / 'Library/Application Support/Agentastic.dev'
print('\n=== Agentastic app-support ===')
interesting = [app/'settings.json', app/'scheduler.sqlite', app/'agent-conversations.sqlite', app/'agent-conversations.sqlite-wal']
ws = list((app/'workspace-state').glob('*.plist')) if (app/'workspace-state').exists() else []
for p in interesting + ws[:4]:
    h,s,t = sha16(p)
    print(f'  {t} sha16={h} size={s} {p}')

print('\n=== WATCH_LATEST targeted ===')
cands = [
    wt/'.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json',
    gb/'state/G0/mc0-watch/WATCH_LATEST.v1.json',
]
for base in [wt/'.agng', gb/'state', wt/'outputs', home/'Desktop/AGNG2']:
    if base.exists():
        for p in base.rglob('WATCH_LATEST.v1.json'):
            try:
                if len(p.relative_to(base).parts) <= 6:
                    cands.append(p)
            except Exception:
                cands.append(p)
seen=set()
for p in cands:
    if not p.exists():
        continue
    sp=str(p)
    if sp in seen: continue
    seen.add(sp)
    h,s,t = sha16(p)
    print(f'  {t} sha16={h} size={s} {p}')
    try:
        print(p.read_text()[:900])
    except Exception as e:
        print(e)

print('\n=== produce_v6 ===')
out, _, _ = sh("pgrep -lf produce_v6 | head; ps -p 34971 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 34971 not found'")
print(out)
prod_cands = []
for base in [home/'Desktop/AGNG2', home/'Desktop/Aphorism Reel', gb, wt]:
    if not base.exists():
        continue
    for p in base.rglob('PRODUCTION.STATUS.v6.json'):
        try:
            if len(p.relative_to(base).parts) <= 6:
                prod_cands.append(p)
        except Exception:
            prod_cands.append(p)
seen=set()
for p in prod_cands:
    if not Path(p).exists():
        continue
    sp=str(p)
    if sp in seen: continue
    seen.add(sp)
    h,s,t = sha16(p)
    print(f'  {t} sha16={h} size={s} {p}')
    try:
        print(Path(p).read_text()[:900])
    except Exception as e:
        print(e)

print('\n=== paced processes / locks / ledger ===')
out, _, _ = sh("pgrep -lf 'agng_vid_paced|paced_run' | head -30 || true")
print('PROCS:')
print(out or '(none)')
out, _, _ = sh("ps -p 85800 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 85800 not found'")
print('SERIAL 85800:')
print(out)

session = home / 'Desktop/grokbot_publish_20261109'
ledger = home / 'Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261117.jsonl'
print('\n--- ledger ---')
if ledger.exists():
    h,s,t = sha16(ledger)
    lines = ledger.read_text().splitlines()
    print(f'mtime={t} size={s} sha16={h} lines={len(lines)} path={ledger}')
    print('TAIL5:')
    for line in lines[-5:]:
        print(line[:500])
else:
    print('MISSING', ledger)
    out,_,_ = sh('ls -lt ~/Desktop/AGNG2/AGNG\\ ENGAGEMENT/drafts/PUBLISH_LEDGER*.jsonl 2>/dev/null | head -8')
    print(out)

print('\n--- session lock / stopped / newest logs ---')
print(f'session exists={session.exists()} path={session}')
for name in ['DRIVER.lock', 'platforms_stopped', 'platforms_stopped.json', 'PLATFORMS.STOPPED.json']:
    p = session / name
    if p.exists():
        h,s,t = sha16(p)
        print(f'  {name}: mtime={t} size={s} sha16={h}')
        try:
            print(p.read_text()[:600])
        except Exception:
            pass
    else:
        print(f'  {name}: absent')

if session.exists():
    files=[]
    for f in session.iterdir():
        if f.is_file():
            try:
                st=f.stat()
                files.append((st.st_mtime, f, st.st_size))
            except Exception:
                pass
    files.sort(reverse=True)
    print('NEWEST session files:')
    for mt,f,sz in files[:15]:
        print('  ' + datetime.fromtimestamp(mt).strftime('%Y-%m-%d %H:%M:%S') + ' ' + str(sz) + ' ' + f.name)
    for dname in ['logs', 'log', 'runs', 'sessions']:
        d = session / dname
        if d.exists() and d.is_dir():
            print(f'-- {d} --')
            print('\n'.join(ls_newest(d, 10)))

out,_,_ = sh('find "$HOME/Desktop/grokbot_publish_20261109" "$HOME/Desktop/AGNG2" "$HOME/Desktop/GbotAR0" -maxdepth 4 \\( -name "DRIVER.lock" -o -name "platforms_stopped*" -o -name "LOCK_RELEASE*" \\) 2>/dev/null | head -40')
print('LOCK FIND:')
print(out or '(none)')

print('\n=== RUNNER.MAINTENANCE / privacy ===')
work = home / 'Desktop/Aphorism Reel/work'
for name in ['RUNNER.MAINTENANCE.json', 'PRIVACY.ACTIVATION.json', 'PRIVACY.REVIEW.json', 'PRIVACY.QUARANTINE.json', 'OWNER_CLEARANCE.json']:
    p = work / name
    if p.exists():
        h,s,t = sha16(p)
        print(f'  {name}: mtime={t} size={s} sha16={h}')
        if name in ('RUNNER.MAINTENANCE.json', 'PRIVACY.ACTIVATION.json'):
            print(p.read_text()[:500])
    else:
        print(f'  {name}: absent')

print('\n=== inbox LATEST ===')
for p in [gb/'state/inbox/LATEST.json', gb/'state/inbox/measure/LATEST.json']:
    if p.exists():
        h,s,t = sha16(p)
        print(f'  {p} mtime={t} size={s} sha16={h}')
        print(p.read_text()[:600])
    else:
        print(f'  MISSING {p}')

print('\n=== daycycle ===')
for p in [gb/'daycycle/handoff/LATEST.md', gb/'daycycle/archive/2026-11-16/HANDOFF.md', gb/'daycycle/archive/2026-11-17/HANDOFF.md']:
    if p.exists():
        h,s,t = sha16(p)
        print(f'  {p} mtime={t} size={s} sha16={h}')
    else:
        print(f'  MISSING {p}')
out,_,_ = sh('ls -lt ~/Desktop/GbotAR0/daycycle/archive 2>/dev/null | head -6')
print(out)

print('\n=== router receipts newest ===')
for d in [gb/'state/router/receipts', wt/'state/router/receipts']:
    if d.exists():
        print(f'-- {d} --')
        print('\n'.join(ls_newest(d, 8)))

print('\n=== DONE LOOK ===')
out,_,_ = sh("date '+%Y-%m-%d %H:%M:%S %Z'")
print('date:', out)
