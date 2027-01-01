"""Stebuklingi žiedlapiai: 28 langeliai po 2 sluoksnius (spalva | reljefas, švytėjimas, perlamutras). u – skersai, v – nuo pamato (viršuje) iki galiuko."""
from PIL import Image,ImageDraw;import numpy as np;from scipy import ndimage as nd
N=512;O='/home/claude/mp/img/3d/';r=np.random.default_rng(77);g=lambda a,s:nd.gaussian_filter(a,s,mode='reflect')
ns=lambda s,sy=None:(lambda a:(a-a.mean())/a.std())(g(r.normal(size=(N,N)),(sy or s,s)))
V,U=np.mgrid[0:N,0:N].astype(float);V=(V+.5)/N;U=(U+.5)/N*2-1;A=np.abs(U)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
H=lambda h:np.array([int(h.lstrip('#')[i:i+2],16) for i in(0,2,4)],float)/255
mx=lambda a,b,t:a+(np.asarray(b)-a)*(t[...,None] if np.ndim(t) else t)
def ramp(st,t): # [(vieta, spalva)…] tiesinėje erdvėje, be purvinų perėjimų
    x=[s[0] for s in st];c=np.array([H(s[1])**2.2 for s in st]);return np.stack([np.interp(t,x,c[:,k]) for k in range(3)],-1)**(1/2.2)
def veins(n=9,br=3,spread=.86,w=1.,wob=.02,pinn=False):
    S=2;im=Image.new('L',(N*S,N*S));d=ImageDraw.Draw(im);P=lambda u,v:((u+1)/2*N*S,v*N*S)
    def ln(p,w0,w1):
        for i in range(len(p)-1): t=i/len(p);d.line([P(*p[i]),P(*p[i+1])],fill=int(255*(1-.45*t)),width=max(1,round((w0+(w1-w0)*t)*S)))
    if pinn: # lapas: pagrindinė gysla ir šoninės
        ln([(.012*np.sin(t*5),t) for t in np.linspace(0,.985,40)],7*w,2*w)
        for k in np.linspace(.04,.86,n):
            for s in(-1,1):
                k_=k+r.uniform(-.015,.015);L=np.linspace(0,1,18);p=[(s*(.97*t**.92),k_+.17*t**1.5+.01*np.sin(t*6)) for t in L];ln(p,3.*w,1*w)
                for q in(5,9,13):
                    a=p[q];ln([(a[0]+s*.16*t,a[1]+(.085*t if q%2 else -.02*t)) for t in np.linspace(0,1,7)],1.4*w,.8*w)
    else:
        for i,a in enumerate(np.linspace(-1,1,n)):
            ph=r.uniform(0,6);e=spread*a;T=np.linspace(0,1-.10*abs(a)**2-r.uniform(0,.05),44);p=[(e*(.55+.45*t**.8)+wob*np.sin(t*9+ph),t) for t in T];ln(p,(3.4-1.3*abs(a))*w,1.2*w)
            for b in range(br):
                j=int(44*(.24+.56*(b+r.uniform(.1,.9))/br));s=1 if (b+i)%2 else -1;q=p[j];L=.30+.22*r.uniform();ln([(q[0]+s*(1.15/n)*t**.8,q[1]+L*t*(1-q[1])) for t in np.linspace(0,1,12)],1.7*w,.8*w)
    return np.asarray(im.resize((N,N),Image.LANCZOS),float)/255
def dust(n,s0=.7,s1=2.2,den=None,star=.15):
    a=np.zeros((N,N));k=0
    while k<n:
        x,y=r.integers(6,N-6,2)
        if den is not None and r.random()>den[y,x]: continue
        k+=1;s=r.uniform(s0,s1)*(2.2 if r.random()<star else 1);R=int(s*5)+1;yy,xx=np.mgrid[-R:R+1,-R:R+1];b=np.exp(-(xx**2+yy**2)/(2*s*s))
        if s>s1: b=np.maximum(b,np.exp(-np.abs(xx)/(s*1.6)-np.abs(yy)/(s*.25))+np.exp(-np.abs(yy)/(s*1.6)-np.abs(xx)/(s*.25)))
        y0,y1,x0,x1=max(0,y-R),min(N,y+R+1),max(0,x-R),min(N,x+R+1);a[y0:y1,x0:x1]=np.maximum(a[y0:y1,x0:x1],b[y0-y+R:y1-y+R,x0-x+R:x1-x+R]*r.uniform(.5,1))
    return a
