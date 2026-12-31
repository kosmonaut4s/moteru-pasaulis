"""Sodo gyventojai (triušis, ežiukas, varlė karalaitė, antis, sraigė, žuvis, bitė, boružė, fėja, paukštis), oro balionas, plaukiojančios salos pagrindas – savi modeliai. Tolimas kaimelis – KayKit „Medieval Hexagon Pack“ (CC0), perspalvintas pastelėmis."""
import bpy,sys;bpy.ops.wm.read_factory_settings(use_empty=True)
from bd import *
import numpy as np
from mathutils.kdtree import KDTree
random.seed(5);E_=[]
def org(n,parts,vox=.012,tris=1800,sm=4,extra=None,p=7,us=.35):
    """rutuliukai sulydomi į vientisą formą, spalva – pagal artimiausią dalį. parts: (vieta, r, sc, spalva, rot)"""
    t=bmesh.new();SP=[]
    for q in parts:
        c,r,sc,col=q[:4];ro=q[4] if len(q)>4 else MM();M=T(c)@ro@MM.Diagonal((sc[0]*r,sc[1]*r,sc[2]*r,1));bmesh.ops.create_uvsphere(t,u_segments=20,v_segments=12,radius=1,matrix=M);SP.append((M.inverted(),col,min(sc)*r))
    me=bpy.data.meshes.new(n);t.to_mesh(me);t.free();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);bpy.context.view_layer.objects.active=o;o.select_set(True)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=sm;bpy.ops.object.modifier_apply(modifier='r');bpy.ops.object.modifier_apply(modifier='s');f=sum(len(x.vertices)-2 for x in o.data.polygons);m=o.modifiers.new('d','DECIMATE');m.ratio=min(1,tris/f);bpy.ops.object.modifier_apply(modifier='d')
    b=Bd(n,p,us);i=b.mi('base');dz=DYD[p]*us;mp=[]
    for v in o.data.vertices:
        w=[];
        for Mi,col,r in SP: d=(Mi@v.co).length;w.append((max(0,d-1)*r,col))
        k=np.array([math.exp(-a/.007) for a,_ in w])+1e-9;c=sum((np.array(cc if not callable(cc) else cc(v.co))*x for (_,cc),x in zip(w,k)),np.zeros(3))/k.sum();q=b.bm.verts.new(v.co);q[b.c]=(*c,(p+1)/10);mp.append(q)
    for f in o.data.polygons:
        try: g=b.bm.faces.new([mp[k] for k in f.vertices])
        except ValueError: continue
        g.smooth=True;g.material_index=i;ax=max(range(3),key=lambda k:abs(f.normal[k]));ab=[k for k in range(3) if k!=ax]
        for l in g.loops: l[b.uv].uv=(l.vert.co[ab[0]]/dz,l.vert.co[ab[1]]/dz)
    bpy.data.objects.remove(o)
    if extra: extra(b)
    b.done()
BK=(.03,.015,.04);WH=(1,.98,.97);PI=(1,.55,.68)
def eye(b,x,y,z,r,iris=(.12,.05,.1)):
    for s in(-1,1): b.ball((s*x,y,z),r,iris,seg=12,rn=8);b.ball((s*x-r*.25,y-r*.72,z+r*.38),r*.36,(1,1,1),'glow',seg=8,rn=5)
# triušis
W=(.98,.93,.92);G1=(.86,.72,.74);G2=(.80,.62,.66)
def ex(b):
    eye(b,.076,-.245,.385,.024);b.ball((0,-.302,.352),.016,PI,sc=(1.2,.7,.8));
    for s in(-1,1):
        b.ball((s*.055,-.118,.60),.1,PI,sc=(.18,.06,.85),rot=R(s*.16,'Y')@R(-.12,'X'),seg=10)
        for k in range(3): b.lathe([(.0018,0),(.0008,.09)],(1,1,1),T=T((s*.03,-.285,.335))@R(s*(1.35+.16*k),'Y')@R(.25,'X'),seg=4,cap=False)
