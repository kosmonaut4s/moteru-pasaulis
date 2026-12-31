"""Vienaragis: Quaternius arklio griaučiai ir judesiai (CC0), išlygintas kūnas, ragas, vaivorykštiniai karčiai ir uodega."""
import bpy,math,random
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath='/home/claude/tilakpatell/tilakverse-assets/quaternius/farm-animals/Blends/Horse.blend')
arm=bpy.data.objects['Armature'];h=bpy.data.objects['Horse']
for o in list(bpy.data.objects):
    if o not in(arm,h): bpy.data.objects.remove(o)
for a in list(bpy.data.actions):
    if a.name not in('Idle','Walk','Run','Jump'): bpy.data.actions.remove(a)
arm.data.pose_position='REST';bpy.context.view_layer.update()
print('arm',arm.matrix_world,'\nh',h.matrix_world,[m.type for m in h.modifiers],h.parent)
for b in arm.data.bones: print(b.name,[round(x,2) for x in arm.matrix_world@b.head_local],[round(x,2) for x in arm.matrix_world@b.tail_local])
M=h.matrix_world;import collections;D=collections.defaultdict(list)
for v in h.data.vertices:
    if v.groups: g=max(v.groups,key=lambda g:g.weight);D[h.vertex_groups[g.group].name].append(M@v.co)
for k,L in D.items(): print(k,len(L),[tuple(round(f(p[i] for p in L),2) for f in(min,max)) for i in range(3)])
import bmesh
random.seed(3);me=h.data;bm=bmesh.new();bm.from_mesh(me);dl=bm.verts.layers.deform.active;G={g.name:g.index for g in h.vertex_groups}
bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.001)
kill=[v for v in bm.verts if v[dl].items() and max(v[dl].items(),key=lambda t:t[1])[0] in(G['Tail2'],G['Tail3'],G['Tail4'])];bmesh.ops.delete(bm,geom=kill,context='VERTS');bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=40);bm.to_mesh(me);bm.free()
bpy.context.view_layer.objects.active=h;s=h.modifiers.new('s','SUBSURF');s.levels=2;bpy.ops.object.modifier_move_to_index(modifier='s',index=0);bpy.ops.object.modifier_apply(modifier='s')
d=h.modifiers.new('d','DECIMATE');d.ratio=.42;bpy.ops.object.modifier_move_to_index(modifier='d',index=0);bpy.ops.object.modifier_apply(modifier='d')
bm=bmesh.new();bm.from_mesh(h.data);dl=bm.verts.layers.deform.active;[setattr(f,'smooth',True) for f in bm.faces]
bm.verts.layers.float_color.new('Col');cl=bm.verts.layers.float_color['Col'];dl=bm.verts.layers.deform.active
for v in bm.verts:
    p=v.co;c=V((.93,.88,.98));c=c.lerp(V((1,.62,.82)),max(0,min(1,(-4.75-p.y)*2.2)) if p.z>4.4 else 0);c=c.lerp(V((.74,.52,.98)),max(0,min(1,(1.5-p.z)/1.4))*.6)
    if p.z<.5: c=V((1,.66,.2))
    v[cl]=(*c,1)
def tube(P,rad,cols,W,seg=6,flat=1.):
    R=[];n=len(P)
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();a=t.cross(V((1,.1,.2)));a.normalize();b=t.cross(a);k=i/(n-1);row=[]
        for s in range(seg):
            q=s/seg*math.tau;v=bm.verts.new(p+a*math.cos(q)*rad(k)+b*math.sin(q)*rad(k)*flat);v[cl]=(*cols(k),1)
            for g,w in W(k).items():
                if w>0: v[dl][G[g]]=w
            row.append(v)
        R.append(row)
    for x,y in zip(R,R[1:]):
        for s in range(seg): f=bm.faces.new((x[s],x[(s+1)%seg],y[(s+1)%seg],y[s]));f.smooth=True