E_=np.minimum(1-A,(1-V)*1.25) # atstumas iki krašto
L=[]
def pet(st,vein='#ffffff',vs=.35,rim='#fff2c8',rw=.05,rs=.8,gl=.35,gv=.3,irr=.5,hue=.06,n=9,br=3,thr=None,spots=None,mid=None,du=90,warp=.07,pinn=False,w=1.,sheen=.10,stripe=0,fn=None):
    nz=ns(48);n2=ns(12);n3=ns(1.6,22);t=np.clip(V+warp*nz*.6-.10*A**2*V,0,1);c=ramp(st,t);ve=veins(n,br,w=w,pinn=pinn);ve=np.clip(ve*1.35,0,1);vb=g(ve,4)
    c=c*(1+hue*.5*np.clip(nz,-1.5,1.5)[...,None]*np.array([.5,.9,.6]))*(1+.012*n2+.032*n3*(.4+.6*V))[...,None] # akvarelė ir šilko pluoštas
    if stripe: f=(.5+.5*np.sin(U*stripe*np.pi))[...,None];c=c*(1-.16*f*V[...,None])
    if mid: c=mx(c,H(mid[0]),np.clip(np.exp(-(A/(mid[1]*(1.15-V*.75)))**2)*ss(0,.12,V)*(1-ss(mid[2],1,V))*mid[3],0,1))
    if thr: c=mx(c,H(thr[0]),1-ss(thr[1]*.35,thr[1],V+.05*nz+.10*A))
    c=mx(c,H(vein),np.clip(ve*vs,0,1));c=c*(1-.10*vb*(vs>0))[...,None]
    if spots:
        m=np.zeros((N,N))
        for _ in range(spots[1]): y=spots[2]+(spots[3]-spots[2])*r.random();x=r.normal()*.34*(1.1-y);s=r.uniform(.010,.022)*(1.25-y);m=np.maximum(m,1-ss(.6,1.,np.hypot((U-x)/2,(V-y)*.62)/s))
        c=mx(c,H(spots[0]),m*.9)
    e=np.exp(-(E_/rw)**1.6)*(.75+.25*np.clip(nz,-1,1));c=mx(c,H(rim),np.clip(e*rs,0,1)*ss(.06,.3,V))
    c=c*(1+sheen*np.cos(U*np.pi)*ss(.1,.6,V))[...,None]
    d=dust(du,den=np.clip(.15+V*.8+.3*nz,0,1)) if du else np.zeros((N,N));G=np.clip(e*.8*gl+ve*gv*.8+d*.9+(1-ss(0,.35,V))*gl*.5,0,1)
    h=.5-.20*ve+.10*vb+.05*n3+.06*n2+.05*np.cos(U*9)*V;I=np.clip(irr*(.45+.3*nz+.4*V),0,1)
    if fn: c,h,G,I=fn(c,h,G,I,ve,nz,d,e)
    L.append(c);L.append(np.dstack([np.clip(h,0,1),G,I]))
