# Builds /blog/ pages and the homepage teaser from _build/posts.py
import os, re, html, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts import POSTS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
def dt(d):
    y,m,dd = d.split("-"); return f"{int(dd)} de {MES[int(m)-1]} de {y}"
WA = "https://wa.me/14752069136?text=" 
from urllib.parse import quote

def head(title, desc, canon, depth, img=None, extra=""):
    up = "../" * depth
    img = img or "https://multimaisusa.com/og.jpg"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#041b47">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Multi+ USA">
<meta property="og:url" content="{canon}">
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
<header class="hdr scrolled"><div class="wrap"><a class="brand" href="{up}" aria-label="Multi+ USA, início"><img src="{up}assets/logo-white-web.png" alt="Multi+ USA" width="228" height="42"></a>
<nav class="nav" id="nav" aria-label="Principal"><a href="{up}#simulador">Simulador</a><a href="{up}#como-funciona">Como funciona</a><a href="{up}blog/">Blog</a><a class="btn btn-gold" href="{up}#simulacao">Quero minha simulação</a></nav>
<button class="menu-btn" id="menuBtn" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg></button></div></header>
"""

def foot(depth):
    up = "../" * depth
    return f"""<footer><div class="wrap"><div class="foot">
<div><img src="{up}assets/logo-white-web.png" alt="Multi+ USA" width="217" height="40" loading="lazy"><p style="margin:0;max-width:320px">Consórcio de imóveis no Brasil para brasileiros que moram nos Estados Unidos.</p></div>
<div><h4>Consórcio</h4><ul><li><a href="{up}#simulador">Simulador</a></li><li><a href="{up}#como-funciona">Como funciona</a></li><li><a href="{up}#duvidas">Dúvidas</a></li><li><a href="{up}blog/">Blog</a></li></ul></div>
<div><h4>Contato</h4><ul><li><a href="{WA}{quote('Olá! Vim pelo site da Multi+ USA.')}">WhatsApp (475) 206-9136</a></li><li><a href="https://www.instagram.com/multimaisusa/" rel="noopener">Instagram @multimaisusa</a></li><li>Brookfield, CT</li></ul></div>
<div><h4>Legal</h4><ul><li><a href="{up}privacidade/">Política de Privacidade</a></li></ul></div></div>
<div class="legal"><p style="margin:0">Conteúdo informativo, não é recomendação financeira nem jurídica. Condições de cada plano dependem da administradora e do contrato. Contemplação por sorteio ou lance, sem data garantida.</p><p style="margin:0">© 2026 Multi+ USA. Multi+ é marca da Multi+ Seguros e Soluções Financeiras, usada com autorização.</p></div></div></footer>
<a class="wa-float" href="{WA}{quote('Olá! Vim pelo blog da Multi+ USA.')}" aria-label="Falar no WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5-4.5-.1-.2-1.2-1.6-1.2-3s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .7.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.5.5c-.2.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.2.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.3.1.8-.2 1.6z"/></svg></a>
<div class="mbar"><a class="btn btn-line" href="{up}#simulador">Simular</a><a class="btn btn-gold" href="{WA}{quote('Olá! Vim pelo blog da Multi+ USA.')}">WhatsApp</a></div>
<script>(function(){{var n=document.getElementById("nav"),b=document.getElementById("menuBtn");b.addEventListener("click",function(){{var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o)}})}})();</script>
</body>
</html>
"""

def card(p, prefix):
    return f"""<a class="post rv" href="{prefix}{p['slug']}/"><img src="{prefix.replace('blog/','')}{'../' if prefix=='' else ''}img/{p['cover']}" alt="{html.escape(p['alt'])}" width="1200" height="630" loading="lazy"><div><small>{dt(p['date'])} · {p['read']} de leitura</small><h3>{html.escape(p['title'])}</h3><p>{html.escape(p['desc'])}</p><span class="more">Ler artigo →</span></div></a>"""

# article pages
for p in POSTS:
    d = os.path.join(ROOT, "blog", p["slug"]); os.makedirs(d, exist_ok=True)
    canon = f"https://multimaisusa.com/blog/{p['slug']}/"
    ld = {"@context":"https://schema.org","@type":"BlogPosting","headline":p["title"],"description":p["desc"],"datePublished":p["date"],"dateModified":p["date"],"inLanguage":"pt-BR","image":f"https://multimaisusa.com/img/{p['cover']}","mainEntityOfPage":canon,"author":{"@type":"Organization","name":"Multi+ USA","url":"https://multimaisusa.com/"},"publisher":{"@type":"Organization","name":"Multi+ USA","logo":{"@type":"ImageObject","url":"https://multimaisusa.com/assets/logo-color-web.png"}}}
    extra = '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'
    src = "".join(f'<li><a href="{u}" rel="noopener">{html.escape(t)}</a></li>' for t,u in p["sources"])
    others = [o for o in POSTS if o["slug"]!=p["slug"]][:2]
    body = f"""<main>
