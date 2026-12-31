"""Naujas logotipas, 2 dalis: raidės (auksas su dygsniu ir perlais / perlamutras su širdelėmis), atlasinis kaspinas, medaliono fonas, sluoksnių surinkimas."""
import numpy as np,json;from PIL import Image,ImageDraw,ImageFont,ImageFilter;from scipy import ndimage as nd
K=1.9;SS=2;BW,BH=1000,1185;W,H=int(BW*K*SS),int(BH*K*SS);U=K*SS # vienetai: 1000 pločio lenta
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.
def grad(t,st): t=np.clip(t,0,1)[...,None];r=np.zeros(t.shape[:-1]+(3,));k=[a for a,_ in st];c=[hx(b) for _,b in st];return np.stack([np.interp(t[...,0],k,[q[i] for q in c]) for i in range(3)],-1)
def over(d,c,a): a=a[...,None]*1.;A=d[...,3:];o=a+A*(1-a);d[...,:3]=np.where(o>1e-6,(c*a+d[...,:3]*A*(1-a))/np.maximum(o,1e-6),0);d[...,3:]=o
F=lambda s:(lambda f:(f.set_variation_by_axes([800]) if hasattr(f,'set_variation_by_axes') and _var else None,f)[1])(ImageFont.truetype('w/baloo.ttf',int(s)))
try: ImageFont.truetype('w/baloo.ttf',20).get_variation_axes();_var=True
except Exception: _var=False
def mask(txt,size,cx,cy,rot,arc,x0,y0,w,h,sp=0):
    """raidės ant lanko, kiekviena truputį pašokusi"""
    f=F(size*U);im=Image.new('L',(w,h),0);ad=[f.getlength(c) for c in txt];sp*=U;tot=sum(ad)+sp*(len(txt)-1);x=-tot/2
    for i,(c,a) in enumerate(zip(txt,ad)):
        m=x+a/2;t=m/(tot/2);S=int(size*U*2);g=Image.new('L',(S,S),0);ImageDraw.Draw(g).text((S/2,S*.68),c,font=f,fill=255,anchor='ms');ang=-np.degrees(rot)-t*arc*60+(3 if i%2 else -3)*.55;g=g.rotate(ang,Image.BICUBIC,center=(S/2,S*.5));px=cx*U-x0+m*np.cos(rot);py=cy*U-y0+m*np.sin(rot)+arc*(t*t)*size*U*1.1+(2.5 if i%2 else -2.5)*U;im.paste(255,(int(px-S/2),int(py-S*.52)),g);x+=a+sp
    return np.asarray(im)>127
