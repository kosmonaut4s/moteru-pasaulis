"""Medžių lapijos kortelės: tikri lapai ir žiedai su gyslelėmis. R – šviesumas, G – gyslelės/žiedo akcentas, B – lapo atspalvio nuokrypis, A – forma. Viskas nupiešta čia."""
import numpy as np;from PIL import Image;from scipy import ndimage as nd
O='/home/claude/mp/img/3d/';ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class C:
    def __init__(s,n): s.n=n;s.a=np.zeros((n,n,4),np.float32);s.a[...,2]=.5
    def put(s,cx,cy,R,f,sh=.5):
        n=s.n;m=int(R+10);x0,x1=max(0,int(cx-m)),min(n,int(cx+m));y0,y1=max(0,int(cy-m)),min(n,int(cy+m))
        if x1<=x0 or y1<=y0: return
        Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);r=f(X-cx,Y-cy)
        if r is None: return
        l,g,b,a=r;d=s.a[y0:y1,x0:x1];S=nd.gaussian_filter(a,7);S=nd.shift(S,(5,2),order=1);d[...,0]*=1-S*sh*(1-a);
        for i,v in enumerate((l,g,b)): d[...,i]=d[...,i]*(1-a)+v*a
        d[...,3]=np.maximum(d[...,3],a)
    def leaf(s,cx,cy,L,W,an,b,kind='ov',lit=1.,r=None):
        c,q=np.cos(an),np.sin(an)
        def f(x,y):
            u=(x*c+y*q)/L;v=(-x*q+y*c)/W;uu=np.clip(u,0,1);v=v+.10*np.sin(uu*3)*(1 if b>.5 else -1)
            if kind=='ov': w=np.sin(np.pi*uu**.78)**.85*.5
            elif kind=='he': w=np.where(uu<.28,np.sqrt(np.clip(uu/.28,0,1))*.5,(1-((uu-.28)/.72)**1.5)*.5)
            else: w=np.sin(np.pi*uu**.62)**.7*.5
            w=w*(1+.05*np.abs(((uu*13)%1)-.5)*2*(kind!='sm'))
            e=(w-np.abs(v))*W;a=ss(-.8,.9,e)*(u>-.01)*(u<1.01);a=np.maximum(a,ss(1.8,.6,np.abs(v)*W)*(u>-.22)*(u<.1))
            mid=ss(2.6,.6,np.abs(v)*W+uu*1.2);p=(uu*7.5-np.abs(v)*2.6)%1;lat=ss(.10,.02,np.minimum(p,1-p))*ss(.5,.3,np.abs(v)/np.maximum(w,.01)*.5)*.65
            bump=.5+.5*np.sin(p*2*np.pi);side=np.where(v>0,1.,.0);l=(.50+.17*side+.10*bump+.20*uu-.16*ss(.25,0,uu)-.10*ss(5,0,e))*lit;return l-lat*.10,np.clip(mid*.9+lat*.6,0,1),np.full_like(l,b),a
        s.put(cx+c*L/2,cy+q*L/2,L*.62,lambda x,y:f(x+c*L/2,y+q*L/2))
    def blos(s,cx,cy,R,an,b,lit=1.):
        def f(x,y):
            r=np.hypot(x,y)/R;t=np.arctan2(y,x)-an;k=(t/(2*np.pi)*5)%1-.5;w=np.cos(k*np.pi)**.55*(1-.13*ss(.10,.0,np.abs(k)));e=(w*.98-r)*R;a=ss(-.8,1,e)
            ve=ss(.12,.02,np.abs(((k*11)%1)-.5))*r*.3;l=(.66+.30*ss(.1,.8,r)-.16*ss(.34,.5,np.abs(k))-ve*.35-.07*ss(4,0,e))*lit;g=ss(.24,.12,r)
            st=np.zeros_like(r)
            for j in range(9): q=j*.698+an;st=np.maximum(st,ss(3.2,1.6,np.hypot(x-np.cos(q)*R*.30,y-np.sin(q)*R*.30)))
            return l*(1-g*.25),np.clip(g+st,0,1),np.full_like(l,b),a
        s.put(cx,cy,R*1.05,f)
    def twig(s,x0,y0,x1,y1,w,l=.34):
        L=np.hypot(x1-x0,y1-y0);an=np.arctan2(y1-y0,x1-x0);c,q=np.cos(an),np.sin(an)
        def f(x,y): u=(x*c+y*q)/L+.5;v=-x*q+y*c+np.sin(u*5)*4;a=ss(w,w-1.4,np.abs(v))*(u>0)*(u<1);return np.full_like(u,l)+v/w*.08,np.zeros_like(u),np.full_like(u,.1),a
        s.put((x0+x1)/2,(y0+y1)/2,L/2,f)
    def save(s,n,to,q=84):
        a=s.a.copy();m=a[...,3:]>.35;ix=nd.distance_transform_edt(~m[...,0],return_distances=False,return_indices=True);a[...,:3]=a[...,:3][ix[0],ix[1]];im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'),'RGBA').resize((to,to),Image.LANCZOS);im.save(O+n+'.webp',quality=q,method=6,exact=True);print(n,m.mean().round(3),(a[...,0]*s.a[...,3]).sum()/s.a[...,3].sum());return im
