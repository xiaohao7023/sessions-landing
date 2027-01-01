"""Standalone printable worksheets with localized UI, 25 independent coaching tasks."""
import json, re
from pathlib import Path
from html import escape

def render(root, base, store, head, footer, stores=None, growth_labels=None):
    root=Path(root)
    data=json.loads((root/'worksheet-data.json').read_text(encoding='utf-8'))
    locs=list(data['locales'])
    langs={x:{"pt":"pt-BR","zh-hans":"zh-Hans","zh-hant":"zh-Hant"}.get(x,x) for x in locs}
    native=dict(zip(locs,['English','Português (Brasil)','Español','Français','Deutsch','Italiano','Magyar','العربية','Русский','日本語','한국어','简体中文','繁體中文','Nederlands','Polski','Svenska','Norsk','Dansk','Suomi','Čeština','Română','Türkçe','Hrvatski','Українська']))
    fields=data['fields']
    base=base.rstrip('/')
    paths=[]
    stores=stores or {}
    growth_labels=growth_labels or {}
    def product_for(loc):
        # Keep the existing balance-tool CPP experiment isolated; other worksheets
        # use the verified existing regional store link, including Brazil's public listing.
        if loc=='pt': return 'https://apps.apple.com/br/app/agenda-do-personal-coach/id6766453138'
        candidate=stores.get(loc) or store
        return candidate if re.match(r'^https://apps\.apple\.com/[^/]+/app/[^?]*id6766453138(?:\?.*)?$',candidate) else store
    esc=lambda v:escape(str(v),quote=True)
    # Use separate routes and a stable per-locale hub; no overwriting previous site pages.
    def path(loc,slug=''):
        return ('/' if loc=='en' else '/'+loc+'/')+'worksheets/'+(slug+'/' if slug else '')
    def href(loc,slug=''):
        return base+path(loc,slug)
    def buildhead(loc,title,desc,slug):
        alt=''.join(f'<link rel="alternate" hreflang="{langs[x]}" href="{href(x,slug)}">\n' for x in locs)+f'<link rel="alternate" hreflang="x-default" href="{href("en",slug)}">\n'
        h=head(esc(title),esc(desc),path(loc,slug),hreflang=alt)
        h=re.sub(r'<html\b[^>]*>',f'<html lang="{langs[loc]}" dir="{"rtl" if loc=="ar" else "ltr"}">',h,count=1)
        # Remove legacy visitor beacon here: no raw referrer or form values sent.
        h=re.sub(r'<link[^>]+href="https://fonts\.googleapis\.com[^>]*>\n?','',h)
        h=re.sub(r'<!-- human-visitor-beacon -->\s*<script>.*?</script>','',h,flags=re.S)
        schema={"@context":"https://schema.org","@type":"WebApplication" if slug else "CollectionPage","name":title,"description":desc,"url":href(loc,slug),"inLanguage":langs[loc]}
        if slug: schema.update({"applicationCategory":"BusinessApplication","operatingSystem":"Any","isAccessibleForFree":True})
        return h.replace('</head>','<link rel="stylesheet" href="/assets/worksheets.css?v=1"><script defer src="/assets/worksheets.js?v=1"></script>\n<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')+'</script>\n</head>')
    def nav(loc,slug):
        ui=data['locales'][loc]['ui']
        return f'<header class="ws-nav"><a href="{"/" if loc=="en" else "/"+loc+"/"}">Client Session Tracker</a><a href="{path(loc)}">{esc(ui[0])}</a></header>'
    def langnav(loc,slug):
        return '<nav class="ws-language" aria-label="'+esc(growth_labels.get(loc,[""]*10+["Language"])[10])+'">'+''.join(f'<a lang="{langs[x]}" hreflang="{langs[x]}" href="{path(x,slug)}"'+(' aria-current="page"' if x==loc else '')+'>'+esc(native[x])+'</a>' for x in locs)+'</nav>'
    def write(loc,slug,markup):
        f=footer().replace("</body></html>","").replace("<footer>","<footer lang=\"en\" dir=\"ltr\">",1)
        f=f.replace(f'href="{store}"', f'href="{esc(product_for(loc))}"')
        markup=markup.replace("</body>",f+"</body>",1)
        p=path(loc,slug)
        out=root/p.strip('/')/'index.html'
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(markup,encoding='utf-8')
        paths.append(p)
    for loc in locs:
        item=data['locales'][loc]
        ui=item['ui']; titles=item['titles']; label=dict(zip(fields,item['fields']))
        for idx,topic in enumerate(data['topics']):
            slug,ks,ex=topic
            keys=ks.split(); example=ex.split()
            assert len(keys)==len(example),(slug,keys,example)
            labels_=[(item['agreedCredits'] if slug=='session-dispute' else item['agreedMoney']) if x=='agreed' else item['expectedAttendees'] if x=='planned' and slug=='group-attendance' else label[x] for x in keys]
            localtitle=titles[idx]
            title=localtitle+' | '+ui[1]+' | Client Session Tracker'
            desc=localtitle+'. '+', '.join(labels_)+'. '+ui[10]
            cols=''.join(f'<th scope="col">{esc(x)}</th>' for x in labels_)
            vals=''.join(f'<td>{esc(v)}</td>' for v in example)
            # Field names are accessible and fully localized. No default client data is populated.
            config={"labels":labels_,"clear":ui[9],"empty":ui[15],"remove":ui[5],"record":ui[16],"slug":slug}
            config_html=json.dumps(config,ensure_ascii=False).replace('<','\\u003c')
            product=product_for(loc)
            money=bool(set(keys)&{'received','outstanding','refunded','net','excess','unit-price','quoted'})
            caution=f'<p>{esc(ui[12])}</p>' if money else ''
            related=''.join(f'<li><a href="{path(loc,data["topics"][j][0])}">{esc(titles[j])}</a></li>' for j in ((idx+1)%len(titles),(idx+2)%len(titles),(idx-1)%len(titles)))
            body=f"""<body id="main">{nav(loc,slug)}<main class="ws-main"><header><p class="ws-eyebrow">{esc(ui[1])}</p><h1>{esc(localtitle)}</h1><p>{esc(ui[10])}</p></header><section class="ws-example-section" aria-labelledby="ws-example"><h2 id="ws-example">{esc(ui[2])}</h2><div class="ws-example"><table><thead><tr>{cols}</tr></thead><tbody><tr>{vals}</tr></tbody></table></div>{caution}</section><section aria-labelledby="ws-heading"><h2 id="ws-heading">{esc(ui[3])}</h2><script type="application/json" id="ws-config">{config_html}</script><div id="ws-rows"></div><div class="ws-actions"><button type="button" id="ws-add">{esc(ui[4])}</button><button type="button" id="ws-download">{esc(ui[6])}</button><button type="button" id="ws-print">{esc(ui[7])}</button><button type="button" id="ws-clear">{esc(ui[8])}</button></div><p id="ws-status" role="status"></p><p>{esc(ui[11])}</p></section><section class="ws-cta"><p>{esc(ui[13])}</p><a class="btn" href="{esc(product)}">{esc(ui[14])}</a></section><ul class="ws-related">{related}</ul>{langnav(loc,slug)}</main></body></html>"""
            write(loc,slug,buildhead(loc,title,desc,slug)+body)
        cards=''.join(f'<li><a href="{path(loc,t[0])}">{esc(titles[i])}</a></li>' for i,t in enumerate(data['topics']))
        title=ui[0]+' | Client Session Tracker'
        body=f'<body id="main">{nav(loc,"")}<main class="ws-main"><h1>{esc(ui[0])}</h1><p>{esc(ui[11])}</p><ul class="ws-list">{cards}</ul>{langnav(loc,"")}</main></body></html>'
        write(loc,'',buildhead(loc,title,ui[11],'')+body)
    # Link only the existing 24 language guide hubs to their new worksheets. Idempotent insertion.
    for loc in locs:
        p=root/(('' if loc=='en' else loc+'/')+'guides/index.html')
        if not p.exists(): raise FileNotFoundError(p)
        content=p.read_text(encoding='utf-8')
        content=re.sub(r'<!-- worksheets-link:start -->.*?<!-- worksheets-link:end -->','',content,flags=re.S)
        insert=f'<!-- worksheets-link:start --><section class="alt"><div class="wrap narrow"><h2><a href="{path(loc)}">{esc(data["locales"][loc]["ui"][0])}</a></h2></div></section><!-- worksheets-link:end -->'
        target='</main>'
        if target not in content: raise ValueError(p)
        p.write_text(content.replace(target,insert+target,1),encoding='utf-8')
    return sorted(paths)