RB=[(1,.36,.66),(1,.62,.42),(1,.86,.40),(.46,.90,.66),(.42,.70,1),(.70,.44,1)];L=lambda a,b,t:tuple(x+(y-x)*t for x,y in zip(a,b))
def bez(a,b,c,d,n=12): return [a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3 for t in[i/(n-1) for i in range(n)]]
# ragas
hp=V((0,-3.98,6.62));hd=V((0,-.62,1)).normalized();n=26;P=[hp+hd*(1.75*i/(n-1)) for i in range(n)]
tube(P,lambda k:.17*(1-k)*(1+.16*math.sin(k*60))+.008,lambda k:L((1,.60,.16),(1,.93,.62),k*.6+.4*(.5+.5*math.sin(k*60))),lambda k:{'Head':1},10)
for s in(-1,1): # akys
    e=V((s*.43,-4.12,6.02))
    for r_,c_,o_ in((.17,(.03,.01,.05),0),(.06,(1,1,1),.12)):
        cc=e+V((s*o_*.75,-o_*.35,o_*.55));m=7;tube([cc+V((s*r_*.5*-math.cos(math.pi*i/m),0,0)) for i in range(m+1)],lambda k,r_=r_:max(.004,r_*math.sin(math.pi*k)),lambda k,c_=c_:c_,lambda k:{'Head':1},10)
# karčiai
for i in range(30):
    t=i/29;b=V((0,-3.75,6.75)).lerp(V((0,-2.05,5.35)),t)+V((random.uniform(-.08,.08),0,0));s=1 if i%3 else -1;l=random.uniform(1.2,1.9);d=b+V((s*random.uniform(.35,.62),.35+.2*random.random(),-l));c=RB[i%6];wv=random.uniform(0,6)
    P=[p+V((.09*math.sin(j*1.1+wv),.07*math.cos(j*1.1+wv),0)) for j,p in enumerate(bez(b,b+V((s*.25,.15,.38)),b+V((s*.62,.35,-.35)),d))];nk=max(0,min(1,(t-.05)*1.4));tube(P,lambda k:.17*min(1,k*5+.4)*(1-k)**.6+.01,lambda k,c=c:L(L(c,(1,1,1),.25),c,k),lambda k,nk=nk:{'Head':(1-nk)*.9,'Neck':1-abs(nk-.4)*.8,'Shoulders':nk*.9},5,.6)
for i in range(5): b=V((random.uniform(-.12,.12),-3.7,6.8));c=RB[i];P=bez(b,b+V((0,-.25,.25)),b+V((random.uniform(-.3,.3),-.65,.05)),b+V((random.uniform(-.35,.35),-.85,-.5)),9);tube(P,lambda k:.1*min(1,k*5+.4)*(1-k)**.6+.01,lambda k,c=c:L(c,(1,1,1),.2),lambda k:{'Head':1},5,.6)
# uodega
for i in range(22):
    a=i/22*6.28;b=V((.12*math.cos(a),2.95,4.72+.1*math.sin(a)));l=random.uniform(2.6,3.7);c=RB[i%6];o=V((.42*math.cos(a),.25*math.sin(a),0));wv=random.uniform(0,6);P=[p+V((.12*math.sin(j*.9+wv),.12*math.cos(j*.9+wv),0)) for j,p in enumerate(bez(b,b+V((0,.9,.35))+o*.3,b+V((0,1.35,-1.2))+o,b+V((0,.85,-l))+o*.6,14))]
    def W(k): q=k*3;return {f'Tail{j+1}':max(0,1-abs(q-j)) for j in range(4)}
    tube(P,lambda k:.15*min(1,k*5+.35)*(1-k)**.55+.01,lambda k,c=c:L(L(c,(1,1,1),.2),c,k),W,5,.7)
bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(h.data);bm.free();h.data.color_attributes.active_color_index=0;h.data.color_attributes.render_color_index=0
h.data.materials.clear();h.data.materials.append(bpy.data.materials.new('uni'))
arm.data.pose_position='POSE';print('TRI',sum(len(p.vertices)-2 for p in h.data.polygons));h.name='vienaragis'
bpy.ops.export_scene.gltf(filepath='/home/claude/b4/w/u.glb',export_format='GLB',export_animation_mode='ACTIONS',export_vertex_color='ACTIVE',export_all_vertex_colors=False)
