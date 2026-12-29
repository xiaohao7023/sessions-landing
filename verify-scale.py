"""Validate localized scale batches; preserve preexisting pages and factual guide prose."""
import sys, subprocess, xml.etree.ElementTree as ET, json, re
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent
BASE="https://sessions.haoapps.tech"
TAG="{http://www.sitemaps.org/schemas/sitemap/0.9}"
baseline=sys.argv[1] if len(sys.argv)>1 else "400b04edd3828d486ab7335e223cc3109bca4afe"
def urls(raw):
    out=[x.find(TAG+"loc").text for x in ET.fromstring(raw)]
    assert len(out)==len(set(out)),"duplicate sitemap URL"
    return set(out)
def path_for(u): return ROOT/u.removeprefix(BASE).strip("/")/"index.html"
def gitshow(path):return subprocess.check_output(["git","show",baseline+":"+path],cwd=ROOT,stderr=subprocess.DEVNULL)
old=urls(gitshow("sitemap.xml"))
current=urls((ROOT/"sitemap.xml").read_bytes())
assert old<=current,old-current
for filename in ("CNAME","robots.txt","assets/style.css","assets/growth-tools.js"):
    assert (ROOT/filename).read_bytes()==gitshow(filename),filename
block=rb'<!-- growth-language-alternates:start -->.*?<!-- growth-language-alternates:end -->\n'
for u in old:
    f=path_for(u);rel=str(f.relative_to(ROOT)); before=gitshow(rel); after=f.read_bytes()
    if before==after:continue
    clean=lambda b:re.sub(block,b"",b,flags=re.S)
    if clean(before)==clean(after):continue
    # Previously authored guides preserve their exact central prose and hero.
    if "/guides/" in u:
        if u.endswith("/guides/"):
            # the locale hub's role is to list actual content; allow additions
            oldlinks=set(re.findall(rb'href="([^"]+/guides/[^"]+/)"',before))
            newlinks=set(re.findall(rb'href="([^"]+/guides/[^"]+/)"',after))
            assert oldlinks<=newlinks,(u,oldlinks-newlinks)
            continue
        marker=b'<section class="alt">'
        a=before.split(b"<main>",1)[1].split(marker,1)[0];b=after.split(b"<main>",1)[1].split(marker,1)[0]
        assert a==b,(u,"existing guide content changed")
        continue
    raise AssertionError(("unexpected old content change",u))
class P(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.alts={};self.canonical="";self.description="";self.title="";self.h1=0;self.intitle=False;self.lang="";self.direction="";self.schema=[];self.in_schema=False;self.buf=""
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=="html":self.lang=a.get("lang","");self.direction=a.get("dir","")
        if t=="title":self.intitle=True
        if t=="h1":self.h1+=1
        if t=="link" and a.get("rel")=="canonical":self.canonical=a.get("href","")
        if t=="link" and a.get("rel")=="alternate":self.alts[a["hreflang"]]=a["href"]
        if t=="meta" and a.get("name")=="description":self.description=a.get("content","")
        if t in ("a","link") and a.get("href"):self.links.append(a["href"])
        if t in ("img","script") and a.get("src"):self.links.append(a["src"])
        if t=="script" and a.get("type")=="application/ld+json":self.in_schema=True;self.buf=""
    def handle_data(self,t):
        if self.intitle:self.title+=t
        if self.in_schema:self.buf+=t
    def handle_endtag(self,t):
        if t=="title":self.intitle=False
        if t=="script" and self.in_schema:
            self.schema.append(json.loads(self.buf));self.in_schema=False
def page(u):
    p=P();p.feed(path_for(u).read_text(encoding="utf-8"));return p
new=current-old
allp={u:page(u) for u in current}
new_titles=set();new_desc=set()
for u in new:
    p=allp[u]
    assert p.canonical==u and p.title and p.description and p.h1==1,(u,"metadata")
    assert p.title not in new_titles and p.description not in new_desc,(u,"duplicate metadata")
    new_titles.add(p.title);new_desc.add(p.description)
    assert p.schema and p.schema[0]["url"]==u and p.schema[0]["inLanguage"]==p.lang,u
    assert p.alts[p.lang]==u,(u,"self hreflang")
    assert p.direction==("rtl" if p.lang in ("ar","he") else "ltr"),u
    assert any("id6766453138" in r for r in p.links),u
    for l in p.links:
        if not l.startswith("/") or l.startswith("//"):continue
        path=urlparse(l).path
        assert ((ROOT/path.strip("/")).exists() and not path.endswith("/")) or (ROOT/path.strip("/")/"index.html").exists(),(u,l)
    for lang,link in p.alts.items():
        assert link in current,(u,link)
        if lang!="x-default":assert allp[link].alts.get(p.lang)==u,(u,link)
# All original content sources from the baseline remain semantically identical.
for f in (ROOT/"growth-content").glob("*.json"):
    try: prev=json.loads(gitshow(str(f.relative_to(ROOT))))
    except subprocess.CalledProcessError:continue
    newrows=json.loads(f.read_text(encoding="utf-8"))
    idx={(d["locale"],d["slug"]):d for d in newrows}
    assert all(idx[(d["locale"],d["slug"])]==d for d in prev),f
print("PASS",len(old),"old routes preserved,",len(new),"new,",len(current),"total;",sorted({allp[u].lang for u in new}))
