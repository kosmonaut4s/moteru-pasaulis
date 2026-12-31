"""Naujas logotipas, 1 dalis (Cycles): auksinis rėmas su perlais ir brangakmeniais, karūna, gėlės."""
import bpy,math,random,sys
from mathutils import Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;O='/home/claude/b4/w/n-';random.seed(4)
def M(n,c,r=.25,met=0,coat=.6,bump=0,sc=30,tr=0,em=0,vc=0,sss=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=met;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08;b.inputs['Transmission Weight'].default_value=tr;b.inputs['IOR'].default_value=1.7 if tr else 1.45
    if sss: b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.3,.12,.14);b.inputs['Subsurface Scale'].default_value=.12
    if em: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if vc: a=N.nodes.new('ShaderNodeVertexColor');N.links.new(a.outputs['Color'],b.inputs['Base Color'])
    if bump: t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=6;p=N.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.02;N.links.new(t.outputs['Fac'],p.inputs['Height']);N.links.new(p.outputs['Normal'],b.inputs['Normal'])
    return m
gold=M('g',(1,.52,.08),.16,1,.5,.25,14);gold2=M('g2',(1,.66,.22),.22,1,.4,.5,60);pearl=M('p',(1,.88,.93),.12,0,1,sss=.4);G=[M('j%d'%i,c,.03,0,1,tr=.55,em=.25) for i,c in enumerate(((1,.05,.35),(.45,.12,1),(.1,.6,1),(1,.2,.65)))]
LY={}
def add(o,l,m=None,sm=1):
    LY[o]=l
    if m: o.data.materials.clear();o.data.materials.append(m)
    if sm and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
def tor(R,r,l,m,z=0,sg=160): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=sg,minor_segments=24,location=(0,0,z));return add(bpy.context.object,l,m)
def sph(p,r,l,m,sc=(1,1,1),sg=24): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=sg,ring_count=sg//2);o=bpy.context.object;o.scale=sc;return add(o,l,m)
def gem(p,r,l,m,rot=(0,0,0)):
    n=10;vs=[(0,0,-.75*r)]+[(r*math.cos(i/n*math.tau),r*math.sin(i/n*math.tau),0) for i in range(n)]+[(r*.8*math.cos((i+.5)/n*math.tau),r*.8*math.sin((i+.5)/n*math.tau),r*.32) for i in range(n)]+[(r*.48*math.cos(i/n*math.tau),r*.48*math.sin(i/n*math.tau),r*.5) for i in range(n)];f=[]
    for i in range(n): j=(i+1)%n;f+=[(0,1+j,1+i),(1+i,1+j,1+n+i),(1+j,1+n+j,1+n+i),(1+n+i,1+n+j,1+2*n+j),(1+n+i,1+2*n+j,1+2*n+i)]
    f.append(tuple(1+2*n+i for i in range(n)));me=bpy.data.meshes.new('gem');me.from_pydata(vs,[],f);me.validate();o=bpy.data.objects.new('gem',me);S.collection.objects.link(o);o.location=p;o.rotation_euler=rot;return add(o,l,m,0)