def heart(X,Y): Y=-Y+.15;return (X*X+Y*Y-1)**3-X*X*Y**3
def word(txt,size,cx,cy,rot,arc,box,kind,sp=0):
    x0,y0,x1,y1=[int(v*U) for v in box];w,h=x1-x0,y1-y0;m=mask(txt,size,cx,cy,rot,arc,x0,y0,w,h,sp);Y,X=np.mgrid[0:h,0:w].astype(np.float32);u=(X+x0)/U;v=(Y+y0)/U;vr=(v-cy)-(u-cx)*np.tan(rot) # vertikalė raidės atžvilgiu
    di=nd.distance_transform_edt(m).astype(np.float32)/U;do=nd.distance_transform_edt(~m).astype(np.float32)/U;D=np.zeros((h,w,4),np.float32)
    # 1. storis žemyn
    R0=15.5;dep=17;ext=np.full((h,w),-1.,np.float32);base=do<R0
    for k in range(int(dep*U),-1,-3): s=np.zeros_like(base);s[k:]=base[:h-k];ext[s]=k/U
    c=grad(ext/dep,[(0,'#e0247f'),(.35,'#b01470'),(1,'#5a0d5c')]);st=.5+.5*np.sin(u*1.15+v*.25);c*=(.90+.13*st)[...,None];over(D,c,(ext>=0).astype(np.float32))
    # 2. apvadas: violetinis emalis su šviesiu auksiniu kantu
    q=np.clip(do/R0,0,1);e=grad(q,[(0,'#3c0a63'),(.55,'#5b1690'),(1,'#7a2bb8')]);gy,gx=np.gradient(nd.gaussian_filter(do,1.5*SS));li=(-gx*.5-gy*.85)*U;e=e*(1+.35*li*np.sin(np.pi*q))[...,None]+.55*(ss(.45,.95,li)*np.sin(np.pi*q)**3)[...,None];over(D,e,ss(R0+.3,R0-.3,do))
    kd=np.abs(do-(R0-1.6));k1=grad(.5+.5*li,[(0,'#a8480a'),(.45,'#ffb52e'),(.75,'#fff0b0'),(1,'#ffffff')]);over(D,k1,ss(1.9,1.3,kd))
    kd=np.abs(do-2.2);over(D,k1,ss(2.5,1.9,kd))
    # 3. paviršius: pagalvėlės iškilimas + raštas
    RR=15.;t=np.clip(di/RR,0,1);hgt=np.sqrt(np.clip(1-(1-t)**2,0,1))*RR*.62;r=np.random.default_rng(3)
    if kind=='gold':
        a=np.pi/4;s=11.5;p=(u*np.cos(a)+vr*np.sin(a))/s;q2=(-u*np.sin(a)+vr*np.cos(a))/s;fp=np.abs(p-np.round(p));fq=np.abs(q2-np.round(q2));gr=np.minimum(fp,fq);pat=np.minimum(gr*2,.8)**.55;dd=np.hypot(p-np.round(p),q2-np.round(q2))*s;st_=np.sqrt(np.clip(1-(dd/2.0)**2,0,1));hgt+=(pat*2.3+st_*2.6)*ss(3,8,di);stud=st_*ss(4,8,di)
        base=grad((vr/size)+1.02-.35,[(0,'#fffad6'),(.28,'#ffe878'),(.55,'#ffc93a'),(.8,'#ffa826'),(1,'#ff8418')]);base*=(.80+.24*pat)[...,None]
    else:
        s=21.;ix=np.floor(u/s);iy0=(vr+ (ix%2)*s*.5)/s;cy_=np.floor(iy0);X_=(u/s-ix-.5)*2.5;Y_=(iy0-cy_-.5)*2.5;f_=heart(X_*1.08,Y_*1.08);hm=ss(.12,-.35,f_);hm=nd.gaussian_filter(hm,1.2*SS);dots=ss(.17,.05,np.hypot((u/s-np.round(u/s))*1.,((iy0)-np.round(iy0))*1.));hgt+=(hm*2.6+dots*1.6)*ss(3,8,di);stud=dots*ss(4,8,di)
        base=grad((vr/size)+.98-.35,[(0,'#ffffff'),(.25,'#ffeaf9'),(.5,'#ffbdec'),(.75,'#ee9cff'),(1,'#bf7dff')]);base=base*(1-hm*.0)[...,None]+(hx('#ff5fb4')-base)*(hm*.42*ss(3,8,di))[...,None]
    # blizgučių dribsniai: ląstelės su atsitiktine normale
    n=int(w*h/(7.*SS)**2*.55);pts=np.zeros((h,w),bool);iy=r.integers(0,h,n);ixx=r.integers(0,w,n);lab=np.zeros((h,w),np.int32);lab[iy,ixx]=np.arange(1,n+1);ii=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True);L=lab[ii[0],ii[1]];fl=r.normal(size=(n+1,2)).astype(np.float32)[L];fb=r.random(n+1).astype(np.float32)[L]
    hs=nd.gaussian_filter(hgt,.9*SS);gy,gx=np.gradient(hs);nx,ny=-gx*U,-gy*U;kf=.12 if kind=='gold' else .07;nx=nx+fl[...,0]*kf;ny=ny+fl[...,1]*kf;nl=1/np.sqrt(nx*nx+ny*ny+1);nx*=nl;ny*=nl;nz=nl
    dif=np.clip(nx*-.42+ny*-.62+nz*.66,0,1);hz=np.clip(nx*-.22+ny*-.42+nz*.88,0,1);spec=hz**46;env=np.exp(-((ny+.42)/.13)**2)*.38+np.exp(-((ny-.60)/.12)**2)*.20
    col=base*((.74 if kind=='gold' else .72)+.52*dif)[...,None]+(hx('#fff6e0') if kind=='gold' else hx('#ffffff'))*(spec*.62+env*.55)[...,None];col+=((fb>.955)*ss(.3,.8,dif)*.65)[...,None]*np.array([1,.97,.85]);
    if kind!='gold': ph=(u*.012+vr*.02+nx*1.2);col+=.06*np.stack([np.sin(6.28*ph),np.sin(6.28*(ph+.33)),np.sin(6.28*(ph+.66))],-1)
    pc=np.array([1,.96,.98])*(.62+.5*dif)[...,None]+spec[...,None]*.7;col=col*(1-stud[...,None])+pc*stud[...,None]
    gl=ss(2.5,5,di)*ss(.02,-.36,(vr/size)+.36-.0+.03*np.sin(u*.05))*.16;col=col+(1-col)*gl[...,None];col*=(1-.35*ss(2.6,.0,di))[...,None];over(D,np.clip(col,0,1),ss(-.2,.35,di-do))
    return D,(x0,y0)
