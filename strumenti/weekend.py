"""Link del weekend con anteprima propria: python3 strumenti/weekend.py "2 e 3 gennaio" img/foto.webp
Crea weekend-2-e-3-gennaio.html (porta a /#weekend) e la sua immagine."""
import sys,os
from playwright.sync_api import sync_playwright
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';g0,foto=sys.argv[1:3];n='weekend-'+g0.replace(' ','-');U='https://www.cronacheghiotte.it/'
open('/tmp/w.html','w').write(f'''<meta charset=utf-8><style>@font-face{{font-family:B;src:url(file://{S}font/bodoni-moda-normal.woff2)}}@font-face{{font-family:F;src:url(file://{S}font/figtree.woff2)}}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;display:flex;background:#7a1231;color:#fff;font:500 30px/1.4 F}}img{{width:600px;height:630px;object-fit:cover;object-position:50% 75%}}div{{flex:1;padding:52px 50px;display:flex;flex-direction:column}}h1,.m{{font:400 76px/1.04 B;font-variation-settings:"opsz" 11}}.g{{color:#ffc93c;font-size:38px;margin:20px 0 6px}}.m{{font-size:48px;color:#ffc93c;margin-top:auto;border-top:2px solid #ffc93c;padding-top:20px}}</style><img src="file://{S}{foto}"><div><h1>Cosa fare<br>nel weekend</h1><p class=g>{g0}</p><p>Nel Cuneese, in Piemonte e in Italia</p><p class=m>Cronache ghiotte</p></div>''')
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':1200,'height':630});g.goto('file:///tmp/w.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'{S}img/condividi/{n}.jpg',type='jpeg',quality=86)
t=f'Cosa fare nel weekend, {g0}';d='Feste, presepi, musei e sagre, con i miei cinque da non perdere.'
open(f'{S}{n}.html','w').write(f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} | Cronache ghiotte</title><meta name="description" content="{d}"><meta name="robots" content="noindex">
<meta property="og:type" content="article"><meta property="og:site_name" content="Cronache ghiotte"><meta property="og:locale" content="it_IT">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:url" content="{U}{n}.html"><meta property="og:image" content="{U}img/condividi/{n}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/stile.css"><script>location.replace("/#weekend")</script></head>
<body><main><article class="pag"><h1>{t}</h1><p><a href="/#weekend">Vai agli eventi del weekend</a></p></article></main></body></html>
''');print(n)
