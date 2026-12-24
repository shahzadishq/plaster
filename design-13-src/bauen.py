# Baut public/design-13/index.html aus vorlage.html. Symbole: npm-Paket lucide-static
import re,os,sys
O=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1] if len(sys.argv)>1 else '/tmp/b/node_modules/lucide-static/icons/'
S=[('Unterhaltsreinigung','Büros, Treppenhäuser und Sanitärräume, regelmäßig und nach festem Plan.','sanitaer','50% 36%'),('Glas und Fassade','Streifenfreie Fenster und gepflegte Fassaden, mit der Hebebühne auch weit oben.','fenster','50% 17%'),('Photovoltaik','Saubere Module bringen mehr Ertrag. Wir reinigen schonend und materialgerecht.','pv','50%'),('Reinraum','Für Pharma, Biotechnologie und Elektronik, abgestimmt auf Ihre Vorgaben.','reinraum','50%'),('Bauschluss','Nach Neubau, Umbau oder Sanierung: Staub raus, Schlüssel übergeben.','wasser','50% 26%'),('Gerätevermietung','Professionelle Reinigungsmaschinen zum Mieten, für Betriebe und Privatleute.','geraet','70% 50%'),('Tatortreinigung','Für Angehörige eine schwere Situation. Wir kommen diskret und arbeiten fachgerecht.','himmel','50% 60%')]
z=''.join(f'<a class="zeile" href="#anfrage"><div class="b"><img src="img/{b}.webp" alt="" loading="lazy" style="object-position:{p}"></div><h3>{t}</h3><p>{x}</p>@@arrow-right</a>' for t,x,b,p in S[2:])
g=''.join(f'<a href="#anfrage"><div class="b"><img src="img/{b}.webp" alt="" loading="lazy" style="object-position:{p}"></div><span><h3>{t}</h3>@@arrow-right<p>{x}</p></span></a>' for t,x,b,p in S[:2])
z=f'<div class="gros">{g}</div>'+z
s=open(O+'/vorlage.html').read().replace('@@ZEI',z)
def ic(m):
    v=re.sub(r'<!--.*?-->','',open(D+m[1]+'.svg').read(),flags=re.S)
    return '<svg viewBox="0 0 24 24" aria-hidden="true">'+re.sub(r'\s*\n\s*','',re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1]).strip()+'</svg>'
s=re.sub(r'@@(arrow-right|map-pin|[a-z]+)',ic,s)
open(O+'/../public/design-13/index.html','w').write(s);print(len(s))
