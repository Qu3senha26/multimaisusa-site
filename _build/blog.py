# Builds the PT and EN blog, the homepage blog teasers, the EN homepage and pages, and the sitemap.
# Run: python3 _build/blog.py   (PT homepage index.html is the hand-edited source; en/index.html is generated from it)
import os, re, html, json, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
import posts, posts_en
from en_strings import HOME_PAIRS, PRIVACY_EN
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://multimaisusa.com"
WA = "https://wa.me/14752069136?text="
MES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
MON = ["January","February","March","April","May","June","July","August","September","October","November","December"]
def dt(d, lang):
    y,m,dd = d.split("-")
    return f"{MON[int(m)-1]} {int(dd)}, {y}" if lang=="en" else f"{int(dd)} de {MES[int(m)-1]} de {y}"
T = {
 "pt": dict(html="pt-BR", og="pt_BR", sim="Simulador", how="Como funciona", faq="Dúvidas", cta="Quero minha simulação", menu="Abrir menu", home="Multi+ USA, início",
   tag="Consórcio de imóveis no Brasil para brasileiros que moram nos Estados Unidos.", contact="Contato", priv="Política de Privacidade", privurl="privacidade/",
   legal="Conteúdo informativo, não é recomendação financeira nem jurídica. Condições de cada plano dependem da administradora e do contrato. Contemplação por sorteio ou lance, sem data garantida.",
   mark="Multi+ é marca da Multi+ Seguros e Soluções Financeiras, usada com autorização.", wa_site="Olá! Vim pelo site da Multi+ USA.", wa_blog="Olá! Vim pelo blog da Multi+ USA.", talk="Falar no WhatsApp", simular="Simular",
   read="de leitura", more="Ler artigo →", guide="Guia", team="Equipe Multi+ USA", sources="Fontes", illus="Imagens ilustrativas.", final1="Quer ver quanto fica", final2="para você?", simusd="Simular em dólar", also="Leia também",
   bt="Blog · Multi+ USA", bd="Guias em português sobre consórcio de imóveis para brasileiros que moram nos EUA.", be="Blog Multi+ USA", bh='Para decidir <em class="gold">com calma.</em>', bl="Guias diretos, em português, para quem mora nos EUA e quer entender o consórcio de imóveis antes de entrar."),
 "en": dict(html="en", og="en_US", sim="Simulator", how="How it works", faq="FAQ", cta="Get my simulation", menu="Open menu", home="Multi+ USA, home",
   tag="Real estate consórcio in Brazil for Brazilians living in the United States.", contact="Contact", priv="Privacy Policy", privurl="privacy/",
   legal="For information only, not financial or legal advice. Each plan's terms depend on the administrator and the contract. Selection is by draw or bid, with no guaranteed date.",
   mark="Multi+ is a brand of Multi+ Seguros e Soluções Financeiras, used with permission.", wa_site="Hi! I found you on the Multi+ USA website.", wa_blog="Hi! I found you on the Multi+ USA blog.", talk="Chat on WhatsApp", simular="Simulate",
   read="read", more="Read article →", guide="Guide", team="Multi+ USA team", sources="Sources", illus="Images are illustrative.", final1="Want to see what it costs", final2="for you?", simusd="Simulate in dollars", also="Keep reading",
   bt="Blog · Multi+ USA", bd="Guides on Brazilian real estate consórcio for Brazilians living in the US.", be="Multi+ USA Blog", bh='Decide <em class="gold">with confidence.</em>', bl="Straightforward guides for people in the US who want to understand a real estate consórcio before joining."),
}
def langsw(cur, pt_href, en_href):
    def a(code, href, lbl):
        hl = "pt-BR" if code=="pt" else "en"
        return f'<a href="{href}" hreflang="{hl}" lang="{hl}"' + (' aria-current="true"' if code==cur else '') + f'>{lbl}</a>'
    return f'<span class="lang">{a("pt",pt_href,"PT")}{a("en",en_href,"EN")}</span>'

def head(lang, title, desc, path, up, img=None, extra="", typ="article"):
    t = T[lang]; img = img or f"{SITE}/og.jpg"
    ptp = path[3:] if path.startswith("en/") else path
    ptp = ptp.replace("privacy/","privacidade/")
    enp = "en/" + ptp.replace("privacidade/","privacy/")
    return f"""<!DOCTYPE html>
<html lang="{t['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}/{ptp}">
<link rel="alternate" hreflang="en" href="{SITE}/{enp}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{ptp}">
<meta name="theme-color" content="#041b47">
<meta property="og:type" content="{typ}">
<meta property="og:locale" content="{t['og']}">
<meta property="og:site_name" content="Multi+ USA">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{up}favicon.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preload" href="{up}assets/fonts/fraunces-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
{extra}</head>
<body>
"""

