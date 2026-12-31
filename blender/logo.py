import bpy,math,random
from mathutils import Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;F=bpy.data.fonts.load('/home/claude/b4/w/baloo.ttf')
def M(n,c,r=.22,met=0,em=0,grad=None,coat=.8):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=met;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if grad:
        t=N.nodes.new('ShaderNodeTexCoord');s=N.nodes.new('ShaderNodeSeparateXYZ');mr=N.nodes.new('ShaderNodeMapRange');r_=N.nodes.new('ShaderNodeValToRGB');N.links.new(t.outputs['Object'],s.inputs[0]);N.links.new(s.outputs['Y'],mr.inputs['Value']);mr.inputs['From Min'].default_value=-.25;mr.inputs['From Max'].default_value=.75;N.links.new(mr.outputs[0],r_.inputs[0]);e=r_.color_ramp.elements;e[0].color=(*grad[0],1);e[1].color=(*grad[1],1);N.links.new(r_.outputs[0],b.inputs['Base Color'])
    return m
gold=M('g',(1,.5,.03),.18,.35,grad=((.95,.2,.01),(1,.78,.18)));lil=M('l',(.8,.6,1),.18,0,grad=((.62,.24,.95),(1,.8,1)));plum=M('p',(.055,.008,.12),.25);pinkE=M('e',(.93,.07,.42),.22);rib=M('r',(.9,.05,.4),.3);wh=M('w',(1,.95,.98),.4)
def txt(s,size,x,y,mat,out=.0,ex=.09,z=0,bev=.028,rot=0,sp=1.):
    c=bpy.data.curves.new(s,'FONT');c.body=s;c.font=F;c.size=size;c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=4;c.offset=out;c.align_x='CENTER';c.space_character=sp;c.resolution_u=10;o=bpy.data.objects.new(s,c);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler.z=rot;c.materials.append(mat);return o
A=.075
def word(s,size,x,y,mat,rot,sp=1.):
    txt(s,size,x,y,mat,0,.10,.16,.03,rot,sp);txt(s,size,x,y,plum,.012,.09,.0,.085,rot,sp);txt(s,size,x,y-.02,pinkE,.02,.07,-.14,.125,rot,sp)
word('Moterų',1.72,-.32,.30,gold,A,1.02);word('pasaulis',1.62,.28,-.74,lil,A,1.02)
# kaspinas
n=60;me=bpy.data.meshes.new('k');vs=[];fs=[]
for i in range(n+1):
    t=i/n*2-1;x=t*2.75+.15;y=-1.42+.075*x+.10*math.cos(t*3.1)-.02;z=.12+.05*math.sin(t*6)
    for w in(-.21,.21): vs.append((x,y+w,z))
    if i<n: fs.append((i*2,i*2+2,i*2+3,i*2+1))
me.from_pydata(vs,[],fs);o=bpy.data.objects.new('k',me);S.collection.objects.link(o);me.materials.append(rib);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.09;b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=3
for s in(-1,1):
    m2=bpy.data.meshes.new('u');x=s*2.72+.15;y=-1.42+.075*x-.16;m2.from_pydata([(x-s*.35,y-.2,-.06),(x+s*.42,y-.17,-.06),(x+s*.22,y+.03,-.06),(x+s*.45,y+.24,-.06),(x-s*.35,y+.2,-.06)],[],[(0,1,2,3,4)]);u=bpy.data.objects.new('u',m2);S.collection.objects.link(u);m2.materials.append(M('d',(.5,.015,.25),.35));u.modifiers.new('s','SOLIDIFY').thickness=.08
