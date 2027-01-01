from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser
import collections, json, re, sys, xml.etree.ElementTree as ET
base=Path(sys.argv[1])
root=Path(sys.argv[2])
origin='https://sessions.haoapps.tech'
def mapped(r):return (root/r.strip('/')/'index.html')
def sitemap(p):return set(x.text for x in ET.parse(p/'sitemap.xml').getroot().iter() if x.tag.endswith('}loc'))
old,new=sitemap(base),sitemap(root)
assert not old-new,old-new
paths=new-old;assert len(paths)==624,len(paths)
assert all('/worksheets/' in p for p in paths),paths
d=json.load(open(root/'worksheet-data.json'))
class P(HTMLParser):
 def __init__(self): super().__init__();self.alt={};self.links=[];self.canon=[];self.forms=0
 def handle_starttag(self,t,p):
  a=dict(p)
  if t=='link' and a.get('rel')=='canonical':self.canon.append(a['href'])
  if t=='link' and a.get('rel')=='alternate':self.alt[a['hreflang']]=a['href']
  if t in ('a','link','script','img'):
   v=a.get('href') or a.get('src')
   if v:self.links.append(v)
  if t=='form':self.forms+=1
pages={}
for u in paths:
 f=mapped(urlsplit(u).path);s=f.read_text();p=P();p.feed(s)
 assert p.canon==[u],(u,p.canon)
 assert len(p.alt)==25 and set(p.alt.values())<=paths,(u,p.alt)
 assert 'hit.haoapps.tech' not in s and p.forms==0
 assert s.count('</body>')==s.count('</html>')==1
 assert 'fonts.googleapis.com/css' not in s
 for l in p.links:
  if l.startswith('/'):
   t=urlsplit(l).path
   exists=(root/t.strip('/')).exists() or mapped(t).exists()
   assert exists,(u,l)
 pages[u]=p
for u,p in pages.items():
 assert all(u in pages[x].alt.values() for x in p.alt.values()),u
old_changed=[]
for u in old:
 r=urlsplit(u).path;f1=base/r.strip('/')/'index.html';f2=root/r.strip('/')/'index.html'
 assert f1.exists() and f2.exists(),u
 if f1.read_bytes()!=f2.read_bytes():
  old_changed.append(r)
  s=f2.read_text();clean=re.sub(r'<!-- worksheets-link:start -->.*?<!-- worksheets-link:end -->','',s,flags=re.S)
  assert clean==f1.read_text(),f'Unexpected old route change: {r}'
assert len(old_changed)==24,old_changed
for locale in d['locales']:
 path=('' if locale=='en' else locale+'/')+'guides/index.html'
 content=(root/path).read_text()
 expected=('' if locale=='en' else '/'+locale)+'/worksheets/'
 assert f'href="{expected}"' in content
br=(root/'pt/tools/package-payment-balance-calculator/index.html').read_text()
assert br.count('ppid=c2f25935-9789-4925-92ae-9e224ec8bd4c')==4 and 'growth-value-card' in br
print('PASS all',len(new),'sitemap URLs;',len(old),'preserved +',len(paths),'new; old HTML only 24 additive hub links; 624 canonical + hreflang sets reciprocal, all local links exist; no legacy beacon or external font/form; BR4 CTA + value card preserved')
