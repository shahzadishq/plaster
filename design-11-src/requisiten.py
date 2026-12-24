import bpy,sys,math,random
from mathutils import Vector
which=sys.argv[1]; W=int(sys.argv[2]); H=int(sys.argv[3]); S=int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(n,c,r=.35,m=0,t=0,coat=0,ior=1.45,sss=0):
    x=bpy.data.materials.new(n); x.use_nodes=True; b=x.node_tree.nodes['Principled BSDF']
    f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    c=[f(int(c[i:i+2],16)/255) for i in(1,3,5)]
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    b.inputs['Transmission Weight'].default_value=t; b.inputs['Coat Weight'].default_value=coat; b.inputs['IOR'].default_value=ior
    return x
GELB=mat('g','#ffc814',.32,coat=.3); BLAU=mat('b','#0a9cdd',.3,coat=.3); NAVY=mat('n','#0b2a5c',.4,coat=.2); WEISS=mat('w','#f7fafc',.35,coat=.2)
CHROM=mat('c','#dfe6ec',.18,1); GUMMI=mat('gu','#1b2430',.6); GLAS=mat('gl','#bfe9fb',.03,t=1,ior=1.12); WASSER=mat('wa','#25a9e6',.05,t=.85,ior=1.2)
TUCH=mat('t','#39b1ea',.95); TUCHG=mat('t2','#d2e897',.95); SCHAUM=mat('s','#ffffff',.45); SCHWAMM=mat('sw','#ffd23c',.95); VLIES=mat('v','#1f9a5a',1)
def fin(o,m,sm=True,bev=0,sub=0):
    o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=5
    if sub:
        s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if sm:
        for p in o.data.polygons:p.use_smooth=True
    return o
def box(l,s,m,bev=.05,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); o=bpy.context.object; o.scale=s
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,True,bev)
def cyl(l,r,h,m,rot=(0,0,0),bev=.02,v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=l,rotation=rot,vertices=v); return fin(bpy.context.object,m,True,bev)
def lathe(prof,m,loc=(0,0,0),n=96):
    vs=[];fs=[]
    for (r,z) in prof:
        for i in range(n):
            a=2*math.pi*i/n; vs.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n):
            fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('l',me); sc.collection.objects.link(o); o.location=loc
    return fin(o,m)
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=24; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts): p.co=q; p.handle_left_type=p.handle_right_type='AUTO'
    s.use_cyclic_u=cyc; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); c.materials.append(m); return o
def grp(fn,loc,rot=(0,0,0),sc_=1):
    a=set(bpy.data.objects); fn(); n=[o for o in bpy.data.objects if o not in a]
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e)
    for o in n:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=rot;e.scale=(sc_,)*3; return e
def abzieher():
    # Griff nach unten, Lippe oben
    cyl((0,0,-.75),.115,1.5,GELB,bev=.05); 
    for z in(-1.1,-.95,-.8,-.65):cyl((0,0,z),.122,.05,NAVY,bev=.015)
    cyl((0,0,.12),.07,.3,CHROM); box((0,0,.3),(.5,.13,.2),NAVY,.05)
    box((0,0,.43),(2.5,.12,.13),CHROM,.03); box((0,0,.55),(2.54,.035,.18),GUMMI,.008)
def flasche(c=BLAU,k=GELB):
    lathe([(0,0),(.42,0),(.5,.05),(.52,.14),(.52,1.0),(.5,1.15),(.4,1.38),(.24,1.55),(.17,1.62),(.17,1.78),(0,1.78)],c)
    lathe([(.527,.32),(.529,.33),(.529,.86),(.527,.87)],WEISS)
    cyl((0,0,1.84),.205,.2,k,bev=.03); box((0,0,2.0),(.22,.2,.2),k,.05)
    box((-.14,0,2.2),(.86,.24,.26),k,.07); box((-.64,0,2.21),(.16,.2,.2),NAVY,.03)
    tube([(-.22,0,2.1),(-.36,0,1.92),(-.36,0,1.7)],.05,NAVY)
def schwamm():
    box((0,0,0),(1.3,.8,.34),SCHWAMM,.1); box((0,0,.22),(1.3,.8,.12),VLIES,.05)
def eimer():
    lathe([(0,0),(.95,0),(1.0,.05),(1.28,1.9),(1.36,1.9),(1.38,1.95),(1.36,2.0),(1.24,2.0),(1.2,1.9),(.95,.12),(0,.12)],GELB)
    lathe([(1.275,1.62),(1.3,1.62),(1.315,1.72),(1.29,1.72)],GELB)
    for s in(-1,1):cyl((s*1.33,0,1.8),.12,.12,NAVY,(0,math.pi/2,0))
    tube([(-1.38,0,1.8),(-1.05,-1.05,1.1),(0,-1.5,.78),(1.05,-1.05,1.1),(1.38,0,1.8)],.035,CHROM)
def blase(l,r): return None
def _b(l,r):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=l,segments=48,ring_count=24); return fin(bpy.context.object,GLAS)
def schaum(z,R,n,seed=2):
    random.seed(seed)
    for i in range(n):
        a=random.random()*6.283;d=R*math.sqrt(random.random());r=random.uniform(.1,.27)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(d*math.cos(a),d*math.sin(a),z+random.uniform(-.05,.13)*(1.3-d/R)),segments=32,ring_count=16); fin(bpy.context.object,SCHAUM)