def ribbon(txt,box):
    x0,y0,x1,y1=[int(v*U) for v in box];w,h=x1-x0,y1-y0;Y,X=np.mgrid[0:h,0:w].astype(np.float32);u=(X+x0)/U;v=(Y+y0)/U;D=np.zeros((h,w,4),np.float32);r=np.random.default_rng(1);hw=38.
    fab=1+.035*np.sin(u*3.9)*np.sin(v*3.9)+.03*nd.gaussian_filter(r.normal(size=(h,w)),(1,14))*8
    yc=lambda x:1108-24*np.cos((x-500)/400*np.pi*.5*1.15)+.0*x
    def band(yf,l,rr,shade,cut=None,tr=1):
        d=(v-yf(u))/hw;a=ss(1.012,.985,np.abs(d))*ss(l-.4,l+.4,u)*ss(rr+.4,rr-.4,u)
        if cut is not None: a*=ss(-.5,.5,cut(d))
        c=grad(.5+.5*d,[(0,'#ff86c6'),(.22,'#ff5bb0'),(.5,'#f5329a'),(.8,'#d81a80'),(1,'#a80f66')])*(shade*fab)[...,None];c+=(.20*np.exp(-((d+.45)/.17)**2)*(.7+.3*np.sin(u*.02)))[...,None]
        if tr:
            for s in(-1,1): g=np.abs(d-s*.86);k=grad(.5-.5*(d-s*.86)/.075,[(0,'#a9500c'),(.4,'#ffbe3c'),(.7,'#fff2ba'),(1,'#ffcf5a')]);aa=ss(.085,.06,g);c=c*(1-aa[...,None])+k*aa[...,None];q=(u%8.2)/8.2;st=ss(.66,.60,q)*ss(.06,.12,q)*ss(.05,.03,np.abs(d-s*.68));c=c*(1-.8*st[...,None])+np.array([1,.86,.94])*.8*st[...,None]
        over(D,np.clip(c,0,1),a)
    # galiukai
    band(lambda x:yc(x)+30-.05*(x-70),14,150,.78+.0*u,lambda d:(u-14)-(1-np.abs(d))*34);band(lambda x:yc(x)+30+.05*(x-930),850,986,.78+.0*u,lambda d:(986-u)-(1-np.abs(d))*34)
    for s,xf in((1,150),(-1,850)): # užlenkimas
        t=(u-(xf-52*(1 if s>0 else -1)))*s/52;yb=yc(np.full_like(u,xf-52*s*.0))+hw;a=(t>0)*(t<1)*(v<yb+1+0*u)*(v>yb-2);tri=ss(0,.02,t)*ss(1.0,.98,t)*ss(-.5,.5,(yb+30*(1-0*t)*1.0-v)-(1-t)*0)*ss(-.5,.5,v-yb+4)*(((v-yb)<30*(t)))
        over(D,np.broadcast_to(hx('#7a0a4e'),D.shape[:2]+(3,)),tri.astype(np.float32))
    sh=1-.45*(ss(140,98,u)+ss(860,902,u));band(yc,98,902,(.95+.10*np.cos((u-330)/90))*1.0)
    # tekstas
    f=F(36*U);ad=[f.getlength(c) for c in txt];tot=sum(ad);x=-tot/2;m=Image.new('L',(w,h),0)
    for c,a in zip(txt,ad):
        mx=528*U+x+a/2;S=int(110*U);g=Image.new('L',(S,S),0);ImageDraw.Draw(g).text((S/2,S/2+14*U),c,font=f,fill=255,anchor='ms');sl=(yc(mx/U+1)-yc(mx/U-1))/2;g=g.rotate(-np.degrees(np.arctan(sl)),Image.BICUBIC);m.paste(255,(int(mx-S/2-x0),int(yc(mx/U)*U-S/2-y0)),g);x+=a
    m=np.asarray(m)>127;di=nd.distance_transform_edt(m)/U;do=nd.distance_transform_edt(~m)/U;s=np.roll(do,int(2.2*U),0);over(D,np.broadcast_to(hx('#8a0a56'),D.shape[:2]+(3,)),ss(3.0,2.2,np.minimum(do,s)));over(D,grad(((v-yc(u))/hw)*.9+.5,[(0,'#ffffff'),(.6,'#fff6fb'),(1,'#ffd7ec')]),ss(-.2,.3,di-do));return D,(x0,y0)
