"""Pasakų sodas. Medžiai, krūmai, grybai, akmenys: Quaternius „Stylized Nature MegaKit“ (CC0). Grybo namas, pilis, kristalai, žibintai, tiltelis: sumodeliuota čia."""
import bpy,bmesh,math,random
from mathutils import Vector as V,Matrix as MM
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;random.seed(3)
MAT={}
def mat(n):
    if n not in MAT: MAT[n]=bpy.data.materials.new(n)
    return MAT[n]
# ---------- 1. ankstesni gėlių ir dekoracijų modeliai ----------
bpy.ops.import_scene.gltf(filepath='/home/claude/b3d/sodas.glb')
old={o.name for o in bpy.data.objects};DROP={'medis','vysnia','ruduo','egle','namas','krumas','grybas','akmuo','sniegas','zole','daigas','pumpuras'} | {f'f{i}' for i in range(12)} - {'suolas'}
for o in list(bpy.data.objects):
    if o.name in DROP or(o.parent and o.parent.name in DROP): bpy.data.objects.remove(o)
for m in list(bpy.data.materials): MAT.setdefault(m.name.split('.')[0],m)
# ---------- 2. rinkinio modeliai ----------
def kit(src,name,h,keep=1.,mats=None):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'kit/{src}.gltf');ob=[o for o in bpy.data.objects if o not in b];ms=[o for o in ob if o.type=='MESH'];bpy.ops.object.select_all(action='DESELECT')
    for o in ms:
        o.data.transform(o.matrix_world);o.parent=None;o.matrix_world=MM();o.select_set(True)
    bpy.context.view_layer.objects.active=ms[0]
    if len(ms)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active;[bpy.data.objects.remove(x) for x in ob if x.name in bpy.data.objects and x!=o and x.type!='MESH']
    me=o.data;z=max(v.co.z for v in me.vertices)-min(v.co.z for v in me.vertices);me.transform(MM.Scale(h/z,4))
    for i,m in enumerate(me.materials):
        n=m.name.split('.')[0].lower();t='leaf' if 'lea' in n else 'bark' if 'bark' in n or 'trunk' in n else 'flow' if 'flower' in n or 'petal' in n else 'mush' if 'mush' in n else 'path' if 'path' in n else 'rock' if 'rock' in n else n;tex=[x.image.name for x in m.node_tree.nodes if x.type=='TEX_IMAGE' and x.image and 'Normal' not in x.image.name];print(src,n,tex[:1]);
        if t=='leaf': t='leaf_'+(tex[0].split('.')[0] if tex else n)
        if mats and t in mats: t=mats[t]
        me.materials[i]=mat(t)
    if keep<1: # praretinti lapų korteles, likusias padidinti
        bm=bmesh.new();bm.from_mesh(me);seen=set();kill=[]
        for v in bm.verts:
            if v in seen: continue
            st=[v];isl=[];seen.add(v)
            while st:
                x=st.pop();isl.append(x)
                for e in x.link_edges:
                    y=e.other_vert(x)
                    if y not in seen: seen.add(y);st.append(y)
            f=isl[0].link_faces
            if f and me.materials[f[0].material_index].name.startswith('leaf'):
                if random.random()>keep: kill+=isl
                else:
                    c=sum((q.co for q in isl),V())/len(isl);k=min(1.5,1/math.sqrt(keep))
                    for q in isl: q.co=c+(q.co-c)*k
        bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(me);bm.free()
    bi=[i for i,m in enumerate(me.materials) if m.name=='bark']
    if bi: # kamienus supaprastinti
        g=o.vertex_groups.new(name='k');g.add(list({v for p in me.polygons if p.material_index in bi for v in p.vertices}),1,'REPLACE');d=o.modifiers.new('d','DECIMATE');nb=sum(len(p.vertices)-2 for p in me.polygons if p.material_index in bi);nt=sum(len(p.vertices)-2 for p in me.polygons);d.vertex_group='k';d.ratio=max(.05,(nt-nb*.68)/nt);bpy.ops.object.modifier_apply(modifier='d');me=o.data
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    while len(me.uv_layers)>1: me.uv_layers.remove(me.uv_layers[-1])
    o.name=name;me.name=name;print(name,sum(len(p.vertices)-2 for p in me.polygons));return o
