"""Paviršių raštai: 8 sluoksniai viename lape (R – šviesumas, GB – normalė) + žolės kilimas. Pagrindas: Quaternius Medieval Village MegaKit (CC0), kita nupiešta čia."""
from PIL import Image,ImageDraw,ImageFilter;import numpy as np;from scipy import ndimage as nd
D='/home/claude/j-ponzo/gltf-medieval-village-megakit/glTF/';N=1024;g=lambda a,s:nd.gaussian_filter(a,s,mode='wrap')
def load(f,box=None,mirror=False):
    o=[]
    for k in('BaseColor','Normal'):
        im=Image.open(D+f'T_{f}_{k}.png').convert('RGB')
        if box: im=im.crop(box)
        if mirror: h=int(N/2);im=im.resize((N,h),Image.LANCZOS);c=Image.new('RGB',(N,N));c.paste(im,(0,0));c.paste(im.transpose(1),(0,h));a=np.asarray(c).astype(float);o.append(a if k!='Normal' else np.dstack([a[...,0],np.r_[a[:h,:,1],255-a[h:,:,1]],a[...,2]]))
        else: o.append(np.asarray(im.resize((N,N),Image.LANCZOS)).astype(float))
    l=o[0].mean(2);return l,o[1]
def pack(l,n,c=1.,fl=170): l=l/np.maximum(g(l,fl),1);l=(l-1)*c+1;return np.dstack([np.clip(l*128,0,255),n[...,0],n[...,1]])
def fromh(h,k): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return (n*.5+.5)*255
r=np.random.default_rng(4);noise=lambda s:(lambda a:(a-a.mean())/a.std())(g(r.normal(size=(N,N)),s));L=[]
L.append(pack(*load('Brick'),1.15));L.append(pack(*load('UnevenBrick'),1.1));l,n=load('Plaster');h=noise(3)*.5+noise(14);L.append(pack(l,n,2.2))
L.append(pack(*load('WoodTrim',(0,8,2048,610),True),1.25));L.append(pack(*load('RoundTiles'),1.))
# 5: grybo kepurės oda – poros, gyslelės, dėmelės
im=Image.new('L',(N,N),128);d=ImageDraw.Draw(im)
def wrap(f,x,y,m=40):
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            if -m<x+ox<N+m and -m<y+oy<N+m: f(x+ox,y+oy)
for i in range(2600):
    x,y=r.uniform(0,N,2);q=r.uniform(1.5,7);v=int(r.choice([88,104,160,176]));wrap(lambda a,b:d.ellipse((a-q,b-q*r.uniform(.6,1),a+q,b+q),fill=v),x,y)
a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.2))).astype(float);h=a/128+noise(2)*.05+noise(24)*.10;L.append(np.dstack([np.clip(h*128,0,255),*(fromh(h,3.5)[...,i] for i in(0,1))]))
# 6: samanos / lapeliai
im=Image.new('L',(N,N),90);d=ImageDraw.Draw(im)
for i in range(9000):
    x,y=r.uniform(0,N,2);an=r.uniform(0,6.28);q=r.uniform(6,15);w=q*.42;v=int(np.clip(r.normal(135,34),50,220));c,s=np.cos(an),np.sin(an);P=[(q,0),(q*.3,w),(-q*.7,w*.5),(-q,0),(-q*.7,-w*.5),(q*.3,-w)];wrap(lambda X,Y:d.polygon([(X+c*u-s*t,Y+s*u+c*t) for u,t in P],fill=v),x,y,20)
a=np.asarray(im.filter(ImageFilter.GaussianBlur(.8))).astype(float);h=a/a.mean();L.append(np.dstack([np.clip(h*128,0,255),*(fromh(h,1.8)[...,i] for i in(0,1))]))
# 7: teptuko potėpiai
im=Image.new('L',(N,N),128);d=ImageDraw.Draw(im)
for i in range(5200):
    x,y=r.uniform(0,N,2);an=r.normal(.5,.5);q=r.uniform(14,60);v=int(np.clip(r.normal(128,17),70,190));wd=int(r.uniform(4,15));c,s=np.cos(an)*q,np.sin(an)*q;wrap(lambda X,Y:d.line([(X-c,Y-s),(X,Y+q*.08),(X+c,Y+s)],fill=v,width=wd),x,y,70)