W='#ffffff'
pet([(0,'#d9f29a'),(.14,'#ffc4e2'),(.45,'#ff7fc0'),(.78,'#ffc2e2'),(1,'#fff4f0')],'#ff5fa8',.45,'#ffe9a8',.055,.9,.55,.22,.6,mid=('#ff3f93',.16,.75,.85),spots=('#b3104f',46,.10,.52)) #0 lelija
pet([(0,'#b00a45'),(.35,'#f5337a'),(.75,'#ff6a9e'),(1,'#ffb8d0')],'#ffd0e0',.30,'#fff3e0',.05,.8,.4,.2,.5) #1 kamelija
pet([(0,'#4a0018'),(.35,'#a80530'),(.75,'#dc1443'),(1,'#f2405f')],'#ff7a98',.22,'#ffd57a',.045,.95,.7,.25,.45,hue=.05) #2 rožė
pet([(0,'#fff3b0'),(.14,'#e9dcff'),(.38,'#7e4bf2'),(.75,'#5a2be0'),(1,'#a98bff')],'#2a0f8a',.55,'#cfe0ff',.05,.8,.5,.15,.7,thr=('#ffc83c',.13),n=9) #3 žibutė
pet([(0,'#f0308a'),(.35,'#ff74b6'),(.75,'#ffaed6'),(1,'#ffe6f2')],'#ffffff',.30,'#fff6dc',.05,.7,.35,.15,.6,n=11) #4 bijūnas
pet([(0,'#a8207f'),(.22,'#e063b4'),(.5,'#fbc9e6'),(.8,'#fff4fb'),(1,'#ffffff')],'#d658aa',.42,'#fff0c4',.045,.6,.4,.2,.75,n=11) #5 magnolija
pet([(0,'#4a0a8c'),(.35,'#8a2be2'),(.75,'#c070ff'),(1,'#ffd6ff')],'#e6b8ff',.34,'#ffe6ff',.07,.8,.55,.25,.6,n=7,stripe=3) #6 jurginas
pet([(0,'#fff6d0'),(.2,'#ffe3fb'),(.55,'#f3a6ee'),(.9,'#ffe6ff'),(1,'#ffffff')],'#c11fa0',.62,'#fff0ff',.05,.7,.45,.3,.85,n=11,br=4,spots=('#a8128a',22,.08,.4)) #7 orchidėja
pet([(0,'#c02a04'),(.35,'#f55a10'),(.75,'#ff8a24'),(1,'#ffc060')],'#fff0b0',.30,'#fff3b0',.05,.95,.75,.3,.4) #8 oranžinė rožė
def tul(c,h,G,I,ve,nz,d,e): n_f=ns(1.6,30)*.6;f=ss(.68,1.0,A+.07*np.sin(V*40+A*9)*V+.10*n_f+.18*(1-V)-.05);c=mx(c,H('#ffd84a'),f*.9*ss(.05,.3,V));return c,h,np.clip(G+f*.18,0,1),I
pet([(0,'#ffe34a'),(.16,'#ff9a3a'),(.4,'#ff3f63'),(.8,'#f5245a'),(1,'#ff7a6a')],'#ffb0a0',.22,'#ffeaa0',.05,.8,.6,.2,.4,fn=tul) #9 tulpė
pet([(0,'#1a1060'),(.13,'#2c1c86'),(.20,'#f4f6ff'),(.34,'#dfe8ff'),(.48,'#4f7dff'),(.8,'#2f5cf2'),(1,'#9cc4ff')],'#1b2fb0',.38,'#d6f0ff',.05,.85,.55,.25,.65,warp=.03) #10 plukė
pet([(0,'#c8ec7a'),(.16,'#fff0e6'),(.4,'#ff4054'),(.8,'#e3122f'),(1,'#ff6a74')],'#ffb8b0',.30,'#fff0e0',.05,.85,.5,.2,.45,mid=('#fff4ee',.17,.8,.9)) #11 amarilis
pet([(0,'#3d55e8'),(.3,'#6f9bff'),(.65,'#a9dcff'),(.9,'#eafcff'),(1,'#ffffff')],'#ffffff',.55,'#f0ffff',.07,.9,1.,.75,.9,n=7,du=130) #12 mėnulio varpelis
def star(c,h,G,I,ve,nz,d,e): s=dust(260,.6,1.9,star=.10);neb=ss(.2,1.6,ns(40)+ns(18)*.4);c=mx(c,H('#b04af0'),neb*.55);c=np.clip(c+s[...,None]*np.array([1,.96,.85]),0,1);return c,h,np.clip(G+s+neb*.15,0,1),I
pet([(0,'#08103f'),(.35,'#141b74'),(.75,'#2b2fa8'),(1,'#5f6cf0')],'#6fe6ff',.45,'#8ff4ff',.05,.95,1.,.5,.8,mid=('#7ff0ff',.05,.9,.7),fn=star,du=0) #13 žvaigždžių lelija
pet([(0,'#ffe34a'),(.16,'#ffb02e'),(.3,'#ff6a5a'),(.46,'#ff5fb4'),(.62,'#a866ff'),(.76,'#4f9dff'),(.9,'#4fe6c8'),(1,'#d8ffb0')],W,.35,'#ffffff',.06,.8,.6,.3,.9,warp=.05,n=5,hue=.03) #14 vaivorykštės ramunė
pet([(0,'#fff9c4'),(.25,'#ffe04a'),(.55,'#ff9a1c'),(.85,'#ff4a2a'),(1,'#ff9a6a')],'#fffbd0',.7,'#fff3a0',.08,1.,1.,.95,.5,n=7,du=170) #15 paparčio žiedas
def cry(c,h,G,I,ve,nz,d,e):
    P=r.uniform(-1,1,(34,2));q=np.sort(np.stack([np.abs(U-p[0])*1.1+np.abs(V*2-1-p[1]) for p in P],-1),-1);i=np.argmin(np.stack([np.abs(U-p[0])*1.1+np.abs(V*2-1-p[1]) for p in P],-1),-1);f=r.uniform(-1,1,34)[i];l=1-ss(0,.05,q[...,1]-q[...,0]);c=np.clip(c*(1+.11*f)[...,None]+l[...,None]*.22,0,1);return c,h+.18*f,np.clip(G+l*.35,0,1),np.clip(I+.2,0,1)
