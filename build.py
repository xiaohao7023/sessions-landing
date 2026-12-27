# -*- coding: utf-8 -*-
"""Generate Client Session Tracker site (sessions.haoapps.tech), same skeleton as wallet-landing."""
import os
BASE="https://sessions.haoapps.tech"
STORE="https://apps.apple.com/us/app/client-session-tracker-coach/id6766453138"
MAIL="mailto:cst.coachtools@gmail.com"
PRIV="https://xiaohao7023.github.io/trainerschedule-legal/privacy.html"
TERMS="https://xiaohao7023.github.io/trainerschedule-legal/terms.html"
ROOT=os.path.dirname(os.path.abspath(__file__))
# Optional scoped output for additive updates. A normal build still generates every page.
BUILD_TARGETS={p for p in os.environ.get("CST_BUILD_TARGETS","").split(",") if p}
def write_target(path): return not BUILD_TARGETS or path in BUILD_TARGETS

# human-visitor-beacon
BEACON_HTML = '''<!-- human-visitor-beacon -->
<script>(function(){try{var u='https://hit.haoapps.tech/c?h='+encodeURIComponent(location.hostname)+'&p='+encodeURIComponent(location.pathname)+'&r='+encodeURIComponent(document.referrer||'');if(navigator.sendBeacon){navigator.sendBeacon(u);}else{new Image().src=u;}}catch(e){}})();</script>'''

def head(title,desc,path,img="/assets/app-icon.png",hreflang=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
{hreflang}
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}{img}">
<link rel="icon" href="/assets/app-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Urbanist:wght@600;700;800&family=Caveat:wght@600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=1">
{BEACON_HTML}
</head>'''

FOOT_EN={"foot_desc":"The coach app for clients, session packs and bookings. Runs on iPhone and iPad, syncs through your own iCloud. No server, no login, no client app.","foot_copy":"&copy; 2026 Xiaohao Huang","foot_tag":"Your business, on your devices.","nav_features":"Features","nav_blog":"Blog","nav_docs":"Docs","nav_download":"Download"}
def footer(S=None):
    F=dict(FOOT_EN, **(S or {}))
    return f'''<footer><div class="wrap">
<div class="f-grid">
<div><div class="f-brand">Client Session Tracker</div>
<p>{F["foot_desc"]}</p></div>
<div><h2>Product</h2><ul>
<li><a href="{STORE}">Download on the App Store</a></li>
<li><a href="/docs/faq/">FAQ</a></li>
<li><a href="/docs/">{F["nav_docs"]}</a></li></ul></div>
<div><h2>{F["nav_features"]}</h2><ul>
<li><a href="/features/">All features</a></li>
<li><a href="/features/session-packs/">Session packs</a></li>
<li><a href="/features/week-calendar/">Week calendar</a></li>
<li><a href="/features/recurring-sessions/">Recurring sessions</a></li>
<li><a href="/features/business-view/">Business view</a></li>
<li><a href="/features/no-client-app/">No client app</a></li></ul></div>
<div><h2>Solutions</h2><ul>
<li><a href="/session-pack-tracker/">Session pack tracker</a></li>
<li><a href="/personal-trainer-scheduling-app/">Trainer scheduling app</a></li>
<li><a href="/trainer-client-management-app/">Client management app</a></li>
<li><a href="/excel-alternative-for-trainers/">Excel alternative</a></li></ul></div>
<div><h2>Resources</h2><ul>
<li><a href="/blog/">{F["nav_blog"]}</a></li>
<li><a href="/tools/trainer-rate-calculator/">Trainer rate calculator</a></li>
<li><a href="{PRIV}">Privacy Policy</a></li>
<li><a href="{TERMS}">Terms of Service</a></li>
<li><a href="{MAIL}">Contact Support</a></li></ul></div>
</div>
<div class="f-bottom"><span>{F["foot_copy"]}</span><span>{F["foot_tag"]}</span></div>
</div></footer>
</body></html>'''

def card(href,ico,title,body):
    return f'<a class="card" href="{href}" style="color:inherit;text-decoration:none"><span class="ico">{ico}</span><h3>{title}</h3><p>{body}</p></a>'
def page(path,title,desc,body,extra=""):
    if not write_target(path): return
    html=head(title,desc,path)+extra+NAV+body+footer()
    out=os.path.join(ROOT,"index.html") if path=="/" else os.path.join(ROOT,path.strip("/"),"index.html")
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w",encoding="utf-8").write(html)
    print("wrote",out,len(html))

# ============ localized homes ============
import i18n
import langs as LANGREG
QR_CAP={"en":"Scan to open on your phone","zh-hant":"掃碼，手機上直接開啟","ja":"スキャンしてスマホで開く","ko":"스캔하여 휴대폰에서 바로 열기","de":"Scannen, aufs Handy öffnen","fr":"Scanner pour ouvrir sur le téléphone","es":"Escanea y ábrelo en tu iPhone"}
LOCS=["en","zh-hant","ja","ko","de","fr","es"]
def shot(loc,n): return f"/assets/shots/{loc}/{n}.jpg"
def nav_i18n(S,cur):
    opts=LANGREG.options_block(cur)
    return f'''<body id="main">
<header class="nav"><div class="wrap nav-in">
<a class="brand" href="/"><img src="/assets/app-icon.png" alt="Client Session Tracker app icon"><span>Client Session Tracker</span></a>
<nav class="nav-links"><a href="/features/">{S["nav_features"]}</a><a href="/blog/">{S["nav_blog"]}</a><a href="/docs/">{S["nav_docs"]}</a>
<details class="langsw"><summary>{S["nav_lang"]}</summary><select onchange="location.href=this.value">{opts}</select></details></nav>
<div class="nav-links-m"><details class="langsw"><summary>{S["name"]}</summary><select onchange="location.href=this.value">{opts}</select></details></div>
<a class="btn small" href="{S["store"]}">{S["nav_download"]}</a>
</div></header>'''

def home_html(loc):
    S=i18n.L[loc]
    faq="".join(f'<details><summary>{q}</summary><div class="a">{a.format(priv=PRIV)}</div></details>' for q,a in S["faq"])
    s2="".join(f'<div class="fcell"><img class="shot" src="{shot(loc,_n)}" alt="{ti}"><a class="card" href="{h}" style="color:inherit;text-decoration:none"><h3>{ti}</h3><p>{bd}</p></a></div>'
        for h,_n,(ti,bd) in zip(["/features/week-calendar/","/features/recurring-sessions/","/features/business-view/"],["1","2","4"],S["s2_cards"]))
    s3="".join(f'<div class="card"><span class="ico">{ic}</span><h3>{ti}</h3><p>{bd}</p></div>'
        for ic,(ti,bd) in zip(["&#128101;","&#127915;","&#128197;","&#128257;","&#128225;","&#127757;"],S["s3_cards"]))
    exp="".join(card(h,ic,ti,bd) for (h,ic),(ti,bd) in zip(zip(["/features/session-packs/","/session-pack-tracker/","/features/business-view/"],["&#9660;","&#128203;","&#9200;"]),S["exp_cards"]))
    more="".join(card(h,ic,ti,bd) for (h,ti,bd),ic in zip(S["more"],["&#127915;","&#128197;","&#128101;","&#128202;"]))
    bl="".join(f"<li>{x}</li>" for x in S["hero_b"]); lb="".join(f"<li>{x}</li>" for x in S["lock_b"]); bb="".join(f"<li>{x}</li>" for x in S["bk_b"])
    tool_link='<p style="margin-top:14px"><a href="/tools/session-pack-calculator/">Try the free session pack calculator &rarr;</a> &nbsp;&middot;&nbsp; <a href="/templates/personal-trainer-session-log/">Free client session log spreadsheet &rarr;</a></p>' if loc=="en" else ""
    return f'''
<section class="hero grain"><div class="wrap hero-grid">
<div><h1>{S["hero_h1"]}</h1>
<p class="sub">{S["hero_sub"]}</p>
<ul>{bl}</ul>
<div class="cta-row"><a class="btn" href="{S["store"]}">{S["nav_download"]}</a><span class="cta-note">{S["hero_note"]}</span></div></div>
<div><img class="shot hero-shot" src="{shot(loc,3)}" alt="{S["hero_h1"]}"><div style="text-align:center;margin-top:8px"><span class="annot">{S["hero_annot"]}</span></div></div>
</div></section>
<section><div class="wrap">
<h2>{S["s2_h2"]}</h2><p class="lede">{S["s2_lede"]}</p>
<div class="grid c3">{s2}</div></div></section>
<section class="alt grain"><div class="wrap">
<h2>{S["s3_h2"]}</h2><div class="grid c3">{s3}</div></div></section>
<section><div class="wrap hero-grid">
<div><img class="shot" src="{shot(loc,5)}" alt=""></div>
<div><h2>{S["lock_h2"]}</h2><p class="lede">{S["lock_lede"]}</p><ul class="plain">{lb}</ul>
<p style="margin-top:18px"><a href="/features/no-client-app/">{S["lock_l1"]} &rarr;</a> &nbsp;&middot;&nbsp; <a href="/trainer-client-management-app/">{S["lock_l2"]} &rarr;</a></p></div>
</div></section>
<section class="alt"><div class="wrap">
<h2>{S["exp_h2"]}</h2><p class="lede">{S["exp_lede"]}</p>
<div class="grid c3">{exp}</div>{tool_link}</div></section>
<section><div class="wrap narrow">
<h2>{S["bk_h2"]}</h2><p class="lede">{S["bk_lede"]}</p><ul class="plain">{bb}</ul>
<p style="margin-top:18px"><a href="/docs/faq/">{S["bk_link"]} &rarr;</a></p></div></section>
<section class="alt"><div class="wrap narrow faq">
<h2>{S["faq_h2"]}</h2>{faq}</div></section>
<section><div class="wrap">
<h2>{S["more_h2"]}</h2><div class="grid c2">{more}</div></div></section>
<section><div class="wrap"><div class="final grain">
<h2>{S["final_h2"]}</h2><p>{S["final_p"]}</p>
<div class="cta-dl"><a class="btn" href="{S["store"]}">{S["nav_download"]}</a>
<div class="qr"><img src="/assets/qr/{loc}.png" alt="QR"><span>{QR_CAP.get(loc,"")}</span></div></div>
</div></div></section>'''

def home_page(loc):
    S=i18n.L[loc]
    path="/" if loc=="en" else f"/{loc}/"
    if not write_target(path): return
    alts=LANGREG.hreflang_block(BASE)
    html=head(S["title"],S["desc"],path,img=shot(loc,3),hreflang=alts)+nav_i18n(S,loc)+home_html(loc)+footer(S)
    out=os.path.join(ROOT,"index.html") if loc=="en" else os.path.join(ROOT,loc,"index.html")
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w",encoding="utf-8").write(html)
    print("wrote",out,len(html))
for _loc in LOCS: home_page(_loc)

NAV='''<body id="main">
<header class="nav"><div class="wrap nav-in">
<a class="brand" href="/"><img src="/assets/app-icon.png" alt="Client Session Tracker app icon"><span>Client Session Tracker</span></a>
<nav class="nav-links"><a href="/features/">Features</a><a href="/blog/">Blog</a><a href="/docs/">Docs</a></nav>
<div class="nav-links-m"><a href="/features/">Features</a><details class="langsw"><summary>EN</summary><select onchange="location.href=this.value">'''+LANGREG.options_block("en")+'''</select></details></div>
<a class="btn small" href="'''+STORE+'''">Download</a>
</div></header>'''

# ============ keyword pages (en) ============
def kw(path,kicker,h1,lede,imgn,sections,faqs,more,cta_h,cta_p,title,desc):
    s=f'''