kit('CherryBlossom_3','T_vysnia',3.6,.62);kit('TwistedTree_1','T_burtu',4.2,.62);kit('TwistedTree_3','T_burtu2',4.4,.6);kit('TallThick_1','T_melyna',4.6,.6);kit('GiantPine_1','T_svyruoklis',4.4,.6)
kit('Bush_Common_Flowers','B1',.8,.8);kit('Bush_Large_Flowers','B2',1.15,.85);kit('Fern_2','P_papartis',.42);kit('Clover_1','P_dobilas',.32);kit('Plant_7_Big','P_zemas',.14);kit('Plant_4','P_roz',.42)
kit('Flower_2_Group','F2',.46);kit('Flower_4_Group','F4',.55)
kit('Mushroom_RedCap','M_kepure',.42);kit('Mushroom_Common','M_sviesa',.36);kit('Mushroom_Oyster','M_dideli',1.5)
kit('RockPath_Round_Small_1','R_takas',.05);kit('RockPath_Round_Small_2','R_takas2',.05);kit('Rock_Medium_3','R_akmuo',.8);kit('Rock_Big_2','R_uola',1.6)
# ---------- 3. savi modeliai ----------
DYD=[1.5,1.3,1.2,.7,.9,1.1,.8,.6] # rašto pasikartojimo dydis: 0 plytos,1 akmenys,2 tinkas,3 mediena,4 čerpės,5 kepurė,6 samanos,7 potėpiai
class Bd:
    def __init__(s,n,p=7,us=1): s.n=n;s.bm=bmesh.new();s.c=s.bm.verts.layers.float_color.new('Col');s.uv=s.bm.loops.layers.uv.new('UVMap');s.m=[];s.p=p;s.us=us
    def mi(s,m):
        if m not in s.m: s.m.append(m)
        return s.m.index(m)
    def pt(s,c): return 3 if c in(WD,PL) else 7 if c==GD else s.p
    def lathe(s,pr,col,mt='base',seg=28,T=MM(),wob=0,smooth=True,cap=True,p=None):
        R=[];i=s.mi(mt);p=(s.p if callable(col) else s.pt(col)) if p is None else p;sc=T.to_scale();dz=DYD[p]*s.us;al=[0]
        for (a,b),(c,d) in zip(pr,pr[1:]): al.append(al[-1]+math.hypot((c-a)*sc.x,(d-b)*sc.z)/dz)
        nu=max(1,round(math.tau*max(r for r,_ in pr)*(sc.x+sc.y)/2/dz))
        for k,(r,z) in enumerate(pr):
            row=[]
            for a in range(seg):
                t=a/seg*math.tau;w=1+wob*(math.sin(3*t+z*2)+.6*math.sin(5*t+1));v=s.bm.verts.new(T@V((r*w*math.cos(t),r*w*math.sin(t),z)));c=col(k/(len(pr)-1),t) if callable(col) else col;v[s.c]=(*c[:3],(p+1)/10);row.append(v)
            R.append(row)
        for k,(a,b) in enumerate(zip(R,R[1:])):
            for q in range(seg):
                f=s.bm.faces.new((a[q],a[(q+1)%seg],b[(q+1)%seg],b[q]));f.smooth=smooth;f.material_index=i
                for l,(u,w) in zip(f.loops,((q,k),(q+1,k),(q+1,k+1),(q,k+1))): u=u/seg*nu;l[s.uv].uv=(al[w],u) if p==3 else (u,al[w])
        if cap:
            for row,fl in((R[0],1),(R[-1],0)):
                f=s.bm.faces.new(row[::-1] if fl else row);f.material_index=i;n=len(row)
                for l,q in zip(f.loops,(range(n-1,-1,-1) if fl else range(n))): r=(pr[0] if fl else pr[-1])[0]*sc.x/dz;l[s.uv].uv=(r*math.cos(q/n*math.tau),r*math.sin(q/n*math.tau))
        return s
    def ball(s,p,r,col,mt='base',sc=(1,1,1),rot=MM(),seg=14,rn=8,pt=None):
        pr=[(max(.001,math.sin(math.pi*k/rn)),-math.cos(math.pi*k/rn)) for k in range(rn+1)];s.lathe(pr,col,mt,seg,MM.Translation(p)@rot@MM.Diagonal((sc[0]*r,sc[1]*r,sc[2]*r,1)),cap=False,p=pt);return s
    def box(s,p,d,col,mt='base',rot=MM(),bv=.02,pt=None):
        t=bmesh.new();bmesh.ops.create_cube(t,size=1);bmesh.ops.transform(t,matrix=MM.Diagonal((*d,1)),verts=t.verts);bmesh.ops.bevel(t,geom=t.edges[:],offset=min(bv,min(d)*.3),segments=2,affect='EDGES');M=MM.Translation(p)@rot;mp={v:s.bm.verts.new(M@v.co) for v in t.verts};i=s.mi(mt);pt=s.pt(col) if pt is None else pt;dz=DYD[pt]*s.us;lg=max(range(3),key=lambda k:d[k]);o=random.random()
        for v in mp.values(): v[s.c]=(*col[:3],(pt+1)/10)
        for f in t.faces:
            q=s.bm.faces.new([mp[v] for v in f.verts]);q.material_index=i;ax=max(range(3),key=lambda k:abs(f.normal[k]));ab=[k for k in range(3) if k!=ax]
            if pt==3 and lg==ab[1]: ab=ab[::-1]
            for l,v in zip(q.loops,f.verts): l[s.uv].uv=(v.co[ab[0]]/dz+o,v.co[ab[1]]/dz+o)
        t.free();return s
    def done(s):
        bmesh.ops.recalc_face_normals(s.bm,faces=s.bm.faces);me=bpy.data.meshes.new(s.n);s.bm.to_mesh(me);s.bm.free();[me.materials.append(mat(m)) for m in s.m];o=bpy.data.objects.new(s.n,me);S.collection.objects.link(o);me.color_attributes.active_color_index=0;me.color_attributes.render_color_index=0;return o