org('Z_triusis',[((0,.06,.18),.17,(.92,1.15,.98),W),((.105,.11,.12),.105,(.8,1.15,1),G1),((-.105,.11,.12),.105,(.8,1.15,1),G1),((0,-.09,.22),.12,(1,1,1.1),WH),((0,-.16,.37),.122,(1,1,.95),W),((0,-.25,.335),.055,(1.15,.9,.8),WH),((.065,-.09,.59),.145,(.30,.17,.95),G2,R(.16,'Y')),((-.065,-.09,.59),.145,(.30,.17,.95),G2,R(-.16,'Y')),((0,.265,.19),.065,(1,1,1),WH),((.06,-.19,.045),.045,(.9,1.35,.9),WH),((-.06,-.19,.045),.045,(.9,1.35,.9),WH),((.11,-.0,.035),.055,(.8,1.9,.6),WH),((-.11,-.0,.035),.055,(.8,1.9,.6),WH)],extra=ex)
# ežiukas
B1=(.62,.38,.3);B2=(.98,.80,.66)
def ex(b):
    eye(b,.056,-.205,.135,.018);b.ball((0,-.30,.098),.022,BK);b.p=7;random.seed(2)
    for i in range(230):
        z=1-(i+.5)/230*1.35;a=i*2.39996;r=math.sqrt(max(0,1-z*z));n=V((r*math.cos(a),r*math.sin(a),z))
        if n.y<-.55 and n.z<.75: continue
        if n.z<-.25: continue
        c=V((n.x*.165,n.y*.205+.04,n.z*.15+.14));d=(n+V((0,.55,.12))).normalized();q=V((0,0,1)).rotation_difference(d).to_matrix().to_4x4();h=.075+.03*random.random();cc=L((.28,.13,.16),(.55,.3,.3),random.random());b.lathe([(.013,0),(.009,h*.6),(.0005,h)],lambda t,a:L(cc,(1,.88,.75),max(0,t*1.4-.4)),T=T(c)@q,seg=5,cap=False)
    # obuoliukas ant nugaros
    b.ball((.02,.05,.335),.05,(.95,.12,.2),sc=(1,1,.9));b.lathe([(.006,0),(.004,.035)],WD,T=T((.02,.05,.375)),seg=5);b.ball((.045,.05,.395),.02,GR,sc=(1.2,.6,.25))
org('Z_eziukas',[((0,.04,.13),.155,(1.02,1.25,.92),B1),((0,-.13,.115),.095,(1,1.1,.9),B2),((0,-.23,.10),.045,(.9,1.3,.8),B2),((.075,-.115,.195),.034,(1,.5,1),(.9,.6,.52)),((-.075,-.115,.195),.034,(1,.5,1),(.9,.6,.52)),*[((s*.085,y,.02),.034,(.9,1.3,.7),B2) for s in(-1,1) for y in(-.09,.12)]],extra=ex,tris=1300)
# varlė karalaitė
F1=(.36,.80,.38);F2=(.90,1,.68);F3=(.22,.62,.36)
def ex(b):
    for s in(-1,1):
        b.ball((s*.062,-.115,.235),.035,(1,.95,.8));b.ball((s*.066,-.140,.238),.022,BK);b.ball((s*.060,-.158,.247),.007,(1,1,1),'glow',seg=6,rn=4);b.ball((s*.085,-.155,.165),.02,PI,sc=(1,.35,.7))
    b.lathe([(.05,0),(.052,.02),(.05,.028)],GD,T=T((0,-.05,.248)),seg=15)
    for k in range(5): a=k/5*math.tau;b.lathe([(.017,0),(.001,.045)],GD,T=T((.047*math.cos(a),-.05+.047*math.sin(a),.27)),seg=5);b.ball((.047*math.cos(a),-.05+.047*math.sin(a),.318),.008,PK,seg=6,rn=4)