# --- rėmas
tor(3.45,.13,'remas',gold);tor(3.12,.07,'remas',gold2,.02);tor(3.78,.07,'remas',gold2,.0)
for k in range(2): # susukta virvelė
    n=900;cu=bpy.data.curves.new('v','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(n-1);sp.use_cyclic_u=True
    for i in range(n): a=i/n*math.tau;q=a*54+k*math.pi;R=3.285+.055*math.cos(q);sp.points[i].co=(R*math.cos(a),R*math.sin(a),.08+.055*math.sin(q),1)
    cu.bevel_depth=.05;cu.bevel_resolution=4;o=bpy.data.objects.new('v',cu);S.collection.objects.link(o);cu.materials.append(gold2);LY[o]='remas'
for i in range(72):
    a=i/72*math.tau
    if i%6==0: x,y=3.62*math.cos(a),3.62*math.sin(a);tor(.145,.035,'remas',gold,.12,40).location=(x,y,.12);gem((x,y,.14),.135,'remas',G[(i//6)%4])
    else: sph((3.62*math.cos(a),3.62*math.sin(a),.10),.072 if i%6 in(1,5) else .058,'remas',pearl)
for i in range(24): # garbanėlės išorėje
    a=(i+.5)/24*math.tau
    for s in(-1,1):
        cu=bpy.data.curves.new('s','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');n=26;sp.points.add(n-1)
        for j in range(n): t=j/(n-1);r=.26*(1-t*.72);b=t*4.6;px=s*(.02+.20-r*math.cos(b)*.8);py=3.88+r*math.sin(b)*.75+.05*t;ra=a-math.pi/2;sp.points[j].co=(px*math.cos(ra)-py*math.sin(ra),px*math.sin(ra)+py*math.cos(ra),.02,1);sp.points[j].radius=1-.55*t
        cu.bevel_depth=.042;cu.bevel_resolution=4;o=bpy.data.objects.new('s',cu);S.collection.objects.link(o);cu.materials.append(gold);LY[o]='remas'
    sph((4.16*math.cos(a),4.16*math.sin(a),.05),.06,'remas',pearl)
# --- karūna
E=bpy.data.objects.new('kr',None);S.collection.objects.link(E);P=5;n=200;vs=[];fs=[]
for i in range(n):
    a=i/n*math.tau;h=.40+.62*abs(math.cos(a*P/2))**2.6
    for k in range(7): t=k/6;R=.86+.24*t*h;vs.append((math.cos(a)*R,math.sin(a)*R,h*t))
for i in range(n):
    for k in range(6): j=(i+1)%n;fs.append((i*7+k,j*7+k,j*7+k+1,i*7+k+1))
me=bpy.data.meshes.new('c');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('c',me);S.collection.objects.link(o);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.07;m=o.modifiers.new('b','BEVEL');m.width=.018;m.segments=3;add(o,'karuna',gold);o.parent=E
def kp(o): o.parent=E;return o
kp(tor(.87,.085,'karuna',gold2,0));kp(tor(.90,.04,'karuna',gold,.17));kp(tor(.87,.04,'karuna',gold,-.11))
for i in range(P):
    a=i/P*math.tau;kp(sph((math.cos(a)*1.12,math.sin(a)*1.12,1.10),.115,'karuna',pearl));g=gem((math.cos(a)*1.05,math.sin(a)*1.05,.52),.15,'karuna',G[i%4],(0,math.pi/2-.2,a));g.scale=(1.35,1,1);kp(g);b=a+math.pi/P;kp(gem((math.cos(b)*.965,math.sin(b)*.965,.27),.085,'karuna',G[(i+2)%4],(0,math.pi/2-.1,b)))
for i in range(28): a=i/28*math.tau;kp(sph((math.cos(a)*.955,math.sin(a)*.955,.0),.05,'karuna',pearl,sg=16))
vel=M('v',(.62,.03,.32),.9,0,0,.6,40);q=sph((0,0,.15),.80,'karuna',vel,(1,1,.75));q.parent=E
E.rotation_euler=(-1.12,0,.0);E.location=(20,0,0)
# --- gėlės: sluoksniuoti žiedlapiai su gyslomis
def petal(n,L,W,cup,curl,c0,c1,c2,l,M4,wav=.03):
    nu,nv=22,17;vs=[];fs=[];co=[]
    for i in range(nu+1):
        t=i/nu;w=W*math.sin(math.pi*min(1,t*.80+.10))**.72*(1 if t<.94 else 1-(t-.94)*2.2)
        for j in range(nv):
            s=j/(nv-1)*2-1;x=s*w*(1-.02*abs(s));y=L*t*(1-.09*s*s*t);z=cup*w*s*s*1.1+curl*L*t*t+wav*math.sin(s*7+t*4)*t*t+.012*math.sin(s*26)*(1-t*.5)*math.sin(math.pi*t);vs.append(M4@V((x,y,z)));k=min(1,max(0,t*1.15));c=[a+(b-a)*min(1,k*2) for a,b in zip(c0,c1)] if k<.5 else [a+(b-a)*(k*2-1) for a,b in zip(c1,c2)];v=1-.13*(abs(math.sin(s*15+t*2*s))**6)-.10*(1-abs(s))**12;co.append([q*v for q in c]+[1])
    for i in range(nu):
        for j in range(nv-1): a=i*nv+j;fs.append((a,a+1,a+nv+1,a+nv))
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);at=me.color_attributes.new('Col','FLOAT_COLOR','POINT')
    for i,c in enumerate(co): at.data[i].color=c
    o=bpy.data.objects.new(n,me);S.collection.objects.link(o);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.018;m=o.modifiers.new('u','SUBSURF');m.levels=m.render_levels=1;return add(o,l,PM)
PM=M('pm',(1,1,1),.42,0,.25,.22,70,vc=1,sss=.35)
from mathutils import Matrix as MM
def flower(l,x,rows,c0,c1,c2,seed):
    random.seed(seed)
    for ri,(n,L,W,el,cup,curl) in enumerate(rows):
        for i in range(n):
            a=i/n*math.tau+ri*.61+random.uniform(-.08,.08);k=random.uniform(.94,1.06);d=.13*ri/len(rows);C=[tuple(min(1,q*(1+.10*(ri/len(rows)))+.02*ri*0) for q in c) for c in(c0,c1,c2)];petal('pt',L*k,W*k,cup,curl,*C,l,MM.Translation((x,0,.07*ri))@MM.Rotation(a,4,'Z')@MM.Rotation(el+random.uniform(-.06,.06),4,'X')@MM.Translation((0,.05+d*.2,0)))
def leaf(l,x,a,L,W,s=0): return petal('lf',L,W,.35,-.12,(.03,.16,.07),(.10,.42,.16),(.35,.72,.28),l,MM.Translation((x,0,-.22))@MM.Rotation(a,4,'Z')@MM.Rotation(-.12,4,'X')@MM.Translation((0,.45,0)),.02)
def stam(l,x,n,h,c):
    m=M('st'+l,c,.4,0,.3);
    for i in range(n): a=i*2.4;r=.03+.10*(i/n);sph((x+r*math.cos(a)*1.4,r*math.sin(a)*1.4,h-.3*r),.035,l,m,sg=12)
peo=[(8,1.05,.40,.12,.35,-.08),(8,.95,.38,.42,.5,.02),(7,.80,.34,.75,.6,.10),(6,.62,.28,1.05,.7,.15),(5,.45,.22,1.30,.8,.15),(4,.32,.16,1.45,.9,.1)]
lil=[(6,1.15,.30,.22,.30,-.22),(6,1.05,.27,.50,.35,-.18)];dah=[(14,1.05,.17,.05,.9,.05),(14,.95,.16,.30,.9,.08),(12,.80,.15,.58,1.,.1),(10,.62,.13,.85,1.,.12),(8,.45,.11,1.10,1.,.12),(6,.30,.08,1.32,1.,.1)]
flower('g-roze',40,peo,(.62,.01,.16),(.95,.10,.36),(1,.50,.70),1);flower('g-viol',44,peo,(.16,.02,.42),(.36,.10,.85),(.70,.48,1),2);flower('g-balt',48,peo,(.95,.42,.55),(1,.80,.84),(1,.97,.96),3);flower('g-lel',52,lil,(.85,.30,.02),(1,.16,.42),(1,.62,.80),4);flower('g-jur',56,dah,(.75,.12,.02),(1,.36,.08),(1,.72,.30),5)
stam('g-lel',52,16,.42,(1,.55,.05));stam('g-roze',40,8,.52,(1,.5,.06));stam('g-viol',44,8,.52,(1,.55,.1));stam('g-balt',48,10,.52,(1,.6,.1))
for l,x in(('g-roze',40),('g-viol',44),('g-balt',48),('g-lel',52),('g-jur',56)):
    for a in (.7,2.4,3.6,5.3): leaf(l,x,a+random.uniform(-.2,.2),1.05,.26)
# šviesos ir vaizdai
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree;tc=N.nodes.new('ShaderNodeTexCoord');se=N.nodes.new('ShaderNodeSeparateXYZ');rp=N.nodes.new('ShaderNodeValToRGB');N.links.new(tc.outputs['Generated'],se.inputs[0]);ma=N.nodes.new('ShaderNodeMapRange');ma.inputs['From Min'].default_value=-1;N.links.new(se.outputs['Y'],ma.inputs['Value']);N.links.new(ma.outputs[0],rp.inputs[0]);N.links.new(rp.outputs[0],N.nodes['Background'].inputs[0]);el=rp.color_ramp.elements;el[0].color=(.75,.25,.45,1);el[1].color=(1,.97,1,1)
for p,c in((.35,(.95,.5,.65,1)),(.52,(.30,.10,.22,1)),(.60,(1,.86,.8,1)),(.8,(1,.95,.95,1))): e=el.new(p);e.color=c
N.nodes['Background'].inputs[1].default_value=.95
cd=bpy.data.cameras.new('c');cd.type='ORTHO';co=bpy.data.objects.new('c',cd);S.collection.objects.link(co);S.camera=co
rig=[]
for l_,e,sz,c in(((-4,5,8),420,2.5,(1,.95,.9)),((5,2,5),160,3,(1,.8,.95)),((0,-6,4),110,4,(1,.65,.85))):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=sz;d.color=c;o=bpy.data.objects.new('l',d);S.collection.objects.link(o);rig.append((o,V(l_)))
S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 64;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='Standard'
for L,cx,sc,rx,til in(('remas',0,8.9,1700,0),('karuna',20,2.75,760,0),('g-roze',40,2.75,560,.45),('g-viol',44,2.75,560,.35),('g-balt',48,2.75,560,.3),('g-lel',52,2.75,560,.3),('g-jur',56,2.75,560,.4)):
    for o,l in LY.items(): o.hide_render=l!=L
    cd.ortho_scale=sc;c=V((cx,.35 if L=='karuna' else 0,0));co.location=c+V((0,-math.sin(til)*12,math.cos(til)*12));co.rotation_euler=(til,0,0);S.render.resolution_x=S.render.resolution_y=rx
    for o,p in rig: o.location=c+p*(1 if L=='remas' else .8);o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler()
    S.render.filepath=O+L+'.png'
    try: bpy.ops.render.render(write_still=True)
    except Exception as e: S.cycles.use_denoising=False;S.cycles.samples=220;bpy.ops.render.render(write_still=True)
    print('OK',L,flush=True)
