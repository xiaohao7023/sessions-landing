#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate all CST locale home pages from App Store localized descriptions.
Base language = one page each (dedupe en-US/en-GB/... -> en, es-ES/es-MX -> es, etc.).
Screenshots dir uses the base code lowercased; we map to existing downloaded dirs."""
import json, os, re, html as H
import langs as LANGREG
META=json.load(open("/tmp/cfx/cst_meta37.json"))
ROOT=os.path.expanduser("~/cst-site")
SHOTS=os.path.join(ROOT,"assets/shots")

# canonical locale per base language (prefer a real store name/desc source)
CANON={"en":"en-US","es":"es-ES","pt":"pt-BR","zh-hans":"zh-Hans","zh-hant":"zh-Hant",
 "de":"de-DE","fr":"fr-FR","nl":"nl-NL","ar":"ar-SA"}
def base_of(lc): return lc.split("-")[0].lower()
langs={}  # base_code -> {src_locale}
for lc in META:
    b=base_of(lc)
    if b=="zh": continue  # handled explicitly as zh-hans / zh-hant below
    if b not in langs: langs[b]=lc
# override with canonical picks (skip the plain "zh" key entirely)
for b,src in CANON.items():
    if b=="zh": continue
    if src in META: langs[b]=src
langs["zh-hans"]="zh-Hans"; langs["zh-hant"]="zh-Hant"

# screenshot dir resolution: try exact base, then known variants present on disk
dirs=set(os.listdir(SHOTS)) if os.path.isdir(SHOTS) else set()
def shot_dir(b):
    cands=[b, {"en":"en","de":"de","fr":"fr","es":"es","pt":"pt-br","zh-hans":"zh-hans","zh-hant":"zh-hant","nl":"nl-nl","ar":"ar-sa"}.get(b,b)]
    for c in cands:
        if c in dirs and len(os.listdir(os.path.join(SHOTS,c)))>=3: return c
    # fallback: any dir whose first token matches base
    for d in dirs:
        if d.split("-")[0]==b and len(os.listdir(os.path.join(SHOTS,d)))>=3: return d
    return None

# language display names (native)
NATIVE={"en":"English","es":"Español","pt":"Português","zh-hans":"简体中文","zh-hant":"繁體中文",
"ja":"日本語","ko":"한국어","de":"Deutsch","fr":"Français","ru":"Русский","it":"Italiano",
"nl":"Nederlands","pl":"Polski","tr":"Türkçe","sv":"Svenska","no":"Norsk","da":"Dansk",
"fi":"Suomi","cs":"Čeština","sk":"Slovenčina","hu":"Magyar","ro":"Română","el":"Ελληνικά",
"he":"עברית","ar":"العربية","hi":"हिन्दी","th":"ไทย","vi":"Tiếng Việt","id":"Bahasa Indonesia",
"ms":"Bahasa Melayu","hr":"Hrvatski","uk":"Українська"}
RTL={"ar","he"}

# extract up to 6 feature bullet headers from a store description (lines that look like headings)
def extract_features(desc):
    lines=[l.strip() for l in desc.split("\n") if l.strip()]
    feats=[]; i=0
    while i<len(lines) and len(feats)<6:
        l=lines[i]
        nxt=lines[i+1] if i+1<len(lines) else ""
        # skip bullet-list items (start with • - * ·) — those are sub-points, not headings
        if l[:1] in ("•","-","*","·","◦"): 
            i+=1; continue
        is_head = (len(l)<=42 and (l.endswith(":") or l.isupper() or (nxt and len(nxt)>len(l)*1.5 and len(nxt)>25 and nxt[:1] not in ("•","-","*"))))
        if is_head and not l.lower().startswith(("client session tracker","note:","privacy","support","contact")):
            title=l.rstrip(":").strip()
            body=nxt.strip() if nxt and not nxt.isupper() and nxt[:1] not in ("•","-","*") else ""
            # reject a "heading" that is actually a long intro sentence (has sentence-ending and >3 words)
            if len(title)>=3 and len(title.split())<=8:
                feats.append((title, body[:220])); i+=2 if body else 1; continue
        i+=1
    return feats

def clean_desc(desc):
    # take first paragraph as intro lede
    paras=[p.strip() for p in desc.split("\n\n") if p.strip()]
    return paras[0] if paras else desc[:240]

STORE_US="https://apps.apple.com/us/app/client-session-tracker-coach/id6766453138"
STORE_BR="https://apps.apple.com/br/app/agenda-do-personal-coach/id6766453138"
PT_TEMPLATE_HOME='<section class="template-home" id="free-session-template"><div class="wrap narrow"><h2>Controle seus pacotes de aulas em uma planilha gratuita</h2><p>Registre aulas de vários alunos, acompanhe o saldo de cada pacote e veja quais precisam de renovação.</p><p style="margin-top:14px"><a href="/pt/planilha-controle-de-aulas-personal-trainer/">Baixar a planilha gratuita &rarr;</a> &nbsp;&middot;&nbsp; <a href="/pt/calculadora-preco-aula-personal/">Calcular preço por aula &rarr;</a></p></div></section>'
PRIV="https://xiaohao7023.github.io/trainerschedule-legal/privacy.html"
MAIL="mailto:cst.coachtools@gmail.com"
BASE="https://sessions.haoapps.tech"

# reuse the shared CSS/head/nav/footer by importing build's helpers? Simpler: emit standalone minimal page using same style.css
def esc(s): return H.escape(s, quote=True)
NAMES=json.load(open("/tmp/cfx/cst_names.json")) if os.path.exists("/tmp/cfx/cst_names.json") else {}
def first_sentence(desc):
    for l in desc.split("\n"):
        l=l.strip()
        if len(l)>15 and not l.startswith(("•","-","*","·")):
            return (l.split("。")[0].split(". ")[0][:60]).rstrip("。. ")
    return ""
def gen_home(code, src_lc):
    m=META[src_lc]; sd=shot_dir(code); rtl=code in RTL
    store=STORE_BR if code=="pt" else STORE_US
    download_label="Baixar" if code=="pt" else "Download"
    template_home=PT_TEMPLATE_HOME if code=="pt" else ""
    name=NAMES.get(code) or m["name"] or "Client Session Tracker"
    disp=name
    sub=m["subtitle"] or first_sentence(m["desc"]) or "Manage clients, sessions & packages in one app"
    feats=extract_features(m["desc"])
    lede=clean_desc(m["desc"])
    shots=[]
    if sd:
        files=sorted(os.listdir(os.path.join(SHOTS,sd)))
        shots=[f"/assets/shots/{sd}/{f}" for f in files if f.endswith(".jpg")]
    feat_html=""
    for t,b in feats:
        feat_html+=f'<div class="card"><h3>{esc(t)}</h3><p>{esc(b)}</p></div>'
    hero_imgs="".join(f'<img class="shot" src="{s}" alt="">' for s in shots[:1])
    strip="".join(f'<img class="shot" src="{s}" alt="">' for s in shots[1:5])
    hreflang=LANGREG.hreflang_block(BASE)
    lang_opts=LANGREG.options_block(code)
    dir_attr=' dir="rtl"' if rtl else ''
    return f'''<!DOCTYPE html>
<html lang="{code}"{dir_attr}>
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(disp)} — {esc(sub)}</title>
<meta name="description" content="{esc(lede[:155])}">
<link rel="canonical" href="{BASE}{("" if code=="en" else "/"+code)}/">
{hreflang}
<meta property="og:title" content="{esc(disp)}"><meta property="og:description" content="{esc(lede[:155])}">
<meta property="og:image" content="{BASE}{shots[0] if shots else '/assets/app-icon.png'}">
<link rel="icon" href="/assets/app-icon.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Urbanist:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=1">
</head>
<body id="main">
<header class="nav"><div class="wrap nav-in">
<a class="brand" href="/"><img src="/assets/app-icon.png" alt=""><span>{esc(disp)}</span></a>
<div class="nav-links-m" style="display:flex;margin-left:auto"><details class="langsw"><summary>{esc(NATIVE.get(code,code))}</summary><select onchange="location.href=this.value">{lang_opts}</select></details></div>
<a class="btn small" href="{store}">{esc(download_label)}</a>
</div></header>
<section class="hero grain"><div class="wrap hero-grid">
<div><h1>{esc(disp)}</h1><p class="sub">{esc(lede)}</p>
<div class="cta-row"><a class="btn" href="{store}">{esc(download_label)}</a><span class="cta-note">iPhone · iPad · Mac</span></div></div>
<div>{hero_imgs}</div>
</div></section>
{template_home}
<section><div class="wrap"><div class="grid c3">{feat_html}</div></div></section>
{'<section class="alt grain"><div class="wrap"><div class="shotrow">'+strip+'</div></div></section>' if strip else ''}
<footer><div class="wrap"><div class="f-bottom"><span>© 2026 Xiaohao Huang</span><span><a href="{PRIV}">Privacy</a> · <a href="{MAIL}">Support</a></span></div></div></footer>
</body></html>'''

made=[]
for code in sorted(langs.keys()):
    if code=="en": continue  # English home is the hand-authored one from build.py; don't overwrite root
    outp=os.path.join(ROOT,code,"index.html")
    os.makedirs(os.path.dirname(outp),exist_ok=True)
    open(outp,"w",encoding="utf-8").write(gen_home(code,langs[code]))
    made.append((code,langs[code],shot_dir(code)))
print("generated",len(made),"extra-language home pages (en left to build.py)")
for c,l,s in made: print(f"  {c:9} <- {l:8} shots={s}")
