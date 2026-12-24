import bpy,sys,math,random,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
D=sys.argv[1]=='d'; W=int(sys.argv[2]); H=int(sys.argv[3]); S=int(sys.argv[4]); OUT=sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
hx=lambda c:(*[f(int(c[i:i+2],16)/255) for i in(1,3,5)],1)
def mat(c,r=.5,m=0,t=0,e=0,dirt=.75):
    x=bpy.data.materials.new('m');x.use_nodes=True;n=x.node_tree;b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hx(c);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    b.inputs['Transmission Weight'].default_value=t;b.inputs['IOR'].default_value=1.15 if t else 1.45
    if e:b.inputs['Emission Color'].default_value=hx(c);b.inputs['Emission Strength'].default_value=0.08 if D else e
    if D and dirt:
        b.inputs['Roughness'].default_value=.95;b.inputs['Metallic'].default_value=0;b.inputs['Transmission Weight'].default_value=t*.25
        g=n.nodes.new('ShaderNodeNewGeometry');no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.1;no.inputs['Detail'].default_value=9;no.inputs['Roughness'].default_value=.68
        ra=n.nodes.new('ShaderNodeMapRange');ra.inputs['From Min'].default_value=.3;ra.inputs['From Max'].default_value=.68;ra.inputs['To Min'].default_value=dirt*.55;ra.inputs['To Max'].default_value=min(.97,dirt*1.25)
        mi=n.nodes.new('ShaderNodeMix');mi.data_type='RGBA';mi.inputs[6].default_value=hx(c);mi.inputs[7].default_value=hx('#7d7566')
        n.links.new(g.outputs['Position'],no.inputs['Vector']);n.links.new(no.outputs[0],ra.inputs[0]);n.links.new(ra.outputs[0],mi.inputs[0]);n.links.new(mi.outputs[2],b.inputs['Base Color'])
    return x
WS=mat('#f8fbfd',.55);WAND=mat('#dcedf7',.8);WANDB=mat('#8fd0ee',.8);LOGO=mat('#0a9cdd',.4);NAVY=mat('#0b2a5c',.45);GELB=mat('#ffc814',.4)
HOLZ=mat('#d9b382',.6);BETON=mat('#a9adb0',.95);BOD=mat('#e9eff3',.25);BLAUB=mat('#bfe3f4',.35);GR=mat('#4fae6b',.9);GR2=mat('#7cc68c',.9);STAMM=mat('#8a6a4a',.9)
GLAS=mat('#a6dff7',.04,t=.4);SOL=mat('#12377a',.12,m=.35);ALU=mat('#e3e9ee',.25,m=.8);SCHW=mat('#1d2530',.6);HAUT=mat('#e0ac86',.6,dirt=0);HAAR=mat('#3a2a22',.8,dirt=0);PFL=mat('#d3dde4',.9);RAS=mat('#cfe8c4',1)
LICHT=mat('#ffffff',e=2.2);LICHTB=mat('#c8f1ff',e=2.4);KART=mat('#c89b62',.9);ORA=mat('#ff7a1a',.6);PORZ=mat('#ffffff',.12);ROT=mat('#e8503a',.5)
def fin(o,m,bev=0,sm=True):
    o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    if sm:
        for p in o.data.polygons:p.use_smooth=True
        o.data.set_sharp_from_angle(angle=.6) if hasattr(o.data,'set_sharp_from_angle') else None
    return o
def B(x0,x1,y0,y1,z0,z1,m,bev=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return fin(o,m,bev)
def C(l,r,h,m,rot=(0,0,0),bev=.02,r2=None):
    if r2 is None:bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=l,rotation=rot,vertices=32)
    else:bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=l,rotation=rot,vertices=32)
    return fin(bpy.context.object,m,bev)
def K(l,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=l,segments=32,ring_count=16);o=bpy.context.object;o.scale=s;return fin(o,m)
def stab(a,b,r,m):
    a,b=Vector(a),Vector(b);d=b-a;o=C((a+b)/2,r,d.length,m,bev=0);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
