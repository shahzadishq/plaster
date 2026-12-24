# Baut public/design-14/index.html aus vorlage.html. Symbole: npm-Paket lucide-static
import re,os,sys
O=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1] if len(sys.argv)>1 else '/tmp/b/node_modules/lucide-static/icons/'
S=[('Unterhaltsreinigung','Büros, Treppenhäuser und Sanitärräume, regelmäßig und nach festem Plan.','sanitaer','55% 38%'),('Glas und Fassade','Streifenfreie Fenster und gepflegte Fassaden, mit der Hebebühne auch weit oben.','fenster','55% 14%'),('Photovoltaik','Saubere Module bringen mehr Ertrag. Wir reinigen schonend und materialgerecht.','pv','34% 50%'),('Reinraum','Für Pharma, Biotechnologie und Elektronik, abgestimmt auf Ihre Vorgaben.','reinraum','44% 50%'),('Bauschluss','Nach Neubau, Umbau oder Sanierung: Staub raus, Schlüssel übergeben.','wasser','58% 10%'),('Gerätevermietung','Professionelle Reinigungsmaschinen zum Mieten, für Betriebe und Privatleute.','geraet','72% 50%'),('Tatortreinigung','Für Angehörige eine schwere Situation. Wir kommen diskret und arbeiten fachgerecht.','himmel','50% 60%')]
sh=lambda t:t.replace('tsreinigung','ts&shy;reinigung').replace('tevermietung','te&shy;vermietung')
f=''.join(f'<article class="fa{" an" if i==0 else ""}"><img src="img/{b}.webp" alt="" loading="lazy" style="object-position:{p}"><button type="button" aria-expanded="{"true" if i==0 else "false"}" aria-label="{t} zeigen"><span>{t}</span></button><div class="in"><h3>{sh(t)}</h3><p>{x}</p><a class="btn we" href="#anfrage">{"Diskret anfragen" if i==6 else "Anfragen"} @@arrow-right</a></div></article>' for i,(t,x,b,p) in enumerate(S))
s=open(O+'/vorlage.html').read().replace('@@FA',f).replace('@@S5','@@star'*5)
def ic(m):
    v=re.sub(r'<!--.*?-->','',open(D+m[1]+'.svg').read(),flags=re.S)
    return '<svg viewBox="0 0 24 24" aria-hidden="true">'+re.sub(r'\s*\n\s*','',re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1]).strip()+'</svg>'
s=re.sub(r'@@(arrow-right|map-pin|[a-z]+)',ic,s)
open(O+'/../public/design-14/index.html','w').write(s);print(len(s))
