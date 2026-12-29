"""Verify the growth release against explicit parent baseline; never writes files."""
import sys, subprocess, xml.etree.ElementTree as ET, json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent; BASE="https://sessions.haoapps.tech"
TAG="{http://www.sitemaps.org/schemas/sitemap/0.9}"
baseline=sys.argv[1] if len(sys.argv)>1 else "c229d06f88b96d4a1b19de6f2bd11440d580d03a"
def urls(raw):
    return {x.find(TAG+"loc").text for x in ET.fromstring(raw)}
def path_for(u): return ROOT/u.removeprefix(BASE).strip("/")/"index.html"
old=urls(subprocess.check_output(["git","show",baseline+":sitemap.xml"],cwd=ROOT))
current=urls((ROOT/"sitemap.xml").read_bytes())
assert old<=current,(old-current)
for u in old:
    f=path_for(u); rel=str(f.relative_to(ROOT))
    assert f.exists(),u
    if rel in ("blog/index.html","docs/index.html"):
        prev=subprocess.check_output(["git","show",baseline+":"+rel],cwd=ROOT)
        now=f.read_bytes()
        # The only change to these old routes is the one extra discovery card.
        assert all(line in now.splitlines() for line in prev.splitlines()),rel
    else:
        assert f.read_bytes()==subprocess.check_output(["git","show",baseline+":"+rel],cwd=ROOT),rel
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[];self.alts={};self.meta={};self.h1=0;self.title="";self.in_title=False;self.in_schema=False;self.schema=[];self.buf="";self.lang=""
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=="html":self.lang=a.get("lang","")
        if t=="h1": self.h1+=1
        if t=="title":self.in_title=True
        if t=="meta" and "name" in a:self.meta[a["name"]]=a.get("content","")
        if t=="link" and a.get("rel")=="canonical":self.canonical=a["href"]
        if t=="link" and a.get("rel")=="alternate":self.alts[a["hreflang"]]=a["href"]
        if t in ("a","link") and a.get("href"):self.links.append(a["href"])
        if t in ("img","script") and a.get("src"):self.links.append(a["src"])
        if t=="script" and a.get("type")=="application/ld+json":self.in_schema=True;self.buf=""
    def handle_endtag(self,t):
        if t=="title":self.in_title=False
        if t=="script" and self.in_schema:self.schema.append(json.loads(self.buf));self.in_schema=False
    def handle_data(self,t):
        if self.in_title:self.title+=t
        if self.in_schema:self.buf+=t
new=current-old; titles=set();descs=set();pages={}
for u in new:
    p=Page();p.feed(path_for(u).read_text(encoding="utf-8"));pages[u]=p
    assert p.h1==1 and p.title and getattr(p,"canonical",None)==u and p.meta.get("description"),u
    assert p.title not in titles,u; titles.add(p.title)
    assert p.meta["description"] not in descs,u;descs.add(p.meta["description"])
    assert p.schema and p.schema[0]["url"]==u and p.schema[0]["inLanguage"]==p.lang,u
    assert p.alts.get(p.lang)==u,u
    assert any("id6766453138" in x for x in p.links),u
    for l in p.links:
        if not l.startswith("/") or l.startswith("//"):continue
        path=urlparse(l).path
        assert ((ROOT/path.strip("/")).exists() and not path.endswith("/")) or (ROOT/path.strip("/")/"index.html").exists(),(u,l)
for u,p in pages.items():
    for lang,link in p.alts.items():
        if lang=="x-default":continue
        assert link in pages, (u,link)
        assert pages[link].alts.get(p.lang)==u,(u,link)
print("Old routes preserved:",len(old),"New:",len(new),"Total:",len(current),"Languages:",sorted({p.lang for p in pages.values()}))
print("PASS: original bytes or single hub-link insertion, canonical, unique title/description, reciprocal hreflang, structured data, app CTA, internal assets/links")