pet([(0,'#5b8ff0'),(.35,'#8fd0ff'),(.7,'#d4f4ff'),(1,'#ffffff')],W,.15,'#ffffff',.06,1.,.9,.2,1.,fn=cry,hue=.12) #16 krištolo rožė
pet([(0,'#ffd9f4'),(.4,'#ffeefb'),(1,'#ffffff')],W,.4,W,.1,1,.9,.5,1.,n=5,du=60) #17 fėjų pūkas
pet([(0,'#ffd0e6'),(.2,'#ff6fb0'),(.6,'#f0217e'),(1,'#ff8ac0')],'#ffc4e0',.35,'#ffe6f0',.06,.9,.7,.25,.6) #18 širduolė
pet([(0,'#b8480a'),(.2,'#f58a10'),(.55,'#ffc41c'),(1,'#ffee7a')],'#d8660a',.42,'#fff6b0',.06,.85,.8,.3,.4,n=7,stripe=5) #19 saulėgrąža
lf=dict(rim='#d6ff9a',rw=.035,rs=.55,gl=.25,gv=.35,irr=.18,du=36,pinn=True,hue=.05,sheen=.05)
pet([(0,'#1c6a3a'),(.5,'#2f9a4e'),(1,'#6fd067')],'#c4f59a',.62,n=9,**lf) #20 platus lapas
lf['pinn']=False;pet([(0,'#2a7f48'),(.5,'#3fa85a'),(1,'#8fe07a')],'#1f6a3c',.42,n=13,br=0,**lf) #21 juostinis lapas
pet([(0,'#e8f6ff'),(.3,W),(1,W)],'#d8c8f4',.4,W,.06,.8,.4,.2,.8,n=7) #22 hortenzija (dažoma)
pet([(0,'#c89ab8'),(.4,'#f0dcea'),(1,W)],W,.35,'#fff4d8',.06,.9,.5,.25,.7,n=7) #23 vijoklinė rožė (dažoma)
def lip(c,h,G,I,ve,nz,d,e): f=ss(.0,.4,np.sin(U*16+nz*.2)*ss(.05,.3,V)*(1-ss(.6,.8,V)));return mx(c,H('#8a0a6a'),f*.8),h,G,I
pet([(0,'#ffe070'),(.25,'#ffc8e8'),(.55,'#e02aa4'),(1,'#ff9ae0')],'#8a0a6a',.4,'#ffe6ff',.06,.8,.5,.2,.6,fn=lip) #24 orchidėjos lūpa
def disk(c,h,G,I,ve,nz,d,e): # sėklų spiralė: u kampas, v spindulys
    a=(U+1)*np.pi;k=V*9;q=np.cos(a*13+k*5)*np.cos(a*21-k*5);b=ss(-.1,.6,q);c=c*(.45+.75*b)[...,None];return c,.3+.5*b,np.clip(b*ss(.5,1,V)*.5+d,0,1),I*0