<section class="art-hero dark" style="padding-bottom:0"><div class="wrap"><a href="../" style="color:#c3cde4;text-decoration:none;font-weight:700;font-size:14px">← Blog</a><br><br><span class="eyebrow">Guia · {p['read']} de leitura</span><h1>{html.escape(p['title'])}</h1><p class="meta">Equipe Multi+ USA · {dt(p['date'])}</p></div>
<div class="art-cover"><img src="../../img/{p['cover']}" alt="{html.escape(p['alt'])}" width="1200" height="630"></div></section>
<article class="article">{p['body']}</article>
<div class="sources"><h4>Fontes</h4><ul>{src}</ul><p>Imagens ilustrativas.</p></div>
<div class="art-cta"><div class="final-box"><h2>Quer ver quanto fica <em class="gold">para você?</em></h2><a class="btn btn-gold" href="../../#simulador">Simular em dólar</a></div></div>
<section style="padding-top:0"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Leia também</span></div></div><div class="posts blog-grid">{''.join(card(o,'../') .replace('src="../img','src="../../img') for o in others)}</div></div></section>
</main>
"""
    open(os.path.join(d,"index.html"),"w").write(head(p["title"]+" · Multi+ USA", p["desc"], canon, 2, f"https://multimaisusa.com/img/{p['cover']}", extra)+body+foot(2))

# blog index
cards = "".join(card(p,"") .replace('src="../img','src="../img') for p in POSTS)
idx = f"""<main><section class="art-hero dark" style="padding-bottom:90px"><div class="wrap" style="max-width:var(--wrap)"><span class="eyebrow">Blog Multi+ USA</span><h1>Para decidir <em class="gold">com calma.</em></h1><p class="lead">Guias diretos, em português, para quem mora nos EUA e quer entender o consórcio de imóveis antes de entrar.</p></div></section>
<section><div class="wrap"><div class="posts blog-grid">{cards}</div></div></section></main>
"""
os.makedirs(os.path.join(ROOT,"blog"),exist_ok=True)
open(os.path.join(ROOT,"blog","index.html"),"w").write(head("Blog · Multi+ USA","Guias em português sobre consórcio de imóveis para brasileiros que moram nos EUA.","https://multimaisusa.com/blog/",1)+idx+foot(1))

# homepage teaser (first 3)
h = open(os.path.join(ROOT,"index.html")).read()
teaser = "".join(card(p,"blog/").replace('src="img','src="img') for p in POSTS[:3])
h = re.sub(r'<div class="posts" id="posts">.*?</div>\n  </div>\n</section>', '<div class="posts" id="posts">'+teaser+'</div>\n  </div>\n</section>', h, count=1, flags=re.S)
if "<!--POSTS-->" in h: h = h.replace("<!--POSTS-->", teaser)
open(os.path.join(ROOT,"index.html"),"w").write(h)

# sitemap
urls = ["https://multimaisusa.com/","https://multimaisusa.com/blog/"]+[f"https://multimaisusa.com/blog/{p['slug']}/" for p in POSTS]+["https://multimaisusa.com/privacidade/"]
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>2026-12-22</lastmod></url>\n" for u in urls)+"</urlset>\n")
print("built", len(POSTS))
