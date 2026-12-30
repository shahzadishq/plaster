"""Trennt die Zweier-Aufnahme (design-10/img/zwei.webp) in zwei einzelne Freisteller."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import colorsys
Q='public/design-10/img/zwei.webp'; Z='public/design-13/img/'
im=Image.open(Q).convert('RGBA'); W,H=im.size
g=[(492,0),(492,340),(495,350),(497,383),(499,417),(499,457),(497,483),(492,517),(484,550),(478,580),(460,650),(452,700),(430,800),(422,H)]
S=4; m=Image.new('L',(W*S,H*S),0)
ImageDraw.Draw(m).polygon([(0,0)]+[(x*S,y*S) for x,y in g]+[(0,H*S)],fill=255)
m=m.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
for name,maske in (('mitarbeiter',m),('kollege',ImageChops.invert(m))):
    t=im.copy(); t.putalpha(ImageChops.multiply(im.getchannel('A'),maske))
    px=t.load()
    for y in range(H):               # gruenes Tuch wird blau
        for x in range(W):
            r,gr,b,a=px[x,y]
            if a and gr>r+12 and gr>b+12:
                h,s,v=colorsys.rgb_to_hsv(r/255,gr/255,b/255)
                r,gr,b=colorsys.hsv_to_rgb(.56,s,v); px[x,y]=(int(r*255),int(gr*255),int(b*255),a)
    t=t.crop(t.getbbox()); t.save(Z+name+'.webp',quality=90); print(name,t.size)

# Gruenes Tuch und gruener Eimer auf zwei Fotos werden blau
import numpy as np
for n,gr in (('wasser',(800,1300)),('fenster',(900,1400))):
    f=Image.open(f'public/design-12/img/{n}.webp').convert('RGB'); f.thumbnail(gr)
    h=np.array(f.convert('HSV')); a=np.array(f).astype(int)
    g=(a[...,1]>a[...,0]+25)&(a[...,1]>a[...,2]+18)
    g=np.array(Image.fromarray((g*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0
    h[...,0]=np.where(g&(h[...,0]>50)&(h[...,0]<130),143,h[...,0])
    Image.fromarray(h,'HSV').convert('RGB').save(Z+n+'.webp',quality=82)
