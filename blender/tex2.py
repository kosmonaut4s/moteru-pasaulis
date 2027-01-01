"""Papildomi raštai: 8 granitas, 9 uolos sluoksniai, 10 žvyras, 11 miško lajos iš toli."""
from PIL import Image;import numpy as np;from scipy import ndimage as nd;from scipy.spatial import cKDTree as KD
N=1024;O='/home/claude/mp/img/3d/';r=np.random.default_rng(12);g=lambda a,s:nd.gaussian_filter(a,s,mode='wrap')
ns=lambda s,sy=None:(lambda a:(a-a.mean())/a.std())(g(r.normal(size=(N,N)),(sy or s,s)))
Y,X=np.mgrid[0:N,0:N].astype(float)
def wor(n,wx=0,wy=0,sx=1,sy=1,k=3,jit=None):
    P=r.uniform(0,N,(n,2)) if jit is None else jit;Q=np.concatenate([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]);d,i=KD(Q*[sx,sy]).query(np.stack([((X+wx))*sx,((Y+wy))*sy],-1).reshape(-1,2),k);return d.reshape(N,N,k),(i%n).reshape(N,N,k)
def fromh(h,k): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return(n*.5+.5)*255
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def pack(l,h,k): l=l/l.mean();n=fromh(h,k);return np.dstack([np.clip(l*128,0,255),n[...,0],n[...,1]])
L=[]
# granitas: plokštumos, įtrūkiai, grūdeliai, kerpės
wx,wy=ns(40)*16+ns(9)*3,ns(40)*16+ns(9)*3;d,i=wor(26,wx,wy);t=r.uniform(-1,1,(26,3));e=d[...,1]-d[...,0];fac=t[i[...,0],0]*(X/N-.5)*0+t[i[...,0],2]*.5;cr=1-ss(1.5,9,e)*1.;d2,i2=wor(120,wx*.6,wy*.6);e2=d2[...,1]-d2[...,0];cr2=(1-ss(.5,4,e2))*ss(.1,.9,ns(60))
gr=ns(1.1)*.5+ns(2.6)*.5;h=fac*6+ns(30)*5+ns(8)*1.6+gr*.7-cr*9-cr2*4;li=ss(.9,1.5,ns(22)+ns(5)*.35)
l=1+fac*.16+ns(50)*.06+ns(12)*.05+gr*.06-cr*.55-cr2*.28+li*.28+(r.random((N,N))>.985)*.25;L.append(pack(g(l,.6),g(h,.8),.17))
# uolos sluoksniai
w=ns(70)*34+ns(20)*8+ns(6)*1.6;v=(Y+w);b=np.zeros((N,N));per=[7,13,29]
for p,a in zip(per,(.5,.32,.18)): f=(v*p/N)%1;b+=a*(1-f)**1.4
dv,iv=wor(40,ns(24)*9,0,1,.28);ve=(1-ss(1,8,dv[...,1]-dv[...,0]));h=b*26+ns(5)*1.2+gr*.8-ve*9;l=.72+b*.62+ns(30)*.07+gr*.05-ve*.42;L.append(pack(g(l,.6),g(h,.9),.15))
# žvyras ir akmenukai
d,i=wor(900,ns(8)*2,ns(8)*2);R_=r.uniform(.72,1.3,900)[i[...,0]];e=d[...,1]-d[...,0];dome=ss(0,15,e);d3,i3=wor(5200);dm3=ss(0,6,d3[...,1]-d3[...,0]);big=r.random(900)[i[...,0]]>.35;h=np.where(big,dome*9,dm3*3)+gr*.3;l=np.where(big,(.50+.62*dome)*R_,(.45+.4*dm3)*(.8+.4*r.random(5200)[i3[...,0]]))+gr*.04;L.append(pack(g(l,.7),g(h,1.),.17))
# lajos iš viršaus
d,i=wor(190,ns(12)*5,ns(12)*5);rr=d[...,0];e=d[...,1]-d[...,0];dome=np.sqrt(np.clip(1-(rr/52)**2,0,1))*ss(0,10,e);lf=ns(2.2)*.6+ns(5)*.6;h=dome*26+lf*2.4;l=(.34+.72*dome+lf*.13)*r.uniform(.78,1.22,190)[i[...,0]];L.append(pack(g(l,.7),g(h,.9),.12))
a=Image.open(O+'rastai-4k.webp').convert('RGB');a=a.crop((0,0,4*N,2*N));S=Image.new('RGB',(4*N,3*N));S.paste(a,(0,0))
for k,q in enumerate(L): S.paste(Image.fromarray(np.clip(q,0,255).astype('uint8')),(k*N,2*N))
S.save(O+'rastai-4k.webp',quality=86,method=5);S.resize((2048,1536),Image.LANCZOS).save(O+'rastai.webp',quality=86,method=5)
S.crop((0,2*N,4*N,3*N)).resize((1600,400)).save('/tmp/t.jpg');S.crop((0,2*N,4*N,3*N)).getchannel('R').resize((1600,400)).save('/tmp/t2.png')