pet([(0,'#ffe27a'),(.3,'#f0a020'),(.7,'#8a4410'),(1,'#ffb83a')],W,0,W,.01,0,.3,0,0,fn=disk,du=60) #25 žiedo vidurys
pet([(0,'#1f5f3c'),(.5,'#2f8a50'),(1,'#9fe67a')],'#bff590',.6,n=12,**{**lf,'pinn':True,'gv':.5,'gl':.5}) #26 papartis
pet([(0,'#4f9a50'),(.5,'#8fce6a'),(1,'#ffd0e0')],'#3f8a48',.35,n=7,**lf) #27 taurėlapis
nl=len(L);S=np.zeros((nl//4*N,4*N,3))
for i,a in enumerate(L): S[i//4*N:i//4*N+N,i%4*N:i%4*N+N]=np.clip(a,0,1)
im=Image.fromarray((S*255).round().astype('uint8'));im.save(O+'ziedai-4k.webp',quality=84,method=5);im.resize((1024,nl//4*256),Image.LANCZOS).save(O+'ziedai.webp',quality=86,method=6);print(nl,im.size)
im.resize((1120,nl//4*280)).save('/tmp/zd.jpg')
# dirva: grumsteliai, šaknelės, akmenukai (šviesumas | normalė)
from scipy.spatial import cKDTree as KD
N=1024;g=lambda a,s:nd.gaussian_filter(a,s,mode='wrap');Y,X=np.mgrid[0:N,0:N].astype(float)
def wor(n,wx=0,wy=0):
    P=r.uniform(0,N,(n,2));Q=np.concatenate([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]);d,i=KD(Q).query(np.stack([X+wx,Y+wy],-1).reshape(-1,2),2);return d.reshape(N,N,2),(i%n).reshape(N,N,2)
h=ns(60)*3.5;l=1+.05*ns(40)
for n,k,sz in((420,1.,17),(1900,.62,8.5),(9000,.33,4)):
    d,i=wor(n,ns(9)*4,ns(9)*4);R_=r.uniform(.45,1.25,n)[i[...,0]]*sz;on=r.random(n)[i[...,0]]>.30;dm=np.sqrt(np.clip(1-(d[...,0]/R_)**2,0,1))*on;h=np.maximum(h,h*.75+dm*sz*1.05*k+ns(3)*.35);l=l*(1-.30*np.exp(-np.clip(d[...,0]-R_,0,99)/(sz*.28))*on*(dm==0))*(1+(.30*dm)*r.uniform(.3,1.1,n)[i[...,0]])
gr=ns(1.2);h+=gr*.55+ns(5)*.9;l*=1+gr*.075+.05*ns(4)
d,i=wor(64);pb=np.sqrt(np.clip(1-(d[...,0]/(r.uniform(6,13,64)[i[...,0]]))**2,0,1));h+=pb*9;l=l*(1-.55*(pb>0))+pb*1.0
S=2;q=Image.new('L',(N*S,N*S));dr=ImageDraw.Draw(q)
for _ in range(34):
    x,y=r.uniform(0,N,2);a=r.uniform(0,6.28);p=[]
    for _ in range(46): a+=r.normal()*.22;x+=np.cos(a)*5;y+=np.sin(a)*5;p.append((x,y))
    for ox in(-N,0,N):
        for oy in(-N,0,N): dr.line([((x+ox)*S,(y+oy)*S) for x,y in p],fill=int(r.uniform(120,255)),width=int(r.integers(3,6)))
ro=g(np.asarray(q.resize((N,N),Image.LANCZOS),float)/255,.6);h+=ro*4;l=l*(1-.3*ro)+ro*.55
h=g(h,.8);dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.17;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.17;n_=1/np.sqrt(dx*dx+dy*dy+1);l=g(l,.5);l/=l.mean();a=np.dstack([np.clip(l*118,0,255),(-dx*n_*.5+.5)*255,(dy*n_*.5+.5)*255]).astype('uint8');Image.fromarray(a).save(O+'dirva.webp',quality=88,method=6);Image.fromarray(a[...,0]).save('/tmp/dv.png')