c=txt('Tavo kūnas. Tavo ritmas. Tavo pasirinkimai.',.262,.15,-1.50+.01,wh,0,.012,.19,.004,A,1.0)
# karūna
def crown(x,y,z,k,rot):
    R=bpy.data.objects.new('kr',None);S.collection.objects.link(R);me=bpy.data.meshes.new('cr');vs=[];fs=[];n=60;P=5
    for i in range(n):
        a=i/n*math.tau;h=.42+.36*abs(math.cos(a*P/2))**2.2;fl=1+.0;vs+=[(math.cos(a)*.5,math.sin(a)*.5,0),(math.cos(a)*(.5+.16*h),math.sin(a)*(.5+.16*h),h)]
    for i in range(n): j=(i+1)%n;fs.append((i*2,j*2,j*2+1,i*2+1))
    me.from_pydata(vs,[],fs);o=bpy.data.objects.new('cr',me);S.collection.objects.link(o);o.parent=R;me.materials.append(M('cg',(1,.52,.04),.16,.75));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.07;b=o.modifiers.new('b','BEVEL');b.width=.02;b.segments=2;[setattr(f,'use_smooth',True) for f in me.polygons]
    bpy.ops.mesh.primitive_torus_add(major_radius=.51,minor_radius=.06);t=bpy.context.object;t.parent=R;bpy.ops.object.shade_smooth();t.data.materials.append(M('cg2',(1,.45,.03),.16,.75))
    for i in range(P): a=i/P*math.tau;bpy.ops.mesh.primitive_uv_sphere_add(radius=.085,location=(math.cos(a)*.63,math.sin(a)*.63,.84));q=bpy.context.object;q.parent=R;bpy.ops.object.shade_smooth();q.data.materials.append(pinkE)
    for i in range(7): a=i/7*math.tau+.2;bpy.ops.mesh.primitive_uv_sphere_add(radius=.07,location=(math.cos(a)*.56,math.sin(a)*.56,.2));q=bpy.context.object;q.parent=R;bpy.ops.object.shade_smooth();q.data.materials.append(M('j'+str(i),[(.5,.1,1),(.95,.05,.4)][i%2],.1))
    R.location=(x,y,z);R.scale=(k,)*3;R.rotation_euler=(-math.pi/2+.35+math.pi,0,0) if False else (-1.15,0,rot);return R
crown(-1.95,1.12,.42,.62,.34)
# gėlės iš sodo
with bpy.data.libraries.load('/home/claude/b4/pasaka.blend') as(a,b): b.objects=[n for n in a.objects if n in('f1','f3','f4','f6','f0')]
fl={o.name.split('.')[0]:o for o in b.objects}
vm=bpy.data.materials.new('vc');vm.use_nodes=True;an=vm.node_tree.nodes.new('ShaderNodeVertexColor');vm.node_tree.links.new(an.outputs[0],vm.node_tree.nodes['Principled BSDF'].inputs['Base Color']);vm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.35;vm.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4
for k,x,y,z,s,rx,rz in(('f4',2.2,.42,.12,1.2,1.05,-.3),('f6',2.66,-.02,.1,1.05,1.15,-.7),('f1',-2.35,-.55,.12,1.1,1.05,.7),('f3',-2.72,-.98,.2,1.05,1.1,.9),('f0',1.98,.98,-.05,1.0,1.0,.15),('f1',2.9,-.62,.05,.85,1.1,-.8)):
    o=fl[k].copy();o.data=fl[k].data.copy();o.data.materials.clear();o.data.materials.append(vm);S.collection.objects.link(o)
    h=max(v.co.z for v in o.data.vertices);import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<h*.62],context='VERTS');bmesh.ops.translate(bm,vec=(0,0,-h*.8),verts=bm.verts);bm.to_mesh(o.data);bm.free();o.parent=None;o.matrix_world.identity();o.location=(x,y,z);o.rotation_mode='XYZ';o.rotation_euler=(.35*math.copysign(1,-y),.25*math.copysign(1,x),rz);o.scale=(s*1.9,)*3
for n,l,e,sz,c in(('k',(-4,4,7),330,3,(1,.93,.88)),('f',(5,1,5),150,4,(.95,.75,1)),('b',(0,-5,4),130,4,(1,.6,.85)),('t',(0,3,9),110,6,(1,1,1))):
    d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=sz;d.color=c;o=bpy.data.objects.new(n,d);S.collection.objects.link(o);o.location=l;o.rotation_euler=(V((0,0,0))-V(l)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.95,.78,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
cd=bpy.data.cameras.new('c');cd.type='ORTHO';cd.ortho_scale=6.72;co=bpy.data.objects.new('c',cd);S.collection.objects.link(co);co.location=(.05,-1.55,9);co.rotation_euler=(.17,0,0);S.camera=co
S.render.engine='CYCLES';S.cycles.samples=56;S.cycles.use_denoising=True;S.render.film_transparent=True;S.render.resolution_x=1080;S.render.resolution_y=660;S.view_settings.view_transform='Standard';S.render.filepath='/home/claude/b4/w/logo.png'
try: bpy.ops.render.render(write_still=True)
except Exception as e: S.cycles.use_denoising=False;S.cycles.samples=160;bpy.ops.render.render(write_still=True)