<section class="hero grain"><div class="wrap hero-grid">
<div><div class="kicker">{kicker}</div><h1>{h1}</h1><p class="sub">{lede}</p>
<div class="cta-row"><a class="btn" href="{STORE}">Download</a><span class="cta-note">Free to download. iPhone and iPad.</span></div></div>
<div><img class="shot hero-shot" src="{shot("en",imgn)}" alt=""></div></div></section>'''
    for cls,body in sections:
        if body: s+=f'\n<section class="{cls}"><div class="wrap">{body}</div></section>'
    if faqs:
        f="".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q,a in faqs)
        s+=f'\n<section class="alt"><div class="wrap narrow faq"><h2>Questions</h2>{f}</div></section>'
    cards="".join(card(*c) for c in more)
    s+=f'\n<section><div class="wrap"><h2>More ways coaches use it</h2><div class="grid c2">{cards}</div></div></section>'
    s+=f'\n<section><div class="wrap"><div class="final grain"><h2>{cta_h}</h2><p>{cta_p}</p><a class="btn" href="{STORE}">Download</a></div></div></section>'
    page(path,title,desc,s)

kw("/session-pack-tracker/","Session pack tracker",
 "The session pack tracker that counts down for you",
 "A client buys 10 sessions. Forty logins later, nobody remembers the number. Client Session Tracker keeps every pack's remaining count current — automatically, on your phone, with no spreadsheet and no web CRM.",
 "3",
 [("",'<h2>How a pack works here</h2><ol class="steps"><li><strong>Create the pack</strong> — client, session count, price, start date.</li><li><strong>Complete a session</strong> — the count drops by one. No second app, no tally marks.</li><li><strong>Watch the flags</strong> — low packs and expiring packs surface on the business screen before the client asks.</li><li><strong>Renew</strong> — sell the next pack from the same client record.</li></ol>'),
  ("alt",'<h2>The counting problem, sized</h2><p class="lede">Every trainer has the story: a client thinks they had four sessions left, you had notes saying two. The awkward version ends with goodwill leaking out of the gym. A tracker that updates at the moment of completion removes the argument entirely — <a href="/features/session-packs/">how auto-deduct works</a>.</p>'),
  ("",'<h2>What trackers you are not buying</h2><p class="lede">Full gym platforms wrap session packs inside memberships, staff rotas and payment processing you already handle elsewhere. This is the opposite trade: one phone app, the client book only, your data in your own iCloud. If you need payroll for twelve trainers, that is a different tool — and you should not pay for it to count ten packs.</p>')],
 [("Does the client see the count?","The app is for you, the coach. Clients never install anything. Show them the row on your screen — it is built for exactly that moment."),
  ("Does it charge per client?","No per-client pricing. One app, unlimited packs per client. Current in-app purchase terms are on the App Store listing."),
  ("Can I import my current balances?","Add each client with their remaining count — most coaches move a full roster in one evening. <a href='/excel-alternative-for-trainers/'>The migration routine</a> covers it.")],
 [("/features/session-packs/","&#127915;","Session packs","Counts that update the moment a session is done."),
  ("/features/business-view/","&#128202;","Business view","Low packs and expiring-soon, counted for you."),
  ("/personal-trainer-scheduling-app/","&#128197;","Scheduling app","The calendar the packs plug into."),
  ("/excel-alternative-for-trainers/","&#128200;","Ditch the spreadsheet","One client tonight, the rest by Friday."),
  ("/tools/session-pack-calculator/","&#127915;","Free session pack calculator","Check remaining sessions and their value. No sign-up."),
  ("/templates/personal-trainer-session-log/","&#128203;","Free client session log spreadsheet","Track multiple clients with a downloadable workbook.")],
 "Count your first pack tonight",
 "Move your busiest client in. Enter the real remaining number. Complete the next session and watch it drop — that single loop is the whole pitch.",
 "Session pack tracker for personal trainers: remaining sessions, auto-counted",
 "Track prepaid session packs on your iPhone. Remaining counts update automatically, low and expiring packs are flagged. No spreadsheet, no per-client CRM fees.")

kw("/personal-trainer-scheduling-app/","Trainer scheduling app",
 "A trainer scheduling app you can run in two minutes a day",
 "Tap the free slot. Pick the client. Booked. Client Session Tracker puts your whole week on one grid — regulars repeating themselves, trials marked, no-shows one tap away — and it takes no longer to plan than to coach.",
 "1",
 [('','<h2>Two taps, three states</h2><p class="lede">Booking is tap-slot, pick-client, done. Each session lives in one of three honest states — completed, cancelled, no-show — and each state does the right thing to the pack count automatically. No dropdown maze, no "maybe" bucket that rots.</p>'),
  ("alt",'<h2>Recurring without the Sunday ritual</h2><p class="lede">The Tuesday 6 pm regular gets scheduled once. It repeats weekly or on your own interval, and every repeat keeps its own history. <a href="/features/recurring-sessions/">How recurring sessions work</a>.</p>'),
  ("",'<h2>Planning on the gym floor</h2><p class="lede">One phone is the whole office. It works offline between classes and syncs through your iCloud when you surface. iPad at the desk, Mac in the evening — same book, no double entry.</p>')],
 [("Is there a client-facing booking page?","No — deliberately. You own the calendar; clients message you. That keeps the app small and your evenings quiet. Full-circle comparison: <a href='/trainer-client-management-app/'>client management</a>."),
  ("Can I run two gyms or time zones?","Sessions carry their place and time; the calendar is one book. Most coaches with two locations keep two devices — honest answer, it is a solo-coach tool first.")],
 [("/session-pack-tracker/","&#127915;","Session packs","The count behind every booking."),
  ("/features/week-calendar/","&#128197;","Week calendar","The grid itself, explained."),
  ("/features/business-view/","&#128202;","Business view","What your week earned."),
  ("/excel-alternative-for-trainers/","&#128200;","Leave Excel","Same grid, minus the formulas.")],
 "Book next week in two minutes",
 "Open the calendar, drop your regulars in, set them to repeat. The first Sunday you save is the pitch.",
 "Personal trainer scheduling app: two-tap bookings and recurring sessions",
 "A trainer scheduling app with a weekly calendar, two-tap booking, recurring sessions and honest states. Works offline, syncs via iCloud. iPhone and iPad.")

kw("/trainer-client-management-app/","Client management",
 "Client management built for the coaching book, not the sales pipeline",
 "A sales CRM is built around leads that might never pay. Your client book is the opposite: people who already pay, and the question is always the same — who trained when, who is running low, who owes a renewal conversation. This app is that question, answered by one list.",
 "3",
 [('','<h2>Every client is four numbers</h2><p class="lede">Sessions left. Last trained. Pack expiry. Contact. The client row carries exactly that, and filters turn the roster into work queues: <strong>low sessions</strong> for the renewal talk, <strong>inactive</strong> for the check-in text. <a href="/features/business-view/">The business view</a> counts them for you.</p>'),
  ("alt",'<h2>Why not a big coaching platform</h2><p class="lede">Platform subscriptions price per client, push you into workout builders and habit quizzes, and hold your roster on their servers. If you coach in person and your real need is the book — names, packs, schedule, renewals — the platform tax buys you furniture you will never assemble.</p>'),
  ("",'<h2>The roster stays yours</h2><p class="lede">Data lives on your device and your own iCloud. Export and print client records. No account to lose, no provider to leave, no export hostage. <a href="/features/no-client-app/">What clients do and do not install</a>: nothing.</p>')],
 [("How many clients fit in the free plan?","The free plan covers a small roster; Pro opens unlimited clients. Exact current terms sit in the App Store listing, not here."),
  ("Is there an API or web dashboard?","No web dashboard — the phone is the office. It is a deliberate trade for keeping your data device-local.")],
 [("/session-pack-tracker/","&#127915;","Session packs","The balances that drive the list."),
  ("/personal-trainer-scheduling-app/","&#128197;","Scheduling","The calendar attached to each client."),
  ("/features/session-packs/","&#9660;","Auto-deduct","Why the numbers stay true."),
  ("/excel-alternative-for-trainers/","&#128200;","Leave Excel","Move the roster in one evening.")],
 "Write the book down once",
 "Every client, every balance, every renewal date — in one list that updates itself. The spreadsheet was a book you maintained by hand.",
 "Trainer client management app: roster, balances and renewals",
 "A client management app for personal trainers: roster with sessions left, last trained, pack expiry and renewal flags. Device-local data via iCloud. No CRM per-client fees.")

kw("/excel-alternative-for-trainers/","Excel alternative",
 "The Excel alternative for trainers who are tired of Excel",
 "The spreadsheet worked for three clients. At twelve it is a second job: updating counts, colouring expiring rows, praying nobody double-books the 5 pm Tuesday. This app is the same grid — with the counting, flagging and history done by the machine.",
 "4",
 [('','<h2>What Excel was already doing for you</h2><div class="grid c3"><div class="card"><h3>The client list</h3><p>Rows and names. Now they carry live pack counts and last-trained dates.</p></div><div class="card"><h3>The week grid</h3><p>Colour-coded cells. Now booking is two taps and repeats themselves.</p></div><div class="card"><h3>The renewal column</h3><p>The one you forget to update. Now the low-pack filter is the column.</p></div></div>'),
  ("alt",'<h2>The one-evening move</h2><ol class="steps"><li><strong>Tonight:</strong> your three busiest clients, their real remaining counts. Ten minutes.</li><li><strong>Coach normally:</strong> complete sessions in the app; keep Excel open as a double-check.</li><li><strong>Friday:</strong> move the rest of the roster.</li><li><strong>Next Sunday:</strong> look at the spreadsheet and notice you did not open it.</li></ol>'),
  ("",'<h2>What you give up, honestly</h2><p class="lede">Custom columns, filters on everything, the formula you spent a year perfecting. A purpose-built book trades flexibility for the thing Excel never gave: the count updating itself at the moment you finish a session. <a href="/session-pack-tracker/">Session pack tracker</a> is that moment.</p>')],
 [("Can I import my spreadsheet?","Move it by hand the first night — it is faster than mapping columns and forces the tidy-up. Records stay exportable if you ever want the grid back."),
  ("What if two of us share the roster?","Data syncs through one iCloud account (the owner\'s). A shared multi-trainer rota is exactly the thing this app is not. That is the honest boundary.")],
 [("/session-pack-tracker/","&#127915;","Session packs","The count that stopped needing you."),
  ("/trainer-client-management-app/","&#128101;","Client management","The roster, alive."),
  ("/features/week-calendar/","&#128197;","Week calendar","The grid, without cells."),
  ("/docs/moving-from-excel/","&#128200;","Migration guide","The full one-evening routine."),
  ("/templates/personal-trainer-session-log/","&#128203;","Free client session log spreadsheet","Use Excel to log completed sessions and renewals.")],
 "Three clients tonight, the rest by Friday",
 "The spreadsheet dies the day the app turns out to be more current than it was. Usually that is day four.",
 "Excel alternative for personal trainers: sessions and packs that update themselves",
 "A purpose-built Excel alternative for trainers: live session counts, weekly calendar, renewal flags. Move your roster in one evening. iPhone, iPad, Mac via iCloud.")

# ============ feature pages ============
def feat(path,h1,lede,blocks,title,desc,imgn="3"):
    s=f'''
