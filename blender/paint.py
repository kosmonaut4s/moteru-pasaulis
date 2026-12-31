"""Kailio tekstūros: kiekvienam taškui žinoma 3D vieta, todėl spalvos ir dryžiai dedami tiesiai ant kūno."""
import numpy as np,json,struct
from PIL import Image,ImageFilter
from scipy import ndimage as nd
N=1024
def load(f):
    b=open(f,'rb').read();l=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+l]);d=b[28+l:]
    def A(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t={5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        return np.frombuffer(d,t,a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
    p=[m for m in j['meshes'] if 'LOD0' in m['name']][0]['primitives'][0];at=p['attributes'];jn=[j['nodes'][k]['name'] for k in j['skins'][0]['joints']]
    J=A(at['JOINTS_0']);W=A(at['WEIGHTS_0']);return A(at['POSITION']).astype(float),A(at['TEXCOORD_0']).astype(float),A(p['indices']).reshape(-1,3).astype(int),np.array(jn)[J[np.arange(len(J)),W.argmax(1)]],jn
def bake(P,U,F):
    pos=np.zeros((N,N,3));idx=-np.ones((N,N),int)
    for f in F:
        u=U[f]*N-.5;x0,y0=np.floor(u.min(0)).astype(int)-1;x1,y1=np.ceil(u.max(0)).astype(int)+2;x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,N),min(y1,N)
        if x1<=x0 or y1<=y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));a,b,c=u;D=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(D)<1e-9: continue
        w0=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/D;w1=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/D;w2=1-w0-w1;m=(w0>-.02)&(w1>-.02)&(w2>-.02)
        q=w0[...,None]*P[f[0]]+w1[...,None]*P[f[1]]+w2[...,None]*P[f[2]];s=pos[y0:y1,x0:x1];s[m]=q[m];idx[y0:y1,x0:x1][m]=f[0]
    return pos,idx
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
rng=np.random.default_rng(4)
def noise(p,s,seed): # 3D triukšmas iš kelių sinusų
    r=np.random.default_rng(seed);o=0
    for k in range(5): d=r.normal(size=3);d/=np.linalg.norm(d);o=o+np.sin((p@d)*s*(1+.6*k)+r.uniform(0,6))/(1+.5*k)
    return o/2.6
