import bpy,bmesh,math,random,sys
from mathutils import Vector,Matrix,noise
bpy.ops.wm.read_factory_settings(use_empty=True)
R=random.Random(7)
def srgb(h):
    h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
def mat(n,rough=.75,em=0,metal=0):
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];a=m.node_tree.nodes.new('ShaderNodeVertexColor');a.layer_name='Col'
    m.node_tree.links.new(a.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if em:
        m.node_tree.links.new(a.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    return m
class M:
    def __init__(s,n):s.n=n;s.v=[];s.f=[];s.c=[];s.m=[]
    def add(s,bm,col,mx=Matrix(),top=None,mi=0,ao=0):
        c0=srgb(col);c1=srgb(top) if top else c0;o=len(s.v);zs=[v.co.z for v in bm.verts];z0,z1=min(zs),max(zs)
        bm.verts.ensure_lookup_table();bm.verts.index_update()
        for v in bm.verts:
            t=(v.co.z-z0)/max(1e-6,z1-z0);k=1-ao*(1-t);s.v.append(mx@v.co);s.c.append([(c0[i]*(1-t)+c1[i]*t)*k for i in range(3)]+[1])
        for f in bm.faces:s.f.append([o+v.index for v in f.verts]);s.m.append((mi,f.smooth))
        bm.free()
    def done(s,smooth=True):
        me=bpy.data.meshes.new(s.n);me.from_pydata([tuple(v) for v in s.v],[],s.f);a=me.color_attributes.new('Col','BYTE_COLOR','CORNER')
        for p in me.polygons:
            p.material_index=s.m[p.index][0];p.use_smooth=s.m[p.index][1]
            for li in p.loop_indices:a.data[li].color=s.c[me.loops[li].vertex_index]
        me.color_attributes.active_color=a
        for k in('base','glow','water'): me.materials.append(mat(k,*{'base':(.72,0),'glow':(.5,2.2),'water':(.08,0)}[k]))
        ob=bpy.data.objects.new(s.n,me);bpy.context.scene.collection.objects.link(ob);return ob
def sm(bm,v=True):
    for f in bm.faces:f.smooth=v
    return bm
def cube(x,y,z,bev=.02):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(x,y,z),verts=bm.verts)
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=2,affect='EDGES')
    return bm
def cyl(r1,r2,h,n=12,sr=True):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r1,radius2=r2,depth=h);bmesh.ops.translate(bm,vec=(0,0,h/2),verts=bm.verts)
    for f in bm.faces:f.smooth=sr and len(f.verts)==4
    return bm
def ico(r,sub=2,ns=0,sc=(1,1,1),fr=1.6,seed=0):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r)
    for v in bm.verts:
        if ns:v.co*=1+ns*noise.noise(v.co*fr/r+Vector((seed,seed*2,0)))
        v.co=Vector((v.co.x*sc[0],v.co.y*sc[1],v.co.z*sc[2]))
    return sm(bm)
def T(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1):return Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(s,4)
def petal(L,W,curl,cup=.25,nu=5,nv=3,tip=.0):
    bm=bmesh.new();g=[]
    for i in range(nu+1):
        t=i/nu;w=W*math.sin(math.pi*min(1,(t*.86+.1)))**.75*(1-tip*t);a=curl*t;r=[]
        for j in range(nv+1):
            u=j/nv*2-1;x=u*w/2;y=L*(math.sin(a)/curl if abs(curl)>.01 else t);z=L*((1-math.cos(a))/curl if abs(curl)>.01 else 0)+cup*W*u*u*.6
            r.append(bm.verts.new((x,y,z)))
        g.append(r)
    for i in range(nu):
        for j in range(nv):
            f=bm.faces.new((g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]));f.smooth=True
    # gradientas eina isilgai z, todel spalva dedama per add2
    return bm,nu,nv
