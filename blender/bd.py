import bpy,bmesh,math,random
from mathutils import Vector as V,Matrix as MM
S=bpy.context.scene;MAT={}
def mat(n):
    if n not in MAT: MAT[n]=bpy.data.materials.new(n)
    return MAT[n]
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