C=lambda *a:np.array(a,float)
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
res={}
for kind,src in(('d','fox'),('c','cat')):
    P,U,F,B,_=load(f'w/{kind}.glb');pos,idx=bake(P,U,F);x,y,z=pos[...,0],pos[...,1],pos[...,2] # y aukštyn, z į priekį
    bn=np.where(idx>=0,B[idx],'');old=np.asarray(Image.open(f'/home/claude/vuena/free-low-poly-animals-cc0/Textures/animal_{src}_albedo.png').convert('RGB').resize((N,N),Image.LANCZOS)).astype(float)
    ax=np.abs(x);head=np.isin(bn,['Head','Jaw']);body=np.isin(bn,['Spine','Hips','Neck']);tail=np.char.find(bn.astype(str),'Tail')>=0;leg=np.char.find(bn.astype(str),'Leg')>=0;ear=np.char.find(bn.astype(str),'Ear')>=0;lids=bn=='Lids'
    V_,_u=np.meshgrid(np.arange(N)/N,1-(np.arange(N)+.5)/N);earA=(V_>.25)&(V_<.5)&(_u<.126);mouth=(V_<.25)&(_u<.063);head&=~mouth&~earA;ear|=earA
    n1=noise(pos,60,1);n2=noise(pos,150,2);g=rng.normal(size=(N,N));g=nd.gaussian_filter(g,(3,.8));g/=g.std()
    # senos akys -> vieta galvoje
    lum=old.mean(-1);hd=head&(_u>.5);dk=hd&(lum<95);lab,k=nd.label(nd.binary_opening(dk,iterations=2));cs=[]
    for i in range(1,k+1):
        q=lab==i
        if q.sum()>250: cs.append((q.sum(),pos[q].mean(0)))
    cs=sorted(cs,key=lambda t:-t[0])[:2];print(kind,'eyes',[(a,b.round(3)) for a,b in cs]);ex=np.mean([abs(b[0]) for _,b in cs]);ey=np.mean([b[1] for _,b in cs])
    if kind=='d':
        c=np.zeros((N,N,3))+C(30,25,33);c=mix(c,C(54,46,60),np.clip(.35+.4*n1+.2*g,0,1)*.7)
        ch=body*sm(.075,.045,ax+.012*n1)*sm(.03,.09,z)*sm(.262,.235,y+.008*n2);c=mix(c,C(238,228,232),np.clip(ch,0,1))
        c=mix(c,C(226,216,224),leg*sm(.032,.016,y+.006*n1)*.85)
        c=mix(c,C(64,54,66),head*sm(.23,.32,z)*sm(.36,.31,y)*.8);c=mix(c,C(214,204,212),head*sm(.26,.31,z)*sm(.292,.276,y)*.75)
        c=mix(c,C(70,58,76),tail*sm(.4,.54,-z)*.6);c=mix(c,C(46,36,46),ear*.5)
        IR=(C(40,18,12),C(138,72,34));RX,RY=.039,.045;ex=.093;ey=.386
    else:
        c=np.zeros((N,N,3))+C(236,138,52);c=mix(c,C(250,172,92),np.clip(.4+.4*n1+.2*g,0,1)*.55)
        st=(body|leg)*sm(.1,.55,np.sin(z*95+3*n1*.5+ax*14))*sm(.13,.2,y);c=mix(c,C(196,92,26),st*.85)
        c=mix(c,C(196,92,26),tail*sm(.1,.5,np.sin(-z*88+n1*.5))*.85)
        fs=head*sm(.40,.44,y)*sm(-.05,.06,z)*sm(.066,.052,ax)*sm(.25,.6,np.cos(x*165))*sm(.55,.5,y);c=mix(c,C(196,92,26),fs*.85)
        sd=head*sm(.15,.18,ax)*sm(.3,.7,np.sin(y*150))*sm(.2,.1,z)*sm(.27,.3,y)*sm(.43,.40,y);c=mix(c,C(200,98,30),sd*.7)
        w=np.maximum.reduce([head*sm(.088,.055,np.hypot(x,(y-.285)*1.05))*sm(.1,.18,z),head*sm(.03,.012,ax)*sm(.1,.2,z)*sm(.46,.36,y)*.9,head*sm(.27,.245,y)*sm(-.02,.06,z)])
        w=np.maximum(w,body*sm(.092,.055,ax+.01*n1)*sm(0,.07,z));w=np.maximum(w,body*sm(.125,.105,y+.006*n1));w=np.maximum(w,leg*sm(.062,.042,y+.007*n1)*(z>0)+leg*sm(.045,.028,y+.007*n1)*(z<=0));c=mix(c,C(255,248,242),np.clip(w,0,1))
        i=(V_>.0)&(ear);c=np.where((ear&(old[...,0]>200)&(old[...,2]>110))[...,None],C(255,176,184),c)
        IR=(C(84,104,20),C(232,206,70));RX,RY=.040,.047;ex=ex;ey=ey
    fur=np.ones((N,N));front=head&(z>.02)
    # skruostų rausvumas
    bl=front*np.exp(-(((ax-ex-.028)/.028)**2+((y-ey+.062)/.017)**2));c=mix(c,C(255,128,160) if kind=='c' else C(150,70,104),bl*(.55 if kind=='c' else .5))
    c0=c.copy()
    if kind=='d':
        for s in(1,-1):
            dx=(x*s-ex)/RX;dy=(y-ey)/RY;ok=front&(x*s>0);q=np.hypot(dx,dy*1.05-.35);c0=mix(c0,C(210,182,214),ok*sm(.13,.05,np.abs(q-.86))*(dy<.12)*sm(1.02,.9,np.abs(dx)))
    for s in(1,-1):
        dx=(x*s-ex)/RX;dy=(y-ey)/RY;d=np.hypot(dx,dy);ok=front&(x*s>0)
        e=ok*sm(1.13,1.06,d);c=mix(c,C(18,10,16),e)
        if kind=='d': ring=ok*sm(1.36,1.16,d)*(1-e);c=mix(c,C(92,76,92),ring*.55)
        t=np.clip(.5-dy*.62,0,1);ir=IR[0]*(1-t[...,None])+IR[1]*t[...,None];a=ok*sm(1.0,.93,d);c=mix(c,ir,a)
        p=np.hypot(dx/(.56 if kind=='d' else .40),(dy-.04)/(.60 if kind=='d' else .66));c=mix(c,C(8,4,10),ok*sm(1.05,.92,p))
        for hx,hy,r,o in((-.30*s,.40,.27,1),(.28*s,-.42,.13,.85)): c=mix(c,C(255,255,255),ok*sm(r+.05,r-.03,np.hypot(dx-hx*s*1,dy-hy))*o)
        fur=np.where(ok&(d<1.12),0,fur)
    if kind=='c':
        no=front&(z>.1);c=mix(c,C(244,112,136),no*sm(1.1,.9,np.hypot(x/.0135,(y-.318)/.0095)))
        for s in(1,-1): q=np.hypot(x-s*.012,y-.300);c=mix(c,C(120,52,60),no*sm(.0036,.0018,np.abs(q-.012))*(y<.300))
        c=mix(c,C(120,52,60),no*sm(.003,.0014,ax)*(y<.312)*(y>.299))
    fur0=np.where((idx>=0)&~mouth,1,fur)
    # vokai: linkelis iš originalo
    ld=lids|((V_>.75)&(_u>.25)&(_u<.375));arc=ld&(lum<110);arc=nd.gaussian_filter(arc.astype(float),.8);base=np.zeros((N,N,3))+(C(40,33,43) if kind=='d' else C(244,152,74));c=np.where(ld[...,None],mix(base,C(196,168,196) if kind=='d' else C(96,40,20),np.clip(arc*1.5,0,1)),c)
    c=np.where(mouth[...,None],old if kind=='c' else old*.9,c);fur=np.where(ld|mouth,0,fur)
    # išplėsti už kraštų
    bad=idx<0;ii=nd.distance_transform_edt(bad,return_distances=False,return_indices=True);c=c[tuple(ii)];c0=c0[tuple(ii)];fur0=fur0[tuple(ii)];fur=fur[tuple(ii)]
    im=Image.fromarray(np.dstack([np.clip(c,0,255),fur*255]).astype('uint8'),'RGBA');im.save(f'w/{kind}.png');im.convert('RGB').save(f'w/{kind}_rgb.png')
    if kind=='d': Image.fromarray(np.dstack([np.clip(np.where(mouth[...,None],c,c0),0,255),np.where(mouth,fur,1)*255]).astype('uint8'),'RGBA').save('w/d2.png')