def disc():
    n=int(700*U/2);Y,X=np.mgrid[0:n,0:n].astype(np.float32)/n*2-1;r=np.hypot(X,Y);c=grad((Y+1)/2,[(0,'#9f7bff'),(.32,'#d79bff'),(.6,'#ffb3e6'),(.85,'#ffd9c8'),(1,'#fff0c8')]);an=np.arctan2(Y+.1,X);c+=(.10*ss(.1,.9,np.sin(an*14))*ss(.15,.5,r))[...,None];R=np.random.default_rng(6)
    for i in range(46): x,y,q=R.uniform(-1,1),R.uniform(-1,1),R.uniform(.03,.13);d=np.hypot(X-x,Y-y)/q;c+=((ss(1,.9,d)*.10+ss(1.0,.93,d)*ss(.80,.93,d)*.12)*R.uniform(.4,1))[...,None]*np.array([1,.95,.9])
    for i in range(150):
        x,y,q=R.uniform(-1,1),R.uniform(-1,1),R.uniform(.006,.022);k=int(n*.05);cx,cy=int((x+1)/2*n),int((y+1)/2*n);sl=(slice(max(0,cy-k),cy+k),slice(max(0,cx-k),cx+k));dx,dy=np.abs(X[sl]-x)/q,np.abs(Y[sl]-y)/q;c[sl]+=(np.clip(1/(1+(dx*dy*14)+(dx+dy)*.9)-.22,0,1)*1.1)[...,None]
    c+=(.5*np.exp(-((X+.0)**2+(Y-.05)**2)/.35)*.55)[...,None];c*=(1-.28*ss(.80,1.,r))[...,None];return np.dstack([np.clip(c,0,1),ss(1.0,.992,r)]),None
OUT='/home/claude/mp/img/';POS={}
def fin(D): im=Image.fromarray((np.clip(D,0,1)*255+.5).astype('uint8'),'RGBA');return im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def put(n,im,x,y,w,q=90): # x,y,w – lentos vienetais
    b=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();k=w/im.width;im2=im.crop(b);POS[n]=[round((x+b[0]*k)/BW*100,3),round((y+b[1]*k)/BH*100,3),round((b[2]-b[0])*k/BW*100,3)];im2.save(OUT+n+'.webp',quality=q,method=6);LAY.append((n,im2));print(n,im2.size,POS[n])
