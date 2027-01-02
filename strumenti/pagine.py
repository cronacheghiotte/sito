"""Crea le pagine degli articoli, le immagini di anteprima, sitemap.xml e 404.html partendo da index.html.
Uso, dalla cartella del sito: python3 strumenti/pagine.py
Un articolo nuovo: si aggiunge in index.html con <div class="cd" data-p="nome-pagina" data-t="Titolo"></div> dentro il suo blocco.
Serve: beautifulsoup4, lxml, pillow, playwright con Chromium."""
import copy,html,json,os,re
from bs4 import BeautifulSoup
from PIL import Image
from playwright.sync_api import sync_playwright
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
U='https://www.cronacheghiotte.it/'
e=lambda s:html.escape(s,quote=True)
src=open(S+'index.html').read();D=BeautifulSoup(src,'lxml')
N={}
for x in re.findall(r'^\[("\d{4}-\d\d-\d\d".*?)\](?:,|\];)$',src,re.M):
    q=json.loads('['+x+']');N[q[6]]=(q[0],q[1],q[3])
def rel(n):
    for t in n.select('[src]'):
        if not t['src'].startswith('http'):t['src']='../'+t['src']
    for t in n.select('[href]'):
        if t['href'].startswith('#'):t['href']='../'+t['href']
        elif t['href'].startswith('notizie/'):t['href']=t['href'][8:]
    return n
def breve(t,m=165):
    o=''
    for f in re.split(r'(?<=[.!?”]) (?=[A-ZÈ“])',t):
        if o and len(o)+len(f)>m:break
        o=(o+' '+f).strip()
    return o if len(o)<=m+40 else o[:m].rsplit(' ',1)[0].rstrip(',;:')+'…'
P=[];visti=set()
for c in D.select('.cd[data-p]'):
    s,t=c['data-p'],c['data-t']
    if s in visti:continue
    visti.add(s);li=c.find_parent('li');art=c.find_parent('article')
    corpo=[];firma=k='';foto=None
    if li:
        k='In giro per paesi';h3=li.h3;sm=h3.small
        firma=f"{li.b.get_text()}, {sm.get_text()}. Di Tiziana Martino"
        q=copy.copy(li)
        for x in [q.b,q.h3,q.select_one('.cd')]:x.decompose()
        for x in q.select('summary'):x.decompose()
        for x in q.select('details'):
            x.div.unwrap();x.unwrap()
        for x in q.find_all('div',class_=False):x.unwrap()
        for x in q.select('h4'):x.name='h2'
        corpo=rel(q).decode_contents()
    elif 'pross' in art['class'] if art.get('class') else False:
        k='Prossimi eventi';firma='24 febbraio 2027, Bra e Salmour (Cuneo)' if s=='pasta-day' else art.select_one('.gg').get_text(' ')
        q=copy.copy(c.parent);q.h3.decompose();q.select_one('.cd').decompose();
        for x in q.select('summary'):x.decompose()
        for x in q.select('details'):
            x.div.unwrap();x.unwrap()
        for x in q.select('h4'):x.name='h2'
        corpo=rel(q).decode_contents()
    else:
        q=copy.copy(art);f=q.select_one('.firma');kk=q.select_one('.k')
        k=kk.get_text() if kk else 'De.Co.';firma=f.get_text() if f else 'Di Tiziana Martino'
        for x in [q.h2,f,kk,q.select_one('.cd')]:
            if x:x.decompose()
        sez=art.find_parent('section');corpo=rel(q).decode_contents()
        if sez.select_one('.art'):
            im=sez.select_one('.art>img')
            if im:corpo=str(rel(BeautifulSoup(str(im),'lxml')).img)+corpo
            elif s=='fozze-ormea':corpo=str(rel(BeautifulSoup(str(D.select_one('.apre>img')),'lxml')).img)+corpo
            a=copy.copy(sez.aside)
            for x in a.select('h3'):x.name='h2'
            corpo+='<!--ASIDE-->'+str(rel(a))
    B=BeautifulSoup(corpo,'lxml');im=B.img
    if im:
        foto=im['src'][3:];im.attrs.pop('loading',None);corpo=B.body.decode_contents()
    d=N[s][2] if s in N else breve(re.sub(r'\s+',' ',B.p.get_text()).strip())
    P.append(dict(s=s,t=t,k=k,firma=firma,corpo=corpo,foto=foto,d=d,data=N.get(s,('',))[0]))
nav=str(rel(BeautifulSoup(str(D.nav),'lxml')).nav);foot=str(rel(BeautifulSoup(str(D.footer),'lxml')).footer)
def testa(t,d,u,img,extra=''):
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)} | Cronache ghiotte</title>
<meta name="description" content="{e(d)}">
{extra}<link rel="stylesheet" href="BASEstile.css">
</head>
<body>
<header><div class="in">
<div class="sotto"><span>Il giornale dei nostri paesi</span><span>www.cronacheghiotte.it</span></div>
<a class="testata" href="BASE">Cronache ghiotte</a>
<p class="autrice">a cura di Tiziana Martino</p>
NAV
</div></header>
'''
def scrivi(p,i):
    u=f"{U}notizie/{p['s']}.html";g=f"{U}img/condividi/{p['s']}.jpg"
    ld={"@context":"https://schema.org","@type":"Article","headline":p['t'],"description":p['d'],"image":g,"url":u,"inLanguage":"it","author":{"@type":"Person","name":"Tiziana Martino"},"publisher":{"@type":"Organization","name":"Cronache ghiotte"}}
    if p['data']:ld["datePublished"]=p['data']
    x=f'''<link rel="canonical" href="{u}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Cronache ghiotte"><meta property="og:locale" content="it_IT">