L=lambda a,b,t:tuple(x+(y-x)*t for x,y in zip(a,b));T=MM.Translation;R=lambda a,x:MM.Rotation(a,4,x)
CR=(.98,.9,.86);PK=(.93,.13,.42);PL=(.36,.1,.58);LV=(.72,.52,.95);GD=(1,.62,.16);WD=(.42,.2,.13);GR=(.25,.55,.3)
def spots(b,prof,n,h0,sz=.13,sd=1):
    random.seed(sd)
    for i in range(n):
        t=.12+.75*((i*.618)%1);k=t*(len(prof)-1);j=int(k);f=k-j;r=prof[j][0]*(1-f)+prof[min(j+1,len(prof)-1)][0]*f;z=prof[j][1]*(1-f)+prof[min(j+1,len(prof)-1)][1]*f;a=i*2.4;d=V((prof[min(j+1,len(prof)-1)][1]-prof[j][1],0,-(prof[min(j+1,len(prof)-1)][0]-prof[j][0]))).normalized()
        n_=V((d.x*math.cos(a),d.x*math.sin(a),d.z)).normalized();q=V((0,0,1)).rotation_difference(n_).to_matrix().to_4x4();b.ball(V((r*math.cos(a),r*math.sin(a),h0+z)),sz*(.6+.6*random.random()),(1,.93,.95),sc=(1,1,.28),rot=q,seg=12)
