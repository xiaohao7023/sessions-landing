"""Add factual coaching workflows and local-only calculators from the build.py entry point.

Content is data; page routes are immutable. Existing authored pages remain under
the original generator and are not rewritten here.
"""
import json
from pathlib import Path
from html import escape
from collections import defaultdict

LABELS={
'en': ('Home','Guides','Worked example','Steps','Avoid these mistakes','Common questions','Related guides and tools','Try Client Session Tracker','Practical coaching workflows','Use an actual client record only in your private workflow.','Choose your language'),
'pt': ('Início','Guias','Exemplo prático','Passo a passo','Evite estes erros','Perguntas frequentes','Guias e ferramentas relacionados','Experimente o Client Session Tracker','Rotinas práticas para personal trainers','Use dados reais de clientes apenas no seu ambiente privado.','Escolha seu idioma'),
'es': ('Inicio','Guías','Ejemplo práctico','Pasos','Evita estos errores','Preguntas frecuentes','Guías y herramientas relacionadas','Prueba Client Session Tracker','Guías prácticas para entrenadores','Usa datos reales de clientes solo en tu entorno privado.','Elige tu idioma'),
'ar': ('الرئيسية','الأدلة','مثال عملي','الخطوات','تجنّب هذه الأخطاء','أسئلة شائعة','أدلة وأدوات ذات صلة','جرّب Client Session Tracker','أدلة عملية للمدربين','استخدم بيانات العملاء الحقيقية في سجلاتك الخاصة فقط.','اختر لغتك'),
'hu': ('Kezdőlap','Útmutatók','Gyakorlati példa','Lépések','Kerüld el ezeket a hibákat','Gyakori kérdések','Kapcsolódó útmutatók és eszközök','Próbáld ki a Client Session Trackert','Gyakorlati útmutatók edzőknek','Valódi ügyféladatokat csak a saját nyilvántartásodban használj.','Válassz nyelvet'),
'de': ('Startseite','Anleitungen','Praxisbeispiel','Schritte','Diese Fehler vermeiden','Häufige Fragen','Weitere Anleitungen und Werkzeuge','Client Session Tracker ausprobieren','Praxisanleitungen für Trainer','Echte Kundendaten gehören nur in deine privaten Unterlagen.','Sprache auswählen'),
'fr': ('Accueil','Guides','Exemple concret','Étapes','Erreurs à éviter','Questions fréquentes','Guides et outils associés','Essayer Client Session Tracker','Guides pratiques pour les coachs','Utilisez les données de vos clients uniquement dans vos dossiers privés.','Choisir la langue'),
'it': ('Home','Guide','Esempio pratico','Passaggi','Errori da evitare','Domande frequenti','Guide e strumenti correlati','Prova Client Session Tracker','Guide pratiche per allenatori','Usa dati reali dei clienti soltanto nei tuoi registri privati.','Scegli la lingua'),
'ru': ('Главная','Руководства','Практический пример','Шаги','Избегайте этих ошибок','Частые вопросы','Другие руководства и инструменты','Попробовать Client Session Tracker','Практические руководства для тренеров','Используйте реальные данные клиентов только в закрытых записях.','Выбрать язык'),
}
LOCALE_TAG={'en':'en','pt':'pt-BR','es':'es','ar':'ar','hu':'hu','de':'de','fr':'fr','it':'it','ru':'ru'}
NATIVE={'en':'English','pt':'Português (Brasil)','es':'Español','ar':'العربية','hu':'Magyar','de':'Deutsch','fr':'Français','it':'Italiano','ru':'Русский'}
def route(loc, slug, kind='guides'):
    return ('/' if loc=='en' else '/'+loc+'/')+kind+'/'+slug+'/'
def hub(loc):
    return ('/' if loc=='en' else '/'+loc+'/')+'guides/'