<meta property="og:title" content="{e(p['t'])} | Cronache ghiotte"><meta property="og:description" content="{e(p['d'])}">
<meta property="og:url" content="{u}"><meta property="og:image" content="{g}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
'''
    alt=[P[(i+j)%len(P)] for j in range(1,5)]
    b,_,a=p['corpo'].partition('<!--ASIDE-->')
    o=testa(p['t'],p['d'],u,g,x).replace('NAV',nav)+f'''<main>
<article class="pag">
<p class="k">{p['k']}</p>
<h1>{p['t']}</h1>
<p class="firma">{p['firma']}</p>
{b}
<div class="cd" data-p="{p['s']}" data-t="{e(p['t'])}"></div>
{a}
</article>
<section class="altre"><div class="in"><h2>Altre storie</h2><ul>
'''+''.join(f'<li><small>{q["k"]}</small><a href="{q["s"]}.html">{q["t"]}</a></li>\n' for q in alt)+f'''</ul><p><a href="../">Torna alla prima pagina</a></p></div></section>
</main>
{foot}
<script src="../condividi.js"></script>
</body>
</html>
'''
    open(f"{S}notizie/{p['s']}.html",'w').write(o.replace('BASE','../'))
def cartolina(g,p):
    f=p['foto'];w=False
    if f:
        a,b=Image.open(S+f).size;w=a/b>1.4
    l=len(p['t'])
    base=f'''<meta charset=utf-8><style>@font-face{{font-family:B;src:url(file://{S}font/bodoni-moda-normal.woff2)}}@font-face{{font-family:F;src:url(file://{S}font/figtree.woff2)}}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;background:#7a1231;color:#fff;font:500 26px F}}.k,.m{{color:#ffc93c}}h1,.m{{font-family:B;font-weight:400;line-height:1.08}}h1{{text-wrap:balance}}h1,.m{{font-variation-settings:"opsz" 11}}'''
    if w:h=base+f'''img{{display:block;width:1200px;height:400px;object-fit:cover;object-position:50% {38 if p['s']=='libro-ministra' else 6}%}}div{{height:230px;padding:0 48px;display:flex;flex-direction:column;justify-content:space-evenly}}h1{{font-size:{50 if l>34 else 64}px;white-space:nowrap}}p{{display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid #ffc93c;padding-top:14px}}.m{{font-size:42px}}</style><img src="file://{S}{f}"><div><h1>{p['t']}</h1><p><span class=m>Cronache ghiotte</span><span>www.cronacheghiotte.it</span></p></div>'''
    else:h=base+f'''body{{display:flex}}img{{width:520px;height:630px;object-fit:cover;object-position:50% 25%}}div{{flex:1;padding:56px 60px;display:flex;flex-direction:column}}.k{{font-size:28px}}h1{{font-size:{62 if f else 92}px;margin:20px 0 auto}}.m{{font-size:{50 if f else 60}px;border-top:2px solid #ffc93c;padding-top:22px;margin-bottom:8px}}</style>{f'<img src="file://{S}{f}">' if f else ''}<div><p class=k>{p['k']}</p><h1>{p['t']}</h1><p class=m>Cronache ghiotte</p><p>www.cronacheghiotte.it</p></div>'''
    if f and 1.25<a/b<=1.4:h=h.replace('</style>','img{width:800px;object-position:50% 50%}div{padding:44px 32px}.k{font-size:24px}h1{font-size:45px}.m{font-size:40px}p{font-size:22px}p.m{font-size:38px;white-space:nowrap}</style>',1)
    tmp='/tmp/cartolina.html';open(tmp,'w').write(h);g.goto('file://'+tmp);g.evaluate('document.fonts.ready');g.wait_for_timeout(200)
    g.screenshot(path=f"{S}img/condividi/{p['s']}.jpg",type='jpeg',quality=86)
os.makedirs(S+'notizie',exist_ok=True);os.makedirs(S+'img/condividi',exist_ok=True)
for i,p in enumerate(P):scrivi(p,i)
with sync_playwright() as pw:
    b=pw.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}))
    g=b.new_page(viewport={'width':1200,'height':630})
    for p in P:cartolina(g,p)
    b.close()
open(S+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in [U]+[f"{U}notizie/{p['s']}.html" for p in P]+[f'{U}notizie/{x}' for x in sorted(os.listdir(S+'notizie')) if x.startswith(('cosa-fare-weekend','cinque-da-non-perdere'))])+'</urlset>\n')
open(S+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {U}sitemap.xml\n')
n4=nav.replace('../','/');open(S+'404.html','w').write((testa('Pagina non trovata','Questa pagina non c’è.','','','<meta name="robots" content="noindex">\n').replace('NAV',n4)+'<main><article class="pag"><h1>Questa pagina non c’è</h1><p>Forse il link è vecchio o è stato copiato a metà.</p><p><a href="/">Vai alla prima pagina</a></p></article></main>\n'+foot.replace('../','/')+'\n</body>\n</html>\n').replace('BASE','/'))
for f,t,d in(('privacy','Privacy','Quali dati passano da Cronache ghiotte, perché e quali diritti hai.'),('cookie','Cookie','Cronache ghiotte non usa cookie: ecco che cosa vuol dire.')):
    open(f'{S}{f}.html','w').write((testa(t,d,'','',f'<link rel="canonical" href="{U}{f}.html">\n').replace('NAV',n4)+f'<main><article class="pag"><h1>{t}</h1><p class="firma">Aggiornata il 1° gennaio 2027</p>\n'+open(f'{S}strumenti/{f}.html').read()+'</article></main>\n'+foot.replace('../','/')+'\n</body>\n</html>\n').replace('BASE','/'))
for p in P:print(p['s'],'|',p['k'],'|',p['firma'],'|',p['foto'],'|',p['d'])