# grybo namas (priekis -y)
b=Bd('G_namas',2);st=[(.98,0),(.99,.06),(1.0,.12),(.95,.3),(.9,.5),(.85,.75),(.82,1.0),(.83,1.2),(.84,1.3),(.95,1.6)];b.lathe(st,lambda t,a:L((.86,.7,.72),CR,min(1,t*1.6)),wob=.0,seg=48,cap=False)
bmesh.ops.delete(b.bm,geom=[f for f in b.bm.faces if f.calc_center_median().y<-.5 and abs(f.calc_center_median().x)<.27 and f.calc_center_median().z<1.28],context='FACES')
b.lathe([(.0,.0),(.96,.0)],(.62,.36,.24),T=T((0,0,.035)),seg=32,cap=False)
cp=[(.9,-.12),(1.45,-.2),(1.72,-.1),(1.78,.1),(1.66,.42),(1.36,.82),(.95,1.14),(.5,1.36),(.16,1.46),(.02,1.48)];Tc=T((0,0,1.62))@R(.06,'Y');b.p=5;b.lathe(cp[2:],lambda t,a:L((.66,.04,.34),(1,.28,.56),min(1,t*1.1+.08*math.sin(a*3))),T=Tc,wob=.02,seg=44);b.lathe([(.85,-.02),(1.2,-.16),(1.5,-.17),(1.72,-.1)],lambda t,a:L((1,.8,.82),(.98,.62,.76),.5+.5*math.sin(a*44)),T=Tc,seg=88,cap=False)
b.p=7;spots(b,cp[2:9],15,1.62,.21)
AR=[(.31*math.cos(t),.31*math.sin(t)) for t in [math.pi*i/9 for i in range(10)]]
[b.box((.355*math.cos(t),-.92,1.04+.355*math.sin(t)),(.16,.17,.10),WD,rot=R(-(t-math.pi/2),'Y'),bv=.02) for t in [math.pi*(i+.5)/9 for i in range(9)]];b.box((-.36,-.9,.52),(.09,.16,1.04),WD);b.box((.36,-.9,.52),(.09,.16,1.04),WD);
for i,(a,z,r) in enumerate(((.95,1.05,.19),(-.95,1.05,.19),(2.2,1.0,.19))): M=R(a,'Z')@T((0,-.84,z))@R(math.pi/2,'X');b.lathe([(r+.06,-.05),(r+.06,.05)],WD,T=M);b.lathe([(r,-.03),(r,.09)],(1,.74,.34),'glow',T=M);b.box((M@V((0,0,.1))),(.03,.03,r*2),WD,rot=R(a,'Z'),bv=.005);b.box((M@V((0,0,.1))),(r*2,.03,.03),WD,rot=R(a,'Z'),bv=.005)
M=Tc@T((0,-1.36,.62))@R(math.pi/2-.55,'X');b.lathe([(.3,-.12),(.3,.12)],CR,T=M);b.lathe([(.22,-.05),(.22,.15)],(1,.74,.34),'glow',T=M)
b.lathe([(.15,0),(.14,.7)],(.8,.62,.72),p=0,T=T((.75,.35,2.35)));b.lathe([(.2,0),(.2,.1),(.03,.32)],PL,T=T((.75,.35,3.05)))
for i in range(3): b.lathe([(.55-.1*i,0),(.52-.1*i,.08)],L((.7,.6,.78),(.9,.82,.95),i/2),T=T((0,-1.18+.1*i,.07*i)),seg=20,p=1)
b.done()
b=Bd('G_vidus',1) # jaukus vidus: židinys, stalas, lentynos, kilimas
b.box((0,.62,.42),(.62,.2,.84),(.62,.5,.62));b.box((0,.55,.86),(.74,.32,.07),WD);b.lathe([(.17,-.04),(.17,.04)],(1,.55,.15),'glow',T=T((0,.53,.3))@R(math.pi/2,'X'));b.lathe([(.0,0),(.5,.004)],(.85,.2,.45),T=T((0,-.1,.045)),seg=28);b.lathe([(.33,0),(.34,.004)],(1,.8,.5),T=T((0,-.1,.05)),seg=28)
b.lathe([(.05,0),(.04,.34)],WD,T=T((.45,.1,.04)));b.lathe([(.22,0),(.22,.035)],WD,T=T((.45,.1,.38)));b.ball((.45,.1,.47),.06,(1,.8,.9));b.lathe([(.03,0),(.03,.09)],(1,.85,.5),'glow',T=T((.36,.03,.41)));b.box((-.55,.35,.75),(.36,.14,.03),WD,rot=R(.6,'Z'));[b.lathe([(.035,0),(.03,.09)],c,T=T((-.64+.09*i,.29+.06*i,.77))) for i,c in enumerate(((.9,.3,.5),(.4,.7,.9),(1,.8,.3)))]
b.done()
b=Bd('G_durys') # vyriai ties x=0
b.box((.30,0,.52),(.60,.08,1.0),PL,bv=.03);b.lathe([(.30,-.04),(.30,.04)],PL,T=T((.30,0,1.03))@R(math.pi/2,'X'))
for z in(.22,.80): b.box((.27,-.045,z),(.5,.025,.07),GD,bv=.01)
for x in(.1,.2,.3,.4,.5): b.box((x,-.042,.55),(.012,.014,.94),(.22,.06,.34),bv=.002)
b.ball((.50,-.08,.55),.04,GD);b.lathe([(.115,-.05),(.115,.05)],(1,.74,.34),'glow',T=T((.30,0,1.08))@R(math.pi/2,'X'));b.lathe([(.145,-.045),(.145,.045)],WD,T=T((.30,0,1.08))@R(math.pi/2,'X'))
b.done()
# pilis
b=Bd('G_pilis',0)
def tower(x,y,r,h,rh,c=(.9,.78,.95),rc=PK):
    b.lathe([(r*1.12,0),(r,.3),(r*.96,h*.9),(r*1.2,h),(r*1.2,h+.22)],lambda t,a:L(L(c,(.6,.42,.8),.5),c,t),T=T((x,y,0)),seg=20);b.lathe([(r*1.34,0),(r*.9,rh*.36),(r*.42,rh*.72),(.02,rh)],lambda t,a:L(L(rc,(.3,.02,.3),.35),rc,t),T=T((x,y,h+.2)),seg=20,p=4);b.lathe([(.025,0),(.02,.5)],GD,T=T((x,y,h+rh+.15)),seg=6);b.box((x+.2,y,h+rh+.56),(.36,.02,.2),(1,.5,.75),bv=.01)
    for k in range(max(1,int(h/1.5))): b.ball((x+.0,y-r*.98,.9+k*1.4),.17,(1,.78,.4),'glow',sc=(.8,.35,1.35),seg=10)