def spray(n,seed,fn,N,rm=.42):
    c=C(1536);r=np.random.default_rng(seed);h=768
    for i in range(9): a=i*.698+r.uniform(-.2,.2);c.twig(h,h,h+np.cos(a)*h*.62,h+np.sin(a)*h*.62,5)
    P=[]
    N=int(N*1.4)
    for i in range(N): q=np.sqrt((i+.5)/N);a=i*2.39996+r.uniform(-.3,.3);P.append((q,a))
    for i,(q,a) in enumerate(sorted(P,key=lambda t:-t[0]*1+r.uniform(-.25,.25))): fn(c,h+np.cos(a)*q*h*rm*2,h+np.sin(a)*q*h*rm*2,a+r.uniform(-.7,.7),q,r,.78+.30*i/N)
    return c
I=[]
def f1(c,x,y,a,q,r,l):
    if r.random()<.22: c.leaf(x,y,r.uniform(150,210),r.uniform(62,84),a,r.uniform(0,.2),'ov',l)
    else: c.blos(x,y,r.uniform(82,122),r.uniform(0,6),r.uniform(.45,1),l)
I.append(spray('c',1,f1,46).save('leaf_CherryBlossom',1024))
def f2(c,x,y,a,q,r,l):
    if r.random()<.10: c.blos(x,y,r.uniform(50,70),r.uniform(0,6),.95,l*1.1)
    else: L=r.uniform(170,250);c.leaf(x-np.cos(a)*L*.5,y-np.sin(a)*L*.5,L,L*r.uniform(.40,.5),a,r.uniform(.1,.95),'ov',l)
I.append(spray('t',2,f2,64).save('leaf_TwistedTree',1024))
def f3(c,x,y,a,q,r,l): L=r.uniform(150,220);c.leaf(x-np.cos(a)*L*.5,y-np.sin(a)*L*.5,L,L*r.uniform(.68,.8),a,r.uniform(.1,.95),'he',l)
I.append(spray('k',3,f3,60).save('leaf_TallThick',1024))
def f4(c,x,y,a,q,r,l): # plunksniniai lapai
    L=r.uniform(330,430);x-=np.cos(a)*L*.5;y-=np.sin(a)*L*.5;b=r.uniform(.1,.95);c.twig(x,y,x+np.cos(a)*L,y+np.sin(a)*L,4.5,.5)
    for i in range(13):
        t=(i+1)/14;w=np.sin(np.pi*(t*.86+.1))**.7
        for s in(-1,1): c.leaf(x+np.cos(a)*L*t,y+np.sin(a)*L*t,108*w+14,34*w+8,a+s*(1.0-.35*t),b+r.uniform(-.06,.06),'sm',l*(1.05 if s>0 else .9))
    c.leaf(x+np.cos(a)*L*.95,y+np.sin(a)*L*.95,70,24,a,b,'sm',l)
I.append(spray('p',4,f4,16,.38).save('leaf_GiantPine',1024))
def f5(c,x,y,a,q,r,l): L=r.uniform(190,280);c.leaf(x-np.cos(a)*L*.5,y-np.sin(a)*L*.5,L,L*r.uniform(.5,.62),a,r.uniform(.1,.95),'ov',l)
I.append(spray('n',5,f5,44).save('leaf_normaltree',1024))
# vijokliai: 0 rožės lapas, 1 gebenė, 2 visterijos plunksninis lapas, 3 visterijos kekė
A=C(1024);h=512
c=C(1024);c.leaf(40,512,940,640,0,.5,'ov',1.);A.a[:h,:h]=c.a[::2,::2]
c=C(1024)
for a,L,W in((-2.25,330,250),(2.25,330,250),(-1.05,470,300),(1.05,470,300),(0,640,380)): c.leaf(300,512,L,W,a,.5,'he',1.)
A.a[:h,h:]=c.a[::2,::2]
c=C(1024);c.twig(20,512,960,512,7,.5)
for i in range(7):
    for s in(-1,1): c.leaf(90+i*122,512,330,118,s*(1.05-.04*i),.3+.05*i,'sm',1.04 if s>0 else .9)
c.leaf(900,512,120,60,0,.6,'sm');A.a[h:,:h]=c.a[::2,::2]
c=C(1024);r=np.random.default_rng(3)
for i in range(70): t=i/70;w=(1-t)**.65*250+25;c.blos(80+t*860,512+r.uniform(-1,1)*w,(1-t)*52+34,r.uniform(0,6),t*.9+.05,.8+.25*r.random())
A.a[h:,h:]=c.a[::2,::2];I.append(A.save('lapai',1024))
s=Image.new('RGB',(6*340,340),(60,60,90))
for i,im in enumerate(I): q=im.resize((336,336));s.paste(q.convert('RGB'),(i*340,0),q.split()[3])
s.save('/tmp/a.png')
