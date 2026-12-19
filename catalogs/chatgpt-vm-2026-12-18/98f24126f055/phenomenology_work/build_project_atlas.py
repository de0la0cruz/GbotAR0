from pathlib import Path
from html import escape

OUT = Path('/workspace/scratch/98f24126f055/phenomenology_output')
OUT.mkdir(exist_ok=True)
W = H = 2400
ink='#183340'; muted='#4d6370'; teal='#087f83'; gold='#a87825'
paper='#f2f1e9'; panel='#ffffff'; border='#d3dedc'; blue='#eaf3f5'
s=[]
s.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>AGNG project atlas — distinct planes and answerable return</title>
<desc>New generated semantic reconstruction from three supplied attachments. Six panels separate lived dynamics, three claim burdens, scales of transformation, ethical commitments, kinds of incompletion, and documentary correspondence. This is not a formal proof or a claim that the entire source corpus has been recovered.</desc>
<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M0 0 L9 5 L0 10 Z" fill="{teal}"/></marker></defs>
<rect width="2400" height="2400" fill="{paper}"/>
<g font-family="DejaVu Sans, sans-serif" fill="{ink}">''')

def rect(x,y,w,h,fill=panel,stroke=border,r=16,dash=None):
    da=f' stroke-dasharray="{dash}"' if dash else ''
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"{da}/>')

def text(x,y,lines,size=25,weight=400,color=ink,leading=None,anchor='start'):
    if isinstance(lines,str): lines=[lines]
    leading = leading or round(size*1.4)
    for i,t in enumerate(lines):
        s.append(f'<text x="{x}" y="{y+i*leading}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(t)}</text>')

def path(d,arrow=False,both=False,dash=None,color=teal,width=3):
    tail=' marker-end="url(#arrow)"' if arrow or both else ''
    if both: tail+=' marker-start="url(#arrow)"'
    if dash: tail+=f' stroke-dasharray="{dash}"'
    s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{tail}/>')

def boxtext(x,y,w,h,title,body=None,fill=blue,title_size=25):
    rect(x,y,w,h,fill=fill)
    text(x+w/2,y+36,title,size=title_size,weight=650,anchor='middle')
    if body: text(x+w/2,y+71,body,size=22,color=muted,anchor='middle',leading=29)

def begin(x,y,letter,title,subtitle):
    rect(x,y,1110,660)
    text(x+32,y+45,letter,23,700,teal)
    text(x+78,y+45,title,32,700)
    text(x+32,y+82,subtitle,23,400,muted)

def cite(x,y,value):
    path(f'M{x+32} {y+606} H{x+1078}',color=border,width=2)
    text(x+32,y+638,value,21,400,muted)

text(72,82,'AGNG  /  The living field and its answerable forms',52,700)
text(74,128,'New generated reconstruction · semantic topology · no formal proof',27,400,teal)
text(74,172,'Keep lived process, claim burden, structural change and documentary status on distinct planes.',25,400,muted)

# A — functional registers inside an embodied, social field.
x,y=72,210
begin(x,y,'A','Lived field and recursive return','A situated process; the registers are functions, not substances.')
rect(x+32,y+108,1046,93,fill='#f4f7f2')
text(x+54,y+144,'BODY · ENVIRONMENT · OTHERS · INSTITUTIONS',24,700,teal)
text(x+54,y+179,'Warmth, fatigue, invitation, memory and obligation shape access.',24,400,muted)
spec=[(32,185,'Salience','what appears'),(263,230,'Possibility','para-real'),(539,247,'Discernment','mixed'),(832,246,'Act / withhold','real consequence')]
for dx,w,ti,bo in spec: boxtext(x+dx,y+260,w,100,ti,bo)
path(f'M{x+124} {y+202} V{y+252}',arrow=True)
path(f'M{x+221} {y+310} H{x+255}',arrow=True)
path(f'M{x+503} {y+310} H{x+529}',both=True)
path(f'M{x+796} {y+310} H{x+822}',both=True)
path(f'M{x+955} {y+363} V{y+414} H{x+378} V{y+368}',arrow=True)
text(x+654,y+451,'consequence · trace · refusal · lesson',24,600,teal,anchor='middle')
text(x+34,y+501,['Return can revise orientation or deepen fixation.','Discernment may permit, change, postpone or refuse.','A trace does not promise progress or redeem a wound.'],24,400,muted,leading=32)
cite(x,y,'S1 LF17–33, 52–78, 224–246 · Generated process model')

# B — burden of justification is independent of register.
x,y=1218,210
begin(x,y,'B','Three burdens, a separate axis','One situation can involve all three; no burden proves the next.')
for yy,tag,title,lines in [
    (115,'EXPERIENCE','What is lived?',['Relief, nourishment, beauty, sufficiency.','A felt good can remain ethically questionable.']),
    (245,'NORMATIVE','What is defensible?',['Reasons, means and consequences for affected beings.','Justification does not establish a cosmic ground.']),
    (375,'COSMOLOGICAL','What, if anything, grounds value?',['Being, intelligibility, source, God / Good.','The stronger metaphysical crossing remains conditional.'])]:
    rect(x+32,y+yy,1046,112,fill='#f4f7f2')
    text(x+51,y+yy+32,tag,20,700,teal)
    text(x+283,y+yy+32,title,25,650)
    text(x+283,y+yy+67,lines,23,400,muted,leading=30)
text(x+34,y+540,['A normative judgment can assess a possible act.','A cosmological hypothesis can enter mixed discernment.'],24,400,muted,leading=33)
cite(x,y,'S1 LF232–234, 6163–6166, 6323–6326 · No one-to-one mapping')

# C — typology of changes, with open identity question.
x,y=72,900
begin(x,y,'C','What kind of change occurred?','Changes in a field do not all transform its relational grammar.')
for yy,tag,title,example in [
    (116,'01','STATE','The body becomes warmer.'),
    (195,'02','ATTENTION','The jacket becomes salient as past labor.'),
    (274,'03','RELATION','A refusal changes the next interaction.'),
    (353,'04','GRAMMAR','Possible kinds of relation or passage change.')]:
    rect(x+32,y+yy,1046,65,fill='#f4f7f2',r=10)
    text(x+53,y+yy+41,tag,22,700,teal)
    text(x+108,y+yy+41,title,24,700)
    text(x+330,y+yy+41,example,24,400,muted)
rect(x+32,y+448,1046,127,fill='#fcf7e9',stroke='#dbc99f',dash='7 6')
text(x+53,y+483,'OPEN: what persists through a structural change?',25,650,gold)
text(x+53,y+521,['Specify domain, admissible transformations and identity criteria.','A stable name is insufficient; the time-rupture question remains open.'],23,400,muted,leading=31)
cite(x,y,'S1 LF34–51, 250–262, 6824–6830 · Analytical distinctions')

# D — six positive commitments, not an exhaustive metric.
x,y=1218,900
begin(x,y,'D','Practical goodness: six commitments','Positive, finite goods; cosmological grounding is optional.')
cards=[
    ('Finite goods','Rest, nourishment, learning, delight.'),
    ('Affected standing','Those bearing an act can answer.'),
    ('Non-possession','A gift leaves another’s future open.'),
    ('Register feedback','Consequence can correct intention.'),
    ('Proportion and repair','Attend to timing, capacity and loss.'),
    ('Reserve with reasons','Do not exhaust; disclose grounds.')]
for i,(ti,bo) in enumerate(cards):
    dx=32+(i%2)*534; yy=122+(i//2)*135
    rect(x+dx,y+yy,512,109,fill=blue)
    text(x+dx+22,y+yy+38,ti,26,650,teal)
    text(x+dx+22,y+yy+80,bo,22,400,muted)
text(x+34,y+552,'Enabling must still answer for harm, coercion and hidden burdens.',24,400,muted)
cite(x,y,'S1 LF6144–6166, 6280–6350, 6816–6822 · Generated ethical account')

# E — distinctions between kinds of incompletion.
x,y=72,1590
begin(x,y,'E','Four kinds of incompletion','Keep the source’s restraint distinct from new questions and gaps.')
items=[
    ('PROTECTED VOID',['A source-preserved nonresolution.','AGNG4 E04 and E26.']),
    ('GENERATED OPENING',['A question introduced by interpretation.','AGNG4 E24 and E42; later proposals.']),
    ('APORIA',['Reasons or goods remain in conflict.','Finite care, suffering, refusal, remainder.']),
    ('ACCESS GAP',['Evidence is absent or not authenticated.','Missing witnesses are not sacred silence.'])]
for i,(ti,bo) in enumerate(items):
    dx=32+(i%2)*534; yy=115+(i//2)*139
    rect(x+dx,y+yy,512,117,fill='#f4f7f2')
    text(x+dx+20,y+yy+33,ti,23,700,teal)
    text(x+dx+20,y+yy+69,bo,22,400,muted,leading=29)
rect(x+32,y+417,1046,161,fill='#fcf7e9',stroke='#dbc99f')
text(x+52,y+452,'E04: “not necessarily” is not “necessarily not.”',26,650,gold)
text(x+52,y+490,['E26: the Fifth is not a controller or source of evidence.','Reserve prevents total replacement; it does not license secrecy.','The stronger Good / God relation remains an open question.'],23,400,muted,leading=31)
cite(x,y,'S1 LF5015–5021, 6158, 6240–6246, 6832–6854 · Distinct statuses')

# F — documentary layers. Dashed arrows mean checked correspondence, not origin.
x,y=1218,1590
begin(x,y,'F','Three supplied documentary planes','Verified correspondence does not prove origin or independence.')
for yy,key,ti,bo in [
    (116,'S2','Composite carrier','Voices, editions, indices, repetitions and prior handoffs.'),
    (261,'S1','Synthesis + reading register','Interpretation, selected quotations, crosswalk and handoff.'),
    (406,'S3','Selected visual projection','A diagram emphasizes some relations and omits others.')]:
    rect(x+32,y+yy,1046,91,fill=blue)
    text(x+59,y+yy+39,key,28,700,teal)
    text(x+133,y+yy+34,ti,26,650)
    text(x+133,y+yy+69,bo,23,400,muted)
path(f'M{x+82} {y+210} V{y+253}',arrow=True,dash='6 5')
text(x+131,y+241,'Current S2 matches S1’s recorded source fingerprint',21,400,teal)
path(f'M{x+82} {y+355} V{y+398}',arrow=True,dash='6 5')
text(x+131,y+386,'S3’s eight cited windows resolve to current S2',21,400,teal)
text(x+34,y+545,['A corpus claim is not a current check; repeated words are not','independent corroboration. Historical locators need their carrier.'],23,400,muted,leading=31)
cite(x,y,'S1 LF159–163, 569–571 · S2 LF1802–1817, 2524–2533')

text(73,2299,'SOURCE LEGEND',20,700,teal)
text(320,2299,'S1  • AntiGod__NotGod •.txt     S2  AGNG(2).txt     S3  AGNG_TOPOLOGY(1).svg',23,400,ink)
text(73,2340,'LF citations refer to physical lines in the current attachments. Panel relations are generated interpretation unless marked as correspondence.',22,400,muted)
text(73,2374,'This selected atlas accompanies the full relation tables, source inventory, void ledger and reading coverage in the report.',22,400,muted)
s.append('</g></svg>')
(OUT/'AGNG_PROJECT_ATLAS.svg').write_text('\n'.join(s),encoding='utf-8')
print(OUT/'AGNG_PROJECT_ATLAS.svg')
