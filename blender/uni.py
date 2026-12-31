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
hp=V((0,-3.98,6.62));hd=V((0,-.62,1)).normalized();n=60;P=[hp+hd*(2.15*i/(n-1)) for i in range(n)]
tube(P,lambda k:.19*(1-k)*(1+.13*math.sin(k*58))+.008,lambda k:L((1,.60,.16),(1,.93,.62),k*.6+.4*(.5+.5*math.sin(k*58))),lambda k:{'Head':1},10)
def ball(c,r,col,n=12,sc=(1,1,1)): tube([c+V((0,0,sc[2]*r*-math.cos(math.pi*i/n))) for i in range(n+1)],lambda k:max(.003,r*sc[0]*math.sqrt(max(0,1-(2*(.5-.5*math.cos(math.pi*k))-1)**2))),lambda k:col(k) if callable(col) else col,lambda k:{'Head':1},16)
for s in(-1,1): # akys: baltymas, violetinė rainelė, vyzdys, blizgesiai, blakstienos
    e=V((s*.35,-4.13,6.03));n=V((s*.86,-.46,.16)).normalized()
    ball(e,.185,(.98,.96,1));ball(e+n*.062,.158,lambda k:L((.36,.10,.62),(.95,.45,.85),k));ball(e+n*.118,.112,(.03,.01,.06));ball(e+n*.185+V((s*.0,-.03,.065)),.045,(1,1,1));ball(e+n*.20+V((0,.03,-.045)),.022,(1,.85,1))
    for k in range(6): a=k/5;b=e+n*.13+V((0,-.17+.34*a,.13-.10*abs(a-.45)));d=V((s*.10,-.10+.22*a,.11));tube([b,b+d*.55,b+d+V((0,0,.05))],lambda k:.017*(1-k)+.003,lambda k:(.16,.05,.20),lambda k:{'Head':1},5)
# karčiai ir uodega: gyvos sruogos žaidime (sruogos.js)
bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(h.data);bm.free();h.data.color_attributes.active_color_index=0;h.data.color_attributes.render_color_index=0
h.data.materials.clear();h.data.materials.append(bpy.data.materials.new('uni'))
arm.data.pose_position='POSE';print('TRI',sum(len(p.vertices)-2 for p in h.data.polygons));h.name='vienaragis'
bpy.ops.export_scene.gltf(filepath='/home/claude/b4/w/u.glb',export_format='GLB',export_animation_mode='ACTIONS',export_vertex_color='ACTIVE',export_all_vertex_colors=False)
