import bpy,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def M(c,r,m=0):
    x=bpy.data.materials.new('m');x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;return x
ST=M((.78,.8,.83),.22,1);GU=M((.012,.013,.015),.45);BL=M((.004,.30,.72),.32);DK=M((.02,.03,.05),.5)
def B(l,s,m,bev):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(scale=True);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=5;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def C(l,r,h,m,rot=(0,0,0),r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r,radius2=r2 or r,depth=h,location=l,rotation=rot);o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=4;b.limit_method='ANGLE';o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
B((0,1.62,0),(7.0,.34,.05),GU,.015);B((0,1.36,.03),(6.9,.34,.22),ST,.09);B((0,1.26,.16),(6.9,.05,.05),ST,.02)
B((0,1.02,.12),(1.25,.62,.26),ST,.1);C((-.36,1.02,.28),.1,.08,DK);C((.36,1.02,.28),.1,.08,DK)
X=(math.pi/2,0,0)
C((0,.55,.12),.24,.7,ST,X);C((0,-1.0,.12),.36,2.6,BL,X,.30);C((0,.32,.12),.40,.16,DK,X);C((0,-2.36,.12),.38,.16,DK,X)
for i in range(6):C((0,-.35-i*.27,.12),.372,.06,DK,X)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);co.location=(0,-.35,12);cam.type='ORTHO';cam.ortho_scale=7.6;S.camera=co
def A(l,s,e):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=s;o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.location=l;o.rotation_euler=(-Vector(l)).to_track_quat('-Z','Y').to_euler()
A((-5,5,7),4,900);A((6,2,5),2,350);A((0,-7,5),5,300)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.87,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
S.render.engine='CYCLES';S.cycles.samples=64;S.cycles.use_denoising=False;S.render.film_transparent=True;S.render.resolution_x=760;S.render.resolution_y=520;S.view_settings.view_transform='Standard';S.render.filepath='/tmp/g/sq.png';bpy.ops.render.render(write_still=True)
