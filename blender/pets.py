"""Diuka ir Ryžė: CC0 lapės/katės griaučiai (Vuena), Blenderyje performuotas kūnas, ausys, snukis, antkakliai. Eksportas be tekstūrų."""
import bpy,bmesh,math,sys
from mathutils import Vector as V,Matrix as MM
def smooth(a,b,x): t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
KEEP={'idle','idle_alt','walk','run','jump','eat','sit','sleep','call'}
for kind,src in(('d','fox'),('c','cat')):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'an/animal_{src}.glb')
    arm=bpy.data.objects[src];ob=bpy.data.objects[src+'_LOD0']
    for n in(src+'_LOD1','Icosphere'):
        if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n])
    for a in list(bpy.data.actions):
        if a.name.split('.')[0] not in KEEP: bpy.data.actions.remove(a)
    me=ob.data;bm=bmesh.new();bm.from_mesh(me);dl=bm.verts.layers.deform.active;uv=bm.loops.layers.uv.active;G={g.name:g.index for g in ob.vertex_groups}
    if kind=='d':
        ear=[f for f in bm.faces if all(.250<l[uv].uv.x<.5 and l[uv].uv.y<.126 for l in f.loops)]
        bmesh.ops.delete(bm,geom=ear,context='FACES');bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        hg={G['Head'],G['Jaw'],G['Lids']}
        for v in bm.verts:
            g=max(v[dl].items(),key=lambda t:t[1])[0];p=v.co
            if g in hg:
                # snukis: trumpesnis, platesnis, apvalesnis
                m=smooth(-.225,-.31,p.y)*smooth(.41,.35,p.z)*smooth(.15,.05,abs(p.x))
                p.y+=m*.035;p.x*=1+m*1.0;p.z+=m*(.012 if p.z>.30 else -.006)
                if p.y<-.31 and p.z>.293 and abs(p.x)<.045: # nosis
                    pass
                ck=smooth(.13,.21,abs(p.x));p.x*=1-.10*ck;p.z=p.z+(.375-p.z)*.0
                p.z=.375+(p.z-.375)*1.04 if p.z>.375 else p.z
            elif g in(G['Tail_1'],G['Tail_2']):
                t=smooth(.2,.5,p.y);c=V((0,.21+.29*t,.2+.16*t*t));p.x=p.x*1.05
            elif g in(G['Hips'],G['Spine']): p.x*=1.08
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if v[dl].get(G['Lids'],0)>.5],context='VERTS')
        def loft(sd):
            R=11;Sg=12;P=[V((.115,-.088,.485)),V((.175,-.092,.482)),V((.218,-.105,.425)),V((.232,-.122,.345)),V((.226,-.135,.262))]
            def path(t):
                q=t*(len(P)-1);i=min(int(q),len(P)-2);f=q-i;a=P[max(i-1,0)];b=P[i];c=P[i+1];d=P[min(i+2,len(P)-1)]
                return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
            rings=[]
            for r in range(R+1):
                t=r/R;c=path(t);d=(path(min(1,t+.02))-path(max(0,t-.02))).normalized();side=V((.12,-1,0));side=(side-d*side.dot(d)).normalized();n=d.cross(side)
                w=(.030+.044*math.sin(math.pi*min(1,t*.62+.12)))*(1 if t<.72 else math.sqrt(max(.02,1-((t-.72)/.29)**2)));th=.013*(1-.35*t)*(1 if t<.9 else .6)
                rr=[]
                for s in range(Sg):
                    a=s/Sg*math.tau;q=c+side*(math.cos(a)*w)+n*(math.sin(a)*th);q.x*=sd;v=bm.verts.new(q);v[dl][G['Ear_L' if sd>0 else 'Ear_R']]=.7*smooth(0,.45,t)+.3*smooth(0,.2,t) if t>0 else 0
                    h=1-sum(v[dl].values());v[dl][G['Head']]=max(0,h);rr.append(v)
                rings.append(rr)
            u0=.254 if sd>0 else .379;W=.117
            def face(vs,uvs):
                if sd<0: vs=vs[::-1];uvs=uvs[::-1]
                f=bm.faces.new(vs);f.smooth=True
                for l,(a,b) in zip(f.loops,uvs): l[uv].uv=(u0+a*W,.004+b*W)
            for r in range(R):
                for s in range(Sg): k=(s+1)%Sg;face([rings[r][s],rings[r][k],rings[r+1][k],rings[r+1][s]],[(s/Sg,r/R),((s+1)/Sg,r/R),((s+1)/Sg,(r+1)/R),(s/Sg,(r+1)/R)])
            face(rings[-1],[(s/Sg,1) for s in range(Sg)])
        loft(1);loft(-1)
    else:
        for v in bm.verts:
            g=max(v[dl].items(),key=lambda t:t[1])[0];p=v.co
            if g in(G['Head'],G['Jaw'],G['Lids']): p.x*=.96
    bm.normal_update();bm.to_mesh(me);bm.free();me.update()
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    # kailio ilgis viršūnėse (COLOR.r); .g – kietos dalys
    ca=me.color_attributes.new('Col','FLOAT_COLOR','POINT')
    names={g.index:g.name for g in ob.vertex_groups}
    pts={}
    for l in me.loops: pts.setdefault(l.vertex_index,me.uv_layers.active.data[l.index].uv.copy())
    for v in me.vertices:
        g=names[max(v.groups,key=lambda g:g.weight).group];p=v.co;u=pts.get(v.index);L=.5
        if g in('Head',): L=.62+.38*smooth(.12,.2,abs(p.x)) if kind=='d' else .42+.5*smooth(.13,.2,abs(p.x))*smooth(.42,.3,p.z)
        if g in('Head','Jaw','Lids') and p.y<-.2: L*=1-.72*smooth(-.2,-.3,p.y)
        if g=='Spine': L=.75 if kind=='d' else .6
        if g=='Hips': L=.8 if kind=='d' else .5
        if 'Tail' in g: L=1.3 if kind=='d' else .8
        if 'Leg' in g: L=(.6 if kind=='d' else .3)*(.35+.65*smooth(.01,.1,p.z))
        if 'Ear' in g: L=(.95 if kind=='d' else .3)
        if g=='Lids': L=.0
        if u and u.x<.25 and u.y<.063: L=0
        ca.data[v.index].color=(max(0,min(1,L/1.35)),0,0,1)
    for m in me.materials: pass
    me.materials.clear();fm=bpy.data.materials.new('kailis');me.materials.append(fm)
    # ---------- kietos dalys ----------
    hb=bmesh.new();cl=hb.verts.layers.float_color.new('Col');hb.verts.layers.deform.new();cl=hb.verts.layers.float_color['Col'];dh=hb.verts.layers.deform.active
    def add(fn,col,w,mat):
        n0=set(hb.verts);fn()
        for v in [v for v in hb.verts if v not in n0]:
            v.co=mat@v.co;v[cl]=(*col,1)
            for k,x in w.items(): v[dh][G[k]]=x
    hed=.0
    def torus(R,r):
        def f():
            A,B=36,12;vs=[[hb.verts.new(((R+r*math.cos(b/B*math.tau)*.55)*math.cos(a/A*math.tau),(R+r*math.cos(b/B*math.tau)*.55)*math.sin(a/A*math.tau),r*math.sin(b/B*math.tau))) for b in range(B)] for a in range(A)]
            for a in range(A):
                for b in range(B): hb.faces.new((vs[a][b],vs[(a+1)%A][b],vs[(a+1)%A][(b+1)%B],vs[a][(b+1)%B])).smooth=True
        return f
    def sph(r,su=16,sv=10): return lambda: [setattr(f,'smooth',True) for v in bmesh.ops.create_uvsphere(hb,u_segments=su,v_segments=sv,radius=r)['verts'] for f in v.link_faces]
    T=MM.Translation;Ro=lambda a,x:MM.Rotation(a,4,x);Sc=lambda x,y,z:MM.Diagonal((x,y,z,1))
    nk={'Neck':.5,'Spine':.5}
    if kind=='d':
        C=T((0,-.105,.236))@Ro(.42,'X');add(torus(.094,.017),(.62,.012,.02),nk,C)
        Bn=T((0,-.212,.178))@Ro(-.12,'X');gold=(.86,.42,.05)
        add(sph(.0165),gold,nk,Bn@T((-.022,0,.0105))@Sc(1,.5,1));add(sph(.0165),gold,nk,Bn@T((-.022,0,-.0105))@Sc(1,.5,1));add(sph(.0165),gold,nk,Bn@T((.022,0,.0105))@Sc(1,.5,1));add(sph(.0165),gold,nk,Bn@T((.022,0,-.0105))@Sc(1,.5,1));add(sph(.02),gold,nk,Bn@Sc(1.25,.38,.62));add(torus(.007,.0035),(.8,.72,.6),nk,T((0,-.205,.2))@Ro(1.57,'Y'))
        add(sph(.027,24,14),(.012,.009,.012),{'Head':1},T((0,-.338,.329))@Sc(1.18,.8,.86))
    else:
        C=T((0,-.1,.236))@Ro(.40,'X');add(torus(.09,.015),(.83,.03,.27),nk,C)
        def heart():
            pr=[];n=28
            for i in range(n):
                a=i/n*math.tau;pr.append((.0019*16*math.sin(a)**3*.62,.0019*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*.62))
            f0=[hb.verts.new((x*.7,-.008,z*.7)) for x,z in pr];f1=[hb.verts.new((x,0,z)) for x,z in pr];f2=[hb.verts.new((x*.7,.008,z*.7)) for x,z in pr];c0=hb.verts.new((0,-.010,.002));c2=hb.verts.new((0,.010,.002))
            for i in range(n):
                k=(i+1)%n
                for q in((c0,f0[k],f0[i]),(f0[i],f0[k],f1[k],f1[i]),(f1[i],f1[k],f2[k],f2[i]),(f2[i],f2[k],c2)): hb.faces.new(q).smooth=True
        add(heart,(.95,.05,.33),nk,T((0,-.204,.182))@Ro(-.12,'X')@Sc(1.35,1.2,1.35));add(torus(.007,.0035),(.9,.75,.7),nk,T((0,-.198,.205))@Ro(1.57,'Y'))
    bmesh.ops.recalc_face_normals(hb,faces=hb.faces)
    hm=bpy.data.meshes.new('daiktai');hb.to_mesh(hm);hb.free();ho=bpy.data.objects.new('daiktai',hm);bpy.context.scene.collection.objects.link(ho)
    for g in ob.vertex_groups: ho.vertex_groups.new(name=g.name)
    ho.parent=arm;ho.matrix_parent_inverse=arm.matrix_world.inverted();md=ho.modifiers.new('a','ARMATURE');md.object=arm;hm.materials.append(bpy.data.materials.new('daiktai'))
    if kind=='d': # liežuvis atskirai, kad miegant būtų paslėptas
        tb=bmesh.new();dt=tb.verts.layers.deform.new();tb.verts.layers.float_color.new('Col');ct=tb.verts.layers.float_color['Col'];dt=tb.verts.layers.deform.active;R=8;rows=[]
        for r in range(R+1):
            t=r/R;w=.019*(1 if t<.6 else math.sqrt(max(.03,1-((t-.6)/.41)**2)));row=[]
            for s in range(7):
                a=(s/6-.5)*2;y=-.318-.032*math.sin(min(1,t*1.5)*1.4);z=.287-.052*t*t-.006*t+.006*a*a
                v=tb.verts.new((a*w,y,z));v[dt][G['Jaw']]=1;v[ct]=(.86,.16-.05*(1-abs(a)),.24,1);row.append(v)
            rows.append(row)
        for r in range(R):
            for s in range(6): tb.faces.new((rows[r][s],rows[r+1][s],rows[r+1][s+1],rows[r][s+1])).smooth=True
        tm=bpy.data.meshes.new('liezuvis');tb.to_mesh(tm);tb.free();to=bpy.data.objects.new('liezuvis',tm);bpy.context.scene.collection.objects.link(to);[to.vertex_groups.new(name=g.name) for g in ob.vertex_groups];to.parent=arm;to.modifiers.new('a','ARMATURE').object=arm;x=bpy.data.materials.new('liezuvis');tm.materials.append(x)
    for q in bpy.data.meshes:
        if q.color_attributes: q.color_attributes.active_color_index=0;q.color_attributes.render_color_index=0
    ob.name='kunas'
    bpy.ops.wm.save_as_mainfile(filepath=f'/home/claude/b4/{kind}.blend')
    bpy.ops.export_scene.gltf(filepath=f'w/{kind}.glb',export_format='GLB',export_animations=True,export_animation_mode='ACTIONS',export_skins=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_optimize_animation_size=True)