org('Z_varle',[((0,.03,.095),.12,(1.05,1.15,.78),F1),((0,-.09,.155),.105,(1.12,.95,.72),F1),((0,-.10,.10),.09,(1,1,.8),F2),((.062,-.095,.225),.043,(1,1,1),F1),((-.062,-.095,.225),.043,(1,1,1),F1),*[((s*.125,.05,.065),.06,(.7,1.5,.9),F3) for s in(-1,1)],*[((s*.15,-.03,.018),.05,(.9,1.3,.3),F3) for s in(-1,1)],*[((s*.085,-.14,.045),.03,(.8,.8,1.7),F1) for s in(-1,1)],*[((s*.1,-.17,.012),.035,(1.1,1.2,.3),F3) for s in(-1,1)]],extra=ex,p=5,us=.4,tris=1300)
# antis (gulbiukė) ir ančiukas
def duck(n,A,B_,C):
    def ex(b):
        eye(b,.052,-.255,.395,.016);b.ball((0,-.325,.355),.04,C,sc=(.95,1.35,.35));b.ball((0,-.30,.366),.03,C,sc=(.8,1,.6))
        for s in(-1,1):
            for k in range(4): b.ball((s*(.15+.006*k),.03+.055*k,.19-.012*k),.09,L(A,B_,.25+.22*k),sc=(.22,1.25,.55-.06*k),rot=R(-.22,'X'),seg=12)
    org(n,[((0,.04,.13),.165,(1,1.45,.78),A),((0,-.13,.17),.115,(1,1,1.05),A),((0,-.19,.27),.075,(.95,.95,1.4),A),((0,-.225,.375),.088,(1,1.05,1),A),((0,.26,.20),.07,(.9,1.5,.6),B_,R(.55,'X'))],extra=ex,tris=1100)
duck('Z_antis',(1,.97,.98),(.93,.80,.92),(1,.55,.2));duck('Z_anciukas',(1,.86,.36),(1,.72,.24),(1,.5,.15))
# sraigė
def ex(b):
    b.p=5;c=V((0,.03,.165));N=24
    for i in range(N):
        t=i/N;a=t*math.tau*2.4;r=.105*(1-t)**.8;q=c+V((0,math.cos(a)*r,math.sin(a)*r));w=.062*(1-t*.62);x=.045*(t-.2);cc=L((1,.55,.72),(.62,.45,1),.5+.5*math.sin(i*.9))
        for s in(-1,1): b.ball(q+V((s*x,0,0)),w,cc,sc=(.9,1,1),seg=9,rn=6)
    b.p=7
    for s in(-1,1): b.lathe([(.008,0),(.006,.1)],(1,.82,.66),T=T((s*.024,-.17,.11))@R(s*.3,'Y')@R(.15,'X'),seg=6);b.ball((s*.055,-.188,.212),.02,(.12,.05,.12));b.ball((s*.053,-.205,.22),.006,(1,1,1),'glow',seg=6,rn=4)
org('Z_sraige',[((0,.0,.03),.05,(.95,3.6,.62),(1,.82,.66)),((0,-.15,.08),.048,(.95,1.1,1.5),(1,.86,.72)),((0,.03,.07),.06,(.9,1.6,.7),(1,.78,.62))],extra=ex,tris=600)
# žuvis
def ex(b):
    eye(b,.047,-.115,.02,.015);
    for a in(-1,1): b.ball((0,.20,a*.045),.065,(1,.62,.3),sc=(.12,1.1,.6),rot=R(a*.6,'X'),seg=10)
    b.ball((0,.02,.08),.05,(1,.75,.5),sc=(.12,1.3,.7),seg=10)