def ring(m,n,L,W,tilt,curl,c0,c1,z=0,off=0,cup=.25,r0=.01,tip=0,base=Matrix()):
    for k in range(n):
        bm,nu,nv=petal(L,W,curl,cup,tip=tip);a=off+k/n*2*math.pi;mx=base@Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,r0,z))@Matrix.Rotation(tilt,4,'X')
        o=len(m.v);A,B=srgb(c0),srgb(c1);bm.verts.ensure_lookup_table();bm.verts.index_update()
        for i,v in enumerate(bm.verts):
            t=(i//(nv+1))/nu;m.v.append(mx@v.co);m.c.append([A[q]*(1-t)+B[q]*t for q in range(3)]+[1])
        for f in bm.faces:m.f.append([o+v.index for v in f.verts]);m.m.append((0,True))
        bm.free()
def stem(m,h=.5,leaves=2,c='#2f8a4f',lw=.13):
    m.add(cyl(.018,.013,h,7),'#256b3f',top=c)
    for i in range(leaves):
        a=i*2.4+.4;bm,nu,nv=petal(.26,lw,-.9,.3);mx=T(0,0,h*(.18+.2*i),rz=a)@Matrix.Rotation(1.05,4,'X');o=len(m.v);bm.verts.ensure_lookup_table();bm.verts.index_update();A,B=srgb('#1f6b3c'),srgb('#5fbf6a')
        for k,v in enumerate(bm.verts):t=(k//(nv+1))/nu;m.v.append(mx@v.co);m.c.append([A[q]*(1-t)+B[q]*t for q in range(3)]+[1])
        for f in bm.faces:m.f.append([o+v.index for v in f.verts]);m.m.append((0,True))
        bm.free()
H=.5
def flower(i):
    m=M(f'f{i}');stem(m,H);z=H;P=lambda *a,**k:ring(m,*a,**k)
    if i==0:P(6,.24,.1,.75,-.9,'#ffe3f1','#ff6fb5',z=z);[m.add(cyl(.005,.005,.14,5),'#ffd35c',T(0,0,z,rx=.35,rz=k*1.05)) for k in range(6)]
    if i==1:
        for l,(n,L,t) in enumerate([(8,.2,.25),(7,.17,.6),(6,.13,.95),(4,.08,1.25)]):P(n,L,.13,t,.6,'#ff4f9a','#ffa9d0',z=z+.01*l,off=l*.4)
    if i==2 or i==8:
        c=('#b80f43','#f2467c') if i==2 else ('#e8650f','#ffb45c')
        for l,(n,L,t) in enumerate([(6,.18,.45),(5,.17,.8),(5,.15,1.1),(4,.13,1.3),(3,.1,1.45)]):P(n,L,.16,t,.9 if l<2 else .5,*c,z=z+.008*l,off=l*.6,cup=.5)
    if i==3:P(5,.17,.15,.3,-.3,'#4b2ba8','#9a7bf5',z=z);m.add(ico(.035,1),'#ffd23f',T(0,0,z+.03))
    if i==4:
        for l,(n,L,t) in enumerate([(9,.2,.3),(9,.18,.6),(8,.15,.9),(7,.12,1.15),(5,.09,1.4)]):P(n,L,.12,t,.8,'#ff7fbd','#ffe0ef',z=z+.01*l,off=l*.35,cup=.4)
    if i==5:P(6,.22,.13,.85,.5,'#d9a7f0','#fff2fb',z=z,cup=.5);P(3,.16,.12,1.25,.4,'#e9c4f7','#ffffff',z=z+.01,off=.5,cup=.5);m.add(cyl(.02,.008,.08,7),'#ffd35c',T(0,0,z))
    if i==6:
        for l,(n,L,t) in enumerate([(14,.2,.15),(13,.17,.45),(11,.14,.75),(9,.1,1.05),(6,.07,1.3)]):P(n,L,.065,t,.5,'#5a2bb5','#b48cff',z=z+.012*l,off=l*.22,cup=.7)
    if i==7:
        B=T(0,0,z,rx=.9);P(3,.2,.11,.25,-.2,'#f7b6ea','#fff0fb',base=B,off=.5);P(2,.2,.19,.35,-.2,'#e67fd6','#ffd9f5',base=B@Matrix.Rotation(1.57,4,'Z'));P(1,.12,.12,.9,-1.2,'#c2127f','#ff5fb0',base=B,off=3.14)
    if i==9:P(6,.24,.17,1.32,.35,'#e0312f','#ff9d5c',z=z-.01,cup=.6,off=.2)
    if i==10:P(8,.2,.13,.3,.2,'#ffffff','#7f9cff',z=z);m.add(ico(.045,2),'#2b1a45',T(0,0,z+.02));[m.add(ico(.01,1),'#f5e6ff',T(.07*math.cos(k*.52),.07*math.sin(k*.52),z+.03)) for k in range(12)]
    if i==11:
        for k in range(3):P(6,.17,.09,.7,-.5,'#fff0e0','#ff3d4e',base=T(0,0,z,rx=1.1,rz=k*2.1))
    return m.done()
F=[flower(i) for i in range(12)]
m=M('daigas');stem(m,.1,2,lw=.1);sprout=m.done()
m=M('pumpuras');stem(m,.36,2);ring(m,5,.12,.09,1.4,.4,'#5fbf6a','#ff9fd0',z=.35,cup=.6);bud=m.done()
# medziai
def tree(n,c,blobs,seed,h=1.5):
    m=M(n);m.add(cyl(.2,.11,h,10),'#6b4030',top='#9a6547');m.add(cyl(.09,.04,.7,7),'#8a5a40',T(.05,0,h*.75,ry=.8))
    for k,(x,y,z,r) in enumerate(blobs):m.add(ico(r,3,.28,(1,1,.88),2.4,seed+k*3),c[0],T(x,y,z),top=c[1],ao=.12)
    return m.done()
bl=[(0,0,2.2,.95),(.65,.1,1.95,.65),(-.62,.2,1.9,.66),(.1,-.6,1.9,.6),(.15,.25,2.85,.62)]
tree('medis',('#2f8a4f','#a6e06f'),bl,1);tree('vysnia',('#e0529c','#ffd3ec'),bl,5);tree('ruduo',('#c4501f','#ffc04a'),bl,9)
m=M('egle');m.add(cyl(.12,.09,.5,8),'#6b4030')
for k in range(4):m.add(cyl(.85-k*.19,.04,.85-k*.08,14),'#1f6b52',T(0,0,.35+k*.5),top='#4fae86')
m.done()
m=M('krumas')
for k,(x,y,z,r) in enumerate([(0,0,.25,.38),(.32,.05,.2,.28),(-.3,.08,.2,.27)]):m.add(ico(r,3,.25,(1,1,.85),3,k*4),'#2c7f4c',T(x,y,z),top='#8fd56b',ao=.2)
for k in range(11):
    a=R.uniform(0,6.28);e=R.uniform(.3,1.2);m.add(ico(.045,1),'#ff7fc0',T(.42*math.cos(a)*math.cos(e),.36*math.sin(a)*math.cos(e),.25+.33*math.sin(e)))
m.done()
# namelis
m=M('namas');W='#fff0fa'
m.add(cube(2.6,2,1.5,.05),'#f6d3ea',T(0,0,.85),top=W);m.add(cube(2.8,2.2,.2,.04),'#b9a3c9',T(0,0,.1))
bm=bmesh.new();v=[bm.verts.new(p) for p in[(-1.3,-1,0),(1.3,-1,0),(-1.3,1,0),(1.3,1,0),(0,-1,1.15),(0,1,1.15)]]
for f in[(0,1,4),(3,2,5),(0,4,5,2),(1,3,5,4),(0,2,3,1)]:bm.faces.new([v[i] for i in f])
m.add(bm,'#fbe0f1',T(0,0,1.6))
for s in(-1,1):
    ang=math.atan2(1.15,1.3)
    for r in range(6):
        t=(r+.5)/6
        for k in range(8):
            L=2.45/8;cx=s*(1.52*(1-t));cz=1.53+1.37*t*(1.15/1.3)*1.13
            m.add(cube(.36,L*.94,.06,.02),['#d92891','#e74aa5','#c41d7f'][(k*7+r*3)%3],T(cx,-1.225+L*(k+.5),cz+.09,ry=s*ang))
m.add(cube(.16,2.5,.14,.05),'#a31469',T(0,0,2.86));m.add(cube(.36,.36,.9,.04),'#c98fb8',T(.75,.4,2.55),top='#e8b8d8');m.add(cube(.46,.46,.1,.03),'#8f5a80',T(.75,.4,3.02))
m.add(cube(.62,.1,1.05,.03),'#7a45c9',T(-.45,-1.02,.72),top='#a878f0');m.add(cube(.76,.06,1.17,.015),'#ffffff',T(-.45,-1.0,.74));m.add(ico(.045,2),'#ffd35c',T(-.24,-1.1,.7))
for x,y,rz in[(.62,-1.01,0),(1.31,.1,1.57),(-1.31,.1,-1.57)]:
    B=T(x,y,1.02,rz=rz);m.add(cube(.66,.06,.66,.015),'#ffffff',B);m.add(cube(.54,.08,.54,.01),'#ffe29a',B@T(0,-.01,0),mi=1);m.add(cube(.04,.11,.56,0),'#ffffff',B);m.add(cube(.56,.11,.04,0),'#ffffff',B)
    m.add(cube(.76,.2,.16,.02),'#9a6547',B@T(0,-.12,-.42))
    for k in range(6):m.add(ico(.075,1),['#ff5fb0','#ffd35c','#b48cff'][k%3],B@T(-.3+k*.12,-.14,-.28));m.add(ico(.07,1),'#4fae5a',B@T(-.27+k*.12,-.18,-.34))
m.add(cyl(.2,.2,.08,18),'#ffe29a',T(0,-1.0,2.15,rx=1.5708),mi=1);m.add(cube(.9,.5,.14,.04),'#b9a3c9',T(-.45,-1.3,.07))
m.done()
# tvora
m=M('tvora')
for k in range(5):
    x=-.8+k*.4;m.add(cube(.13,.06,.62,.02),'#f3d6ea',T(x,0,.33),top='#ffffff');m.add(cyl(.095,.0,.13,4,False),'#ffffff',T(x,0,.63,rz=.785))
for z in(.22,.48):m.add(cube(2,.05,.07,.01),'#f8e2f1',T(0,.04,z))
m.done()
m=M('arka')
for s in(-1,1):m.add(cube(.12,.12,1.9,.03),'#ffffff',T(s*.75,0,.95));m.add(cube(.12,.12,1.9,.03),'#ffffff',T(s*.75,.45,.95))
for k in range(13):
    a=math.pi*k/12
    for y in(0,.45):m.add(cube(.24,.1,.1,.02),'#ffffff',T(.75*math.cos(a),y,1.9+.7*math.sin(a),ry=-a+1.57))
for k in range(70):
    a=R.uniform(-.55,math.pi+.55);r=.8+R.uniform(-.06,.1);x=.75*math.copysign(1,math.cos(a)) if a<0 or a>math.pi else r*math.cos(a);z=1.9+(r*math.sin(a)*.95 if 0<=a<=math.pi else -abs(a if a<0 else a-math.pi)*2.4)
    m.add(ico(R.uniform(.08,.14),1,.2),'#3a934f',T(x+R.uniform(-.05,.05),R.uniform(-.05,.5),z),top='#8fd56b')
    if k%2:m.add(ico(R.uniform(.05,.085),1),R.choice(['#ff5fb0','#ff9fd0','#d92891','#fff0f8']),T(x+R.uniform(-.12,.12),R.choice([-.1,.55]),z+.03))
m.done()
# fontanas ir tvenkinys
m=M('fontanas')
for r,h,z,c in[(1.0,.14,0,'#b9a3c9'),(.9,.34,.1,'#dccbe6'),(.16,.75,.3,'#e9dcf1'),(.46,.1,1.0,'#dccbe6'),(.09,.42,1.08,'#e9dcf1'),(.24,.07,1.46,'#dccbe6')]:m.add(cyl(r,r*.94,h,26),c,T(0,0,z),top='#fbf3ff')
m.add(cyl(.8,.8,.02,26),'#6fd0f2',T(0,0,.43),mi=2);m.add(cyl(.4,.4,.02,22),'#8fe0ff',T(0,0,1.09),mi=2)
bm=ico(.1,3);m.add(bm,'#ff5fb0',T(0,0,1.6));m.done()
m=M('tvenkinys')
bm=bmesh.new();vs=[bm.verts.new((1.25*math.cos(a)*(1+.12*math.sin(3*a)),.9*math.sin(a)*(1+.1*math.cos(2*a)),.05)) for a in[k/32*6.2832 for k in range(32)]];bm.faces.new(vs);m.add(bm,'#4fb8e8',mi=2)
for k in range(24):
    a=k/24*6.2832;m.add(ico(R.uniform(.12,.2),2,.25,(1,1,.65),2,k),'#a99bb8',T(1.3*math.cos(a)*(1+.12*math.sin(3*a)),.96*math.sin(a)*(1+.1*math.cos(2*a)),.05),top='#e6dcef')
for x,y in[(.4,.2),(-.5,-.1),(-.1,.45)]:m.add(cyl(.2,.2,.015,14),'#3f9e58',T(x,y,.06));ring(m,7,.12,.06,.7,.5,'#ff8fc6','#fff0f8',z=.08,base=T(x,y,0))
m.done()
m=M('suolas')
for k in range(3):m.add(cube(1.5,.13,.05,.015),'#c98a5a',T(0,-.17+k*.16,.45))
for k in range(3):m.add(cube(1.5,.04,.12,.015),'#d79a68',T(0,.24+.03*k,.6+k*.16,rx=-.2))
for s in(-1,1):m.add(cube(.07,.5,.45,.02),'#7a45c9',T(s*.65,0,.22));m.add(cube(.07,.07,.65,.02),'#7a45c9',T(s*.65,.26,.7,rx=-.2));m.add(cube(.09,.46,.05,.02),'#7a45c9',T(s*.65,-.02,.68))
m.add(cube(.4,.12,.36,.09),'#ff8fc6',T(.4,.12,.66,rx=-.25));m.done()
m=M('zibintas');m.add(cyl(.13,.09,.12,10),'#3a1249');m.add(cyl(.035,.03,1.5,8),'#4d1f60',T(0,0,.1));m.add(cyl(.11,.15,.3,8,False),'#ffe29a',T(0,0,1.6),mi=1);m.add(cyl(.21,.02,.18,8,False),'#3a1249',T(0,0,1.9));m.add(ico(.035,1),'#ffd35c',T(0,0,2.1));m.done()
m=M('pavesine')
m.add(cyl(1.35,1.3,.16,8,False),'#dccbe6',top='#fbf3ff')
for k in range(8):
    a=(k+.5)/8*6.2832;x,y=1.12*math.cos(a),1.12*math.sin(a);m.add(cyl(.06,.055,1.7,9),'#ffffff',T(x,y,.16))
    if k!=5:
        b=(k+1)/8*6.2832;m.add(cube(.82,.05,.07,.01),'#ffffff',T(1.04*math.cos(b),1.04*math.sin(b),.6,rz=b+1.5708));[m.add(cube(.04,.04,.42,0),'#ffffff',T(1.04*math.cos(b)-math.sin(b)*t,1.04*math.sin(b)+math.cos(b)*t,.38)) for t in(-.2,0,.2)]
    m.add(ico(.14,1,.2),'#ff8fc6',T(x,y,1.78))
m.add(cyl(1.5,.06,.95,8,False),'#b3207d',T(0,0,1.84),top='#ff8fcf');m.add(cyl(1.55,1.5,.08,8,False),'#ffffff',T(0,0,1.79));m.add(ico(.1,2),'#ffd35c',T(0,0,2.84));m.done()
m=M('supynes')
for s in(-1,1):
    for t in(-1,1):m.add(cyl(.05,.04,2.15,8),'#c98a5a',T(s*.9,t*.55,0,rx=t*.26))
m.add(cyl(.05,.05,2.1,8),'#c98a5a',T(-1.05,0,2.05,ry=1.5708))
for s in(-.35,.35):m.add(cyl(.013,.013,1.5,5),'#fff0fa',T(s,0,.55))
m.add(cube(.95,.36,.07,.03),'#d92891',T(0,0,.55));m.add(cube(.8,.3,.1,.05),'#ffb0dc',T(0,0,.63));m.done()
m=M('grybas')
for x,y,k in[(0,0,1),(.16,.1,.65),(-.13,.08,.5)]:
    m.add(cyl(.045*k,.035*k,.16*k,9),'#fff0e6',T(x,y,0));bm=ico(.12*k,3,0,(1,1,.75));bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True);m.add(bm,'#c2127f',T(x,y,.14*k),top='#ff5fa8')
    for q in range(5):a=q*1.3;m.add(ico(.018*k,1),'#ffffff',T(x+.075*k*math.cos(a),y+.075*k*math.sin(a),(.14+.065)*k))
m.done()
m=M('akmuo');m.add(ico(.24,2,.18,(1.1,.8,.25),2,3),'#b7a6c6',top='#eadff2');m.done()
m=M('zole')
for k in range(7):
    a=k*.9;bm,nu,nv=petal(R.uniform(.12,.2),.022,.5,.1,3,1);mx=T(.03*math.cos(a),.03*math.sin(a),0,rz=a)@Matrix.Rotation(1.3,4,'X');o=len(m.v);bm.verts.ensure_lookup_table();bm.verts.index_update();A,B=srgb('#3f8f45'),srgb('#a9e06a')
    for i,v in enumerate(bm.verts):t=(i//2)/3;m.v.append(mx@v.co);m.c.append([A[q]*(1-t)+B[q]*t for q in range(3)]+[1])
    for f in bm.faces:m.f.append([o+v.index for v in f.verts]);m.m.append((0,True))
    bm.free()
m.done()
m=M('sparnas');ring(m,1,.16,.14,0,.15,'#7a2bb5','#ff9fe0',cup=.05);ring(m,1,.12,.11,0,.15,'#b0127b','#ffd35c',cup=.05,off=-.9);m.done()
m=M('laistytuvas');m.add(cyl(.15,.13,.24,16),'#b48cff',top='#d9c2ff');m.add(cyl(.025,.02,.32,8),'#9a6fe8',T(.12,0,.07,ry=.85));m.add(cyl(.02,.06,.05,10),'#9a6fe8',T(.36,0,.28,ry=.85))
for k in range(9):a=k/8*3.14;m.add(ico(.02,1),'#9a6fe8',T(-.13-.1*math.sin(a),0,.12+.1*-math.cos(a)+.03))
m.done()
m=M('sniegas');m.add(ico(.17,3),'#e6e2ff',T(0,0,.15),top='#ffffff');m.add(ico(.12,3),'#eeeaff',T(0,0,.38),top='#ffffff');m.add(ico(.085,3),'#f3f0ff',T(0,0,.55),top='#ffffff');m.add(cyl(.018,.0,.1,7),'#ff8a3d',T(0,-.08,.55,rx=1.57));[m.add(ico(.011,1),'#280b35',T(x,-.075,.585)) for x in(-.03,.03)];m.add(cyl(.09,.09,.03,14),'#d92891',T(0,0,.45));m.done()
print('tris',{o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.data.objects})
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/b3d/sodas.blend')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath='/home/claude/b3d/sodas.glb',export_format='GLB',export_apply=False,export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=False,export_animations=False,export_materials='EXPORT')
