from pathlib import Path
from html import escape
out=Path('/workspace/scratch/4e6b8f10535a/AGNG_Tree3_Topology.svg')
a=[]
def add(s): a.append(s)
def rect(x,y,w,h,fill='#FFFFFF',stroke='#CFDADE',rx=16):
 add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
def text(x,y,t,size=23,weight=400,fill='#273E49',anchor='start'):
 add(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(t)}</text>')
def lines(x,y,ts,size=23,leading=32,**kw):
 for i,t in enumerate(ts):text(x,y+i*leading,t,size,**kw)
def path(d,both=False,color='#1E6881',arrow=True):
 markers=' marker-end="url(#arrow)"' if arrow else ''
 if both:markers+=' marker-start="url(#arrow)"'
 add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"{markers}/>')
add('<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="2300" viewBox="0 0 2000 2300" role="img" aria-labelledby="title desc">')
add('<title id="title">AGNG Tree(3) · A living archive of relations</title>')
add('<desc id="desc">A new editorial reading map in three branches: Relations, Claims, and Transformations and limits. The Relations panel preserves the attached source diagram’s five-node cyclic feedback graph, with possibility and discernment reciprocal, discernment and action reciprocal, action returning through trace to possibility and discernment, and another person’s response feeding trace. Three claim classes have distinct burdens and are not the three registers. State changes do not establish changes of relational grammar. Protected voids, generated questions, access gaps and non-exhaustion remain distinct. Tree(3) is an edition title, not a mathematical result. This diagram reports no engine, audit or publication status.</desc>')
add('<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#1E6881" stroke-width="1.5"/></marker></defs>')
rect(0,0,2000,2300,'#F3F6F6','#F3F6F6',0)
text(60,77,'AGNG Tree(3) · A living archive of relations',44,700,'#18313D')
text(62,126,'Editorial tree · feedback retained · interpretations, not physical mechanisms',25,400,'#52707D')
rect(838,156,324,48,'#E3ECEF','#A3BAC3',10)
text(1000,188,'Edition structure',23,700,'#315662','middle')
path('M1000 204 V225 M350 242 V225 H1650 V242 M1000 225 V242',color='#9AAFBA',arrow=False)
for x,label in [(80,'Relations'),(730,'Claims'),(1380,'Transformations and limits')]:
 rect(x,246,540,56,'#E8F0F2','#AAC1C9',12)
 text(x+270,283,label,25,700,'#1E6178','middle')
# RELATIONS: five nodes, six visible connectors, eight directed arcs.
rect(60,340,940,980)
text(94,393,'Relations',33,700,'#1E6178')
text(94,432,'Reciprocal correction; no compulsory ladder.',22,400,'#52707D')
for x,title,sub in [(108,'Possibility','para-real'),(412,'Discernment','mixed'),(716,'Act / consequence','real')]:
 rect(x,474,230,114,'#E7F1F6','#8CB0C0')
 if title=='Act / consequence':
  lines(x+115,508,['Act /','consequence'],22,27,weight=700,anchor='middle')
  text(x+115,568,sub,21,400,'#52707D','middle')
 else:
  text(x+115,519,title,25,700,'#273E49','middle')
  text(x+115,560,sub,22,400,'#52707D','middle')
