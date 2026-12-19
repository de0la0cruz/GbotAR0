# Portable build checks. Install test dependencies listed in requirements-test.txt.
from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json,re,urllib.parse,xml.etree.ElementTree as ET,hashlib
R=Path(__file__).resolve().parents[1];P=R/'preview';T=R/'theme'
checks=[]
def check(name,condition,detail=''):
 checks.append({'test':name,'passed':bool(condition),'detail':detail})
 if not condition:print('FAIL',name,detail)

posts=json.loads((R/'content/posts.json').read_text())
check('Six draft journal posts',len(posts)==6 and all(p['status']=='draft' for p in posts))
# All internal static links resolve under the packaged preview directory.
htmls=list(P.rglob('*.html'));broken=[]
for f in htmls:
 soup=BeautifulSoup(f.read_text(),'html.parser')
 check('Heading and title: '+str(f.relative_to(P)),bool(soup.title and soup.find('h1')))
 check('Staging noindex: '+str(f.relative_to(P)),bool(soup.find('meta',attrs={'name':'robots','content':'noindex,nofollow'})))
 for a in soup.select('[href]'):
  url=a.get('href','');u=urllib.parse.urlparse(url)
  if not u.scheme and u.path:
   q=(f.parent/urllib.parse.unquote(u.path)).resolve()
   if not q.exists() or not q.is_relative_to(P.resolve()):broken.append({'file':str(f),'link':url})
 check('No remote execution assets: '+str(f.relative_to(P)),not soup.select('script[src],iframe,form[action]'))
check('All local page links resolve',not broken,json.dumps(broken))
rss=ET.parse(P/'feed.xml').getroot();check('RSS 2.0 with six entries',rss.tag=='rss' and len(rss.findall('./channel/item'))==6)
atom=ET.parse(P/'feed.atom').getroot();check('Atom feed with six entries',len(atom.findall('{http://www.w3.org/2005/Atom}entry'))==6)
fixture=json.loads((R/'tests/source_excerpts.json').read_text())
check('All source excerpts match selected frozen witness',all(p['quote']==fixture.get(p['locator']) for p in posts))
check('No art invented',json.loads((R/'content/PRODUCTS_TO_COMPLETE.json').read_text())['products']==[])
check('No payment collection in preview','name="card"' not in (P/'art.html').read_text() and '<form' not in (P/'art.html').read_text())

# Bounded structure checks, not a substitute for official Shopify Theme Check.
for f in T.rglob('*.json'):
 try:json.loads(f.read_text());ok=True
 except:ok=False
 check('JSON parses: '+str(f.relative_to(T)),ok)
for f in (T/'templates').glob('*.json'):
 d=json.loads(f.read_text());check('Section references: '+f.name,all((T/'sections'/(s['type']+'.liquid')).exists() for s in d.get('sections',{}).values()))
opens={'if':'endif','unless':'endunless','for':'endfor','form':'endform','paginate':'endpaginate','capture':'endcapture','schema':'endschema','case':'endcase','comment':'endcomment','raw':'endraw','style':'endstyle','javascript':'endjavascript','stylesheet':'endstylesheet'}
for f in T.rglob('*.liquid'):
 text=f.read_text();stack=[];errs=[]
 for token in re.findall(r'{%[-]?\s*(.*?)\s*[-]?%}',text,re.S):
  cmd=token.strip().split()[0]
  if cmd in opens:stack.append(opens[cmd])
  elif cmd.startswith('end'):
   if not stack or stack.pop()!=cmd:errs.append(cmd)
 check('Liquid block balance: '+str(f.relative_to(T)),not stack and not errs)
 for m in re.finditer(r"{%\s*render\s+'([^']+)'",text):check('Snippet exists '+m.group(1),(T/'snippets'/(m.group(1)+'.liquid')).exists())
 for m in re.finditer(r'{% schema %}(.*?){% endschema %}',text,re.S):
  d=json.loads(m.group(1));check('Section schema '+f.name,len(d['name'])<=25 and isinstance(d.get('settings'),list))