def mensch(x,y,z,a=0,weste=False,arm=((.3,-.35,.95),(-.25,-.35,.9)),werk=None):
    if D:return
    ca,sa=math.cos(a),math.sin(a);P=lambda p:(x+p[0]*ca-p[1]*sa,y+p[0]*sa+p[1]*ca,z+p[2])
    for s in(-.12,.12):stab(P((s,0,.05)),P((s,0,.75)),.1,NAVY);K(P((s,-.05,.06)),.12,SCHW,(1,1.3,.6))
    stab(P((0,0,.72)),P((0,0,1.25)),.215,ORA if weste else SCHW);K(P((0,0,1.27)),.215,ORA if weste else SCHW,(1,1,.75));K(P((0,0,.75)),.21,NAVY,(1,1,.7))
    if weste:stab(P((0,0,.93)),P((0,0,1.0)),.222,WS)
    K(P((0,0,1.62)),.2,HAUT);K(P((0,.04,1.68)),.2,HAAR,(1.03,1,.9))
    for s,q in zip((.24,-.24),arm):stab(P((s,0,1.25)),P(q),.065,SCHW);K(P(q),.09,LOGO)
    if werk=='mopp':
        stab(P((.05,-.75,.05)),P((.02,-.28,1.45)),.028,ALU);p=P((.06,-.8,.06));C(p,.24,.08,LOGO)
    if werk=='abz':
        q=P((.32,-.55,1.55));stab(P(arm[0]),q,.025,GELB);stab(P((.02,-.6,1.62)),P((.62,-.5,1.5)),.03,SCHW)
F=3.2;X=12;Y=5
# Boden
o=B(-4.6,18.4,-6.6,7.2,-.55,0,PFL,.5);B(-4.1,17.9,-6.1,6.7,-.04,.03,RAS,.3);B(-3.2,17.2,-5.6,-.2,-.02,.06,PFL,.15);B(12.4,17.2,-5.6,6.0,-.02,.061,PFL,.15)
# Gebäude
B(-.25,X+.25,-.15,Y+.25,0,.2,WS)
B(-.2,X,Y,Y+.2,.2,3*F+.2,WS);B(-.2,0,0,Y,.2,3*F+.2,WS)
for k in(1,2,3):B(-.2,X+.2,-.12,Y+.2,k*F,k*F+.22,WS,.05)
fl=[[(0,4,BETON),(4,8,BOD),(8,12,BOD)],[(0,4,HOLZ),(4,8,BLAUB),(8,12,HOLZ)],[(0,8,HOLZ),(8,12,BOD)]]
wa=[[BETON,WANDB,WAND],[WAND,PORZ,WANDB],[WAND,PORZ]]
for k in range(3):
    for (a,b,m),w in zip(fl[k],wa[k]):
        z=k*F+.2;B(a,b-.01,0,Y,z,z+.05,m,0);B(a+.01,b-.01,Y-.06,Y,z,z+F-.2,w,0)
        if b<12:B(b-.08,b+.08,.02,Y,z,z+F-.2,WS,.02)
        if a==0:B(0,.05,0,Y,z,z+F-.2,w,0)
        for x in ([(a+b)/2] if b-a<5 else [2,6]):
            if not(k==0 and a==0):B(x-.9,x+.9,1.6,1.95,z+F-.3,z+F-.22,LICHTB if k==2 and a==8 else LICHT,0)
def fenster(x,z,w=1.5,h=1.3):B(x-w/2,x+w/2,Y-.12,Y-.05,z,z+h,WS);B(x-w/2+.08,x+w/2-.08,Y-.15,Y-.1,z+.08,z+h-.08,GLAS,0)
# rechte Glasfassade
for k in range(3):
    z=k*F+.22
    for j in range(4):
        y=j*1.25;B(X+.02,X+.07,y+.06,y+1.22,z+.05,z+F-.27,GLAS,0)
    for j in range(5):y=min(j*1.25,Y);B(X-.02,X+.14,y-.05,y+.05,z,z+F-.2,WS,.01)
    B(X-.02,X+.13,0,Y,z+.95,z+1.03,WS,.01)