org('Z_zuvis',[((0,-.02,0),.075,(.8,1.9,1),(1,.5,.25)),((0,-.09,.0),.06,(.95,1.1,1),(1,.96,.92)),((0,.06,.02),.05,(.9,1,1),(1,.96,.92))],extra=ex,tris=500,p=4,us=.18)
# bitė, boružė
b=Bd('Z_bite',7,.2);b.ball((0,.01,0),.05,lambda t,a:(1,.78,.2) if int(t*7.99)%2 else (.16,.07,.12),sc=(1,1,1.45),rot=R(math.pi/2,'X'),seg=14,rn=16);b.ball((0,-.075,.005),.036,(1,.8,.3));eye(b,.02,-.1,.014,.011);[b.lathe([(.002,0),(.0015,.045)],BK,T=T((s*.012,-.085,.036))@R(s*.35,'Y')@R(.4,'X'),seg=4) for s in(-1,1)];b.done()
b=Bd('Z_sparnelis',7,.2);b.ball((.052,.012,.03),.05,(.9,.97,1),'glow',sc=(1,.55,.08),rot=R(-.5,'Y'),seg=10,rn=6);b.done()
b=Bd('Z_boruze',7,.2);b.ball((0,0,.012),.06,(1,.16,.24),sc=(1,1.12,.8));b.ball((0,-.055,.014),.034,BK);b.box((0,.01,.053),(.005,.09,.012),BK);[b.ball((x,y,z),.013,BK,sc=(1,1,.5),seg=8,rn=5) for x,y,z in((.03,-.01,.05),(-.03,-.01,.05),(.035,.035,.04),(-.035,.035,.04))];[b.ball((s*.018,-.08,.03),.009,WH,seg=6,rn=4) for s in(-1,1)];b.done()
# fėja
for n,dc,hc in(('Z_feja1',(1,.45,.72),(1,.78,.35)),('Z_feja2',(.55,.5,1),(.55,.22,.2)),('Z_feja3',(.35,.85,.75),(.95,.42,.3))):
    b=Bd(n,7,1.3);SK=(1,.80,.70);b.lathe([(.02,.0),(.035,.05),(.03,.075),(.06,-.0),(.10,-.075)][:3],dc,T=T((0,0,.12)),seg=16)
    for k in range(9): a=k/9*math.tau;b.ball((.045*math.cos(a),.045*math.sin(a),.085),.05,L(dc,(1,1,1),.35*(k%2)),sc=(.55,.25,1.1),rot=R(a+math.pi/2,'Z')@R(-.55,'X'),seg=8,rn=6)
    for s in(-1,1): b.lathe([(.011,0),(.009,.1)],SK,T=T((s*.018,0,-.035)),seg=7);b.ball((s*.018,-.008,-.04),.015,dc,sc=(1,1.5,.8),seg=7,rn=5);b.lathe([(.009,0),(.008,.075)],SK,T=T((s*.03,0,.18))@R(s*2.1,'Y'),seg=7)
    b.ball((0,0,.245),.052,SK,seg=16,rn=10);b.ball((0,.014,.258),.057,hc,sc=(1,.95,.95),seg=16,rn=10);b.ball((0,.03,.325),.03,hc);eye(b,.02,-.048,.243,.008,(.1,.15,.35));[b.ball((s*.032,-.042,.228),.009,PI,sc=(1,.4,.7),seg=6,rn=4) for s in(-1,1)];b.lathe([(.055,0),(.055,.008)],GD,T=T((0,0,.285)),seg=14,cap=False)
    b.lathe([(.003,0),(.003,.1)],GD,T=T((-.095,-.02,.13)),seg=5);b.ball((-.095,-.02,.24),.017,(1,.9,.5),'glow',seg=8,rn=6);b.done()
