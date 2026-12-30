"""Baut public/design-13/index.html aus vorlage.html. {{i:name}} wird zum Lucide-Icon.
Icons: npm i lucide-static, Pfad als erstes Argument."""
import re,sys
D=sys.argv[1]
def icon(m):
    s=open(f'{D}/icons/{m[1]}.svg').read()
    s=re.sub(r'<!--.*?-->','',s,flags=re.S); inn=re.sub(r'\s+',' ',re.search(r'<svg[^>]*>(.*)</svg>',s,re.S)[1]).strip()
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{inn}</svg>'
t=re.sub(r'\{\{i:([\w-]+)\}\}',icon,open('design-13-src/vorlage.html').read())
open('public/design-13/index.html','w').write(t); print(len(t))
