# Baut public/design-12/index.html aus vorlage.html. Symbole: npm-Paket lucide-static
import re,os,sys
O=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1] if len(sys.argv)>1 else '/tmp/b/node_modules/lucide-static/icons/'
S=[('Unterhaltsreinigung','Büros, Treppenhäuser und Sanitärräume, regelmäßig nach festem Plan.','sanitaer','60% 30%','building-2'),
('Glas und Fassade','Streifenfreie Fenster und gepflegte Fassaden, auch weit oben.','fenster','55% 14%','app-window'),
('Photovoltaik','Saubere Module bringen mehr Ertrag. Wir reinigen sie schonend.','pv','34% 50%','sun'),
('Reinraum','Für Pharma, Biotechnologie und Elektronik, nach Ihren Vorgaben.','reinraum','44% 50%','microscope'),
('Bauschluss','Nach Neubau, Umbau oder Sanierung: Staub raus, Schlüssel übergeben.','hof','60% 10%','hard-hat'),
('Gerätevermietung','Professionelle Maschinen zum Mieten, für Betriebe und Privatleute.','geraet','72% 50%','key-round'),
('Tatortreinigung','In einer schweren Situation kommen wir diskret und arbeiten fachgerecht.','himmel','50% 60%','shield-check')]
k=''.join(f'<li{" class=an" if i==0 else ""}><button type="button" aria-expanded="{"true" if i==0 else "false"}" aria-controls="t{i}">@@{c};{t}@@chevron-right;</button><div class="tf" id="t{i}"><img src="img/{b}.webp" alt="" loading="lazy" style="object-position:{p}"><div><p>{x}</p><a class="btn" href="#anfrage" data-l="{i}" aria-label="{t} anfragen">{"Diskret anfragen" if i==6 else "Anfragen"}</a></div></div></li>' for i,(t,x,b,p,c) in enumerate(S))
o=''.join(f'<option>{t}</option>' for t,*_ in S)+'<option>Etwas anderes</option>'
h={0:'Unterhalts&shy;reinigung',5:'Geräte&shy;vermietung',6:'Tatort&shy;reinigung'}
f=''.join(f'<label><img src="img/{b}.webp" alt="" loading="lazy" style="object-position:{p}"><span>{h.get(i,t)}</span>@@HAK;<input type="checkbox" name="l" value="{t}"{" checked" if i==0 else ""}></label>' for i,(t,x,b,p,c) in enumerate(S))+'<label><div class="bi">@@sparkles;</div><span>Etwas anderes</span>@@HAK;<input type="checkbox" name="l" value="Etwas anderes"></label>'
s=open(O+'/vorlage.html').read().replace('@@KACH;',f).replace('@@KARTEN;',k).replace('@@OPT;',o).replace('@@S5;','@@star;'*5)
def ic(m):
    v=re.sub(r'<!--.*?-->','',open(D+m[1]+'.svg').read(),flags=re.S)
    return '<svg viewBox="0 0 24 24" aria-hidden="true">'+re.sub(r'\s*\n\s*','',re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1]).strip()+'</svg>'
s=s.replace('@@HAK;',ic(re.match(r'(check)','check')).replace('<svg ','<svg class="hak" '))
s=re.sub(r'@@([a-z0-9-]+);',ic,s)
open(O+'/../public/design-12/index.html','w').write(s);print(len(s))