# paukščiukas
def ex(b): eye(b,.034,-.092,.135,.011);b.lathe([(.013,0),(.001,.035)],(1,.6,.2),T=T((0,-.108,.125))@R(math.pi/2,'X'),seg=6);[b.lathe([(.004,0),(.004,.04)],(1,.6,.3),T=T((s*.02,.0,.0)),seg=4) for s in(-1,1)]
org('Z_paukstis',[((0,.01,.085),.062,(1,1.25,.95),(.35,.62,1)),((0,-.03,.075),.052,(1,1,1),(1,.72,.6)),((0,-.055,.13),.05,(1,1,1),(.38,.66,1)),((0,.105,.085),.028,(1,2.2,.4),(.25,.45,.9),R(.25,'X'))],extra=ex,tris=600,vox=.008)
b=Bd('Z_psparnas',7,.2);b.ball((.075,.02,0),.08,lambda t,a:(.35,.6,1),sc=(1,.52,.09),seg=10,rn=6);b.done()
# oro balionas
b=Bd('Z_balionas',7,2.5);pr=[(.05,0),(.42,.35),(.86,.95),(1.12,1.6),(1.18,2.1),(1.05,2.6),(.72,3.0),(.35,3.2),(.02,3.27)];CC=((1,.38,.62),(1,.93,.88),(.66,.48,1),(1,.80,.42))
b.lathe(pr,lambda t,a:CC[int(a/math.tau*16+1e-6)%4],seg=48,cap=False);
for k in range(16): a=(k+.5)/16*math.tau;b.ball((1.1*math.cos(a),1.1*math.sin(a),1.42),.16,GD,sc=(1,1,.8),seg=8,rn=5)
b.box((0,0,-.85),(.5,.5,.42),WD,bv=.05);b.box((0,0,-.62),(.58,.58,.07),(.8,.5,.3),bv=.02,pt=3)
for x in(-1,1):
    for y in(-1,1): b.lathe([(.012,0),(.012,.72)],WD,T=T((x*.24,y*.24,-.62))@R(-x*.0,'Y'),seg=4)