def title(d): return escape(d['title'])
def render(root, base, store, head, footer):
    root=Path(root)
    labels=json.loads((root/"growth-labels.json").read_text(encoding="utf-8"))
    LABELS.update(labels["labels"]);NATIVE.update(labels["native"])
    LOCALE_TAG.update({code:{"zh-hans":"zh-Hans","zh-hant":"zh-Hant"}.get(code,code) for code in labels["native"]})
    masters={r["slug"]:r for r in json.loads((root/"growth-masters.json").read_text(encoding="utf-8"))}
    # A translated description without the underlying spreadsheet tool is not
    # equivalent to an interactive source template. Do not publish it as such.
    excluded={"personal-trainer-session-log","tutoring-session-log"}
    docs=[]
    seen=set()
    for file in sorted((root/'growth-content').glob('*.json')):
        rows=json.loads(file.read_text(encoding='utf-8'))
        assert isinstance(rows,list)
        for d in rows:
            if d.get('locale')=='pt-BR': d['locale']='pt'
            assert d['locale'] in LABELS
            assert all(d.get(k) for k in ['slug','title','desc','intro','example','steps','cautions','faq'])
            if d.get("source_path"):
                assert d["locale"]!="en" and d["slug"] in masters
                assert d["source_path"]==masters[d["slug"]]["source_path"]
                assert d["slug"] not in excluded
            pair=(d["locale"],d["slug"])
            assert pair not in seen,pair
            seen.add(pair)
            docs.append(d)
    byslug=defaultdict(list); byloc=defaultdict(list)
    for d in docs:
        byslug[d['slug']].append(d);byloc[d['locale']].append(d)
    allpaths=set()
    old_related={
        "record-partial-package-payments": ("/features/session-packs/","Session packs"),
        "track-trial-sessions": ("/features/week-calendar/","Week calendar"),
        "log-a-completed-session": ("/features/session-packs/","Session packs"),
        "monthly-client-session-summary": ("/trainer-client-management-app/","Client management"),
        "group-session-booking": ("/features/week-calendar/","Week calendar"),
        "export-session-and-payment-records": ("/features/business-view/","Business view"),
    }
    def write(path, content):
        assert path not in allpaths, path
        allpaths.add(path)
        out=root/path.strip('/')/'index.html'
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(content,encoding='utf-8')
    def alternates(rows, path_for):
        vals=[f'<link rel="alternate" hreflang="{LOCALE_TAG[d]}" href="{base}{path_for(d)}">' for d in sorted(rows)]
        if 'en' in rows: vals.append(f'<link rel="alternate" hreflang="x-default" href="{base}{path_for("en")}">')
        return '\n'.join(vals)
    def setup(loc, title_, desc, path, langs, path_for, body):
        labels=LABELS[loc]
        direction='rtl' if loc in ('ar','he') else 'ltr'
        localehead=head(escape(title_),escape(desc,quote=True),path,hreflang=alternates(langs,path_for))
        localehead=localehead.replace('<html lang="en">',f'<html lang="{LOCALE_TAG[loc]}" dir="{direction}">')
        kind = "WebApplication" if "/tools/" in path else ("CollectionPage" if path.endswith("/guides/") else "Article")
        schema={"@context":"https://schema.org","@type":kind,"name":title_,"description":desc,"url":base+path,"inLanguage":LOCALE_TAG[loc]}
        if kind=="WebApplication": schema.update({"applicationCategory":"BusinessApplication","operatingSystem":"Any","isAccessibleForFree":True})
        if kind=="Article": schema.update({"headline":title_,"publisher":{"@type":"Organization","name":"Client Session Tracker"}})
        schema_json=json.dumps(schema,ensure_ascii=False).replace("<","\\u003c")
        localehead=localehead.replace('</head>','<link rel="stylesheet" href="/assets/growth.css?v=1">\n<script type="application/ld+json">'+schema_json+'</script>\n</head>')
        options=''.join(f'<a lang="{LOCALE_TAG[x]}" hreflang="{LOCALE_TAG[x]}" href="{path_for(x)}">{NATIVE[x]}</a>' for x in sorted(langs))
        nav=f'<body id="main"><header class="nav"><div class="wrap nav-in growth-nav"><a href="{"/" if loc=="en" else "/"+loc+"/"}" class="brand"><img src="/assets/app-icon.png" alt=""><span>Client Session Tracker</span></a><a class="growth-home" href="{hub(loc)}">{labels[1]}</a><a class="btn small" href="{store}">App Store</a></div></header>'
        language=f'<section class="growth-languages"><div class="wrap narrow"><h2>{labels[10]}</h2><nav aria-label="{labels[10]}">{options}</nav></div></section>'
        return localehead+nav+body+language+footer({"foot_desc":labels[8],"foot_tag":labels[9],"nav_blog":"Blog","nav_docs":labels[1]}).replace("<footer>","<footer lang=\"en\" dir=\"ltr\">",1)
    def hero(loc, h1, intro):
        labels=LABELS[loc]
        return f'<main><section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="{"/" if loc=="en" else "/"+loc+"/"}">{labels[0]}</a> &rsaquo; <a href="{hub(loc)}">{labels[1]}</a></div><h1>{escape(h1)}</h1><p class="sub">{escape(intro)}</p></div></section>'
    def cta(loc):
        return f'<section class="growth-cta"><div class="wrap narrow"><a href="{store}" class="btn">{LABELS[loc][7]}</a></div></section></main>'
    def related_card(path, h, text=''):
        return f'<a class="card growth-card" href="{path}"><h3>{escape(h)}</h3><p>{escape(text)}</p></a>'
    for d in docs:
        loc=d['locale'];slug=d['slug'];l=LABELS[loc]
        path=route(loc,slug)
        section=f'<section><div class="wrap narrow prose growth-prose"><h2>{l[2]}</h2><div class="growth-example">{escape(d["example"])}</div><h2>{l[3]}</h2><ol class="steps">'+''.join(f'<li>{escape(v)}</li>' for v in d['steps'])+f'</ol><h2>{l[4]}</h2><ul>'+''.join(f'<li>{escape(v)}</li>' for v in d['cautions'])+f'</ul><h2>{l[5]}</h2><div class="growth-faq">'+''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in d['faq'])+'</div></div></section>'
        other=[x for x in byloc[loc] if x['slug']!=slug][:3]
        cards=''.join(related_card(route(loc,x['slug']),x['title'],x['desc']) for x in other)
        target,old_title=old_related.get(slug,(d.get("source_path"),masters.get(slug,{}).get("title","English")))
        assert target
        cards+=related_card(target,old_title,'English' if loc != 'en' else '')
        if slug=='record-partial-package-payments' and loc in ('en','pt'):
            cards+=related_card(route(loc,'package-payment-balance-calculator','tools'), TOOL_TEXT[loc]['payment'][0],TOOL_TEXT[loc]['payment'][1])
        if slug in ('group-session-booking','log-a-completed-session') and loc in ('en','pt'):
            cards+=related_card(route(loc,'recurring-session-date-planner','tools'),TOOL_TEXT[loc]['dates'][0], TOOL_TEXT[loc]['dates'][1])
        rel=f'<section class="alt"><div class="wrap narrow"><h2>{l[6]}</h2><div class="grid c2">{cards}</div></div></section>'
        if not cards: rel=''
        body=hero(loc,d['title'],d['intro'])+section+rel+cta(loc)
        languages=[x["locale"] for x in byslug[slug]]
        original=d.get("source_path")
        if original: languages=["en"]+languages
        def path_for(x): return original if original and x=="en" else route(x,slug)
        write(path,setup(loc,d["title"]+" | Client Session Tracker",d["desc"],path,languages,path_for,body))
    # Attach reciprocal metadata to the original English route without rewriting
    # its article, template, links or design. Managed block is idempotent.
    import re
    start="<!-- growth-language-alternates:start -->"
    end="<!-- growth-language-alternates:end -->"
    for slug,rows in byslug.items():
        original=rows[0].get("source_path")
        if not original: continue
        assert all(x.get("source_path")==original for x in rows)
        f=root/original.strip("/")/"index.html"
        html=f.read_text(encoding="utf-8")
        clean=re.sub(re.escape(start)+r".*?"+re.escape(end)+r"\n", "", html, flags=re.S)
        assert f'<link rel="canonical" href="{base}{original}">' in clean,original
        assert not re.search(r'rel="alternate"[^>]*hreflang=',clean),original
        locs=["en"]+[x["locale"] for x in rows]
        block=alternates(locs,lambda x:original if x=="en" else route(x,slug))
        f.write_text(clean.replace("</head>",start+"\n"+block+"\n"+end+"\n</head>",1),encoding="utf-8")
    for loc,rows in byloc.items():
        l=LABELS[loc]
        cards=''.join(related_card(route(loc,d['slug']),d['title'],d['desc']) for d in rows)
        if loc in ('en','pt'):
            cards+=related_card(route(loc,'package-payment-balance-calculator','tools'),*TOOL_TEXT[loc]['payment'][:2])+related_card(route(loc,'recurring-session-date-planner','tools'),*TOOL_TEXT[loc]['dates'][:2])
        body=hero(loc,l[8],l[9])+f'<section><div class="wrap"><div class="grid c2 growth-grid">{cards}</div></div></section>'+cta(loc)
        write(hub(loc),setup(loc,l[8]+' | Client Session Tracker',l[8],hub(loc),list(byloc),hub,body))
    for loc,T in TOOL_TEXT.items():
        for kind,slug in [('payment','package-payment-balance-calculator'),('dates','recurring-session-date-planner')]:
            path=route(loc,slug,'tools'); name,desc,markup=T[kind]
            body=hero(loc,name,desc)+f'<section><div class="wrap narrow prose growth-prose"><div class="growth-tool" data-locale="{LOCALE_TAG[loc]}" data-tool="{kind}">{markup}</div></div></section>'+cta(loc)
            body=body.replace('</main>','<script src="/assets/growth-tools.js?v=1" defer></script></main>')
            page=setup(loc,name+' | Client Session Tracker',desc,path,list(TOOL_TEXT),lambda x:route(x,slug,'tools'),body)
            if path == '/pt/tools/package-payment-balance-calculator/':
                product = 'https://apps.apple.com/br/app/agenda-do-personal-coach/id6766453138?ppid=c2f25935-9789-4925-92ae-9e224ec8bd4c'
                page = page.replace(f'href="{store}"', f'href="{product}"')
                page = page.replace('</head>', '<style>#growth-value-card{margin-top:16px;padding-top:16px;border-top:1px solid #efd7c8}#growth-value-card h3{margin:0 0 8px}#growth-value-card p{margin:0 0 12px}#growth-value-card .btn{min-height:44px;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;max-width:100%;white-space:normal;text-align:center}#growth-value-card a:focus-visible{outline:3px solid #e8551f;outline-offset:2px}@media print{#growth-value-card{display:none!important}}</style>'+'</head>', 1)
                page = page.replace('<p id="growth-status" role="status"></p></section>', '<p id="growth-status" role="status"></p>'+f'<aside id="growth-value-card" aria-labelledby="growth-value-title"><h3 id="growth-value-title">Controle também as aulas restantes</h3><p>Organize seus alunos, agende aulas e acompanhe os créditos usados e restantes. Mantenha as parcelas em um registro financeiro separado.</p><a class="btn" href="{product}">Conheça o app</a></aside>'+'</section>', 1)
            write(path,page)
    return sorted(allpaths)