def tuch(m,x,y,rot):
    n=40; vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):
            u=i/n-.5;t=j/n
            z=.12*math.sin(t*3.0) if t<.3 else .1-(t-.3)*1.75
            out=t*.9 if t<.3 else .27+.12*math.sin((t-.3)*3)
            w=1.05-.12*t
            out+=.075*math.sin(u*17+t*2)*min(1,t*2)
            vs.append((u*w,-out,z+.05*math.sin(u*9)*t))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('t',me);sc.collection.objects.link(o)
    s=o.modifiers.new('so','SOLIDIFY');s.thickness=.035;fin(o,m,True,0,1);o.location=(x,y,2.02);o.rotation_euler=(0,0,rot)
tgt=(0,0,1.6);dist=14;lens=60;elev=.2
if which=='eimer':
    eimer(); schaum(1.98,1.08,95)
    grp(abzieher,(-.42,.35,2.75),(.05,-.28,.25),1.05); grp(lambda:flasche(BLAU,WEISS),(.5,.3,1.55),(.02,.2,-.5),1.0)
    tuch(TUCH,.62,-1.0,.5)
    grp(flasche,(1.95,-.35,0),(0,0,-.35),.92); grp(schwamm,(-1.45,-1.15,.17),(0,0,.45),.95)
    for l,r in(((-1.7,-.2,2.7),.2),((1.55,0,3.35),.27),((-1.95,0,3.6),.13),((.15,-.4,3.9),.12)):blase(l,r)
    tgt=(.2,0,1.95);dist=15;lens=78
elif which=='abzieher':
    grp(abzieher,(0,0,.35),(0,.55,.35),1.25);[blase(l,r) for l,r in(((-1.1,-.2,-.6),.26),((1.25,-.2,-.7),.17),((-1.45,-.2,.15),.12))]
    tgt=(.05,0,.15);dist=12;lens=85;elev=.08
elif which=='klemmbrett':
    def k():
        box((0,0,0),(1.7,.1,2.3),BLAU,.06); box((0,-.07,-.08),(1.45,.03,1.95),WEISS,.01); box((0,-.1,1.08),(.75,.16,.24),GELB,.05); cyl((0,-.1,1.24),.13,.12,GELB,(math.pi/2,0,0))
        for i,z in enumerate((.55,.05,-.45)):
            box((-.47,-.1,z),(.27,.04,.27),GELB if i<2 else NAVY,.04); box((.2,-.095,z),(.75,.02,.1),TUCH,.01)
    grp(k,(0,0,0),(.05,.12,.42),1.05)
    def s():
        cyl((0,0,0),.075,1.3,GELB,bev=.02); lathe([(.075,-.65),(.02,-.86),(0,-.87)],NAVY); cyl((0,0,.7),.078,.12,NAVY,bev=.03)
    grp(s,(.98,-.75,-.35),(.15,.5,0),1.15)
    tgt=(.08,0,0);dist=12;lens=88;elev=.1
elif which=='telefon':
    def t():
        box((0,0,0),(1.25,.16,2.45),NAVY,.075); box((0,-.075,0),(1.12,.03,2.28),TUCH,.01)
        cyl((0,-.1,-.62),.24,.05,GELB,(math.pi/2,0,0),.02)
        box((0,-.1,.55),(.8,.03,.1),WEISS,.02); box((0,-.1,.32),(.55,.03,.1),WEISS,.02)
    grp(t,(-.12,0,0),(.05,.16,-.42),1.0)
    def b():
        box((0,0,0),(1.25,.26,.82),GELB,.13); 
        for x in(-.32,0,.32):cyl((x,-.15,0),.085,.06,NAVY,(math.pi/2,0,0),.02)
        bpy.ops.mesh.primitive_cone_add(radius1=.2,radius2=0,depth=.42,location=(-.36,0,-.5),rotation=(math.pi,0,0),vertices=4);fin(bpy.context.object,GELB,False,.03)
    grp(b,(.72,-.55,.85),(0,-.08,-.3),.95)
    tgt=(.12,0,.05);dist=12;lens=88;elev=.1
cam=bpy.data.cameras.new('k');cam.lens=lens;co=bpy.data.objects.new('k',cam);sc.collection.objects.link(co);sc.camera=co
T=Vector(tgt);co.location=T+Vector((0,-dist*math.cos(elev),dist*math.sin(elev)));co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler()
def licht(l,s,e,c=(1,1,1)):
    d=bpy.data.lights.new('a','AREA');d.size=s;d.energy=e;d.color=c;o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=T+Vector(l);o.rotation_euler=(-Vector(l)).to_track_quat('-Z','Y').to_euler()
licht((-5,-6,7),5,900);licht((7,-4,3),4,350,(.85,.95,1));licht((0,6,6),5,600);licht((0,-8,-1),6,120)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.85,.93,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
if which=='eimer':
    pass
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.film_transparent_glass=True
sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-.28
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=f'/tmp/r/{which}.png'
bpy.ops.render.render(write_still=True)