# Büro oben
def tisch(x,y,z,l=1.7):
    B(x,x+l,y,y+.85,z+.72,z+.79,WS);[B(q,q+.06,y+.05,y+.8,z,z+.72,ALU,.01) for q in(x+.06,x+l-.12)]
    B(x+l/2-.36,x+l/2+.36,y+.58,y+.63,z+.92,z+1.36,SCHW);B(x+l/2-.05,x+l/2+.05,y+.58,y+.66,z+.78,z+.95,SCHW,0)
    B(x+l/2-.32,x+l/2+.32,y+.565,y+.58,z+.96,z+1.32,LOGO,0)
    C((x+l/2,y-.4,z+.45),.27,.09,LOGO);C((x+l/2,y-.4,z+.22),.04,.42,ALU);C((x+l/2,y-.4,z+.04),.22,.05,SCHW);B(x+l/2-.25,x+l/2+.25,y-.72,y-.65,z+.55,z+1.05,LOGO,.03)
def pflanze(x,y,z,s=1):
    C((x,y,z+.2*s),.17*s,.4*s,WS,r2=.22*s)
    random.seed(int(x*7+z));[K((x+random.uniform(-.17,.17)*s,y+random.uniform(-.17,.17)*s,z+random.uniform(.55,1.05)*s),.2*s,GR if i%2 else GR2,(1,1,1.2)) for i in range(7)]
z=2*F+.25
for x in(.7,2.9,5.3):tisch(x,2.7,z)
fenster(1.6,z+1);fenster(3.9,z+1);fenster(6.2,z+1);pflanze(.45,.7,z);pflanze(7.45,4.3,z);mensch(4.5,1.2,z,.5,werk='mopp')
B(6.6,7.6,1.2,1.6,z,z+1.1,WS);B(6.65,7.55,1.18,1.21,z+.1,z+.5,LOGO,0);B(6.65,7.55,1.18,1.21,z+.58,z+1.0,GELB,0)
# Reinraum
B(8.4,11.6,3.7,4.5,z,z+.9,ALU);B(8.4,11.6,3.95,4.7,z+.9,z+.95,PORZ);B(8.8,9.8,4.2,4.7,z+.95,z+1.65,LOGO);B(8.88,9.72,4.17,4.21,z+1.05,z+1.55,LICHTB,0)
for i,x in enumerate((10.2,10.5,10.8)):C((x,4.2,z+1.12),.07,.32,[LOGO,GELB,GR][i])
B(8.9,10.3,1.2,1.9,z,z+.85,PORZ);C((9.8,1.55,z+1.0),.09,.3,ALU);stab((9.8,1.55,z+1.15),(10.05,1.4,z+1.45),.06,WS);C((9.2,1.55,z+.93),.14,.12,LOGO);mensch(11.1,.9,z,-.5,werk='mopp')

# Mitte: Besprechung, Sanitär, Pausenraum
z=F+.25
B(.9,3.2,1.8,2.9,z+.7,z+.78,HOLZ);C((2.05,2.35,z+.35),.12,.7,ALU);C((2.05,2.35,z+.03),.45,.05,ALU)
for x,y in((1.3,1.4),(2.7,1.4),(1.3,3.3),(2.7,3.3)):C((x,y,z+.42),.25,.09,LOGO);C((x,y,z+.2),.035,.4,ALU);B(x-.24,x+.24,y+(-.28 if y<2 else .22),y+(-.22 if y<2 else .28),z+.5,z+.95,LOGO)
B(.09,.13,1.4,3.5,z+1,z+2.2,WS);B(.13,.15,1.5,3.4,z+1.08,z+2.12,NAVY,0);fenster(2.6,z+1);pflanze(3.5,4.3,z)
for x in(4.9,6.0,7.1):
    B(x-.32,x+.32,4.35,4.85,z+.75,z+.9,PORZ,.06);C((x,4.72,z+1.02),.03,.24,ALU);C((x,4.86,z+1.75),.36,.04,ALU,(math.pi/2,0,0))