def header(lang, up, home, sw):
    t = T[lang]
    return f"""<header class="hdr scrolled"><div class="wrap"><a class="brand" href="{home}" aria-label="{t['home']}"><img src="{up}assets/logo-white-web.png" alt="Multi+ USA" width="228" height="42"></a>
<nav class="nav" id="nav" aria-label="Menu"><a href="{home}#simulador">{t['sim']}</a><a href="{home}#como-funciona">{t['how']}</a><a href="{home}blog/">Blog</a>{sw}<a class="btn btn-gold" href="{home}#simulacao">{t['cta']}</a></nav>
<button class="menu-btn" id="menuBtn" aria-label="{t['menu']}" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg></button></div></header>
"""

def foot(lang, home, up, wa_key="wa_blog"):
    t = T[lang]
    return f"""<footer><div class="wrap"><div class="foot">
<div><img src="{up}assets/logo-white-web.png" alt="Multi+ USA" width="217" height="40" loading="lazy"><p style="margin:0;max-width:320px">{t['tag']}</p></div>
<div><h4>Consórcio</h4><ul><li><a href="{home}#simulador">{t['sim']}</a></li><li><a href="{home}#como-funciona">{t['how']}</a></li><li><a href="{home}#duvidas">{t['faq']}</a></li><li><a href="{home}blog/">Blog</a></li></ul></div>
<div><h4>{t['contact']}</h4><ul><li><a href="{WA}{quote(t['wa_site'])}">WhatsApp (475) 206-9136</a></li><li><a href="https://www.instagram.com/multimaisusa/" rel="noopener">Instagram @multimaisusa</a></li><li>Brookfield, CT</li></ul></div>
<div><h4>Legal</h4><ul><li><a href="{home}{t['privurl']}">{t['priv']}</a></li></ul></div></div>
<div class="legal"><p style="margin:0">{t['legal']}</p><p style="margin:0">© 2026 Multi+ USA. {t['mark']}</p></div></div></footer>
<a class="wa-float" href="{WA}{quote(t[wa_key])}" aria-label="{t['talk']}"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5-4.5-.1-.2-1.2-1.6-1.2-3s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .7.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.5.5c-.2.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.2.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.3.1.8-.2 1.6z"/></svg></a>
<div class="mbar"><a class="btn btn-line" href="{home}#simulador">{t['simular']}</a><a class="btn btn-gold" href="{WA}{quote(t[wa_key])}">WhatsApp</a></div>
<script>(function(){{var n=document.getElementById("nav"),b=document.getElementById("menuBtn");b.addEventListener("click",function(){{var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o)}})}})();</script>
<script src="https://docs.flydigitalmkt.com/js/external-tracking.js" data-tracking-id="tk_1880ce569cae40448381d5aa2281cbd0" defer></script>
</body>
</html>
"""

def card(lang, p, href, imgp):
    t = T[lang]
    return f'<a class="post rv" href="{href}{p["slug"]}/"><img src="{imgp}img/{p["cover"]}" alt="{html.escape(p["alt"])}" width="1200" height="630" loading="lazy"><div><small>{dt(p["date"],lang)} · {p["read"]} {t["read"]}</small><h3>{html.escape(p["title"])}</h3><p>{html.escape(p["desc"])}</p><span class="more">{t["more"]}</span></div></a>'