LAY=[]
def rich(im,s=1.35,g=1.12,k=1.04): a=np.asarray(im).astype(np.float32)/255;c=a[...,:3]**g*k;l=c.mean(-1,keepdims=True);c=np.clip(l+(c-l)*s,0,1);return Image.fromarray((np.dstack([c,a[...,3]])*255).astype('uint8'),'RGBA')
o=lambda n:Image.open(f'w/n-{n}.png').convert('RGBA')
D,_=disc();put('n-fonas',fin(D),500-342,452-342,684,86)
put('n-remas',rich(o('remas'),1.12,1.05),500-478,452-478,956,88)
hd=Image.open('/tmp/lh.png').convert('RGBA');ey=Image.open('/tmp/le.png').convert('RGBA');hw=600;hx0,hy0=500-hw/2+2,148
hh=hd.filter(ImageFilter.UnsharpMask(2.2,55,2));b=hh.size;t=(1240,round(b[1]*1240/b[0]));hh=hh.resize(t,Image.LANCZOS);ee=ey.resize(t,Image.LANCZOS)
hh.save(OUT+'n-galva.webp',quality=91,method=6);ee.save(OUT+'n-akys.webp',quality=88,method=6);POS['hd']=[round(hx0/10,3),round(hy0/BH*100,3),hw/10];LAY.append(('hd',hh));print('head',t)
c=rich(o('karuna'),1.15,1.05);put('n-karuna',c.rotate(-12,Image.BICUBIC,expand=False),448,20,250)
for n,s,x,y,w,ro in(('g-balt','g-balt',84,566,176,-20),('g-lel2','g-lel',752,556,168,-30),('g-viol','g-viol',-24,650,250,18),('g-lel','g-lel',-14,832,196,40),('g-roze','g-roze',786,650,240,-14),('g-jur','g-jur',830,826,176,24)):
    q=o(s);a=np.asarray(q).copy();yy,xx=np.mgrid[0:q.height,0:q.width]/q.height*2-1;a[...,3]=(a[...,3]*ss(1.0,.90,np.maximum(np.abs(xx),np.abs(yy)))).astype('uint8');q=rich(Image.fromarray(a,'RGBA'),1.55,1.22,1.06).rotate(ro,Image.BICUBIC);put('n-'+n,q.resize((round(w*2.05),)*2,Image.LANCZOS),x,y,w)
D,(x,y)=ribbon('Tavo kūnas. Tavo ritmas. Tavo pasirinkimai.',(0,1030,1000,1184));put('n-kaspinas',fin(D),x/U,y/U,D.shape[1]/U)
D,(x,y)=word('pasaulis',192,484,928,-.055,.09,(40,740,960,1090),'pink',1.5);put('n-pasaulis',fin(D),x/U,y/U,D.shape[1]/U)
D,(x,y)=word('Moterų',200,492,742,-.055,.10,(60,540,930,900),'gold',1.5);put('n-moteru',fin(D),x/U,y/U,D.shape[1]/U)
json.dump(POS,open('w/logo-pos.json','w'))
S=Image.new('RGBA',(1500,1778),(168,138,232,255))
for n,im in LAY: p=POS[n];w=round(p[2]*15);q=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);S.alpha_composite(q,(max(0,round(p[0]*15)),max(0,round(p[1]/100*1778))),(max(0,-round(p[0]*15)),max(0,-round(p[1]/100*1778))))
S.convert('RGB').save('/tmp/a.png')

# programėlės ikonos
def ico(n,k,out):
    I=Image.new('RGBA',(n*2,)*2);g=np.linspace(0,1,n*2);c=grad(np.add.outer(g,g)/2,[(0,'#ffd3ef'),(.5,'#ff9fdc'),(1,'#b58cff')]);I=Image.fromarray((np.dstack([c,np.ones(c.shape[:2])])*255).astype('uint8'),'RGBA');T=dict(LAY)
    for q in('n-fonas','n-remas','hd','n-karuna','n-g-balt','n-g-lel2','n-g-viol','n-g-roze'):
        p=POS[q];z=n*2*k/1000;w=round(p[2]*10*z);im=T[q].resize((w,round(T[q].height*w/T[q].width)),Image.LANCZOS);X=round(n+(p[0]*10-500)*z);Yy=round(n+(p[1]*BH/100-470)*z)
        if q=='hd': m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse([round(500*z+n-500*z-342*z-X+n*0)+0,-10**4,0,0] if False else [n-330*z-X,n-10**3*z-Yy,n+330*z-X,n+(452-470+322)*z-Yy],fill=255);im.putalpha(Image.fromarray(np.minimum(np.asarray(im.getchannel('A')),np.asarray(m))))
        I.alpha_composite(im,(max(0,X),max(0,Yy)),(max(0,-X),max(0,-Yy)))
    I.convert('RGB').resize((n,n),Image.LANCZOS).save(out)
ico(512,.90,'/home/claude/mp/icon-512.png');ico(192,.90,'/home/claude/mp/icon-192.png')
