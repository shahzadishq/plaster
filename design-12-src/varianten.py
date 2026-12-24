# Baut public/design-12/leistungen/index.html: fuenf Varianten fuer den Bereich Leistungen
import re,os,sys
O=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1] if len(sys.argv)>1 else '/tmp/b/node_modules/lucide-static/icons/'
src=open(O+'/bauen.py').read();ns={};exec(src[src.index('S=['):src.index("k=''")],ns);S=ns['S']
b=lambda i,x='':f'<img src="../img/{S[i][2]}.webp" alt="" loading="lazy" style="object-position:{S[i][3]}"{x}>'
an=lambda i:'Diskret anfragen' if i==6 else 'Anfragen'
R=range(7)
v1=''.join(f'<li><div class="ra">{b(i)}</div><h3>{S[i][0]}</h3><p>{S[i][1]}</p><a href="../#anfrage">{an(i)}</a></li>' for i in R)
v2=''.join(f'<li class="f{i%4}" style="--i:{i}"><div class="tx"><i>@@{S[i][4]};</i><h3>{S[i][0]}</h3><p>{S[i][1]}</p><a class="btn" href="../#anfrage">{an(i)}</a></div>{b(i)}</li>' for i in R)
P=[(270,190,260),(20,40,240),(545,55,220),(40,335,210),(555,325,230),(300,0,172),(300,472,166)]
v3=''.join(f'<li style="--x:{x/8.2:.2f}%;--y:{y/6.4:.2f}%;--s:{s/8.2:.2f}%;--v:{i*-1.7}s"><button type="button" aria-pressed="false" data-i="{i}">{b(i)}<span>{S[i][0]}</span><b>@@check;</b></button></li>' for i,(x,y,s) in enumerate(P))
W=lambda i,t:f'<span role="button" tabindex="0" class="wo{" an" if i==0 else ""}" data-i="{i}" aria-pressed="{"true" if i==0 else "false"}"><span class="zs"><span class="bi">{b(i)}</span>{t.split(" ")[0]}</span>{t[len(t.split(" ")[0]):]}</span>'
v4='Wir reinigen '+W(0,'Büros')+', '+W(1,'Glas und Fassaden')+', '+W(2,'Solaranlagen')+', '+W(3,'Reinräume')+' und '+W(4,'Neubauten')+'. Wir '+W(5,'vermieten Maschinen')+' und übernehmen diskret die '+W(6,'Tatortreinigung')+'.'
K=lambda i:f'<li style="--n:{i%4}"><a href="../#anfrage"><s></s>{b(i)}<strong>{S[i][0]}</strong><span>{S[i][1]}</span></a></li>'
RUF='<li style="--n:3"><a class="blau" href="tel:+4925729586810"><s></s><i>@@phone;</i><strong>Noch nicht sicher?</strong><span>Rufen Sie an, wir beraten Sie gern.</span><em>02572 958 6810</em></a></li>'
LI='<svg class="seil" viewBox="0 0 1280 80" preserveAspectRatio="none" aria-hidden="true"><path d="M-400-70Q640 170 1680-70" vector-effect="non-scaling-stroke"/></svg>'
v5=f'<div class="leine">{LI}<ul>{"".join(K(i) for i in range(4))}</ul></div><div class="leine">{LI}<ul>{"".join(K(i) for i in range(4,7))}{RUF}</ul></div>'
import json
s=open(O+'/varianten.html').read()
for k,v in dict(V1=v1,V2=v2,V3=v3,V4=v4,V5=v5,DATEN=json.dumps([[x[0],x[1]] for x in S],ensure_ascii=False)).items():s=s.replace('@@'+k+';',v)
def ic(m):
    v=re.sub(r'<!--.*?-->','',open(D+m[1]+'.svg').read(),flags=re.S)
    return '<svg viewBox="0 0 24 24" aria-hidden="true">'+re.sub(r'\s*\n\s*','',re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1]).strip()+'</svg>'
s=re.sub(r'@@([a-z0-9-]+);',ic,s);open(O+'/../public/design-12/leistungen/index.html','w').write(s);print(len(s))