def build_blog(lang, P):
    t = T[lang]; pre = "en/" if lang=="en" else ""
    blogdir = os.path.join(ROOT, pre, "blog")
    for p in P:
        d = os.path.join(blogdir, p["slug"]); os.makedirs(d, exist_ok=True)
        path = f"{pre}blog/{p['slug']}/"; up = "../../" + ("../" if lang=="en" else ""); home = "../../"
        ld = {"@context":"https://schema.org","@type":"BlogPosting","headline":p["title"],"description":p["desc"],"datePublished":p["date"],"dateModified":p["date"],"inLanguage":t["html"],"image":f"{SITE}/img/{p['cover']}","mainEntityOfPage":f"{SITE}/{path}","author":{"@type":"Organization","name":"Multi+ USA","url":f"{SITE}/"},"publisher":{"@type":"Organization","name":"Multi+ USA","logo":{"@type":"ImageObject","url":f"{SITE}/assets/logo-color-web.png"}}}
        extra = '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'
        sw = langsw(lang, up+f"blog/{p['slug']}/", up+f"en/blog/{p['slug']}/")
        src = "".join(f'<li><a href="{u}" rel="noopener">{html.escape(n)}</a></li>' for n,u in p["sources"])
        others = [o for o in P if o["slug"]!=p["slug"]][:2]
        body = f"""<main>
<section class="art-hero dark" style="padding-bottom:0"><div class="wrap"><a href="../" style="color:#c3cde4;text-decoration:none;font-weight:700;font-size:14px">← Blog</a><br><br><span class="eyebrow">{t['guide']} · {p['read']} {t['read']}</span><h1>{html.escape(p['title'])}</h1><p class="meta">{t['team']} · {dt(p['date'],lang)}</p></div>
<div class="art-cover"><img src="{up}img/{p['cover']}" alt="{html.escape(p['alt'])}" width="1200" height="630"></div></section>
<article class="article">{p['body']}</article>
<div class="sources"><h4>{t['sources']}</h4><ul>{src}</ul><p>{t['illus']}</p></div>
<div class="art-cta"><div class="final-box"><h2>{t['final1']} <em class="gold">{t['final2']}</em></h2><a class="btn btn-gold" href="{home}#simulador">{t['simusd']}</a></div></div>
<section style="padding-top:0"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">{t['also']}</span></div></div><div class="posts blog-grid">{''.join(card(lang,o,'../',up) for o in others)}</div></div></section>
</main>
"""
        out = head(lang, p["title"]+" · Multi+ USA", p["desc"], path, up, f"{SITE}/img/{p['cover']}", extra) + header(lang, up, home, sw) + body + foot(lang, home, up)
        open(os.path.join(d,"index.html"),"w").write(out)
    up = "../" + ("../" if lang=="en" else ""); home = "../"
    sw = langsw(lang, up+"blog/", up+"en/blog/")
    idx = f"""<main><section class="art-hero dark" style="padding-bottom:90px"><div class="wrap" style="max-width:var(--wrap)"><span class="eyebrow">{t['be']}</span><h1>{t['bh']}</h1><p class="lead">{t['bl']}</p></div></section>
<section><div class="wrap"><div class="posts blog-grid">{''.join(card(lang,p,'',up) for p in P)}</div></div></section></main>
"""
    os.makedirs(blogdir, exist_ok=True)
    open(os.path.join(blogdir,"index.html"),"w").write(head(lang, t["bt"], t["bd"], f"{pre}blog/", up, typ="website") + header(lang, up, home, sw) + idx + foot(lang, home, up))

def fill_teaser(h, lang, P, imgp):
    teaser = "".join(card(lang,p,"blog/",imgp) for p in P[:3])
    return re.sub(r'(<div class="posts" id="posts">).*?(</div>\n  </div>\n</section>)', lambda m: m.group(1)+teaser+m.group(2), h, count=1, flags=re.S)

# 1) PT blog + PT homepage teaser
build_blog("pt", posts.POSTS)
pt = open(os.path.join(ROOT,"index.html")).read()
pt = fill_teaser(pt, "pt", posts.POSTS, "")
open(os.path.join(ROOT,"index.html"),"w").write(pt)

# 2) EN homepage generated from PT homepage
en = pt
missing = [a for a,b in HOME_PAIRS if a not in en]
if missing: raise SystemExit("EN pairs not found:\n" + "\n".join(m[:90] for m in missing))
for a,b in HOME_PAIRS: en = en.replace(a,b)
en = fill_teaser(en, "en", posts_en.POSTS, "../")
en = re.sub(r'(href|src)="(assets/|img/|favicon\.png|apple-touch-icon\.png)', r'\1="../\2', en)
en = en.replace('href="privacidade/"','href="privacy/"')
leftover = [w for w in ["Você","você","Simulação","Olá","mês","Dúvidas","Consórcio de imóveis no Brasil ·"] if w in re.sub(r'<script.*?</script>','',en,flags=re.S)]
if leftover: print("WARN possible untranslated:", leftover)
os.makedirs(os.path.join(ROOT,"en"),exist_ok=True)
open(os.path.join(ROOT,"en","index.html"),"w").write(en)

# 3) EN blog + privacy
build_blog("en", posts_en.POSTS)
os.makedirs(os.path.join(ROOT,"en","privacy"),exist_ok=True)
open(os.path.join(ROOT,"en","privacy","index.html"),"w").write(PRIVACY_EN)

# 4) sitemap with hreflang
pages = ["", "blog/"] + [f"blog/{p['slug']}/" for p in posts.POSTS] + ["privacidade/"]
def enp(p): return "en/" + p.replace("privacidade/","privacy/")
x = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for p in pages:
    for u in (p, enp(p)):
        x.append(f'<url><loc>{SITE}/{u}</loc><lastmod>2026-12-22</lastmod><xhtml:link rel="alternate" hreflang="pt-BR" href="{SITE}/{p}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}/{enp(p)}"/></url>')
x.append("</urlset>")
open(os.path.join(ROOT,"sitemap.xml"),"w").write("\n".join(x)+"\n")
print("built pt+en", len(posts.POSTS), len(posts_en.POSTS))