TOOL_TEXT={
'en':{
'payment':("Session package payment balance calculator","Work out outstanding payment and overpayment from the agreed price, actual receipts and refunds. Use a separate private payment record; this tool does not collect payments or change session credits.",'''
<p>Example: total 600, payments 400, later another 200. Use amounts in one currency. Enter one amount per line (decimal point or comma, no thousands separator). No values are uploaded or saved by this calculator.</p>
<form id="growth-form"><label>Currency<select id="currency"><option>USD</option><option>BRL</option><option>EUR</option><option>GBP</option><option>CAD</option><option>AUD</option></select></label><label>Agreed total <input id="total" inputmode="decimal" placeholder="600.00" required></label><label>Payments received (one per line)<textarea id="paid" rows="4" inputmode="decimal" placeholder="400.00"></textarea></label><label>Refunds actually returned (one per line)<textarea id="refund" rows="2" inputmode="decimal" placeholder="0.00"></textarea></label><div class="growth-actions"><button type="submit" class="btn">Calculate</button><button type="reset">Reset</button></div></form>
<p id="growth-error" role="alert" hidden></p><section id="growth-result" aria-live="polite" hidden><h2>Payment summary</h2><dl id="growth-summary"></dl><div class="growth-actions"><button id="growth-copy" type="button">Copy summary</button><button id="growth-print" type="button">Print</button></div><p id="growth-status" role="status"></p></section><p><a href="/guides/record-partial-package-payments/">Read the installment record workflow</a></p>
'''),
'dates':("Recurring session date planner","List possible future coaching dates before adding bookings. Start with the first date, choose a weekly or other interval, and use no more than 30 dates or the remaining agreed credits.",'''
<p>This is a planning list, not live availability or an automatic calendar booking. Verify holidays and client availability before creating a series.</p><form id="growth-form"><label>First session date<input type="date" id="first" required></label><label>Interval<select id="interval"><option value="7">Every week</option><option value="14">Every two weeks</option><option value="custom">Custom days</option></select></label><label id="custom-label" hidden>Custom days between sessions<input id="custom" inputmode="numeric" type="number" min="1" max="365" value="7" disabled></label><label>Number of dates<input type="number" id="count" min="1" max="30" value="8" required></label><label>Remaining agreed credits<input type="number" id="credits" min="1" max="999" value="8" required></label><div class="growth-actions"><button type="submit" class="btn">List dates</button><button type="reset">Reset</button></div></form><p id="growth-error" role="alert" hidden></p><section id="growth-result" aria-live="polite" hidden><h2>Planned dates</h2><ol id="growth-summary"></ol><div class="growth-actions"><button id="growth-copy" type="button">Copy dates</button><button id="growth-csv" type="button">Download CSV</button><button id="growth-print" type="button">Print</button></div><p id="growth-status" role="status"></p></section><p><a href="/features/recurring-sessions/">Read how recurring sessions work in the app</a></p>''')},
'pt':{
'payment':("Calculadora do saldo de pagamento de um pacote de aulas","Calcule quanto falta receber ou se houve pagamento a mais, a partir do valor combinado, dos pagamentos recebidos e dos reembolsos. É um controle separado: a ferramenta não cobra pagamentos nem altera os créditos de aulas.",'''
<p>Exemplo: valor total de 600, pagamento de 400 e depois mais 200. Use uma única moeda. Digite um valor por linha, com vírgula ou ponto decimal, sem separador de milhares. Esta calculadora não envia nem guarda os valores.</p><form id="growth-form"><label>Moeda<select id="currency"><option>BRL</option><option>USD</option><option>EUR</option><option>GBP</option></select></label><label>Valor total combinado<input id="total" inputmode="decimal" placeholder="600,00" required></label><label>Pagamentos recebidos (um por linha)<textarea id="paid" rows="4" inputmode="decimal" placeholder="400,00"></textarea></label><label>Reembolsos efetuados (um por linha)<textarea id="refund" rows="2" inputmode="decimal" placeholder="0,00"></textarea></label><div class="growth-actions"><button type="submit" class="btn">Calcular</button><button type="reset">Limpar</button></div></form><p id="growth-error" role="alert" hidden></p><section id="growth-result" aria-live="polite" hidden><h2>Resumo de pagamentos</h2><dl id="growth-summary"></dl><div class="growth-actions"><button id="growth-copy" type="button">Copiar resumo</button><button id="growth-print" type="button">Imprimir</button></div><p id="growth-status" role="status"></p></section><p><a href="/pt/guides/record-partial-package-payments/">Veja como controlar pagamentos parcelados</a></p>'''),
'dates':("Planejador de datas de aulas recorrentes","Liste datas possíveis antes de agendar as aulas. Escolha o primeiro dia, o intervalo e até 30 datas, sem exceder os créditos combinados que ainda restam.",'''
<p>Esta lista serve apenas para planejamento, não verifica a agenda em tempo real nem cria reservas automaticamente. Confira feriados e a disponibilidade do cliente antes de montar a série.</p><form id="growth-form"><label>Data da primeira aula<input type="date" id="first" required></label><label>Intervalo<select id="interval"><option value="7">Toda semana</option><option value="14">A cada duas semanas</option><option value="custom">Intervalo em dias</option></select></label><label id="custom-label" hidden>Dias entre aulas<input id="custom" inputmode="numeric" type="number" min="1" max="365" value="7" disabled></label><label>Número de datas<input type="number" id="count" min="1" max="30" value="8" required></label><label>Créditos combinados restantes<input type="number" id="credits" min="1" max="999" value="8" required></label><div class="growth-actions"><button type="submit" class="btn">Listar datas</button><button type="reset">Limpar</button></div></form><p id="growth-error" role="alert" hidden></p><section id="growth-result" aria-live="polite" hidden><h2>Datas planejadas</h2><ol id="growth-summary"></ol><div class="growth-actions"><button id="growth-copy" type="button">Copiar datas</button><button id="growth-csv" type="button">Baixar CSV</button><button id="growth-print" type="button">Imprimir</button></div><p id="growth-status" role="status"></p></section>''')
}}