for x in(4.35,5.55):B(x,x+.05,1.2,2.7,z+.1,z+1.95,LOGO)
B(4.7,5.2,2.1,2.7,z,z+.42,PORZ,.12);B(4.72,5.18,2.55,2.75,z+.4,z+.85,PORZ,.05);mensch(6.4,1.2,z,-.6,werk='mopp');C((7.35,1.0,z+.22),.2,.42,GELB,r2=.26)
B(8.3,11.7,4.3,4.9,z,z+.9,WS);B(8.3,11.7,4.25,4.9,z+.9,z+.96,HOLZ);B(8.3,11.7,4.55,4.9,z+1.6,z+2.3,LOGO);B(9.1,9.5,4.5,4.8,z+.96,z+1.35,SCHW)
C((9.8,1.8,z+.75),.6,.06,WS);C((9.8,1.8,z+.37),.05,.74,ALU);[ (C((9.8+.95*math.cos(a),1.8+.95*math.sin(a),z+.45),.2,.07,GELB),C((9.8+.95*math.cos(a),1.8+.95*math.sin(a),z+.22),.03,.44,ALU)) for a in(.4,2.4,4.4)];pflanze(11.4,.7,z)
# Erdgeschoss: Baustelle
z=.25
for s in(-.32,.32):stab((1.6+s,2.2,z),(1.6+s*.7,2.9,z+2.2),.04,GELB);stab((1.6+s,3.6,z),(1.6+s*.7,2.9,z+2.2),.04,ALU)
for i in range(5):t=.15+i*.17;stab((1.6-.32+.096*t,2.2+.7*t,z+2.2*t),(1.6+.32-.096*t,2.2+.7*t,z+2.2*t),.03,GELB)
B(2.6,3.4,3.8,4.6,z,z+.7,KART);B(2.7,3.2,3.9,4.5,z+.7,z+1.15,KART);C((.6,1.2,z+.2),.2,.4,WS);C((1.05,.9,z+.2),.2,.4,LOGO);[B(.15+i*.09,.22+i*.09,3.6,4.8,z,z+2.2-.12*i,HOLZ,.01) for i in range(4)];mensch(2.2,1.1,z,.6,werk='mopp')
stab((2,2.4,z+F-.3),(2,2.4,z+2.25),.015,SCHW);K((2,2.4,z+2.18),.1,LICHT)
# Empfang
B(4.6,6.5,2.0,2.7,z,z+1.05,LOGO,.08);B(4.5,6.6,1.9,2.75,z+1.05,z+1.13,WS);B(5.2,5.7,2.3,2.36,z+1.2,z+1.6,SCHW);pflanze(7.5,1.0,z,1.15);pflanze(4.5,4.3,z,1.15)
def bild(l,w,h,rot):
    bpy.ops.mesh.primitive_plane_add(size=1,location=l,rotation=rot);o=bpy.context.object;o.scale=(w,h,1);x=bpy.data.materials.new('l');x.use_nodes=True;n=x.node_tree;i=n.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/logo.png');b=n.nodes['Principled BSDF'];n.links.new(i.outputs[0],b.inputs['Base Color']);n.links.new(i.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.6;o.data.materials.append(x);return o
