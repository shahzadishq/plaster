import numpy as np,cv2
rng=np.random.default_rng(4);W,H=1600,1000
def fbm(sx,sy,o=5):
    a=np.zeros((H,W),np.float32);k=1
    for i in range(o):
        g=rng.random((max(2,int(sy*2**i))+2,max(2,int(sx*2**i))+2)).astype(np.float32);a+=k*cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);k*=.55
    return cv2.normalize(a,None,0,1,cv2.NORM_MINMAX)
# Wischspuren des Einwaschers: verbogene Streifen
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
w=fbm(2,2,3);s=yy/H*7+np.sin(xx/W*5+1)*1.1+w*2.2
bands=.5+.5*np.sin(s*2*np.pi*.5);fine=.5+.5*np.sin(s*40+fbm(3,8,4)*16)
t=cv2.normalize(.5*bands+.2*fine+.62*fbm(4,5,6),None,0,1,cv2.NORM_MINMAX);t=np.clip((t-.18)/.62,0,1)
h=np.zeros((H,W),np.float32)
T=t.copy()
def stamp(n,rmin,rmax,p,dens,dur=1.):
    c=0
    for _ in range(n):
        x,y=rng.integers(0,W),rng.integers(0,H)
        if rng.random()>dens(t[y,x]):continue
        r=rmin+(rmax-rmin)*rng.random()**p;R=int(r)+1
        x0,x1,y0,y1=max(0,x-R),min(W,x+R+1),max(0,y-R),min(H,y+R+1)
        d=((xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2)/(r*r)
        b=np.sqrt(np.clip(1-d,0,1))*r
        base=h[y0:y1,x0:x1];m=b+rng.random()*2*(b>0)>base;base[m]=(b+0)[m];T[y0:y1,x0:x1][m&(b>0)]*=dur;c+=1
    return c
stamp(210000,1.1,3.0,2.0,lambda v:max(0,v*1.5-.25));T=cv2.GaussianBlur(T,(0,0),1);stamp(5200,3,8.5,2.4,lambda v:max(0,v-.42)*2,.8);stamp(170,8,19,2.2,lambda v:max(0,v-.5)*2,.62)
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
nz=1/np.sqrt(gx*gx+gy*gy+1);nx,ny=-gx*nz,-gy*nz
out=np.dstack([T*255,(ny*.5+.5)*255,(nx*.5+.5)*255]).clip(0,255).astype(np.uint8)
cv2.imwrite('schaum.png',out)
# Vorschau
L=np.array([-.45,-.62,.64]);sp=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)[...,None];rim=(1-nz)[...,None]
bg=cv2.resize(cv2.imread('/home/claude/plaster/public/assets/469479909_122124989606401905_1792001857027702583_n.jpg'),(W,1067))[:H];bg=cv2.GaussianBlur(bg,(0,0),20).astype(np.float32)/255
wh=np.clip(.26+.72*T,0,1)[...,None];c=(bg*.8+.17)*(1-wh)+np.array([.995,.985,.965])*wh
c=c*(.93+.11*(sp-.64)/.36)-rim*.10*wh+rim**3*.25+(sp**70)*.35
cv2.imwrite('v.jpg',(c.clip(0,1)*255).astype(np.uint8))
S=(.93+.11*(sp-.64)/.36)-rim*.10*wh+rim**3*.25+(sp**70)*.35
g=np.vstack([T*255,np.clip((S[...,0]-.6)/.8,0,1)*255]).clip(0,255).astype(np.uint8);cv2.imwrite('g.png',g)