check('Commerce disabled by default',not json.loads((T/'config/settings_data.json').read_text())['current']['enable_sales'])
check('Shopify native product form',"{% form 'product', product" in (T/'sections/main-product.liquid').read_text())
check('Shopify native contact form',"{% form 'contact'" in (T/'sections/main-contact.liquid').read_text())
check('Shopify native Atom link',"append: '.atom'" in (T/'layout/theme.liquid').read_text())
check('No invented wallet addresses',not any('0x'+'0'*40 in f.read_text() for f in T.rglob('*') if f.is_file()))

browser_checks=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1024},device_scale_factor=1)
 errors=[];requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda req:requests.append(req.url))
 try:
  page.goto((P/'index.html').as_uri(),timeout=6000)
  nav='native file navigation available'
 except Exception as e:nav='blocked: '+str(e).splitlines()[0]
 page.close()
 page=b.new_page(viewport={'width':1440,'height':1024},device_scale_factor=1)
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda req:requests.append(req.url))
 page.set_content((P/'index.html').read_text(),wait_until='load')
 check('Browser main title',page.title()=='Journal — Edgar de la Cruz')
 check('Browser home content','The work can end.' in page.locator('h2').first.inner_text())
 check('Desktop no horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
 page.screenshot(path=str(R/'tests/desktop.png'),full_page=False)
 page.set_content((P/'archive.html').read_text(),wait_until='load')
 check('Archive initial count',page.locator('[data-entry]:visible').count()==6)
 page.locator('[data-post-search]').fill('physics')
 check('Archive search filters title',page.locator('[data-entry]:visible').count()==1 and 'physics' in page.locator('[data-entry]:visible').inner_text().lower())
 page.locator('[data-post-search]').fill('ThisDoesNotExist738')
 check('Search no-results state',page.locator('[data-no-results]').is_visible() and page.locator('[data-entry]:visible').count()==0)
 page.locator('[data-post-search]').fill('')
 check('Search reset restores entries',page.locator('[data-entry]:visible').count()==6)
 page.locator('[data-post-search]').fill('<img src=x onerror=alert(1)>')
 check('Search input treated as text',page.locator('img').count()==0)
 page.set_content((P/'subscribe.html').read_text(),wait_until='load')
 page.locator('[data-copy-feed]').click()
 page.wait_for_timeout(150)
 check('RSS clipboard unavailable handled',page.locator('[data-copy-status]').inner_text() in ['Select and copy the feed address above.','Feed address copied.'])
 page.set_content((P/'art.html').read_text(),wait_until='load')
 check('Art page no fake checkout',page.locator('button').count()==0 and 'Not for sale. Yet.' in page.content())
 mobile=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
 mobile.set_content((P/'index.html').read_text(),wait_until='load')
 check('Mobile no horizontal overflow',mobile.evaluate('document.documentElement.scrollWidth <= innerWidth'))
 check('Mobile navigation visible',mobile.locator('nav a').count()==5 and all(mobile.locator('nav a').nth(i).is_visible() for i in range(5)))
 mobile.screenshot(path=str(R/'tests/mobile.png'),full_page=False)
 for f in htmls:
  page.set_content(f.read_text(),wait_until='load')
 check('No JavaScript page errors',not errors,json.dumps(errors))
 check('No external requests during preview interactions',not any(u.startswith('http') for u in requests),json.dumps(requests))
 b.close()

report={'scope':'Static preview and bounded custom theme structure checks. No Shopify runtime, real checkout, payment activation, domain ownership, DNS, or production deployment tested.','browser_mode':'Unmodified self-contained HTML loaded with set_content in native Chromium. No JS/crypto substitutions. Normal file navigation was attempted; result below.','navigation_result':nav,'official_shopify_theme_check':'Not run: package registry unavailable. These checks are not the official linter.','counts':{'passed':sum(x['passed'] for x in checks),'failed':sum(not x['passed'] for x in checks)},'checks':checks}
(R/'tests'/'TEST_RESULTS.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:report[k] for k in ['counts','navigation_result','scope']},indent=2))
assert report['counts']['failed']==0
