"""Articolo del weekend, da condividere sui social: python3 strumenti/weekend.py "2 e 3 gennaio" img/foto.webp "Descrizione della foto" 2027-01-01
Legge gli eventi (E) e i cinque scelti (T) da index.html. Crea notizie/cosa-fare-weekend-….html e la sua immagine; gli indirizzi corti portano lì.
Senza og:url e canonical apposta: se Facebook ricorda una vecchia anteprima basta aggiungere ?f=5 al link.
Poi: aggiungere la riga in N (index.html) e lanciare strumenti/pagine.py."""
import sys,os,re,json,html
from PIL import Image
from playwright.sync_api import sync_playwright
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';g0,foto,alt,data=sys.argv[1:5];n='cosa-fare-weekend-'+g0.replace(' ','-');U='https://www.cronacheghiotte.it/'
src=open(S+'index.html').read();e=lambda s:html.escape(s,quote=True)
E=json.loads(re.search(r'^const E=(\[.*?\]\]);',src,re.M|re.S)[1]);T=json.loads(re.search(r'^const T=(\[.*?\])',src,re.M)[1])
t=f'Cosa fare nel weekend, {g0}';d='I miei cinque da non perdere, e poi presepi, feste e musei nel Cuneese, in Piemonte e in Italia.'
a,b=Image.open(S+foto).size;u=f'{U}notizie/{n}.html';im=f'{U}img/condividi/{n}-foto5.jpg';w=800 if a/b>1.25 else 560
# Anteprima: foto a tutto campo, scritta piccola al centro: Facebook può tagliare i lati, quindi tutto sta nei 480 px centrali
open('/tmp/w.html','w').write(f'''<meta charset=utf-8><style>@font-face{{font-family:B;src:url(file://{S}font/bodoni-moda-normal.woff2)}}@font-face{{font-family:F;src:url(file://{S}font/figtree.woff2)}}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;position:relative;color:#fff;font:500 30px/1.2 F}}img{{display:block;width:1200px;height:630px;object-fit:cover;object-position:50% 60%}}div{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:#1a0d1266}}h1{{font:400 56px/1.08 B;font-variation-settings:"opsz" 11;width:400px}}p{{color:#ffc93c;margin-top:14px;font-size:28px}}</style><img src="file://{S}{foto}"><div><h1>Cosa fare nel weekend</h1><p>{g0}</p></div>''')
with sync_playwright() as p:
    k=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}));g=k.new_page(viewport={'width':1200,'height':630});g.goto('file:///tmp/w.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'{S}img/condividi/{n}-foto5.jpg',type='jpeg',quality=90)
def riga(x):
    q=x[1]+(', '+('ore ' if x[2][0].isdigit() else '')+x[2] if x[2] else '')
    return f'<li><strong>{x[4]}</strong><br>{x[3]}. {q}. {x[5]}</li>\n'
c='<h2>I miei cinque da non perdere</h2>\n<ul>\n'+''.join(riga(next(x for x in E if x[4]==s)) for s in T)+'</ul>\n'
for z,h in(('Cuneese','Nel Cuneese'),('Piemonte','In Piemonte'),('Italia','In Italia')):
    q=[x for x in E if x[0]==z and x[4] not in T]
    if q:c+=f'<h2>{h}</h2>\n'+''.join(f'<h3>{k}</h3>\n<ul>\n'+''.join(riga(x) for x in q if x[7]==k)+'</ul>\n' for k in dict.fromkeys(x[7] for x in q))
m=open(S+'notizie/zampognari-vottignasco.html').read();cima=m[m.index('<body>'):m.index('<main>')];piede=m[m.index('<footer>'):m.index('</footer>')+9]
ld={"@context":"https://schema.org","@type":"Article","headline":t,"description":d,"image":im,"url":u,"inLanguage":"it","author":{"@type":"Person","name":"Tiziana Martino"},"publisher":{"@type":"Organization","name":"Cronache ghiotte"},"datePublished":data}
og=f'''<meta property="og:type" content="article"><meta property="og:site_name" content="Cronache ghiotte"><meta property="og:locale" content="it_IT">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}">
<meta property="og:image" content="{im}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
'''
testa=f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)} | Cronache ghiotte</title>
<meta name="description" content="{e(d)}">
'''+og
cd=f'<div class="cd" data-p="{n}" data-t="{e(t)}"></div>\n'
open(f'{S}notizie/{n}.html','w').write(testa+f'''<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<link rel="stylesheet" href="../stile.css">
<style>.pag ul{{list-style:none;padding:0;margin:0 0 26px;max-width:64ch}}.pag ul li{{border-top:1px solid var(--line);padding:14px 0}}.pag h3{{margin:26px 0 12px;color:var(--vino)}}</style>
</head>
{cima}<main>
<article class="pag">
<p class="k">Weekend</p>
<h1>{t}</h1>
<p class="firma">Di Tiziana Martino</p>
<img alt="{e(alt)}" class="fo" height="{b}" src="../{foto}" width="{a}">
<p>Presepi, treni, castelli e pentole sul fuoco. Comincio dai cinque appuntamenti che ho scelto io, poi trovi tutti gli altri, divisi tra Cuneese, Piemonte e Italia.</p>
{cd}{c}<p class="firma">Prima di partire chiedi sempre conferma agli organizzatori: orari e programmi possono cambiare.</p>
{cd}</article>
<section class="altre"><div class="in"><p><a href="../">Torna alla prima pagina</a></p></div></section>
</main>
{piede}
<script src="../condividi.js"></script>
</body>
</html>
''')
v='weekend-'+g0.replace(' ','-')
for q in (f'{S}{v}.html',f'{S}notizie/{v}.html'):
    open(q,'w').write(testa+f'''<meta name="robots" content="noindex"><script>location.replace("/notizie/{n}.html")</script></head>
<body><p><a href="/notizie/{n}.html">{t}</a></p></body></html>
''');print(n)