a=np.asarray(im.filter(ImageFilter.GaussianBlur(2))).astype(float);h=a/128+noise(1.2)*.02;L.append(np.dstack([np.clip(h*128,0,255),*(fromh(h,3.)[...,i] for i in(0,1))]))
S=Image.new('RGB',(4*N,2*N))
for i,q in enumerate(L): S.paste(Image.fromarray(np.clip(q,0,255).astype('uint8')),(i%4*N,i//4*N))
O='/home/claude/mp/img/3d/';S.save(O+'rastai-4k.webp',quality=88,method=5);S.resize((2048,1024),Image.LANCZOS).save(O+'rastai.webp',quality=88,method=5)
# žolės kilimas (spalvotas, dvigubos raiškos piešimas)
M=2048;im=Image.new('RGB',(M,M),(96,112,100));d=ImageDraw.Draw(im)
def wr(f,x,y,m=90):
    for ox in(-M,0,M):
        for oy in(-M,0,M):
            if -m<x+ox<M+m and -m<y+oy<M+m: f(x+ox,y+oy)
for k in range(5):
    for i in range(6500):
        x,y=r.uniform(0,M,2);an=r.uniform(0,6.28);q=r.uniform(20,52)*(1-.08*k);b=r.uniform(-.5,.5);v=.62+.13*k+r.uniform(-.1,.12);col=tuple(int(np.clip(c*v,0,255)) for c in((112,132,112),(128,138,104),(106,136,128),(140,140,116))[r.integers(0,4)]);w=r.uniform(2.5,5)
        def bl(X,Y):
            p1=(X+np.cos(an+b)*q*.55,Y+np.sin(an+b)*q*.55);p2=(X+np.cos(an)*q,Y+np.sin(an)*q);nx,ny=-np.sin(an)*w,np.cos(an)*w;d.polygon([(X+nx,Y+ny),(p1[0]+nx*.8,p1[1]+ny*.8),p2,(p1[0]-nx*.8,p1[1]-ny*.8),(X-nx,Y-ny)],fill=col)
        wr(bl,x,y)
for i in range(420): # dobilai
    x,y=r.uniform(0,M,2);q=r.uniform(8,15);a0=r.uniform(0,6);v=r.uniform(.85,1.2);c=tuple(int(np.clip(t*v,0,255)) for t in(96,150,112))
    for j in range(3): a=a0+j*2.09;wr(lambda X,Y:d.ellipse((X+np.cos(a)*q-q*.8,Y+np.sin(a)*q-q*.8,X+np.cos(a)*q+q*.8,Y+np.sin(a)*q+q*.8),fill=c),x,y)
for i in range(300): # žiedlapiai ir ramunėlės
    x,y=r.uniform(0,M,2);q=r.uniform(5,9);a0=r.uniform(0,6);c=[(255,196,226),(255,236,246),(232,200,255),(255,226,160)][r.integers(0,4)]
    if i%3: wr(lambda X,Y:d.ellipse((X-q*1.3,Y-q*.7,X+q*1.3,Y+q*.7),fill=c),x,y)
    else:
        for j in range(5): a=a0+j*1.2566;wr(lambda X,Y:d.ellipse((X+np.cos(a)*q-q*.72,Y+np.sin(a)*q-q*.72,X+np.cos(a)*q+q*.72,Y+np.sin(a)*q+q*.72),fill=c),x,y)
        wr(lambda X,Y:d.ellipse((X-q*.5,Y-q*.5,X+q*.5,Y+q*.5),fill=(255,214,90)),x,y)
im.filter(ImageFilter.GaussianBlur(.7)).save(O+'zole-4k.webp',quality=80,method=5);im.resize((1024,1024),Image.LANCZOS).save(O+'zole.webp',quality=82,method=5)
s=Image.new('RGB',(1640,820));s.paste(S.resize((1640,820)),(0,0));q=im.resize((410,410));s.paste(q,(1230,410));s.save('/tmp/a.png')