b.box((0,0,1.2),(4.2,1.3,2.4),(.86,.72,.92),bv=.06)
for i in range(9): b.box((-1.9+i*.475,-.55,2.5),(.26,.2,.34),(.93,.82,.97))
tower(-2.2,-.2,.62,3.2,2.0);tower(2.2,-.2,.62,3.5,2.1,rc=PL);tower(-.95,.5,.7,4.6,2.5,rc=PL);tower(.8,.4,.85,5.8,3.0);tower(3.3,.4,.42,2.3,1.5);tower(-3.3,.3,.42,2.1,1.5,rc=PL)
b.lathe([(.5,-.06),(.5,.06)],(.5,.2,.5),T=T((0,-.68,1.0))@R(math.pi/2,'X'));b.box((0,-.68,.5),(1,.12,1),(.5,.2,.5))
b.done()
# kristalai
b=Bd('G_kristalai');random.seed(8)
for i in range(7):
    a=i*2.1;r=.05+.055*i;h=.95-.1*i;w=.15-.012*i;M=T((r*math.cos(a),r*math.sin(a),0))@R(a,'Z')@R(.12+.09*i,'Y');cc=[(.75,.4,1),(1,.45,.85),(.45,.75,1)][i%3];b.lathe([(w*.7,0),(w,h*.66),(.01,h)],lambda t,q,cc=cc:L(L(cc,(.3,.1,.6),.45),L(cc,(1,1,1),.35),t),'kryst',6,M,smooth=False)