<section class="hero grain"><div class="wrap narrow pagehead">
<div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/features/">Features</a></div>
<h1>{h1}</h1><p class="sub">{lede}</p>
<div class="cta-row"><a class="btn" href="{STORE}">Download</a><span class="cta-note">Free to download. iPhone and iPad.</span></div>
</div></section>
<section><div class="wrap hero-grid"><div><img class="shot" src="{shot("en",imgn)}" alt=""></div><div>'''+blocks+'</div></div></section>'
    s+=f'\n<section><div class="wrap"><div class="final grain"><h2>Try it with one client</h2><p>Add your busiest client and their real balance. The feature above is live from the first session you complete.</p><a class="btn" href="{STORE}">Download</a></div></div></section>'
    page(path,title,desc,s)

feat("/features/session-packs/","Packs that count themselves",
 "Create a pack with a session count and a price. Every completed session deducts one. Undo a mistake and the count comes back. The number on the client row is true the second you make it.",
 '<h2>The rules the app enforces</h2><ul class="plain"><li>Completed deducts one. Cancelled and no-show deduct nothing.</li><li>Zero left blocks new bookings — the renewal talk happens first.</li><li>Packs carry expiry dates; expiring-soon gets counted on the business screen.</li><li>Every session keeps its date and state, so a disputed count is checkable, never vibes.</li></ul><p style="margin-top:16px"><a href="/session-pack-tracker/">Session pack tracker &rarr;</a></p>',
 "Session packs with automatic remaining counts | Client Session Tracker",
 "Prepaid session packs on iPhone: automatic deduction on completion, undo, expiry dates, zero-left booking blocks. The remaining count is always true.")

feat("/features/week-calendar/","Two taps to book the week",
 "The week sits on one grid. Tap a free slot, pick the client, done. Day view lists your sessions in time order with their state — completed, cancelled, no-show — at a glance.",
 '<h2>What the calendar carries</h2><ul class="plain"><li>Recurring marks for standing clients.</li><li>Trial sessions marked apart from packs.</li><li>Today list with times, states and remaining counts.</li><li>Works offline; syncs through your own iCloud.</li></ul><p style="margin-top:16px"><a href="/personal-trainer-scheduling-app/">Trainer scheduling app &rarr;</a></p>',
 "Week calendar with two-tap booking | Client Session Tracker",
 "A weekly calendar for trainers: tap a slot, pick a client, booked. Day list with completed, cancelled and no-show states. Offline-first, iCloud-synced.",
 imgn="1")

feat("/features/recurring-sessions/","Set once, repeat forever",
 "The 6 pm Tuesday regular is scheduled once. Weekly or custom interval, it repeats until you stop it — and every repeat keeps its own history on the client record.",
 '<h2>Where the ritual dies</h2><p class="lede">Trainers who run group slots or standing clients lose an evening a week to re-booking. Recurring sessions delete that evening. Change one instance without touching the series; stop the series when the client does.</p><p><a href="/personal-trainer-scheduling-app/">The scheduling app &rarr;</a></p>',
 "Recurring sessions for regular clients | Client Session Tracker",
 "Weekly or custom-interval recurring sessions for personal trainers. Set once, auto-repeat, per-instance edits, full history. iPhone and iPad.",
 imgn="2")

feat("/features/business-view/","What to chase this week",
 "One screen: revenue, sessions logged, packs running low, empty packs, packages expiring within 14 days. The renewal conversation starts when you have time, not when the client runs out.",
 '<h2>Three lists that pay the rent</h2><ul class="plain"><li><strong>Running low</strong> — clients near zero, weeks ahead of the deadline.</li><li><strong>Empty</strong> — the renewal queue, already filtered.</li><li><strong>Expiring soon</strong> — date-based packs dying inside 14 days.</li></ul><p style="margin-top:16px"><a href="/session-pack-tracker/">Session pack tracker &rarr;</a></p>',
 "Business view: revenue, low packs and renewals | Client Session Tracker",
 "A business dashboard for trainers: revenue, sessions, packs running low, empty and expiring-soon packages — counted automatically on your device.",
 imgn="4")

feat("/features/no-client-app/","Clients install nothing",
 "There is no client login, no portal, no QR to scan. Clients never touch the app — you keep the book, they keep showing up. The whole tool fits one phone because it serves exactly one person: you.",
 '<h2>The trade, stated</h2><p class="lede">Client portals are real features with real costs: accounts, passwords, support tickets, per-seat pricing. None of them make your sessions better. This app deletes that entire layer — and your data stays device-local with it. <a href="/trainer-client-management-app/">Client management, the small way &rarr;</a></p>',
 "No client app, no login, no portal | Client Session Tracker",
 "Client Session Tracker is coach-side only: clients never install or log into anything. One phone runs the whole book. No accounts, no servers.",
 imgn="5")

f_cards="".join(card(*c) for c in [
 ("/features/session-packs/","&#127915;","Session packs","Counts that update the moment a session is done."),
 ("/features/week-calendar/","&#128197;","Week calendar","Two taps to book, three honest states."),
 ("/features/recurring-sessions/","&#128257;","Recurring sessions","Standing clients, scheduled once."),
 ("/features/business-view/","&#128202;","Business view","Low packs and renewals, counted for you."),
 ("/features/no-client-app/","&#128101;","No client app","The book serves one person: you."),
])
page("/features/","Features: what Client Session Tracker does",
 "Session packs with auto-count, two-tap week calendar, recurring sessions, business view, no client app. The feature set of Client Session Tracker.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; Features</div>
<h1>Everything the app does</h1><p class="sub">Five features, one idea: the client book runs itself, on your devices.</p></div></section>
<section><div class="wrap"><div class="grid c2">{f_cards}</div></div></section>''')

# ============ docs ============
page("/docs/","Documentation | Client Session Tracker",
 "Guides for Client Session Tracker: FAQ, moving from Excel, deleting your data, privacy and terms.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; Docs</div>
<h1>Documentation</h1><p class="sub">The short answers, before you move your roster.</p></div></section>
<section><div class="wrap"><div class="grid c2">
{card("/docs/faq/","&#10067;","FAQ","Data, sync, clients, pricing questions — answered straight.")}
{card("/docs/moving-from-excel/","&#128200;","Moving from Excel","The one-evening migration routine.")}
{card("/docs/delete-account/","&#129529;","Deleting your data","There is no account. Here is what deleting the app does.")}
{card(PRIV,"&#128737;","Privacy policy","What the app collects: nothing.")}
{card(TERMS,"&#128220;","Terms of service","The agreement.")}
{card(MAIL,"&#9993;","Contact support","cst.coachtools@gmail.com — answered by the developer.")}
</div></div></section>''')

page("/docs/faq/","FAQ | Client Session Tracker",
 "Frequently asked questions: data location, iCloud sync, client access, no-shows, pricing model for Client Session Tracker.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/docs/">Docs</a> &rsaquo; FAQ</div>
<h1>Questions, answered straight</h1></div></section>
<section><div class="wrap narrow faq">
<details open><summary>Where is my data?</summary><div class="a">On your device, synced through your own iCloud to iPad and Mac. There is no company server holding your roster. <a href="{PRIV}">Privacy policy</a>.</div></details>
<details><summary>Do clients need an app or login?</summary><div class="a">No. The app is coach-side only. Clients never install, register or see anything. <a href="/features/no-client-app/">Why</a>.</div></details>
<details><summary>Does it sync between iPhone, iPad and Mac?</summary><div class="a">Yes, through iCloud (Pro). Book on the floor, review at the desk.</div></details>
<details><summary>What happens when a client no-shows?</summary><div class="a">Mark the session as no-show or cancelled. It stays in history and does not deduct a pack session.</div></details>
<details><summary>Is this a gym management system?</summary><div class="a">No — deliberately. It runs the client book for independent coaches: roster, packs, schedule, renewals. Staff rotas, membership billing and workout builders are out of scope.</div></details>
<details><summary>What does it cost?</summary><div class="a">Free to download with a starter roster. Pro unlocks unlimited clients and iCloud backup. Current numbers live in the App Store listing.</div></details>
<details><summary>Can I get my data out?</summary><div class="a">Records are exportable and printable. And the app never held your data on a server — there is nothing to "deport".</div></details>
</div></section>
<section><div class="wrap"><div class="final grain"><h2>Ready to look?</h2><p>The answers above are the whole design: local, coach-side, self-counting.</p><a class="btn" href="{STORE}">Download</a></div></div></section>''')

page("/docs/moving-from-excel/","Moving from Excel | Client Session Tracker",
 "The one-evening routine to move your client roster, pack balances and recurring schedule from a spreadsheet into Client Session Tracker.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/docs/">Docs</a> &rsaquo; Moving from Excel</div>
<h1>Moving from Excel in one evening</h1><p class="sub">Twelve clients, ninety minutes, zero downtime.</p></div></section>
<section><div class="wrap narrow prose">
<ol class="steps">
<li><strong>Start with the three busiest.</strong> Add each client with their real remaining count and pack expiry. Yes, the real number — look it up once, then it lives in one place.</li>
<li><strong>Book next week\'s regulars.</strong> Set the standing sessions to recurring. This is the moment the app starts paying rent.</li>
<li><strong>Coach normally, both systems open.</strong> Complete sessions in the app. Keep the spreadsheet as your double-check for one week.</li>
<li><strong>Move the tail of the roster</strong> on a quiet evening. Inactive clients can arrive later or never.</li>
<li><strong>Retire the sheet.</strong> After a week of matching counts, the spreadsheet becomes history — keep it read-only, or delete it like a good habit ends.</li></ol>
<div class="card"><h3>The one rule</h3><p>From the moment a client lives in the app, that client\'s count changes only in the app. Splitting updates across two systems is how both die.</p></div>
<p style="margin-top:18px"><a href="/excel-alternative-for-trainers/">Why the trade is worth it</a> &nbsp;&middot;&nbsp; <a href="{MAIL}">Stuck? Write to support</a></p>
</div></section>''')

page("/docs/delete-account/","Deleting your data | Client Session Tracker",
 "There is no account to delete. What deleting the app does to your data and your iCloud copy.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/docs/">Docs</a> &rsaquo; Delete</div>
<h1>Deleting your data</h1></div></section>
<section><div class="wrap narrow prose">
<p>Client Session Tracker has no accounts and no company server. There is nothing on our side to delete, because nothing is on our side.</p>
<h2>To remove everything</h2><ol class="steps">
<li><strong>Optional — keep a copy:</strong> export or print the client records you want.</li>
<li><strong>Turn off iCloud sync</strong> in the app\'s settings if you want the cloud copy gone too.</li>
<li><strong>Delete the app.</strong> iOS removes its local data with it.</li></ol>
<p>Questions: <a href="{MAIL}">cst.coachtools@gmail.com</a>.</p></div></section>''')

