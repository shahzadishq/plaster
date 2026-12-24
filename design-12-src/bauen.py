# Baut public/design-12/index.html aus vorlage.html. Symbole: npm-Paket lucide-static
import re,os,sys
O=os.path.dirname(os.path.abspath(__file__));D=(sys.argv[1] if len(sys.argv)>1 else '/tmp/b/node_modules/lucide-static/icons/')
S=[('Unterhaltsreinigung','Büros, Treppenhäuser und Sanitärräume, regelmäßig und nach festem Plan.','s-unterhalt','40% 45%','72%'),
('Glas und Fassade','Streifenfreie Fenster und gepflegte Fassaden, mit der Hebebühne auch weit oben.','glas-sauber','80% 40%','14%'),
('Photovoltaik','Saubere Module bringen mehr Ertrag. Wir reinigen schonend und materialgerecht.','pv','50% 50%','50%'),
('Reinraum','Für Pharma, Biotechnologie und Elektronik, abgestimmt auf Ihre Vorgaben.','reinraum','50% 50%','74%'),
('Bauschluss','Nach Neubau, Umbau oder Sanierung: Staub raus, Schlüssel übergeben.','s-bau','60% 50%','20%'),
('Gerätevermietung','Professionelle Reinigungsmaschinen zum Mieten, für Betriebe und Privatleute.','geraet','70% 50%','24%'),
('Tatortreinigung','Für Angehörige eine schwere Situation. Wir kommen diskret und arbeiten fachgerecht.','','','50%')]
fe=''
for n,(t,x,b,p,s) in enumerate(S):
    im=f'<img src="img/{b}.webp" alt="" loading="lazy" style="object-position:{p}">' if b else ''
    ja=''.join(f'<i style="--i:{i}"></i>' for i in range(14))
    fe+=f'<a class="fe{"" if b else " zu"}" href="#anfrage" style="--v:{[0,.14,.28,0,.12,.24,0][n]}"><div class="gl" style="--s:{s}">{im}<div class="ja" aria-hidden="true">{ja}</div></div><div class="bank"><h3>{t}</h3><p>{x}</p><span>{"Anfragen" if b else "Diskret anfragen"} @@arrow-right</span></div></a>'
# Figuren
def l(p,c,w=8.5): return f'<path d="M{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def hand(x,y,h=True): return f'<circle cx="{x}" cy="{y}" r="5" fill="{"#1c8fd6" if h else "var(--s)"}"/>'
T,H='var(--t)','var(--s)'
ARM={'ab':(l('24 50 18 66',T,10)+l('17 68 16 80',H,7),(16,84)),'huefte':(l('24 50 12 64',T,10)+l('12 66 21 78',H,7),(22,79))}
ARMR={'ab':(l('48 50 54 66',T,10)+l('55 68 56 80',H,7),(56,84)),'wink':(l('48 50 59 44',T,10)+l('60 42 63 26',H,7),(64,20)),'huefte':(l('48 50 60 64',T,10)+l('60 66 51 78',H,7),(50,79)),'vorn':(l('48 50 57 62',T,10)+l('57 63 62 58',H,7),(64,56))}
haar={'kurz':'<path d="M24.500 21C23 8 49 8 47.500 21C45 15 40 14 36 14S27 15 24.500 21Z" fill="var(--h)"/>','lang':'<path d="M23 38C20 6 52 6 49 38L44 36V20C38 19 32 18 28 20V36Z" fill="var(--h)"/>','dutt':'<circle cx="36" cy="6" r="5.500" fill="var(--h)"/><path d="M24.500 22C23 7 49 7 47.500 22C44 15 28 15 24.500 22Z" fill="var(--h)"/>','bart':'<path d="M24.500 20C24 9 48 9 47.500 20C44 14 28 14 24.500 20Z" fill="var(--h)"/><path d="M25 24C25 38 47 38 47 24C44 28 40 27.500 36 27.500S28 28 25 24Z" fill="var(--h)"/>','glatze':'','kappe':'<path d="M24.500 19C24 7 48 7 47.500 19H53V21.500H24.500Z" fill="#0a9cdd"/>'}
ger={'mop':'<path d="M64 14V132" stroke="#c7d3db" stroke-width="3.500" stroke-linecap="round"/><path d="M55 130H73L75 138H53Z" fill="#0a9cdd"/>','abz':'<path d="M64 22V4" stroke="#0b2a5c" stroke-width="3.500"/><path d="M52 3H76" stroke="#0a9cdd" stroke-width="5" stroke-linecap="round"/>','eimer':'<path d="M7 98C7 84 25 84 25 98" stroke="#0b2a5c" stroke-width="2" fill="none"/><path d="M5 98H27L24 118H8Z" fill="#0a9cdd"/>'}
def person(id,hr,al,ar,g=None,arbeit=True):
    a,ha=ARM[al];b,hb=ARMR[ar]
    logo='<path d="M40 55H46" stroke="#5cc0ee" stroke-width="3" stroke-linecap="round"/>' if arbeit else ''
    return f'<symbol id="{id}" viewBox="0 0 72 140" overflow="visible">{ger[g] if g=="mop" else ""}<path d="M26 82H46L48 131H38L36 96L34 131H24Z" fill="var(--p)"/><path d="M20 137C20 131 24 130 34 130V137ZM52 137C52 131 48 130 38 130V137Z" fill="#10151d"/>{ger[g] if g=="eimer" else ""}{a}{b}<path d="M22 52C22 45 27 43 31 42H41C45 43 50 45 50 52L48 88H24Z" fill="{T}"/>{logo}<path d="M31 34H41V42C39 46 33 46 31 42Z" fill="{H}"/><ellipse cx="36" cy="23" rx="11" ry="12.500" fill="{H}"/>{haar[hr]}<circle cx="32" cy="23" r="1.300" fill="#1c1c22"/><circle cx="40" cy="23" r="1.300" fill="#1c1c22"/><path d="M32 28.500C34 31 38 31 40 28.500" stroke="{"#fff" if hr=="bart" else "#7a3b2c"}" stroke-width="1.600" fill="none" stroke-linecap="round"/>{ger[g] if g=="abz" else ""}{hand(*ha,arbeit)}{hand(*hb,arbeit)}</symbol>'
