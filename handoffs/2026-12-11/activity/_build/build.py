import re,os,hashlib,sys
A=os.path.expanduser('~/Desktop/GbotAR0/handoffs/2026-12-11/activity/')
bots=[('GbotC1','Co-Parenting Aide (private lane)'),('GbotE1','Email'),('GbotF1','Fotos'),('GbotL1','Latest'),('GbotM1','AGNG2'),('GbotQ1','Queue'),('GbotR1','REGEX'),('GbotS1','Status'),('GbotV1','Voice'),('GbotX1','Pornotheologist')]
src={b:open(A+b+'-activity-12h.md').read() for b,_ in bots}
status={'GbotC1':'STOPPED as of Dec 11 10:09 AM ET (nothing running, nothing queued)',
'GbotE1':'STOPPED as of Dec 11 ~10:06 AM ET (halted after boot-up item; file written ~10:12 AM)',
'GbotF1':'STOPPED as of Dec 11 10:06 AM ET (halted, waiting on Edgar)',
'GbotL1':'STOPPED as of Dec 11 10:10 AM ET (no subagents running)',
'GbotM1':'STOPPED as of Dec 11 10:10 AM ET (waiting on Edgar)',
'GbotQ1':'STOPPED as of Dec 11 10:10 AM ET (idle, read-only, no jobs or helpers)',
'GbotR1':'STOPPED as of Dec 11 10:10 AM ET (nothing running)',
'GbotS1':'STOPPED as of Dec 11 10:10 AM ET (halted, write-forward only)',
'GbotV1':'STOPPED as of Dec 11 10:10 AM ET (no posting or uploads; 7:48 AM "Stop gbot" not lifted)',
'GbotX1':'STOPPED as of Dec 11 10:10 AM ET (only the daily read-only X brief routine remains scheduled)'}
oneline={'GbotC1':'idle all window; wrote its handoff 9:58 AM; no sends',
'GbotE1':'idle overnight; read-only Gmail check ~10:02 AM; handoff ~10:05 AM',
'GbotF1':'daily family routine missed (7:41-7:49 AM RCA); screened 253 photos 10:00-10:05 AM',
'GbotL1':'nightly repo-sync ran 12:56 AM; test run of weekly hunt on box 10:00 AM',
'GbotM1':'no AGNG2 inputs; held public commit of handoffs; ledger verify 10:09 AM',
'GbotQ1':'idle until 7:15 AM; wrote handoff 10:00 AM; no queue changes',
'GbotR1':'idle overnight; read-only privacy scans of handoffs ~10:00-10:06 AM',
'GbotS1':'idle overnight; wrote boot-up board on box 10:00 AM',
'GbotV1':'Spotify uploads overnight (ledger 10:03 PM-1:17 AM), Apple feeds built and pushed 9:54-10:00 AM, queue staged 10:02 AM',
'GbotX1':'idle; daily X brief 9:30 AM; read-only audit of ledger ~10:02 AM'}

def strip_private(b,t):
    out=[]
    for ln in t.splitlines():
        if '[PRIVATE]' in ln: continue
        out.append(ln)
    return '\n'.join(out)+'\n'
def scrub(t):
    t=t.replace('receipt match for Papa Sancho','a receipt match')
    t=t.replace('waits on LFS billing','waits on a Git LFS plan limit')
    t=t.replace('December finance events','December calendar events')
    t=t.replace(' (family members)','').replace('notice: 4 posts removed for nudity, Nov 6–29','notice: 4 posts removed by the platform, Nov 6–29').replace('the ghp_ value','the token-looking value').replace('Co-Parenting, X and Latest originals','The private-lane, X and Latest originals')
    return t
def shared_section(b,name):
    h='## %s · %s\n\n'%(b,name if b!='GbotC1' else 'private lane')
    if b in('GbotC1','GbotF1'):
        return '## %s · %s\n\nSTATUS: %s\n\nprivate lane: status STOPPED, details in Edgar\'s iCloud copy (Edgar-bot-activity-2026-12-11.txt).\n'%(b,'private lane' if b=='GbotC1' else 'Fotos (private lane in this copy)',status[b])
    t=scrub(strip_private(b,src[b]))
    t=re.sub(r'^# .*\n','',t,count=1)
    # demote headings
    t=re.sub(r'^## ','### ',t,flags=re.M)
    return h+t

xcheck=open(A+'_build/xcheck.md').read()
relay=open(A+'_build/relay.md').read()
routines=open(A+'_build/routines.md').read()

table_hdr='| Bot | Status | Basis | Last real action in window |\n|---|---|---|---|\n'
def table(shared):
    rows=''
    for b,n in bots:
        nm=('GbotC1 (private lane)' if b=='GbotC1' else '%s %s'%(b,n)) if shared else '%s %s'%(b,n)
        one=oneline[b] if not(shared and b in('GbotC1','GbotF1')) else 'details withheld in shared copy'
        rows+='| %s | STOPPED | own file, %s | %s |\n'%(nm,status[b].split('as of ')[1].split(' (')[0],one)
    rows+='| GbotAR0 Relay | RUNNING | evidence 10:17 AM ET | routines enabled; Grok TUI for Life in Video started 10:10; stopped lanes reopened 10:15 for read-only help (see Relay section) |\n'
    return table_hdr+rows

hdr_common='''# Bot activity record, Dec 10 10:00 PM to Dec 11 10:10 AM ET (2026-12-11)
Compiled by GbotAR0 Relay (executor) at about %s ET on Dec 11, 2026. Version 2: only the Relay section and its status row changed from the version GbotR1 scanned (sha256 6a07b705...e76bd9).
Window: Dec 10 10:00 PM ET to Dec 11 10:10 AM ET. All times Eastern.
Sources: each lane's own activity file (Studio ~/Desktop/GbotAR0/handoffs/2026-12-11/activity/, sha256 verified by GbotQ1 in Q1-verify.txt at 10:11 AM ET), the lane handoff files, the voice-memo-bot git log and posting ledger, the GbotAR0 git log, GitHub API commit times, and the live state of the Edgars-Life-in-Video folder. Where nothing could be confirmed the text says "no evidence". Secrets are redacted. Nothing here is GREEN or LIVE.

## Status table (one line per bot)
%s
Note: at about 10:00 AM Relay told Edgar that Voice, Status and Queue were still running. Their own files, written 10:10 AM, now say STOPPED. The later, self-written status is used here.
'''
import datetime
now=datetime.datetime.now().strftime('%I:%M %p').lstrip('0')

def build(shared):
    s=hdr_common%(now,table(shared))
    s+='\n# Per-bot records\n\n'
    for b,n in bots:
        if shared:
            s+=shared_section(b,n)+'\n'
        else:
            s+='## %s · %s\n\n'%(b,n)
            t=src[b]; t=re.sub(r'^# .*\n','',t,count=1); t=re.sub(r'^## ','### ',t,flags=re.M)
            s+='STATUS (compiled): '+status[b]+'\n\n(Lane\'s own file verbatim, sha256 %s)\n\n'%hashlib.sha256(src[b].encode()).hexdigest()+t+'\n'
    s+='\n'+(scrub(relay) if shared else relay)+'\n'+routines+'\n'+xcheck+'\n'
    return s
open(A+'_build/FULL.body.txt','w').write(build(False))
open(A+'_build/SHARED.body.md','w').write(build(True))
print('ok')
