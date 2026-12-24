# Schneidet die Mitarbeiter aus den Originalfotos frei. Modell: isnet-general-use.onnx (Pfad als Argument)
import cv2,numpy as np,onnxruntime as ort,glob,os,sys
from PIL import Image
O=os.path.dirname(os.path.abspath(__file__));A=sorted(glob.glob(O+'/../public/assets/*_n.jpg'));Z=O+'/../public/design-12/img/'
s=ort.InferenceSession(sys.argv[1])
def mask(im):
    h,w=im.shape[:2];x=cv2.resize(im[:,:,::-1],(1024,1024)).astype('f4')/255-.5
    m=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]
    m=(m-m.min())/(m.max()-m.min());return cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
def groesste(a,n=1):
    k,l,st,_=cv2.connectedComponentsWithStats((a>.35).astype('u1'));r=np.argsort(-st[1:,4])[:n]+1
    g=cv2.dilate(np.isin(l,r).astype('u1'),np.ones((5,5)));return a*g
def raus(n,im,a,h,q=86):
    # Randfarbe nach innen ziehen, damit kein dunkler oder heller Saum bleibt
    kern=(a>.93).astype('u1');f=im.copy().astype('f4');w=kern.astype('f4')
    b=cv2.GaussianBlur(f*w[...,None],(0,0),4);g=cv2.GaussianBlur(w,(0,0),4)[...,None]
    innen=np.where(g>.02,b/np.maximum(g,.02),f);t=np.clip((.93-a)/.5,0,1)[...,None];f=f*(1-t)+innen*t
    ys,xs=np.where(a>.1);f=f[ys.min():ys.max()+1,xs.min():xs.max()+1];a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    p=Image.fromarray(np.dstack([f[:,:,::-1],a*255]).clip(0,255).astype('u1'));k=h/p.height
    if k<1:p=p.resize((round(p.width*k),h),3)
    p.save(Z+n+'.webp',quality=q,alpha_quality=90);print(n,p.size,os.path.getsize(Z+n+'.webp')//1024,'KB')
lv=lambda m,u,o:np.clip((m-u)/(o-u),0,1)
# 1 Mann mit erhobener Hand (Hero)
im=cv2.imread(A[6])[250:2048,0:1000];raus('hand',im,groesste(lv(mask(im),.45,.92)),1500)
# 2 Fensterputzer mit Abzieher
im=cv2.imread(A[2]);m=mask(im);n=np.zeros_like(m);n[150:1500]=mask(im[150:1500]);z=np.zeros(m.shape,'u1');z[430:700,240:470]=1
m=np.maximum(m,n*z);a=groesste(lv(m,.35,.9))
g=np.zeros((m.shape[0]*4,m.shape[1]*4),'u1')
for P in ([(85,513),(300,411),(474,303),(484,318),(335,398),(322,424),(262,436),(92,526)],[(300,424),(330,424),(362,480),(397,528),(386,544),(372,540),(330,476)]):
    cv2.fillPoly(g,[np.array([(x*4,(y+100)*4) for x,y in P])],255)
g=cv2.resize(g,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_AREA)/255.;a=np.maximum(a,g);a[:, 1110:]=0
raus('putzer',im,a,1500)
# 3 Mann mit Schlauch
im=cv2.imread(A[7])[60:2048];a=lv(mask(im),.4,.85);a[1250:,555:760]=np.where(np.arange(555,760)[None]>570,0,1)*a[1250:,555:760]
a[1500:,740:]=0;raus('schlauch',im[:1905],groesste(a[:1905]),1500)