path('M351 531 H399',both=True)
path('M655 531 H703',both=True)
rect(412,664,230,114,'#E7F3ED','#8DB9A7')
lines(527,707,['Trace / learning','return and revision'],21,33,weight=500,anchor='middle')
path('M831 588 V721 H655')
path('M399 721 H223 V601')
path('M527 651 V601')
text(668,638,'leaves a trace',18,400,'#52707D')
lines(114,804,['Learning revises possibility','and judgment.'],21,28,fill='#52707D')
rect(108,866,838,124,'#EFF4F6','#A6BBC4')
text(133,908,'Other-person response',26,700)
lines(133,946,['Refusal, need and testimony','can correct the proposal.'],22,30)
path('M527 853 V791')
rect(108,1038,838,119,'#F5F0E6','#C8BBA1')
lines(132,1077,['Situated body and environment · capacity · timing','Care and boundaries may require now, not yet, or no.'],21,39)
lines(96,1214,['Arrows preserve the source’s interpreted feedback.','The context band constrains the field; it adds no arrow.'],21,32,fill='#52707D')
text(96,1290,'Visual basis: SVG · Panel A',19,400,'#52707D')
# CLAIMS: no arrows / no entailment.
rect(1030,340,910,980)
text(1066,393,'Claims',33,700,'#1E6178')
text(1066,432,'These are not the three registers.',24,700,'#1E6178')
for y,title,question,detail in [
 (474,'Experience · phenomenological','What is encountered?',['Report the experience.','Universal value needs further support.']),
 (700,'Normative claim · ethical justification','What is defensible?',['Examine benefits, burdens and means.','Allow affected lives to correct the claim.']),
 (926,'Metaphysical claim · cosmological ground','What grounds existence?',['A further argument is required.','Suffering remains counterpressure.'])]:
 rect(1074,y,822,197,'#F7F9FA','#D1DDE1')
 text(1100,y+40,title,24,700)
 text(1100,y+86,question,27,700,'#1E6178')
 lines(1100,y+129,detail,22,34)
text(1074,1182,'No automatic inference between these claims.',24,700,'#315662')
lines(1074,1222,['A lived good does not by itself establish','a good cosmic ground.'],22,30,fill='#52707D')
text(1066,1290,'Visual basis: SVG · Panel B',19,400,'#52707D')
# TRANSFORMATIONS AND LIMITS.
rect(60,1350,1880,655)
text(94,1404,'Transformations and limits',33,700,'#1E6178')
text(94,1444,'Distinguish a changed state, a structural proposal, and the different kinds of unfinished knowledge.',22,400,'#52707D')
# left: transformation inquiry
rect(96,1480,830,403,'#F7F9FA','#CFDADE')
text(124,1522,'State change',27,700)
lines(124,1561,['Attention or comfort can change.','This does not establish a change of relational grammar.'],22,32)
path('M124 1614 H895',color='#D1DDE1',arrow=False)
text(124,1659,'Proposed grammar change',27,700)
lines(124,1698,['Which relations become possible?','Which conditions change?','What would count as identity being maintained?'],22,34)
text(124,1826,'No system invariant is established by this map.',22,700,'#526A76')
# right: four limits, no arrows
limits=[
 (960,1480,'Protected void',['A source preserves a limit.','Do not invent a controller','or hidden identity.'],'#F1ECF5'),
 (1448,1480,'Generated void',['Interpretation opens a question.','Its answer is not thereby','source-explicit.'],'#FCF3DF'),
 (960,1688,'Access gap',['Evidence is unavailable.','Reopening may resolve it.','It is not a sacred limit.'],'#EAF0F4'),
 (1448,1688,'Non-exhaustion ≠ secrecy',['An account does not exhaust','its referent. Consequential','claims still owe reasons','and evidence.'],'#E7F3ED')]
for x,y,title,ls,fill in limits:
 rect(x,y,452,195,fill,'#CCD8DD')
 text(x+22,y+41,title,22 if title.startswith('Non-exhaustion') else 25,700)
 lines(x+22,y+82,ls,20 if len(ls)>3 else 21,28 if len(ls)>3 else 31)
text(96,1930,'Unfinished knowledge has different causes; one kind must not be silently substituted for another.',22,500,'#315662')
text(96,1974,'Visual basis: SVG · Panels C–D',19,400,'#52707D')
# provenance
rect(60,2040,1880,184,'#E8EFF1','#B6C9D0')
text(90,2083,'New reading map; source graph is cyclic; Tree(3) is the edition title.',27,700,'#315662')
text(90,2123,'Three branches are an editorial regrouping of the source diagram’s four panels.',22)
text(90,2161,'Reading corpus: A3 = Three-Three · A3P = A Brush with the Ecosystem · C = Continued Reading',21)
text(90,2197,'SVG = attached AGNG_TOPOLOGY(2).svg. Exact relations above follow SVG; companion-text links belong to the archive.',20)
text(62,2270,'Generated for this edition · Source locators from earlier composites are not silently transferred to these attachments.',20,400,'#52707D')
add('</svg>')
out.write_text('\n'.join(a)+'\n',encoding='utf-8')
print(out)