# ============ blog ============
page("/blog/","Blog | Client Session Tracker",
 "Short, practical answers for independent trainers: session counts, renewals, no-shows and running the book.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; Blog</div>
<h1>The blog</h1><p class="sub">Questions coaches actually text at 9 pm.</p></div></section>
<section><div class="wrap"><div class="grid c2">
{card("/blog/how-many-sessions-left/","&#127915;","\"How many sessions do I have left?\"","The question that ends coaching relationships. Why it happens, and the boring fix that works.")}
{card("/blog/trainer-no-show-policy/","&#128683;","Your no-show policy is a bookkeeping problem","24-hour rules are easy to announce and impossible to remember. Make the calendar keep score instead.")}
{card("/blog/how-many-clients-can-one-personal-trainer-handle/","&#128101;","How many clients can one personal trainer actually handle?","The honest napkin math on capacity &mdash; sessions you can deliver, admin you can't see, and the signs your book is too big.")}
{card("/blog/how-to-track-personal-training-sessions-left/","&#128203;","How to track personal training sessions left (2026)","A practical weekly system for remaining counts: methods compared, swaps and no-shows, and renewal triggers that never rely on memory.")}
{card("/blog/personal-trainer-no-show-policy-that-clients-actually-accept/","&#128172;","A no-show policy clients actually accept (2026)","Policies fail at the agreement stage, not the enforcement stage: first-session wording, template sentences, grace rules, fair fee logic.")}
{card("/blog/recurring-personal-training-schedule/","&#128257;","Recurring personal training schedule: set it once, run it for years (2026)","Standing weekly clients without re-booking every week: swaps, holidays, and what a recurring series does to your pack counts.")}
{card("/blog/ptminder-shutting-down/","&#128230;","PTminder is reportedly shutting down: a migration plan (2026)","What customers were emailed, what nobody has answered about your data, and the export-first order of work &mdash; plus when a tracker beats a platform.")}
{card("/blog/session-package-ideas-10-packs-memberships-or-pay-per-session/","&#128176;","Session package ideas: 10-packs, memberships, or pay-per-session (2026)","What each model actually buys you: a side-by-side on cash, commitment and admin, the pricing logic behind pack discounts, and what to change first.")}
{card("/blog/24-hour-cancellation-rule-wording-templates-for-trainers/","&#9997;","24-hour cancellation rule: word templates that clients accept (2026)","Copy-paste scripts for the five hard moments: setting the rule, the reminder, the late cancel, the no-show, and the pushback &mdash; plus where 24h beats 48h.")}
{card("/blog/the-20-minute-weekly-admin-audit-for-solo-trainers/","&#9201;","The 20-minute weekly admin audit for solo trainers (2026)","A fixed five-check ritual on one evening each week: pack balances, the week ahead, no-show follow-ups, a paid-vs-delivered cross-check, and one renewal action.")}
{card("/blog/booking-clients-without-a-booking-website/","&#128285;","Booking clients without a booking website (2026): the text-and-calendars method","You do not need a portal to take bookings. How texts plus a shared calendar plus a session counter run a solo book, where it breaks, and what CST deliberately leaves out.")}
{card("/blog/striive-alternative-for-session-tracking/","&#128300;","Striive alternative for session tracking: what actually fits (2026)","InGym Ltd dissolved in April 2026 &mdash; what that means for studios, plus the honest solo-coach comparison: what a studio system buys, when it is too much machine, and how to move your counts in one evening.")}
{card("/blog/when-to-ask-a-client-to-renew-their-package/","&#128179;","When to ask a client to renew their package (2026)","Renewal talks fail on timing more than on price. The five renewal moments compared, the hold signals that mean wait, and how to anchor the ask on the remaining count instead of the calendar.")}
{card("/blog/how-to-handle-makeup-sessions-without-losing-count/","&#128260;","How to handle makeup sessions without losing count (2026)","Three makeup policies compared on goodwill, revenue risk and bookkeeping &mdash; plus the wording that grants a session back without killing your rule or your pack count.")}
{card("/blog/personal-trainer-pricing-why-per-client-saas-fees-eat-your-margin/","&#128184;","Personal trainer pricing: why per-client SaaS fees eat your margin (2026)","Flat, per-client or revenue-share: how each software fee model scales with your book, why small packs go underwater, and the arithmetic to run on your own numbers.")}
{card("/blog/google-calendar-vs-a-trainer-calendar-where-counts-break/","&#128197;","Google Calendar vs a trainer calendar: where counts break (2026)","Google Calendar keeps your week visible; it cannot keep your pack counts true. The five places the numbers break &mdash; statuses, reschedules, recurring edits, renewal signals &mdash; and the calendar-plus-ledger split that fixes them.")}
{card("/blog/personal-training-package-expiry-dates/","&#8987;","Package expiry dates for personal training: should you use them? (2026)","Expiry dates protect cash flow but can burn goodwill. The prepaid-liability case for and against, a side-by-side table, the 1.5&times;-burn-time rule, and how to set dates that stay fair.")}
{card("/blog/trainerize-alternatives-for-in-person-coaches-who-hate-portals/","&#128241;","Trainerize alternatives for in-person coaches who hate portals (2026)","What Trainerize is genuinely great at, where a portal-first platform is the wrong shape for face-to-face coaching, and the seat-price math before you commit.")}
{card("/blog/my-pt-hub-alternative-smaller-offline-yours/","&#127919;","My PT Hub alternative: smaller, offline, yours (2026)","My PT Hub read honestly from its own pricing page: what the all-in-one is genuinely great at, where it is the wrong shape for face-to-face coaching, and when one number &mdash; sessions left &mdash; deserves a smaller tool.")}
{card("/blog/moving-from-spreadsheet-to-app-the-one-evening-routine/","&#128190;","Moving from spreadsheet to app: the one-evening routine (2026)","The 60&ndash;90 minute migration ritual: map the three columns that matter, count the truth with each client, enter the packs once, then retire the sheet for good.")}
{card("/blog/how-to-price-a-personal-training-package/","&#128200;","How to Price a Personal Training Package (2026): The Math, Not Guesswork","A copy-out worksheet for package pricing: the discount ladder, a leakage allowance, one worked numeric example, and the ceiling formula that tells you when a bundle stops paying.")}
{card("/blog/personal-training-package-agreement-what-to-put-in-writing/","&#128221;","Personal Training Package Agreement: What to Put in Writing Before Payment (2026)","The 10-line package agreement checklist: which clauses to write down before payment, what each one prevents, a copy-paste client confirmation message, and the honest legal limits.")}
{card("/blog/punch-card-vs-spreadsheet-vs-app-for-tracking-pt-sessions/","&#128273;","Punch card vs spreadsheet vs app for tracking PT sessions (2026)","Three carriers, one number, three different answers. A 6-question audit of where your counts break, a worked 20-session example, and the honest limits of paper, cells and an offline tracker.")}
{card("/blog/how-many-sessions-should-you-sell-in-a-personal-training-package/","&#128290;","How many sessions should you sell in a personal training package? (2026)","Pack size from frequency &times; goal block, not habit: the 8 / 12 / 24 tier table, a copyable pack-size decision checklist, and a worked 10K-client example.")}
{card("/blog/personal-trainer-invoice-what-to-include/","&#129534;","Personal Trainer Invoice: What to Include in 2026","A paste-ready invoice line-item template, a worked pack-cancellation refund calculation, the invoice-vs-tool-vs-tracker table, and where tax actually bites for solo trainers.")}
</div></div></section>''')

page("/blog/how-many-sessions-left/","How many sessions does each client have left? | Client Session Tracker",
 "The remaining-sessions question every trainer fears: why memory and spreadsheets both fail, and the auto-deduct loop that keeps the number true.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/blog/">Blog</a></div>
<h1>"How many sessions do I have left?"</h1><p class="sub">The innocent question that ends a coaching relationship, and how to never answer it from memory again.</p></div></section>
<section><div class="wrap narrow prose">
<p>It comes as a text, mid-session, or worse, at renewal time: <em>"Just checking — I thought I had four left?"</em> You check your notes. Your notes check the spreadsheet. The spreadsheet disagrees with the week you swapped Tuesday for Thursday in March.</p>
<h3>Why memory fails at pack counts</h3><p>A pack is a promise with a counter attached. Humans are bad counters for three boring reasons: sessions happen in motion (you log nothing), swaps look like completions (double count), and the number only matters at the worst moment (renewal). None of that is carelessness. It is arithmetic without a machine.</p>
<h3>Why spreadsheets fail too</h3><p>A spreadsheet is correct exactly as often as you update it — and updating a file on a laptop is a habit that dies the week you get busy. The count has to change at the moment the session changes. That means the tool that completes the session must be the tool that counts it.</p>
<h3>The loop that fixes it</h3><ol class="steps">
<li><strong>One record per client,</strong> with the pack\'s real starting count entered once.</li><li><strong>Completing a session deducts immediately</strong> — same tap, same screen, no second place to update.</li><li><strong>Swaps and no-shows don\'t deduct</strong> — the state decides the math, so a moved Tuesday never becomes two sessions.</li><li><strong>Low counts surface themselves</strong> — the renewal talk starts from a list, not from a client\'s surprise.</li></ol>
<p>That loop is the whole feature: <a href="/features/session-packs/">session packs that count themselves</a>. The payoff is not tidiness — it is that every renewal conversation now begins with an agreed number, and you get to spend the rest of it talking about the client\'s goals instead of your bookkeeping.</p>
<p style="margin-top:14px"><em>Related:</em> <a href="/tools/session-pack-calculator/">free session pack calculator</a> &nbsp;&middot;&nbsp; <a href="/session-pack-tracker/">session pack tracker</a> &nbsp;&middot;&nbsp; <a href="/blog/trainer-no-show-policy/">your no-show policy</a> &nbsp;&middot;&nbsp; <a href="/docs/moving-from-excel/">moving from Excel</a></p>
</div></section>
<section><div class="wrap"><div class="final grain"><h2>Enter the real number once</h2><p>Your busiest client, their true remaining count, tonight. The next "how many left?" text gets a two-second answer.</p><a class="btn" href="{STORE}">Download</a></div></div></section>''')

