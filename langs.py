# -*- coding: utf-8 -*-
"""Shared language registry for CST site. All locale codes present on the site."""
# base_code -> native display name (used in every page's language switcher + hreflang)
LANGS = [
 ("en","English"),("zh-hans","简体中文"),("zh-hant","繁體中文"),("ja","日本語"),("ko","한국어"),
 ("de","Deutsch"),("fr","Français"),("es","Español"),("pt","Português"),("it","Italiano"),
 ("nl","Nederlands"),("ru","Русский"),("pl","Polski"),("tr","Türkçe"),("sv","Svenska"),
 ("no","Norsk"),("da","Dansk"),("fi","Suomi"),("cs","Čeština"),("sk","Slovenčina"),
 ("hu","Magyar"),("ro","Română"),("el","Ελληνικά"),("he","עברית"),("ar","العربية"),
 ("hi","हिन्दी"),("th","ไทย"),("vi","Tiếng Việt"),("id","Bahasa Indonesia"),("ms","Bahasa Melayu"),
 ("hr","Hrvatski"),("uk","Українська"),
]
CODES=[c for c,_ in LANGS]
RTL={"ar","he"}
def url(code): return "/" if code=="en" else f"/{code}/"
def hreflang_block(base):
    lines=[f'<link rel="alternate" hreflang="{c}" href="{base}{url(c)}">' for c in CODES]
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{base}/">')
    return "\n".join(lines)
def options_block(current):
    return "".join(f'<option value="{url(c)}"{" selected" if c==current else ""}>{n}</option>' for c,n in LANGS)