b.done()
# kabantis žibintas
b=Bd('G_zibintas');b.lathe([(.05,0),(.13,.03),(.13,.05)],GD,seg=10);b.lathe([(.1,.05),(.12,.16),(.1,.28)],(1,.72,.32),'glow',seg=10);b.lathe([(.15,.28),(.09,.36),(.015,.44)],PL,seg=10);b.lathe([(.006,.44),(.006,1.2)],WD,seg=5);b.done()
# švytintis grybas
for nm,cc,c2 in(('G_grybas1',(1,.3,.62),(.7,.06,.42)),('G_grybas2',(.55,.35,1),(.3,.12,.75)),('G_grybas3',(.3,.85,.95),(.1,.45,.75))):
    b=Bd(nm,5);pr=[(.62,.0),(.66,.1),(.55,.3),(.34,.46),(.1,.54),(.01,.55)];b.lathe([(.16,0),(.11,.3),(.12,.75),(.2,.98)],lambda t,a:L((.8,.66,.8),CR,t),wob=.03,seg=16);b.lathe(pr,lambda t,a:L(c2,cc,t),T=T((0,0,.95)),seg=26,wob=.02);b.lathe([(.2,.05),(.45,.0),(.62,.0)],lambda t,a:L((1,.9,.8),cc,t*.4),'glow',T=T((0,0,.94)),seg=40,cap=False);spots(b,pr[1:],8,.95,.08,nm.__hash__()%7);b.done()
# tiltelis
b=Bd('G_tiltas',3)
for i in range(11): t=i/10-.5;b.box((0,t*2.2,.32*(1-4*t*t)+.05),(.95,.18,.06),L((.62,.32,.3),(.8,.48,.42),(i*.37)%1),rot=R(-1.25*t*.5,'X'))
for sx in(-1,1):
    for i in range(5): t=i/4-.5;z=.32*(1-4*t*t);b.box((sx*.46,t*2.1,z+.24),(.07,.07,.46),(.98,.8,.9));b.ball((sx*.46,t*2.1,z+.5),.055,PK)
    for i in range(10): t=(i+.5)/10-.5;b.box((sx*.46,t*2.1,.32*(1-4*t*t)+.42),(.05,.23,.05),(.98,.84,.92),rot=R(-2.5*t*.5,'X'),bv=.01)
b.done()
# širdelių vartai iš rožių
b=Bd('G_sirdis');P=[]
for i in range(64): a=i/64*math.tau;P.append(V((1.02*.078*16*math.sin(a)**3,0,.078*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))+1.55)))
random.seed(5)
for i,p in enumerate(P):
    if p.z<.12: continue
    b.ball(p,.13,(.93,.8,.9),seg=5,rn=3);
    for k in range(2): q=p+V((random.uniform(-.13,.13),random.uniform(-.15,.15),random.uniform(-.13,.13)));b.ball(q,random.uniform(.1,.16),L((.2,.5,.36),(.42,.74,.5),random.random()),seg=6,rn=4)
    if i%2==0: q=p+V((random.uniform(-.12,.12),-.17,random.uniform(-.12,.12)));c=random.choice([PK,(1,.5,.75),(1,.86,.93),LV]);b.ball(q,.105,c,seg=7,rn=5);b.ball(q+V((0,-.06,.01)),.06,L(c,(1,1,1),.25),seg=6,rn=4)
b.done()
for o in list(bpy.data.objects):
    if o.type not in('MESH','EMPTY'): bpy.data.objects.remove(o)
for m in bpy.data.materials: # be vaizdų: tekstūras deda žaidimas
    if m.node_tree:
        for n in list(m.node_tree.nodes):
            if n.type=='TEX_IMAGE': m.node_tree.nodes.remove(n)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/b4/pasaka.blend')
bpy.ops.export_scene.gltf(filepath='w/pasaka0.glb',export_format='GLB',export_animations=False,export_vertex_color='ACTIVE',export_all_vertex_colors=False)
tot=0
for o in bpy.data.objects:
    if o.type=='MESH': n=sum(len(p.vertices)-2 for p in o.data.polygons);tot+=n;print('OBJ',o.name,n,[m.name for m in o.data.materials],[round(x,2) for x in o.dimensions])
