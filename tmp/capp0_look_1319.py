#!/usr/bin/env python3
import os, hashlib, subprocess, json
from pathlib import Path
from datetime import datetime

home = Path.home()
print('LOOK_AT', datetime.now().strftime('%Y-%m-%d %H:%M:%S %Z'))
print('DATE', datetime.now().isoformat())

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return r.returncode, (r.stdout or '').strip(), (r.stderr or '').strip()

def sha16(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()[:16]

def stat_line(p):
    p = Path(os.path.expanduser(str(p)))
    if not p.exists():
        return 'MISSING ' + str(p)
    st = p.stat()
    mt = datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
    return '%s mtime=%s size=%s sha16=%s' % (p, mt, st.st_size, sha16(p))

print('=== HOST ===')
for cmd in [
    'date',
    'hostname',
    'scutil --get ComputerName',
    'scutil --get LocalHostName',
    'scutil --get HostName || true',
]:
    rc, out, err = sh(cmd)
    print(cmd, '=>', out or err or rc)

print('=== AGENTASTIC ===')
rc, out, err = sh('ps -p 659 -o pid=,lstart=,etime=,pcpu=,command=')
print('ps659', rc, out or 'not found')
pjson = home / 'Library/Application Support/Agentastic.dev/instances/primary.json'
print(stat_line(pjson))
if pjson.exists():
    print(pjson.read_text()[:400])
# recent app-support writes
rc, out, err = sh("ls -lt '" + str(home / 'Library/Application Support/Agentastic.dev') + "' 2>/dev/null | head -8")
print('app-support top:')
print(out[:800])

receipts = home / 'Desktop/GbotAR0/receipts'
print('=== RECEIPTS newest 15 ===')
if receipts.exists():
    files = sorted([p for p in receipts.iterdir() if p.is_file()], key=lambda p: p.stat().st_mtime, reverse=True)
    for p in files[:15]:
        st = p.stat()
        mt = datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
        print('%s %8d %s' % (mt, st.st_size, p.name))
    print('COUNT', len(files))
else:
    print('MISSING receipts dir')

print('=== CAPSULE ===')
for c in [
    home / 'Desktop/GbotAR0/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json',
    home / 'Desktop/openai-codex-execution-prompt-ag-ng-2/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json',
]:
    print(stat_line(c))
    if c.exists():
        print(c.read_text()[:400])

print('=== IR MESSAGES newest ===')
for base in [
    home / 'Desktop/GbotAR0/state/ir/messages',
    home / 'Desktop/openai-codex-execution-prompt-ag-ng-2/state/ir/messages',
]:
    print('DIR', base, 'exists', base.exists())
    if base.exists():
        files = sorted([p for p in base.iterdir() if p.is_file()], key=lambda p: p.stat().st_mtime, reverse=True)
        for p in files[:8]:
            st = p.stat()
            mt = datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            print('%s %8d %s' % (mt, st.st_size, p.name))

print('=== INBOX-OUTBOX ===')
for base in [home / 'Desktop/GbotAR0', home / 'Desktop/openai-codex-execution-prompt-ag-ng-2']:
    for rel in ['inbox-outbox', 'state/inbox-outbox']:
        d = base / rel
        if d.exists():
            files = sorted([p for p in d.iterdir() if p.is_file()], key=lambda p: p.stat().st_mtime, reverse=True)
            print('DIR', d, 'count', len(files))
            for p in files[:12]:
                st = p.stat()
                mt = datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                s = sha16(p) if st.st_size < 5000000 else 'big'
                print('%s %8d %s sha16=%s' % (mt, st.st_size, p.name, s))

print('=== USER-BRIDGE SEARCH ===')
cmd = 'find ' + str(home / 'Desktop/GbotAR0') + ' ' + str(home / 'Desktop/openai-codex-execution-prompt-ag-ng-2') + r" -maxdepth 5 \( -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' -o -iname '*user-bridge*' \) 2>/dev/null | head -40"
rc, out, err = sh(cmd)
print(out or '(none)')

print('=== WORKTREE ===')
wt = home / 'Desktop/openai-codex-execution-prompt-ag-ng-2'
if wt.exists():
    rc, out, err = sh('git -C ' + str(wt) + " rev-parse --abbrev-ref HEAD && git -C " + str(wt) + " log -3 --format='%h %ci %s' && echo '---STATUS---' && git -C " + str(wt) + ' status -sb')
    print(out)
    if err:
        print('giterr', err[:500])

print('=== DRIVER.LOCK + lock.sh ===')
sess = home / 'Desktop/grokbot_publish_20261109'
lock = sess / 'DRIVER.lock'
print(stat_line(lock))
if lock.exists():
    print(lock.read_text()[:800])
locksh = sess / 'lock.sh'
print('lock.sh', stat_line(locksh))
if (sess / 'lock.sh').exists():
    rc, out, err = sh("bash '" + str(sess / 'lock.sh') + "' status 2>&1 | head -20")
    print('lock.sh status =>', out or err)

print('=== SESSION newest ===')
if sess.exists():
    files = sorted([p for p in sess.iterdir() if p.is_file()], key=lambda p: p.stat().st_mtime, reverse=True)
    print('SESSION top-level files', len(files))
    for p in files[:15]:
        st = p.stat()
        mt = datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
        print('%s %8d %s' % (mt, st.st_size, p.name))
    for name in ['agng_vid_paced_run.log', 'agng_vid_paced_run.stdout.log']:
        print('LOG', stat_line(sess / name))

print('=== LEDGER ===')
for name in ['PUBLISH_LEDGER.20261118.jsonl', 'PUBLISH_LEDGER.20261117.jsonl']:
    ledger = home / 'Desktop/AGNG2/AGNG ENGAGEMENT/drafts' / name
    print(stat_line(ledger))
    if ledger.exists():
        lines = ledger.read_text(errors='replace').splitlines()
        print('LEDGER_LINES', name, len(lines))
        print('LEDGER_TAIL_START', name)
        for line in lines[-10:]:
            print(line[:600])
        print('LEDGER_TAIL_END', name)

print('=== PRODUCE ===')
rc, out, err = sh("ps -p 34971 -o pid=,lstart=,etime=,pcpu=,command= || echo 'pid 34971 not found'")
print(out)
rc, out, err = sh('find ' + str(home / 'Desktop') + " -maxdepth 6 -name 'PRODUCTION.STATUS.v6.json' 2>/dev/null")
print('produce_find')
print(out)
if out:
    for line in out.splitlines():
        print(stat_line(line))
        p = Path(line)
        if p.exists() and p.stat().st_size < 4000:
            print(p.read_text()[:1200])

print('=== INBOX LATEST / state glance ===')
for cand in [
    home / 'Desktop/GbotAR0/inbox/LATEST.json',
    home / 'Desktop/GbotAR0/state/inbox/LATEST.json',
    home / 'Desktop/openai-codex-execution-prompt-ag-ng-2/inbox/LATEST.json',
    home / 'Desktop/openai-codex-execution-prompt-ag-ng-2/state/inbox/LATEST.json',
]:
    if cand.exists():
        print(stat_line(cand))

print('=== WATCH_LATEST ===')
rc, out, err = sh('find ' + str(home / 'Desktop/openai-codex-execution-prompt-ag-ng-2') + ' ' + str(home / 'Desktop/GbotAR0') + ' ' + str(home / 'Desktop/AGNG2') + " -maxdepth 6 -name 'WATCH_LATEST.v1.json' 2>/dev/null")
print(out or '(none)')
if out:
    for line in out.splitlines()[:6]:
        print(stat_line(line))
        p = Path(line)
        if p.exists() and p.stat().st_size < 4000:
            print(p.read_text()[:1500])

print('=== PACED PROCESSES ===')
rc, out, err = sh("pgrep -lf 'agng_vid_paced|agng-eng-video|agng_eng' | head -20")
print(out or '(no paced procs)')
rc, out, err = sh("ps aux | egrep -i 'agng_vid_paced|DRIVER.lock|lock.sh' | egrep -v egrep | head -15")
print(out or '(none)')

print('=== DAYCYCLE ===')
for p in [
    home / 'Desktop/GbotAR0/daycycle/handoff/LATEST.md',
    home / 'Desktop/GbotAR0/daycycle/archive/2026-11-17/HANDOFF.md',
    home / 'Desktop/GbotAR0/daycycle/archive/2026-11-17/CLOSE_RECEIPT.json',
]:
    print(stat_line(p))
rc, out, err = sh("ls -1d '" + str(home / 'Desktop/GbotAR0/daycycle/archive') + "'/2026-11-* 2>/dev/null")
print('archives', out)

print('=== SPARK ===')
# find resume dir and pause file
rc, out, err = sh("ls -ld " + str(home / 'Desktop') + "/AGNG*Spark* " + str(home / 'Desktop') + "/AGNG2/*Spark* " + str(home / 'Desktop') + "/Aphorism\\ Reel/work/SPARK.POSTER.PAUSE.json 2>/dev/null; find '" + str(home / 'Desktop') + "' -maxdepth 3 -iname '*Spark*RESUME*' -o -iname 'SPARK.POSTER.PAUSE.json' 2>/dev/null | head")
print(out)
pause = home / 'Desktop/Aphorism Reel/work/SPARK.POSTER.PAUSE.json'
print('PAUSE', stat_line(pause))
# newest under typical spark resume
rc, out, err = sh("find '" + str(home / 'Desktop') + "' -maxdepth 4 -type d -iname '*Spark*RESUME*' 2>/dev/null | head")
print('spark dirs', out)
if out:
    for d in out.splitlines()[:2]:
        rc2, out2, err2 = sh("find '" + d + "' -type f -newer '" + d + "' ! -name '.' 2>/dev/null | wc -l; ls -lt '" + d + "' | head -5")
        # newest files
        rc3, out3, err3 = sh("find '" + d + "' -type f -print0 2>/dev/null | xargs -0 stat -f '%m %N' 2>/dev/null | sort -nr | head -5")
        print('dir', d)
        print(out3 or out2)

print('=== ROUTER RECEIPTS ===')
for base in [
    home / 'Desktop/GbotAR0/state/router/receipts',
    home / 'Desktop/openai-codex-execution-prompt-ag-ng-2/state/router/receipts',
]:
    if base.exists():
        files = sorted([p for p in base.iterdir() if p.is_file()], key=lambda p: p.stat().st_mtime, reverse=True)
        print('DIR', base, 'count', len(files))
        for p in files[:8]:
            st = p.stat()
            mt = datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            print('%s %8d %s' % (mt, st.st_size, p.name))

print('=== OWNER ORDER / PRIVACY ===')
work = home / 'Desktop/Aphorism Reel/work'
for name in ['OWNER_ORDER.20261110T1642.json', 'RUNNER.MAINTENANCE.json', 'PRIVACY.ACTIVATION.json', 'OWNER_CLEARANCE.json']:
    print(stat_line(work / name))

print('=== ELIGIBLE (if a helper exists) ===')
# try common eligible count files
rc, out, err = sh("ls -lt '" + str(home / 'Desktop/AGNG2/AGNG ENGAGEMENT') + "'/drafts/*eligib* '" + str(sess) + "'/*eligib* 2>/dev/null | head")
print(out or '(no eligible files at first glance)')

print('LOOK_DONE')