page("/blog/trainer-no-show-policy/","Your no-show policy is a bookkeeping problem | Client Session Tracker",
 "No-show rules fail because nobody tracks them. How to make the calendar keep score: states, deductions and the 24-hour rule without arguments.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/blog/">Blog</a></div>
<h1>Your no-show policy is a bookkeeping problem</h1><p class="sub">Everyone has a 24-hour rule. Almost nobody can say who broke it last.</p></div></section>
<section><div class="wrap narrow prose">
<p>A no-show policy is easy to write on your website and impossible to enforce from memory. The failure is never the rule — it is that the evidence lives in your head, your texts and your mood. Three months later, "I always give you leeway" meets "you charged me last time." Both are sincere.</p>
<h3>What the calendar already knows</h3><p>Every session has a date, a client and an outcome. If the outcome is a real recorded state — completed, cancelled, no-show — the policy stops being a memory test:</p>
<ul><li><strong>No-show deducts nothing</strong> (or deducts one, if that is your rule — the point is the state exists and is consistent).</li><li><strong>Cancelled inside 24 hours</strong> is a different moment from cancelling in advance, and both are countable.</li><li><strong>History per client</strong> answers "is this a pattern or a bad day" without vibes.</li></ul>
<h3>Set the rule once, in writing, in the app</h3><ol class="steps">
<li>Pick your states and what each does to the pack count. Two rules total, one line each.</li>
<li>Put them on your booking message, so the policy is announced before it is ever broken.</li>
<li>Record every session\'s state as it happens — the same tap that closes the session.</li>
<li>When the pattern question comes up, look at the client\'s history instead of your feelings.</li></ol>
<p>The unglamorous truth: a fair policy is a recorded policy. <a href="/features/week-calendar/">The calendar\'s three states</a> exist precisely so the enforcement is arithmetic, not negotiation.</p>
<p style="margin-top:14px"><em>Related:</em> <a href="/personal-trainer-scheduling-app/">trainer scheduling app</a> &nbsp;&middot;&nbsp; <a href="/blog/how-many-sessions-left/">how many sessions left</a> &nbsp;&middot;&nbsp; <a href="/features/session-packs/">session packs</a></p>
</div></section>
<section><div class="wrap"><div class="final grain"><h2>Write the rule down once</h2><p>Two lines, recorded in the same place sessions close. Enforcement becomes bookkeeping, and bookkeeping never raises its voice.</p><a class="btn" href="{STORE}">Download</a></div></div></section>''')

# ============ tool: trainer rate calculator ============
TOOL_PATH = "/tools/trainer-rate-calculator/"
TOOL_HTML = r'''
<style>
.calc{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:6px}
@media(max-width:820px){.calc{grid-template-columns:1fr}}
.panel{background:#fffdf9;border:1px solid #e8ded2;border-radius:16px;padding:18px}
.panel h2{margin:0 0 12px;font:700 17px/1.3 Urbanist,Inter,sans-serif;color:#2b2320}
.fld{margin:0 0 12px}
.fld label{display:block;font:600 12.5px/1.4 Inter,sans-serif;color:#6b5d52;letter-spacing:.02em;text-transform:uppercase}
.fld input,.fld select{width:100%;margin-top:5px;padding:10px 12px;border:1px solid #d9ccbc;border-radius:10px;background:#fff;font:500 15px/1.2 Inter,sans-serif;color:#2b2320}
.fld input:focus,.fld select:focus{outline:2px solid #c98a5e;border-color:#c98a5e}
.hint{font:400 12px/1.45 Inter,sans-serif;color:#8b7c6f;margin-top:4px}
.res{background:#2b2320;color:#f7f1e8;border-radius:16px;padding:18px}
.big{font:800 34px/1.05 Urbanist,Inter,sans-serif;color:#ffd9a8;margin:2px 0}
.k{font:600 11.5px/1.4 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#b9a693}
.line{border-top:1px solid #46392f;padding:11px 0}
.line:first-child{border-top:0;padding-top:0}
.gap{color:#ffb3a8}
.ok{color:#a8e0b8}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.mini{padding:9px 14px;border-radius:10px;border:1px solid #d9ccbc;background:#fff;font:600 13.5px/1 Inter,sans-serif;color:#5a4a3e;cursor:pointer}
.mini:hover{border-color:#c98a5e;color:#2b2320}
.note{font:400 12.5px/1.5 Inter,sans-serif;color:#8b7c6f;margin-top:10px}
pre.copy{background:#f6efe6;border:1px dashed #d9ccbc;border-radius:12px;padding:14px;font:400 13px/1.6 Inter,sans-serif;white-space:pre-wrap;color:#4a3d33}
</style>

<section class="hero grain"><div class="wrap narrow pagehead">
<div class="crumb"><a href="/">Home</a> &rsaquo; Free tools</div>
<div class="kicker">Free tool · nothing is uploaded</div>
<h1>What should you actually charge per session?</h1>
<p class="lede">Not what a blog post says, and not what you guessed in 2023. Two numbers: what your income math requires, and what your market pays. Take the higher one.</p>
</div></section>

<section><div class="wrap narrow">
<div class="calc">
<div class="panel">
<h2>Your inputs</h2>
<div class="fld"><label>Where you teach</label>
<select id="tier"><option value="0">Small town / low cost area</option><option value="1" selected>Mid-size city</option><option value="2">Big city (US, UK, DE, AU)</option></select></div>
<div class="fld"><label>What you coach</label>
<select id="disc"><option value="pt" selected>Personal training (1-to-1)</option><option value="yoga">Yoga / Pilates private</option><option value="rehab">Rehab-adjacent / clinical</option><option value="nutri">Nutrition coaching</option><option value="online">Online coaching only</option></select></div>
<div class="fld"><label>Take-home you need per year (after tax)</label><input id="need" type="number" inputmode="numeric" value="50000"><div class="hint">Your real target, not a fantasy. Currency-agnostic: it is the same unit you use for prices.</div></div>
<div class="fld"><label>Teachable hours per week</label><input id="hrs" type="number" inputmode="numeric" value="25"><div class="hint">Hours you could actually deliver, not the hours you are open.</div></div>
<div class="fld"><label>Utilisation (% of those hours paid)</label><input id="util" type="number" inputmode="numeric" value="75"><div class="hint">Gaps, cancellations, admin weeks. 60–75% is normal for solo coaches.</div></div>
<div class="fld"><label>Direct cost per session (venue, travel)</label><input id="dcost" type="number" inputmode="numeric" value="10"></div>
<div class="fld"><label>Fixed costs per year (insurance, software, certs)</label><input id="fcost" type="number" inputmode="numeric" value="1500"></div>
<div class="fld"><label>Tax rate (%)</label><input id="tax" type="number" inputmode="numeric" value="22"></div>
<div class="fld"><label>What you charge now (optional)</label><input id="now" type="number" inputmode="numeric" placeholder="leave blank if unsure"></div>
<div class="btns"><button class="mini" id="go" style="background:#c98a5e;color:#fff;border-color:#c98a5e">Calculate</button><button class="mini" id="rst">Reset</button></div>
</div>

<div class="panel" style="padding:0;border:0;background:transparent">
<div class="res">
<div class="line"><div class="k">Break-even (covers costs, pays you nothing)</div><div class="big" id="r_be">—</div></div>
<div class="line"><div class="k">Your income needs this rate</div><div class="big" id="r_need">—</div></div>
<div class="line"><div class="k">Market band where you are</div><div class="big" id="r_mkt">—</div></div>
<div class="line"><div class="k">Charge in this range</div><div class="big" id="r_rec">—</div></div>
<div class="line"><div class="k">Sessions per week at that rate</div><div class="big" id="r_sess">—</div></div>
<div class="line"><div class="k">If you charge the market top instead</div><div class="big" id="r_take">—</div></div>
<div class="line" id="gapline" style="display:none"><div class="k">If you stay at your current price</div><div class="big" id="r_gap">—</div></div>
</div>
<div class="btns"><button class="mini" id="png">Save result card</button><button class="mini" id="cp">Copy wording for my rate card</button></div>
<div class="note" id="note">The market band is a range of what solo coaches report charging in 2026, grouped by cost of area. It is a reference point, not a survey. Your costs and your calendar are yours — they are the part that is arithmetic.</div>
</div>
</div>
</div></section>

<section><div class="wrap narrow prose">
<h2>How the two numbers are built</h2>
<p><strong>Break-even</strong> is your fixed costs divided by the paid sessions you can deliver in a year, plus the cost of each session. Below that line you are paying to work.</p>
<p><strong>Your income-needed rate</strong> solves the other direction: the take-home you want, grossed back up for tax, spread over the paid sessions your calendar can honestly hold. Paid sessions = teachable hours × 52 × utilisation.</p>
<p><strong>The market band</strong> is what coaches near you report charging. It tells you what a client will accept without a conversation. It does not tell you what you need — and those two numbers disagree more often than people admit.</p>
<h3>Why the higher number is the right one</h3>
<p>If your income-needed rate sits above the market band, the market is not the problem — your capacity is. Either you need more paid sessions from the same hours (tighter scheduling, fewer gaps, shorter admin), or you need to sell outcomes instead of hours: packs, small groups, a 12-week programme. The calculator will happily show you a rate nobody pays; the useful reaction is to change the shape of what you sell.</p>
<p>If the market band sits above your income-needed rate, you are undercharging and the fix is a number, not more clients. Most solo coaches in that position add hours instead of price, then discover they have bought themselves a second job.</p>
<h3>What to do with the answer this week</h3>
<ol class="steps">
<li>Set your rate at the low end of the recommended range and write it down where you can see it.</li>
<li>Apply it to new enquiries only. Existing clients keep their price until their pack ends — that is the quiet version of a price rise, and it never causes a fight.</li>
<li>Track the number of enquiries that mention price. Two in ten is normal; eight in ten means the band, not the number, is wrong for who you serve.</li>
<li>After two full packs at the new rate, decide whether to move again.</li>
</ol>
<p style="margin-top:14px"><em>Related:</em> <a href="/blog/how-many-clients-can-one-personal-trainer-handle/">how many clients you can actually carry</a> &nbsp;&middot;&nbsp; <a href="/blog/session-package-ideas-10-packs-memberships-or-pay-per-session/">pack, membership or pay-per-session</a> &nbsp;&middot;&nbsp; <a href="/features/business-view/">what your book earns</a></p>
</div></section>

<section><div class="wrap"><div class="final grain"><h2>Price is a number. Keeping score is a habit.</h2><p>Once the rate is set, the next question is whether the pack math holds. That part is bookkeeping, and bookkeeping is what this app does.</p><a class="btn" href="@@STORE@@">Download</a></div></div></section>

<script>
(function(){
 var BAND={pt:[[35,55],[45,75],[60,110]],yoga:[[30,45],[40,65],[55,95]],rehab:[[50,75],[65,95],[85,140]],nutri:[[40,60],[55,85],[70,120]],online:[[30,50],[45,70],[60,100]]};
 function v(id){var x=parseFloat(document.getElementById(id).value);return isNaN(x)?0:x;}
 function money(n){return n>=1000?Math.round(n).toLocaleString('en-US'):Math.round(n*100)/100;}
 function calc(){
  var tier=parseInt(document.getElementById('tier').value,10);
  var disc=document.getElementById('disc').value;
  var need=v('need'), hrs=v('hrs'), util=v('util')/100, dcost=v('dcost'), fcost=v('fcost'), tax=v('tax')/100, now=v('now');
  var paid=hrs*52*Math.max(util,0.05);
  var be=(fcost/paid)+dcost;
  var gross=(need/Math.max(1-tax,0.05))+fcost;
  var needRate=(gross/paid)+dcost;
  var band=BAND[disc][tier];
  var lo=Math.max(needRate,band[0]), hi=Math.max(needRate*1.15,band[1]);
  if(hi<lo) hi=lo*1.1;
  document.getElementById('r_be').textContent=money(be);
  document.getElementById('r_need').textContent=money(needRate);
  document.getElementById('r_mkt').textContent=band[0]+' – '+band[1];
  document.getElementById('r_rec').textContent=Math.round(lo)+' – '+Math.round(hi);
  document.getElementById('r_sess').textContent=(lo>0?Math.round((gross/lo)/52*10)/10:'—')+' / week';
  document.getElementById('r_take').textContent=Math.round(((band[1]-dcost)*paid*Math.max(1-tax,0.05)-fcost)/1000)+'k a year take-home';
  var gl=document.getElementById('gapline');
  if(now>0){
   var diff=(lo-now)*paid;
   gl.style.display='block';
   var el=document.getElementById('r_gap');
   el.textContent=(diff<0?'−':'')+Math.abs(Math.round(diff)).toLocaleString('en-US')+' per year';
   el.className='big '+(diff<0?'gap':'ok');
  } else gl.style.display='none';
  window.__res={lo:Math.round(lo),hi:Math.round(hi),be:Math.round(be),need:Math.round(needRate),paid:Math.round(paid),band:band,disc:disc,tier:tier,now:now};

 }
 function card(){
  var r=window.__res||{}; var c=document.createElement('canvas'); c.width=1000; c.height=560; var x=c.getContext('2d');
  x.fillStyle='#2b2320'; x.fillRect(0,0,1000,560);
  x.fillStyle='#b9a693'; x.font='600 26px Inter,sans-serif'; x.fillText('MY SESSION RATE', 60, 90);
  x.fillStyle='#ffd9a8'; x.font='800 120px Urbanist,Inter,sans-serif'; x.fillText('$'+r.lo+' – $'+r.hi, 60, 220);
  x.fillStyle='#f7f1e8'; x.font='500 30px Inter,sans-serif';
  x.fillText('Break-even: $'+r.be+'   ·   Income needs: $'+r.need, 60, 300);
  x.fillText('Market band here: $'+(r.band?r.band[0]+'–'+r.band[1]:'-'), 60, 350);
  x.fillText('Paid sessions a year: '+r.paid, 60, 400);
  x.fillStyle='#8b7c6f'; x.font='400 24px Inter,sans-serif'; x.fillText('sessions.haoapps.tech/tools/trainer-rate-calculator', 60, 480);
  var a=document.createElement('a'); a.download='my-session-rate.png'; a.href=c.toDataURL('image/png'); a.click();
 }
 // Rendering is intentionally unchanged: initial results, Reset and even
 // non-billable input still use the original calculator. Completion is a
 // separate measurement and requires a genuine, valid explicit action.
 function validCompletion(){
  function number(id,optional){
   var raw=document.getElementById(id).value.trim();
   if(raw==='') return optional?0:NaN;
   return Number(raw);
  }
  var need=number('need',false), hrs=number('hrs',false), util=number('util',false),
    dcost=number('dcost',false), fcost=number('fcost',false), tax=number('tax',false), now=number('now',true);
  var tier=document.getElementById('tier').value, disc=document.getElementById('disc').value;
  var r=window.__res||{};
  return Object.prototype.hasOwnProperty.call(BAND,disc)&&['0','1','2'].indexOf(tier)>=0
    && [need,hrs,util,dcost,fcost,tax,now,r.lo,r.hi,r.be,r.need,r.paid].every(Number.isFinite)
    && need>=0 && hrs>0 && hrs<=168 && util>0 && util<=100
    && dcost>=0 && fcost>=0 && tax>=0 && tax<100 && now>=0 && r.paid>0;
 }
 function complete(event){
  calc();
  if(!event || event.isTrusted!==true || !validCompletion()) return;
  document.dispatchEvent(new CustomEvent('en_rate_calculation_success_v2'));
  // Existing collector only; fixed public route + version; never send form
  // values, result, referrer, user/device ID or arbitrary page parameters.
  // Local previews/tests emit the local event but cannot send a live beacon.
  if(location.protocol!=='https:' || location.hostname!=='sessions.haoapps.tech' ||
      location.pathname!=='/tools/trainer-rate-calculator/') return;
  try{if(navigator.sendBeacon) navigator.sendBeacon('https://hit.haoapps.tech/c?h=sessions.haoapps.tech&p='+encodeURIComponent('/tools/trainer-rate-calculator/?tool_completed=v2')+'&r=');}catch(e){}
 }
 document.getElementById('go').addEventListener('click',complete);
 document.getElementById('png').addEventListener('click',card);
 document.getElementById('rst').addEventListener('click',function(){document.getElementById('tier').value='1';document.getElementById('disc').value='pt';['need','hrs','util','dcost','fcost','tax','now'].forEach(function(i){var e=document.getElementById(i);e.value={need:50000,hrs:25,util:75,dcost:10,fcost:1500,tax:22,now:''}[i];});document.getElementById('r_gap').textContent='—';calc();});
 document.getElementById('cp').addEventListener('click',function(){
  var r=window.__res||{lo:0,hi:0};
  var txt='1-to-1 session: $'+r.lo+' – $'+r.hi+'\n10-session pack: $'+Math.round(r.lo*9.4)+' (two bonus sessions held for rescheduling)\nNew clients from '+new Date().getFullYear()+' at this rate. Existing packs keep their price until they end.';
  if(navigator.clipboard){navigator.clipboard.writeText(txt);}else{var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();}
  document.getElementById('note').textContent='Copied. Paste it into your rate card, your booking message or your website.';
 });
 calc();
})();
</script>
'''

page(TOOL_PATH, "Trainer Rate Calculator: what your sessions should cost | Client Session Tracker",
 "Free calculator. Two numbers: the rate your income math requires, and the market band where you teach. Nothing uploaded, no signup.",
 TOOL_HTML.replace('@@STORE@@', STORE))

# ============ free session pack balance calculator ============
PACK_TOOL_PATH = "/tools/session-pack-calculator/"
PACK_TOOL_HTML = r'''
<style>
.pack-intro{padding:44px 0 20px}.pack-intro h1{max-width:19ch}.pack-intro .sub{margin-bottom:0}.pack-work{padding:28px 0 48px}.pack-grid{display:grid;gap:20px;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:start}.pack-panel{border:1px solid #e8ded2;border-radius:20px;background:#fffdf9;padding:24px;min-width:0}.pack-panel h2{font-size:23px;margin-bottom:18px}.pack-field{margin-bottom:16px}.pack-field label{display:block;font-weight:600;font-size:14px;margin-bottom:5px}.pack-field input,.pack-field select{font:inherit;width:100%;border:1px solid #d5c8bb;background:#fff;border-radius:10px;padding:12px;min-height:46px;color:#2b2320}.pack-field input:focus,.pack-field select:focus{outline:2px solid #e8551f;outline-offset:2px}.pack-row{display:grid;grid-template-columns:1fr 110px;gap:10px}.pack-action{border:0;cursor:pointer;font:inherit;display:block;width:100%;margin-top:20px}.pack-result{scroll-margin-top:82px;background:#2b2320;color:#f7f1e8;border:0}.pack-result h2{color:#f7f1e8}.pack-label{font-size:13px;color:#ceb9a8}.pack-big{font:800 clamp(44px,8vw,68px)/1.05 var(--display);color:#ffd9a8;margin:6px 0}.pack-sub{font-size:14px;color:#d6c8bb}.pack-bar{height:9px;background:#66564b;border-radius:99px;margin:20px 0;overflow:hidden}.pack-bar span{display:block;height:100%;background:#f0b999;border-radius:99px;width:40%}.pack-stat{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 12px;padding:14px 0;border-top:1px solid #594a40}.pack-stat strong{font-size:clamp(18px,4vw,21px);text-align:right;white-space:nowrap;flex-shrink:0;margin-left:auto;font-variant-numeric:tabular-nums;color:#fff}.pack-chip{display:inline-block;border-radius:99px;background:#604a34;color:#ffdfba;padding:5px 12px;font-size:13px;font-weight:600;margin-bottom:4px}.pack-error{color:#a0281d;font-size:13px;min-height:1.5em}.pack-note{font-size:13px;color:#73665a;margin-top:12px}.pack-export{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}.pack-export button{padding:10px 12px;border:1px solid #bba394;background:#fff;color:#2b2320;border-radius:10px;font:600 14px var(--sans);cursor:pointer;min-height:44px}.pack-export button:disabled{opacity:.45;cursor:not-allowed}.pack-help{margin-top:16px}.pack-help summary{font-weight:600;cursor:pointer}.pack-help p{margin-top:8px}.pack-result[aria-busy=true] .pack-big,.pack-result[aria-busy=true] .pack-stat{opacity:.45}.pack-cta .btn{display:inline-block}.pack-cta{margin-top:24px}.pack-cta h3{margin-bottom:8px}.pack-cta p{margin-bottom:12px}.pack-export a:focus,.pack-export button:focus{outline:2px solid #e8551f;outline-offset:2px}.pack-faq h3{margin-top:24px}
@media(max-width:720px){.pack-grid{grid-template-columns:1fr}.pack-intro{padding-top:28px}.pack-work{padding-top:18px}.pack-panel{padding:19px}.pack-row{grid-template-columns:minmax(0,1fr) 95px}.pack-intro h1{font-size:34px}}
</style>
<section class="hero grain pack-intro"><div class="wrap">
<div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/session-pack-tracker/">Session packs</a> &rsaquo; Free calculator</div>
<div class="kicker">Free tool for personal trainers</div>
<h1>Personal training session pack calculator</h1>
<p class="sub">Find out how many prepaid sessions a client has left, what those sessions are worth, and when it's time to discuss a renewal. No sign-up.</p>
</div></section>
<section class="pack-work"><div class="wrap">
<div class="pack-grid">
<form class="pack-panel" id="pack-form" novalidate>
<h2>Enter the session pack</h2>
<div class="pack-field"><label for="pack-size">Sessions purchased</label><input type="number" min="1" max="10000" step="1" id="pack-size" inputmode="numeric" value="10" required></div>
<div class="pack-field"><label for="pack-used">Sessions completed</label><input type="number" min="0" max="10000" step="1" id="pack-used" inputmode="numeric" value="4" required></div>
<div class="pack-field"><label for="pack-price">Total package price</label><div class="pack-row"><input type="number" min="0" max="10000000" step="0.01" id="pack-price" inputmode="decimal" value="500" required><select id="pack-currency" aria-label="Currency"><option>USD</option><option>GBP</option><option>EUR</option><option>CAD</option><option>AUD</option><option>BRL</option><option>INR</option><option>JPY</option></select></div></div>
<p class="pack-note">The starting values are an example. Replace them with your client's real pack.</p>
<p class="pack-error" id="pack-error" role="alert"></p>
<button class="btn pack-action" type="submit">Calculate balance</button>
<p class="pack-note">Calculations happen in your browser. We do not send your entered values to our server.</p>
</form>
<div><div class="pack-panel pack-result" id="pack-result" aria-live="polite">
<h2>Pack balance</h2><div class="pack-chip" id="pack-status">Active pack</div>
<div class="pack-label">Sessions remaining</div><div class="pack-big" id="pack-left">6</div><div class="pack-sub" id="pack-summary">4 of 10 sessions completed</div>
<div class="pack-bar" role="progressbar" aria-label="Sessions completed" aria-valuemin="0" aria-valuemax="100" aria-valuenow="40" id="pack-progress"><span id="pack-fill"></span></div>
<div class="pack-stat"><span>Value of remaining sessions</span><strong id="pack-balance">$300.00</strong></div>
<div class="pack-stat"><span>Price per session</span><strong id="pack-rate">$50.00</strong></div>
<p class="pack-sub">An allocation of the package price, not a refund amount or outstanding invoice.</p>
</div><div class="pack-export"><button type="button" id="pack-csv">Download CSV</button><button type="button" id="pack-reset">Reset example</button></div>
<div class="pack-cta pack-panel"><h3>Stop counting sessions by hand</h3><p>Manage clients, prepaid packs and bookings together. Client Session Tracker updates remaining sessions when you complete a booking.</p><a class="btn" id="pack-app" href="@@STORE@@">Get the iPhone &amp; iPad app</a></div></div>
</div>
<details class="pack-help"><summary>How is the balance calculated?</summary><p>Remaining sessions = purchased sessions − completed sessions. Price per session = package price ÷ purchased sessions. Remaining value = package price × remaining sessions ÷ sessions purchased. Any discounts or adjustments should already be included in the total package price.</p></details>
</div></section>
<section class="alt"><div class="wrap narrow prose pack-faq"><h2>A simple way to track prepaid training sessions</h2><p>If a client pays $500 for ten personal training sessions and completes four, six sessions are left. Their unused portion of the package price is $300. Keep this balance current after each completed session.</p><h3>When should I ask a client to renew?</h3><p>Consider checking in when two or fewer sessions remain. Choose a timing that works for your client and your booking policy.</p><h3>How do I track multiple clients?</h3><p>Use a separate balance for each pack. For a downloadable multi-client ledger, use the <a href="/templates/personal-trainer-session-log/">free session log spreadsheet</a>. For ongoing bookings, cancellations and session history, explore <a href="/session-pack-tracker/">Client Session Tracker's session pack management</a>.</p><h3>Can I calculate the rate for a new package?</h3><p>Yes. Enter the planned number of sessions and total price, with zero completed sessions. For a suggested hourly rate based on your costs, try the <a href="/tools/trainer-rate-calculator/">trainer rate calculator</a>.</p></div></section>
<script>
(function(){
 const $=id=>document.getElementById(id);
 const money=(value,currency)=>new Intl.NumberFormat('en-US',{style:'currency',currency}).format(value);
 const event=(name)=>{if(location.hostname!=='sessions.haoapps.tech')return;try{navigator.sendBeacon('https://hit.haoapps.tech/c?h='+encodeURIComponent(location.hostname)+'&p='+encodeURIComponent(location.pathname+'?event='+name)+'&r='+encodeURIComponent(document.referrer||''));}catch(e){}};
 let result=null;
 function read(){
  const fields=['pack-size','pack-used','pack-price'];
  const [size,used,price]=fields.map(id=>$(id).value.trim()===''?NaN:Number($(id).value));
  if(!Number.isInteger(size)||size<1||size>10000)throw Error('Enter a whole number of purchased sessions from 1 to 10,000.');
  if(!Number.isInteger(used)||used<0||used>size)throw Error('Completed sessions must be a whole number from 0 to the number purchased.');
  if(!Number.isFinite(price)||price<0||price>10000000||Math.abs(price*100-Math.round(price*100))>1e-6)throw Error('Enter a valid package price with up to two decimal places.');
  return {size,used,price,currency:$('pack-currency').value,left:size-used,rate:price/size,balance:price*(size-used)/size};
 }
 function render(){
  try{result=read();$('pack-error').textContent='';$('pack-result').removeAttribute('aria-busy');$('pack-csv').disabled=false;
   const r=result,p=Math.round(100*r.used/r.size);$('pack-left').textContent=r.left;$('pack-summary').textContent=r.used+' of '+r.size+' sessions completed';$('pack-fill').style.width=p+'%';$('pack-progress').setAttribute('aria-valuenow',p);$('pack-status').textContent=r.left===0?'Pack complete':r.left<=2?'Renewal soon':'Active pack';$('pack-rate').textContent=money(r.rate,r.currency);$('pack-balance').textContent=money(r.balance,r.currency);return true;
  }catch(e){result=null;$('pack-error').textContent=e.message;$('pack-csv').disabled=true;$('pack-result').removeAttribute('aria-busy');$('pack-left').textContent='—';$('pack-summary').textContent='Check the numbers above';$('pack-status').textContent='Check your inputs';$('pack-rate').textContent='—';$('pack-balance').textContent='—';$('pack-fill').style.width='0%';$('pack-progress').setAttribute('aria-valuenow',0);return false;}
 }
 $('pack-form').addEventListener('submit',e=>{e.preventDefault();if(render()){event('calculated');if(matchMedia('(max-width:720px)').matches)$('pack-result').scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});}});
 $('pack-form').addEventListener('input',render);
 $('pack-form').addEventListener('change',render);
 $('pack-reset').addEventListener('click',()=>{$('pack-form').reset();render();});
 $('pack-csv').addEventListener('click',()=>{if(!render())return;const r=result;const csv='Purchased,Completed,Remaining,Currency,Package price,Price per session,Remaining value\r\n'+[r.size,r.used,r.left,r.currency,r.price.toFixed(2),r.rate.toFixed(2),r.balance.toFixed(2)].join(',')+'\r\n';const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='session-pack-balance.csv';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);event('export_csv');});
 $('pack-app').addEventListener('click',()=>event('app_store_click'));
 render();
})();
</script>'''
page(PACK_TOOL_PATH, "Personal Training Session Pack Calculator | Free Session Balance Tool",
 "Calculate remaining prepaid personal training sessions, per-session price and unused package value. Free online calculator with CSV export, no signup.",
 PACK_TOOL_HTML.replace('@@STORE@@', STORE))

# ============ US / Brazil: original downloadable client ledger ============

TEMPLATE_EN_PATH="/templates/personal-trainer-session-log/"
TEMPLATE_BR_PATH="/pt/planilha-controle-de-aulas-personal-trainer/"
STORE_BR="https://apps.apple.com/br/app/agenda-do-personal-coach/id6766453138"
TEMPLATE_HOME_BR='<section class="template-home" id="free-session-template"><div class="wrap narrow"><h2>Controle seus pacotes de aulas em uma planilha gratuita</h2><p>Registre aulas de vários alunos, acompanhe o saldo de cada pacote e veja quais precisam de renovação.</p><p style="margin-top:14px"><a href="/pt/planilha-controle-de-aulas-personal-trainer/">Baixar a planilha gratuita &rarr;</a> &nbsp;&middot;&nbsp; <a href="/pt/calculadora-preco-aula-personal/">Calcular preço por aula &rarr;</a></p></div></section>\n'

TEMPLATE_COPY={
    "en":{
        "path":TEMPLATE_EN_PATH,"other":TEMPLATE_BR_PATH,"locale":"en-US","home":"/",
        "brand":"Client Session Tracker","store":STORE,"lang_switch":"Português (Brasil)",
        "title":"Free Personal Trainer Client Session Log Spreadsheet (Excel)",
        "desc":"Download an original free Excel session log for personal trainers. Track multiple clients' prepaid packs, completed sessions, remaining credits and renewal flags.",
        "kicker":"FREE EXCEL TEMPLATE · ENGLISH (US)",
        "headline":"Track every client and every prepaid session.",
        "intro":"One workbook for your whole roster. Log completed sessions, see each package balance and spot who is ready to renew — without signing up.",
        "blank":"Download blank workbook (.xlsx)","example":"Download filled example (.xlsx)",
        "download_note":"Free · 100 packages · 500 session records · USD",
        "fname":"personal-trainer-session-log-en-us",
        "preview":"WORKBOOK PREVIEW • FICTIONAL CLIENTS",
        "tablehead":["Client","Purchased","Used","Left","Review"],
        "rows":[["Alex","10","5","5","Active"],["Sam","5","3","2","Renew soon"],["Jamie","8","1","7","Active"]],
        "preview_note":"Example values are fictional; actual formulas update when you log a session.",
        "how":"Three steps, one workbook",
        "steps":[("1. Add prepaid packages","Use a unique package ID (letters, numbers and hyphens), client nickname, credits, purchase date, expiry date and price."),
                 ("2. Record each session","Select the package and status. Completed and an explicitly charged no-show use one credit. Scheduled, cancelled, free or non-charged no-shows use none. Mark a no-show as charged only when your own agreed policy calls for it."),
                 ("3. See the balance","The Packages sheet sums credits across the log, calculates remaining value and marks low or expiring packages for review.")],
        "limits_title":"What is included",
        "limits":"Two usable worksheets plus instructions: Packages, Session log, and Start here. Each workbook supports 100 packages and 500 session entries, with USD and US-style dates. No macros or login. Your file stays wherever you choose to save it.",
        "notes_title":"A clear credit policy",
        "notes":"For prepaid packages consuming one credit per billable attendance; this is not a non-package trial or variable-credit tracker. For group lessons, use one row for each participant. Update the existing scheduled row to its new status instead of making a duplicate. Use a fresh package ID for each renewal. Review dates before purchase or after expiry according to your agreed terms; the workbook does not decide contractual billing. A negative balance is flagged for review, never hidden or rounded to zero in the credit count. Remaining value is the unused share of the package price, not a refund or invoice.",
        "cta_title":"When the spreadsheet starts slowing you down",
        "cta":"Use Client Session Tracker to manage your roster, session packs, recurring bookings and payments from your iPhone or iPad. Log a completed session to keep its remaining balance current. Optional Apple Calendar integration is available in Settings.",
        "app_button":"Get Client Session Tracker","trust":"Free to download · In-app purchases available",
        "resources":"Other resources: <a href='/tools/session-pack-calculator/'>Session pack balance calculator</a> · <a href='/excel-alternative-for-trainers/'>Moving from Excel</a>",
        "privacy":"Privacy","terms":"Terms","support":"Support","home_label":"Home",
    },
    "pt":{
        "path":TEMPLATE_BR_PATH,"other":TEMPLATE_EN_PATH,"locale":"pt-BR","home":"/pt/",
        "brand":"Agenda do Personal: Coach","store":STORE_BR,"lang_switch":"English (US)",
        "title":"Planilha grátis de controle de aulas e pacotes para personal trainer (Excel)",
        "desc":"Baixe uma planilha grátis de controle de aulas para personal trainer. Gerencie vários alunos, pacotes pré-pagos, aulas realizadas, saldo e renovação.",
        "kicker":"PLANILHA GRÁTIS · PORTUGUÊS (BRASIL)",
        "headline":"Controle as aulas e os pacotes de todos os seus alunos.",
        "intro":"Uma planilha para organizar sua carteira de alunos. Registre aulas realizadas, acompanhe o saldo de cada pacote e identifique a hora de renovar — sem cadastro.",
        "blank":"Baixar planilha em branco (.xlsx)","example":"Baixar exemplo preenchido (.xlsx)",
        "download_note":"Grátis · 100 pacotes · 500 registros de aulas · BRL (R$)",
        "fname":"personal-trainer-session-log-pt-br",
        "preview":"PRÉVIA DA PLANILHA • ALUNOS FICTÍCIOS",
        "tablehead":["Aluno","Contratadas","Usadas","Saldo","Status"],
        "rows":[["Ana","10","5","5","Ativo"],["Bruno","5","3","2","Renovar"],["Camila","8","1","7","Ativo"]],
        "preview_note":"Dados fictícios. As fórmulas se atualizam quando você registra uma aula.",
        "how":"Três passos, uma planilha",
        "steps":[("1. Cadastre os pacotes","Use um ID único (letras, números e hífens), apelido do aluno, quantidade de aulas, data de compra, validade e valor pago."),
                 ("2. Registre cada aula","Escolha o pacote e o status. Realizada ou Falta cobrada descontam um crédito. Agendada, Cancelada, Cortesia e Falta sem cobrança não descontam. Defina a falta como cobrada apenas quando sua política combinada com o aluno permitir."),
                 ("3. Confira o saldo","A aba Pacotes soma aulas usadas, calcula saldo e valor restante e sinaliza pacotes que precisam de revisão.")],
        "limits_title":"O que está incluído",
        "limits":"Três abas: Comece aqui, Pacotes e Registro de sessões. Capacidade para 100 pacotes e 500 registros de aulas, em reais (BRL) e datas no formato brasileiro. Sem macros e sem cadastro. O arquivo fica onde você o salvar.",
        "notes_title":"Uma regra clara para o saldo",
        "notes":"Para pacotes pré-pagos que descontam um crédito por aula cobrada; não abrange aulas avulsas experimentais nem descontos de créditos variáveis. Em aulas em grupo, use uma linha por aluno. Atualize o status do agendamento na linha existente, sem duplicar o registro. Na renovação, crie um novo ID. Revise datas anteriores à compra ou posteriores à validade conforme seu acordo; a planilha não decide cobranças contratuais. Um saldo negativo é sinalizado para revisão, sem ocultar o excesso. O valor restante representa a parte não utilizada do pacote; não é uma cobrança nem um reembolso.",
        "cta_title":"Quando manter a planilha começa a tomar seu tempo",
        "cta":"Com Agenda do Personal, organize alunos, pacotes, horários recorrentes e pagamentos pelo iPhone ou iPad. Registre cada aula realizada para manter o saldo atualizado. Ative a integração opcional com o Calendário da Apple nos ajustes.",
        "app_button":"Baixar Agenda do Personal","trust":"Download gratuito · Compras dentro do app",
        "resources":"Veja também: <a href='/pt/'>Agenda do Personal: Coach</a>",
        "privacy":"Privacidade","terms":"Termos de uso","support":"Suporte","home_label":"Início",
    },
}
TEMPLATE_STYLE='''<style>
.template-hero {padding:56px 0 42px}
.template-hero .hero-grid {gap:34px}
.template-hero .cta-row {align-items:stretch;gap:10px;flex-direction:column;max-width:376px}
.template-hero .cta-row .btn {display:block;text-align:center;white-space:normal;}
.template-hero .btn:not(.ghost),.final .btn:not(.ghost){background:#c2410c}
.template-hero .btn.ghost{color:#c2410c!important;border-color:#c2410c}
.template-hero .kicker{color:#c2410c}
.final .cta-row{justify-content:center}
.final .cta-note{color:#cfd3ff}
.template-hero .cta-note {display:block;margin-top:12px}
.template-preview {background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 12px 28px rgba(43,35,32,.08);min-width:0}
.template-preview .label {font-size:11px;font-weight:700;letter-spacing:.08em;color:var(--ink);margin-bottom:16px}
.template-preview table {width:100%;border-collapse:collapse;font-size:12px;table-layout:auto}
.template-preview th,.template-preview td {padding:10px 5px;text-align:right;vertical-align:middle;border-bottom:1px solid var(--line);overflow-wrap:anywhere}
.template-preview th:first-child,.template-preview td:first-child {text-align:left}
.template-preview th {font-weight:700;color:var(--navy);font-size:11px}
.template-preview td:last-child {color:#247650;font-weight:650}
.template-preview tr:nth-child(2) td:last-child {color:#985523}
.template-preview .caption {margin-top:14px;color:#6b625b;font-size:12px;line-height:1.55}
.template-step {padding:22px;border:1px solid var(--line);border-radius:16px;background:white}
.template-step h3 {font-size:18px;margin-bottom:10px;color:var(--navy)}
.template-footer {padding:26px 0;border-top:1px solid var(--line);font-size:13px}
.template-footer .wrap {display:flex;gap:18px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.template-nav {position:static!important}
.template-nav .nav-in {gap:12px;min-height:64px;height:auto;padding-top:10px;padding-bottom:10px}
.template-nav .brand {min-width:0;font-size:15px;line-height:1.2}
.template-nav .brand span {overflow-wrap:break-word}
.template-nav .lang-link {white-space:nowrap;font-size:13px}
@media(max-width:390px){.template-preview {padding:12px}.template-preview th,.template-preview td {padding:8px 3px;font-size:10px}.template-nav .brand {font-size:13px}.template-hero {padding-top:38px}}
</style>'''
# No referrer, input, user ID, email, workbook data or third-party fonts in new page telemetry.
TEMPLATE_TRACKER='''<script>
(function(){
 if(location.hostname!=="sessions.haoapps.tech")return;
 function record(event){
   try{
     const url="https://hit.haoapps.tech/c?h="+encodeURIComponent(location.hostname)+"&p="+encodeURIComponent(location.pathname+"?event="+event);
     if(navigator.sendBeacon){navigator.sendBeacon(url);}else{new Image().src=url;}
   }catch(e){}
 }
 record("template_view");
 document.addEventListener("click",function(e){
   const target=e.target.closest("[data-template-event]");
   if(target){record(target.getAttribute("data-template-event"));}
 });
})();
</script>'''

def template_page(lang):
    d=TEMPLATE_COPY[lang]
    if not write_target(d["path"]): return
    alts=(f'<link rel="alternate" hreflang="en-US" href="{BASE}{TEMPLATE_EN_PATH}">\n'
          f'<link rel="alternate" hreflang="pt-BR" href="{BASE}{TEMPLATE_BR_PATH}">\n'
          f'<link rel="alternate" hreflang="x-default" href="{BASE}{TEMPLATE_EN_PATH}">')
    h=head(d['title'],d['desc'],d['path'],hreflang=alts).replace('<html lang="en">',f'<html lang="{d["locale"]}">')
    # New pages don't pass website referrer to the aggregate hit endpoint or third-party fonts.
    h=h.replace(BEACON_HTML,"")
    h='\n'.join(line for line in h.split('\n') if "fonts.googleapis.com" not in line)
    h=h.replace("<head>","<head>\n<meta name=\"referrer\" content=\"no-referrer\">")
    table_head="".join(f"<th scope='col'>{t}</th>" for t in d['tablehead'])
    table_rows="".join("<tr>"+"".join(f"<td>{v}</td>" for v in row)+"</tr>" for row in d['rows'])
    step_cards="".join(f'<article class="template-step"><h3>{t}</h3><p>{b}</p></article>' for t,b in d['steps'])
    blank=f'/assets/templates/{d["fname"]}.xlsx'
    example=f'/assets/templates/{d["fname"]}-example.xlsx'
    body=f'''<body id="main">
<header class="nav template-nav"><div class="wrap nav-in">
<a class="brand" href="{d["home"]}"><img src="/assets/app-icon.png" alt=""><span>{d["brand"]}</span></a>
<a class="lang-link" href="{d["other"]}" hreflang="{'pt-BR' if lang=='en' else 'en-US'}">{d["lang_switch"]} &rarr;</a>
</div></header>
<main>
<section class="hero grain template-hero"><div class="wrap hero-grid">
<div><div class="kicker">{d["kicker"]}</div><h1>{d["headline"]}</h1><p class="sub">{d["intro"]}</p>
<div class="cta-row">
<a class="btn" href="{blank}" download data-template-event="template_download_blank">{d["blank"]}</a>
<a class="btn ghost" href="{example}" download data-template-event="template_download_example">{d["example"]}</a>
</div><span class="cta-note">{d["download_note"]}</span></div>
<div class="template-preview" aria-label="{d["preview"]}"><div class="label">{d["preview"]}</div>
<table><thead><tr>{table_head}</tr></thead><tbody>{table_rows}</tbody></table>
<p class="caption">{d["preview_note"]}</p></div>
</div></section>
<section><div class="wrap">
<h2>{d["how"]}</h2><div class="grid c3">{step_cards}</div></div></section>
<section class="alt"><div class="wrap narrow prose">
<h2>{d["limits_title"]}</h2><p>{d["limits"]}</p><h3>{d["notes_title"]}</h3><p>{d["notes"]}</p>
<p style="margin-top:16px">{d["resources"]}</p></div></section>
<section><div class="wrap"><div class="final grain"><h2>{d["cta_title"]}</h2><p>{d["cta"]}</p>
<div class="cta-row"><a class="btn" href="{d["store"]}" data-template-event="template_store_click">{d["app_button"]}</a><span class="cta-note">{d["trust"]}</span></div>
</div></div></section>
</main>
<footer class="template-footer"><div class="wrap"><span>&copy; 2026 Xiaohao Huang</span><span><a href="{PRIV}">{d["privacy"]}</a> · <a href="{TERMS}">{d["terms"]}</a> · <a href="{MAIL}">{d["support"]}</a></span></div></footer>
{"<p class='wrap' style='padding:16px 20px'><a href='/pt/calculadora-preco-aula-personal/'>Calcule também o preço da sua aula &rarr;</a></p>" if lang=="pt" else ""}
{TEMPLATE_TRACKER}</body></html>'''
    html=h.replace("</head>",TEMPLATE_STYLE+"</head>")+body
    out=os.path.join(ROOT,d["path"].strip("/"),"index.html")
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w",encoding="utf-8").write(html)
    print("wrote",out,len(html))

for _template_lang in ("en","pt"):
    template_page(_template_lang)

def sync_portuguese_entry():
    """Idempotently correct the pre-existing generated pt home in the current checkout.
    gen_all.py's per-locale source also contains the same BR-only links for future rebuilds.
    The old generator consumes a private local metadata export; keep all non-PT homes intact.
    """
    if not write_target("/pt/"): return
    pt=os.path.join(ROOT,"pt/index.html")
    if not os.path.isfile(pt):
        return
    s=open(pt,encoding="utf-8").read()
    # Replace only this locale's exact existing Apple product CTA.
    s=s.replace(STORE,STORE_BR)
    s=s.replace(f'href="{STORE_BR}">Download</a>',f'href="{STORE_BR}">Baixar</a>')
    if 'id="free-session-template"' not in s:
        anchor='<section><div class="wrap"><div class="grid c3">'
        if s.count(anchor)!=1: raise RuntimeError("Portuguese home template anchor changed; inspect before building")
        s=s.replace(anchor,TEMPLATE_HOME_BR+anchor,1)
    elif '/pt/calculadora-preco-aula-personal/' not in s:
        # Existing published template section must gain the new related link on rebuild.
        old_link='Baixar a planilha gratuita &rarr;</a></p></div></section>'
        if s.count(old_link)!=1: raise RuntimeError("Portuguese home template CTA changed; inspect before building")
        s=s.replace(old_link,'Baixar a planilha gratuita &rarr;</a> &nbsp;&middot;&nbsp; <a href="/pt/calculadora-preco-aula-personal/">Calcular preço por aula &rarr;</a></p></div></section>',1)
    open(pt,"w",encoding="utf-8").write(s)

sync_portuguese_entry()


# ============ Brazilian rate calculator ============
from br_rate import BR_RATE_PATH, render_br_rate
if write_target(BR_RATE_PATH):
    _rate_out=os.path.join(ROOT,BR_RATE_PATH.strip("/"),"index.html")
    os.makedirs(os.path.dirname(_rate_out),exist_ok=True)
    open(_rate_out,"w").write(render_br_rate(head,BASE,BEACON_HTML))
    print("wrote",_rate_out)

# ============ QR + sitemap ============

try:
    import segno
except ImportError:
    segno = None          # QR 图已存在仓库时允许跳过（系统 python 无 segno，asc-venv 有）
os.makedirs(os.path.join(ROOT,"assets/qr"),exist_ok=True)
if segno and not BUILD_TARGETS:
    for loc,S in i18n.L.items():
        segno.make(S["store"],error="m").save(os.path.join(ROOT,"assets/qr",f"{loc}.png"),scale=6,border=2,dark="#2b2320",light="#ffffff")
paths=[LANGREG.url(c) for c in LANGREG.CODES]+[
 "/session-pack-tracker/","/personal-trainer-scheduling-app/","/trainer-client-management-app/","/excel-alternative-for-trainers/",
 "/features/","/features/session-packs/","/features/week-calendar/","/features/recurring-sessions/","/features/business-view/","/features/no-client-app/",
 "/docs/","/docs/faq/","/docs/moving-from-excel/","/docs/delete-account/",
 "/blog/","/blog/how-many-sessions-left/","/tools/trainer-rate-calculator/",PACK_TOOL_PATH,TEMPLATE_EN_PATH,TEMPLATE_BR_PATH,BR_RATE_PATH,"/blog/trainer-no-show-policy/","/blog/how-many-clients-can-one-personal-trainer-handle/","/blog/how-to-track-personal-training-sessions-left/","/blog/personal-trainer-no-show-policy-that-clients-actually-accept/","/blog/recurring-personal-training-schedule/","/blog/ptminder-shutting-down/","/blog/session-package-ideas-10-packs-memberships-or-pay-per-session/","/blog/24-hour-cancellation-rule-wording-templates-for-trainers/","/blog/the-20-minute-weekly-admin-audit-for-solo-trainers/","/blog/booking-clients-without-a-booking-website/","/blog/striive-alternative-for-session-tracking/","/blog/when-to-ask-a-client-to-renew-their-package/","/blog/how-to-handle-makeup-sessions-without-losing-count/","/blog/personal-trainer-pricing-why-per-client-saas-fees-eat-your-margin/","/blog/google-calendar-vs-a-trainer-calendar-where-counts-break/","/blog/personal-training-package-expiry-dates/","/blog/trainerize-alternatives-for-in-person-coaches-who-hate-portals/","/blog/my-pt-hub-alternative-smaller-offline-yours/","/blog/moving-from-spreadsheet-to-app-the-one-evening-routine/","/blog/how-to-price-a-personal-training-package/","/blog/personal-training-package-agreement-what-to-put-in-writing/","/blog/punch-card-vs-spreadsheet-vs-app-for-tracking-pt-sessions/","/blog/how-many-sessions-should-you-sell-in-a-personal-training-package/","/blog/personal-trainer-invoice-what-to-include/"]
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{'2026-12-26' if p in (PACK_TOOL_PATH,TEMPLATE_EN_PATH,TEMPLATE_BR_PATH) else '2026-12-02'}</lastmod></url>" for p in paths)+"\n</urlset>\n")
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
# The new page has not been published: no fabricated lastmod.
_sitemap=os.path.join(ROOT,"sitemap.xml")
_sitemap_text=open(_sitemap).read().replace(f"<loc>{BASE}{BR_RATE_PATH}</loc><lastmod>2026-12-02</lastmod>",f"<loc>{BASE}{BR_RATE_PATH}</loc>")
open(_sitemap,"w").write(_sitemap_text)
print("sitemap+robots,",len(paths),"urls")