B(4.75,7.25,Y-.12,Y-.06,z+1.45,z+2.55,WS);bild((6,Y-.14,z+2.0),2.3,.78,(math.pi/2,0,0))
# geschlossener Raum
B(8,X+.02,-.02,.12,z-.05,z+F-.25,WS,.01);B(8.7,9.75,-.08,-.01,z-.05,z+2.25,NAVY,.02);C((9.6,-.12,z+1.05),.04,.1,ALU,(math.pi/2,0,0))
B(10.2,11.5,-.07,-.01,z+.9,z+2.2,WS);B(10.28,11.42,-.09,-.05,z+.98,z+2.12,BLAUB,0);[B(10.28,11.42,-.11,-.08,z+1.02+i*.16,z+1.13+i*.16,WS,.005) for i in range(7)]
B(8.5,9.95,-.75,0,.05,.16,BETON)
# Dach
z=3*F+.22;B(-.2,X+.2,-.12,.02,z,z+.4,WS);B(-.2,X+.2,Y+.06,Y+.2,z,z+.4,WS);B(-.2,-.06,-.1,Y+.2,z,z+.4,WS);B(X+.06,X+.2,-.1,Y+.2,z,z+.4,WS)
for r in range(2):
    for i in range(5):
        a=.5+i*1.55;y=.55+r*2.1
        bpy.ops.mesh.primitive_cube_add(size=1,location=(a+.7,y+.75,z+.62),rotation=(.42,0,0));o=bpy.context.object;o.scale=(1.42,1.6,.07);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);fin(o,ALU,.01)
        for u in range(3):
            for v in range(3):
                bpy.ops.mesh.primitive_cube_add(size=1,location=(a+.7+(u-1)*.46,y+.75+(v-1)*.51*math.cos(.42)-.04*math.sin(.42),z+.62+(v-1)*.51*math.sin(.42)+.04*math.cos(.42)),rotation=(.42,0,0));q=bpy.context.object;q.scale=(.43,.48,.02);fin(q,SOL)
        stab((a+.1,y+1.4,z),(a+.1,y+1.4,z+.9),.03,ALU);stab((a+1.3,y+1.4,z),(a+1.3,y+1.4,z+.9),.03,ALU)
B(9.1,11.3,2.9,4.4,z,z+1.1,WS,.05);[C((x,3.65,z+1.13),.42,.08,SCHW) for x in(9.7,10.75)];mensch(9.0,1.3,z,1.3,arm=((.1,-.55,1.05),(-.1,-.45,1.0)),werk='mopp')
# Hebebühne
B(14.2,15.5,2.3,4.6,.3,.95,LOGO,.08);[C((x,y,.36),.33,.24,SCHW,(0,math.pi/2,0)) for x in(14.15,15.55) for y in(2.7,4.2)]
C((14.85,3.5,1.1),.4,.4,LOGO);stab((14.85,3.5,1.25),(15.5,4.6,4.6),.15,LOGO);stab((15.5,4.6,4.6),(13.9,2.2,6.9),.12,LOGO);K((15.5,4.6,4.6),.22,NAVY)
B(12.95,14.15,1.5,2.9,6.75,6.87,NAVY)
for zz in(7.3,7.85):
    for a,b in(((13,1.55),(14.1,1.55)),((14.1,1.55),(14.1,2.85)),((14.1,2.85),(13,2.85)),((13,2.85),(13,1.55))):stab((*a,zz),(*b,zz),.03,LOGO)
