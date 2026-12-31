import bpy,math,json,random,sys
from mathutils import Vector,noise
bpy.ops.wm.open_mainfile(filepath='/home/claude/b3d/sodas.blend');bpy.ops.preferences.addon_enable(module='cycles')
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.use_denoising=True;s.cycles.samples=40;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
L=json.load(open('/home/claude/b3d/layout.json'));P={o.name:o for o in bpy.data.objects};R=random.Random(3)
for o in P.values():o.location=(0,900,0)
def put(n,x,z,ry=0,k=1,y=0):
    o=P[n].copy();o.location=(x,-z,y);o.rotation_euler=(0,0,ry);o.scale=(k,)*3;s.collection.objects.link(o);return o
def hgt(x,z):
    d=max(0,math.hypot(x*.9,z)-7.2);return d*.16+max(0,-z-7)*.25+.12*noise.noise((x*.3,z*.3,0))*min(1,d)
for n,x,z,r,k in L['base']:put(n,x,z,r,k,hgt(x,z))
for n,(x,z,r,k) in L['deco'].items():
    if n!='tvora':put(n,x,z,r,k)
for i in range(8):
    for sd in(-1,1):
        if i>0:put('tvora',sd*(.05+i*1.95-.0),5.25 - i*i*.035,sd*-.05*i,1,hgt(sd*i*1.95,5.2))
sl=[]
for sd in(-1,1):
    for r in range(5):
        for c in range(6):sl.append((sd*(1.35+c*.74+(r%2)*.3+R.uniform(-.1,.1)),1.0+r*.72+R.uniform(-.1,.1)))
for i,(x,z) in enumerate(sl):put(f'f{(i*5+i//12)%12}',x,z,R.uniform(0,6),R.uniform(1.15,1.5),.03)
for i in range(900):
    x,z=R.uniform(-12,12),R.uniform(-9,7)
    if abs(x)>.75 and not(1<abs(x)<6 and .6<z<4.4):put('zole',x,z,R.uniform(0,6),R.uniform(.8,1.7),hgt(x,z))
for i in range(12):put('akmuo',.25*math.sin(i*1.7)-(.9*max(0,(i-6)/5) if i>6 else 0),4.4-i*.58,i,1.15,-.01)
import bmesh
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=90,y_segments=90,size=22)
for v in bm.verts:v.co.z=hgt(v.co.x,-v.co.y)-.02
me=bpy.data.meshes.new('g');bm.to_mesh(me);[setattr(p,'use_smooth',True) for p in me.polygons];g=bpy.data.objects.new('g',me);s.collection.objects.link(g)
def pm(n,c,r=.9):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
me.materials.append(pm('zeme',(.16,.38,.11)))
for sd in(-1,1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(sd*3.45,-2.45,0));o=bpy.context.object;o.scale=(2.75,1.95,.05);o.data.materials.append(pm('d',(.16,.07,.05)));bpy.ops.object.shade_smooth()
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0])
sun=bpy.data.lights.new('s','SUN');so=bpy.data.objects.new('s',sun);s.collection.objects.link(so)
def lamp(x,z,y,e,c=(1,.7,.35)):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=.15;o=bpy.data.objects.new('p',l);o.location=(x,-z,y);s.collection.objects.link(o);return o
def sky(a,b,c):
    e=cr.color_ramp;e.elements[0].position=.0;e.elements[0].color=(*a,1);e.elements[1].position=.75;e.elements[1].color=(*c,1)
    m=e.elements.new(.22) if len(e.elements)<3 else e.elements[1];m.color=(*b,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co
def shot(n,loc,look,lens,W,H):
    cam.lens=lens;co.location=(loc[0],-loc[2],loc[1]);t=Vector((look[0],-look[2],look[1]));co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler();s.render.resolution_x=W;s.render.resolution_y=H;s.render.filepath=f'/home/claude/b3d/{n}.png';bpy.ops.render.render(write_still=True);print('SHOT',n,flush=True)
# diena
sky((.95,.75,.9),(.62,.75,1),(.2,.42,.95));bg.inputs[1].default_value=.75;sun.energy=4;sun.color=(1,.93,.82);sun.angle=.04;so.rotation_euler=(.75,.15,.7)
shot('diena',(0,4.6,11.2),(0,.7,-.6),34,1200,760)
# vakaras
sky((1,.42,.62),(.62,.3,.85),(.16,.07,.4));bg.inputs[1].default_value=.8;sun.energy=1.6;sun.color=(1,.5,.7);so.rotation_euler=(1.15,0,-.9)
lamp(-1,-.6,1.9,70);lamp(-3.3,-2.2,1.6,60);lamp(6.2,-2.6,1.5,60);lamp(0,4.2,1.8,30,(1,.5,.8))
shot('vakaras',(.6,3.3,11.5),(.4,1.7,-1),30,1400,900)