b.ball((0,0,-.12),.09,(1,.7,.3),'glow',seg=8,rn=6);b.done()
# sala: uolos kūgis ir žalia kepurė
random.seed(9);b=Bd('Z_sala',1,1.6);N=40;pr=[(.05,-2.9),(.35,-2.3),(.62,-1.7),(1.05,-1.1),(1.5,-.55),(1.95,-.18),(2.08,0)];b.lathe(pr,lambda t,a:L((.42,.28,.62),(.80,.66,.84),t+.12*math.sin(a*5+t*7)),seg=N,wob=.085,cap=False)
for k in range(9): a=k*2.4;r=.5+.13*k;h=.7+random.random()*.9;z=-1.25+.12*k;b.lathe([(.02,-h),(.17,-h*.35),(.3,.1)],lambda t,a:L((.40,.26,.6),(.75,.6,.8),t),T=T((r*math.cos(a)*.8,r*math.sin(a)*.8,z)),seg=9,cap=False)
b.p=6;b.lathe([(2.0,-.22),(2.24,-.1),(2.2,.06),(1.7,.2),(.9,.3),(.01,.34)],lambda t,a:L((.30,.68,.52),(.62,.92,.6),t+.15*math.sin(a*4)),seg=N,wob=.085,cap=False)
for k in range(34): a=k/34*math.tau;w=1+.085*(math.sin(3*a)+.6*math.sin(5*a+1));b.lathe([(.12,.1),(.09,-.1),(.01,-.3-.35*random.random())],lambda t,a:L((.5,.85,.58),(.22,.55,.5),t),T=T((2.14*w*math.cos(a),2.14*w*math.sin(a),-.05)),seg=6,cap=False)
b.done()
# ---------- tolimas kaimelis ----------
D='/home/claude/kk/KayKit-Medieval-Hexagon-Pack-1.0/addons/kaykit_medieval_hexagon_pack/Assets/gltf/';import subprocess,colorsys
def find(n): return subprocess.run(['find',D,'-name',n+'.gltf'],capture_output=True,text=True).stdout.split('\n')[0]
def kk(n,name,roof=None):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=find(n));ob=[o for o in bpy.data.objects if o not in b]
    fans=[o for o in ob if o.type=='MESH' and('fan' in o.name)]
    def pack(ms,name,piv=None):
        B=Bd(name,7,.5);i=B.mi('base')
        for o in ms:
            me=o.data;im=next(x.image for x in me.materials[0].node_tree.nodes if x.type=='TEX_IMAGE');w,h=im.size;px=np.array(im.pixels[:]).reshape(h,w,4);uv=me.uv_layers[0].data;M=o.matrix_world.copy();M3=M.to_3x3()
            if piv: M=T(-piv)@M
            for f in me.polygons:
                c=np.mean([px[min(h-1,max(0,int((uv[l].uv.y%1)*h))),min(w-1,int((uv[l].uv.x%1)*w)),:3] for l in f.loop_indices],0);H,s,v=colorsys.rgb_to_hsv(*c);p=7
                cs=[];
                if s<.22 and v<.86: p=7 if name[2:5]=='kal' else 0;c2=lambda c:np.array(L(tuple(c),(.86,.74,.95),.55))*1.12
                elif s<.2: p=2;c2=lambda c:np.array(L(tuple(c),(1,.93,.9),.6))
                elif roof and((H<.03 or H>.95) and s>.68): p=3;c2=lambda c,r=roof:np.array(r)*(.55+.6*max(c))
                elif .03<=H<.13: p=3;c2=lambda c:np.array(L(tuple(c),(.72,.42,.42),.35))
                elif .13<=H<.24: p=6;c2=lambda c:np.array(L(tuple(c),(.55,.92,.58),.7))
                elif .24<=H<.5: p=6;c2=lambda c:np.array(L(tuple(c),(.45,.8,.72),.5))
                else: c2=lambda c:np.array(L(tuple(c),(.8,.6,1),.3))
                vs=[]
                for l in f.loop_indices:
                    k=px[min(h-1,max(0,int((uv[l].uv.y%1)*h))),min(w-1,int((uv[l].uv.x%1)*w)),:3];q=B.bm.verts.new(M@me.vertices[me.loops[l].vertex_index].co);q[B.c]=(*np.clip(np.array(c2(k))**1.15,0,1),(p+1)/10);vs.append(q)
                g=B.bm.faces.new(vs);g.material_index=i;nn=M3@f.normal;ax=max(range(3),key=lambda k:abs(nn[k]));ab=[k for k in range(3) if k!=ax];dz=DYD[p]*.45
                for l,v in zip(g.loops,vs): l[B.uv].uv=(v.co[ab[0]]/dz,v.co[ab[1]]/dz)
        bmesh.ops.remove_doubles(B.bm,verts=B.bm.verts,dist=1e-5) if False else None;B.done()
    bpy.context.view_layer.update();ms=[o for o in ob if o.type=='MESH' and o not in fans];pack(ms,name)
    if fans: pv=fans[0].matrix_world.translation.copy();pack(fans,name+'_s',pv);print('FAN',name,[round(x,3) for x in pv])
    for o in ob: bpy.data.objects.remove(o)
kk('building_windmill_red','Y_malunas',(1,.42,.62));kk('building_home_A_red','Y_namas1',(.98,.45,.68));kk('building_home_B_red','Y_namas2',(.62,.45,1));kk('building_castle_red','Y_pilis',(.95,.35,.72));kk('building_tower_A_red','Y_bokstas',(.62,.45,1));kk('building_watermill_red','Y_vmalunas',(1,.6,.42))
for n,k in(('hills_A_trees','Y_kalva1'),('hills_B_trees','Y_kalva2'),('mountain_A_grass_trees','Y_kalnas1'),('mountain_B_grass_trees','Y_kalnas2')): kk(n,k)
for o in list(bpy.data.objects):
    if o.type!='MESH': bpy.data.objects.remove(o)
for m in list(bpy.data.materials):
    if m.name not in('base','glow'): bpy.data.materials.remove(m)
bpy.ops.export_scene.gltf(filepath='w/gyv0.glb',export_format='GLB',export_animations=False,export_vertex_color='ACTIVE',export_all_vertex_colors=False)
for o in bpy.data.objects: print('OBJ',o.name,sum(len(p.vertices)-2 for p in o.data.polygons),[round(x,2) for x in o.dimensions])