sym=''.join(person(f'p{i}',*v) for i,v in enumerate([('kurz','ab','ab'),('bart','huefte','huefte'),('dutt','ab','vorn','mop'),('glatze','ab','wink'),('lang','huefte','ab'),('kappe','ab','ab','eimer'),('kurz','huefte','wink','abz'),('dutt','ab','wink'),('bart','ab','vorn','mop'),('lang','ab','ab','eimer')]))
sym+=person('k0','kurz','ab','wink',None,False)+person('k1','bart','huefte','ab',None,False)+person('k2','lang','ab','wink',None,False)+person('k3','glatze','ab','huefte',None,False)
Z=[('Wir bedanken uns für die super schnelle Bedienung und der sauberen Arbeit. Ich kann die Firma Pläster nur empfehlen.','Dr Phone','#e8b893','#2b2019','#0a9cdd'),('Sehr gute und saubere Arbeit!','Philipp Wimber','#f3cfb3','#8c5e34','#5b7fa6'),('Wir sind seit Jahren zufriedene Kunden der Firma Pläster. Sehr freundlicher Umgang.','Edda','#f7dcc6','#8f9499','#0b2a5c'),('Tolle und höfliche Mitarbeiter, zuverlässig und ordentlich. Ist weiterzuempfehlen.','Carsten Schmidt','#f3cfb3','#5a3a22','#0071ae')]
zit=''.join(f'<figure><blockquote><span class="st" aria-hidden="true">@@S5</span>„{t}“</blockquote><div class="sprecher"><svg class="ps" viewBox="0 0 72 100" aria-hidden="true" style="--s:{s};--h:{h};--t:{c};--p:#34496b"><use href="#k{i}" width="72" height="140"/></svg><figcaption>{n}</figcaption></div></figure>' for i,(t,n,s,h,c) in enumerate(Z))
s=open(O+'/vorlage.html').read()
for k,v in dict(SYM=sym,FE=fe,ZIT=zit).items(): s=s.replace('@@'+k,v)
s=s.replace('@@S5','@@star'*5)
def ic(m):
    v=re.sub(r'<!--.*?-->','',open(D+m[1]+'.svg').read(),flags=re.S)
    return '<svg viewBox="0 0 24 24" aria-hidden="true">'+re.sub(r'\s*\n\s*','',re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1]).strip()+'</svg>'
s=re.sub(r'@@((?:arrow-left|arrow-right|phone-call|map-pin|[a-z]+))',ic,s)
open(O+'/../public/design-12/index.html','w').write(s);print(len(s))