for q in((13,1.55),(14.1,1.55),(14.1,2.85),(13,2.85)):stab((*q,6.85),(*q,7.85),.035,LOGO)
mensch(13.55,2.2,6.87,-math.pi/2,True,arm=((.3,-.45,1.5),(-.25,-.3,1.0)),werk='abz')
# Lieferwagen
_a=set(bpy.data.objects)
B(10.6,15.2,-4.2,-2.3,.45,1.25,WS,.15);B(10.6,14.0,-4.2,-2.3,1.0,2.55,WS,.2)
o=B(13.6,14.75,-4.1,-2.4,1.1,2.4,WS,.25);B(13.98,14.7,-4.13,-2.37,1.42,2.12,SCHW,.1);B(14.62,14.84,-3.95,-2.55,1.45,2.1,SCHW,.08);B(10.62,15.0,-4.225,-4.19,.72,.95,LOGO,.01)
[ (C((x,y,.42),.42,.3,SCHW,(math.pi/2,0,0),.05),C((x,y-.03,.42),.2,.32,ALU,(math.pi/2,0,0))) for x in(11.6,14.2) for y in(-4.1,-2.4)];bild((12.2,-4.23,1.72),2.3,.78,(math.pi/2,0,0));[B(15.17,15.24,y,y+.35,.85,1.05,GELB,.02) for y in(-4.0,-2.85)]
for o in set(bpy.data.objects)-_a:o.location.x+=1.9;o.location.y-=.5
# Reinigungsmaschine und Sauger
B(-1.9,.1,-4.5,-3.2,.35,1.25,GELB,.18);B(-1.75,-.35,-4.4,-3.3,1.2,1.55,LOGO,.12);[C((x,-3.85,.32),.27,1.2,SCHW,(math.pi/2,0,0),.04) for x in(-1.5,-.3)]
C((.35,-3.85,.2),.62,.22,SCHW);C((.35,-3.85,.33),.5,.12,ALU);stab((-1.8,-4.3,1.3),(-2.35,-4.3,1.95),.04,SCHW);stab((-1.8,-3.4,1.3),(-2.35,-3.4,1.95),.04,SCHW);stab((-2.35,-4.35,1.95),(-2.35,-3.35,1.95),.055,NAVY)
C((2.1,-3.7,.55),.42,.8,LOGO,bev=.06);K((2.1,-3.7,.95),.42,NAVY,(1,1,.55));[C((2.1+.33*math.cos(a),-3.7+.33*math.sin(a),.13),.1,.12,SCHW) for a in(.6,2.6,4.6)]
c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=.05;s=c.splines.new('BEZIER');s.bezier_points.add(3)
for p,q in zip(s.bezier_points,((2.4,-4,.8),(3,-4.5,1.2),(3.5,-4.3,.6),(3.7,-4.7,.15))):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);c.materials.append(SCHW);B(3.4,4.0,-4.95,-4.65,.06,.18,SCHW)
def baum(x,y,s):C((x,y,.5*s),.1*s,1.0*s,STAMM);K((x,y,1.7*s),.85*s,GR);K((x+.35*s,y-.3*s,1.35*s),.6*s,GR2);K((x-.35*s,y+.1*s,2.1*s),.6*s,GR2)
baum(-2.6,1.2,1.15);baum(-2.7,4.4,1.4);baum(17.1,5.3,1.15);baum(-3.3,-1.8,.8)
[K((x,-.75,.22),.33,GR if i%2 else GR2,(1.1,1,.85)) for i,x in enumerate((.3,.9,1.5,2.1,2.7,3.3,10.4,11.0,11.6))]
# Kamera
cam=bpy.data.cameras.new('k');cam.type='ORTHO';cam.ortho_scale=27.0;co=bpy.data.objects.new('k',cam);sc.collection.objects.link(co);sc.camera=co
T=Vector((7.25,-.6,3.75));r=math.radians(27);e=math.radians(23);v=Vector((math.sin(r)*math.cos(e),-math.cos(r)*math.cos(e),math.sin(e)));co.location=T+v*50;co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler();cam.clip_end=200
def L(l,s,en,c=(1,1,1)):
    d=bpy.data.lights.new('a','AREA');d.size=s;d.energy=en;d.color=c;o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=T+Vector(l);o.rotation_euler=(-Vector(l)).to_track_quat('-Z','Y').to_euler()
su=bpy.data.lights.new('s','SUN');su.energy=2.3 if not D else 1.3;su.angle=.09;su.color=(1,.96,.9);so=bpy.data.objects.new('s',su);sc.collection.objects.link(so);so.rotation_euler=(-Vector((3.5,-9,7.5))).to_track_quat('-Z','Y').to_euler()
L((-8,-22,6),14,1700,(.93,.97,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;g=w.node_tree.nodes['Background'];g.inputs[0].default_value=(.8,.91,1,1) if not D else (.85,.84,.8,1);g.inputs[1].default_value=.62 if not D else .5
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-.12
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=OUT
bpy.context.view_layer.update()
print('PKT',json.dumps({k:[round(q[0]*100,1),round(100-q[1]*100,1)] for k,q in {n:w2c(sc,co,Vector(p)) for n,p in dict(unterhalt=(4,1.5,7.8),glas=(12.6,2.2,7.6),pv=(4.2,1.6,10.6),reinraum=(10,1.5,7.9),bau=(2,1,1.7),geraet=(-.4,-3.8,1.2),mitte=(6,1,4.8),tatort=(9.8,0,1.6)).items()}.items()}))
bpy.ops.render.render(write_still=True)
