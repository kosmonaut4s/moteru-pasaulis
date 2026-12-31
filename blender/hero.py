from PIL import Image,ImageFilter,ImageDraw
import numpy as np
O='/home/claude/mp/img/';h=Image.open('w/hero0.webp').convert('RGBA');A=np.asarray(h).astype(float)
M=Image.new('L',h.size,0);d=ImageDraw.Draw(M)
d.polygon([(132,410),(170,365),(230,338),(300,332),(312,385),(355,378),(372,410),(440,404),(480,425),(560,425),(598,425),(612,470),(640,480),(665,455),(696,470),(690,510),(722,530),(765,600),(760,716),(120,716),(100,640),(108,560),(180,560),(180,490),(150,440)],fill=255)
m=np.asarray(M.filter(ImageFilter.GaussianBlur(5))).astype(float)[...,None]/255
yy,xx=np.mgrid[0:h.height,0:h.width]
hair=np.roll(np.roll(A,170,0),10,1)[...,:3] # plaukai iš viršaus
hair2=A[np.clip(yy-190,0,715),np.clip(xx+60,0,899),:3]
t=np.clip((yy-380)/330,0,1)[...,None];fold=(6*np.sin(xx*.035+yy*.012)+5*np.sin(xx*.011-yy*.03))[...,None];sw=np.array([104,20,78.])*(1-t)+np.array([58,9,50.])*t+fold
w=np.clip((xx-335+30*np.sin(yy*.03))/40,0,1)[...,None];lum=hair.mean(-1,keepdims=True);hh=np.where(lum>110,hair2,hair);hh=np.where(hh.mean(-1,keepdims=True)>110,np.array([50,26,34.]),hh)
B=hh*(1-w)+sw*w;B=np.dstack([np.asarray(Image.fromarray(np.clip(B[...,i],0,255).astype('uint8')).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(1.2))).astype(float) for i in range(3)]);C=A.copy();C[...,:3]=A[...,:3]*(1-m)+B*m;C[...,3]=np.where((m[...,0]>.5)&(A[...,3]>0),np.maximum(A[...,3],A[...,3]),A[...,3])
# kairėje už plaukų ribų – skaidru, kur buvo kaspinas
base=Image.fromarray(np.clip(C,0,255).astype('uint8'),'RGBA')
# apačia švelniai išnyksta
L=Image.open('w/logo.png').convert('RGBA');L=L.crop(L.getbbox());W=820;n=L.resize((W,int(L.height*W/L.width)),Image.LANCZOS);H=790;c=Image.new('RGBA',(900,H));c.paste(base,(0,0));x=30;y=H-n.height
a=np.asarray(c).astype(float);yy=np.mgrid[0:H,0:900][0];a[...,3]*=np.clip((712-yy)/46,0,1);c=Image.fromarray(a.astype('uint8'),'RGBA')
s=Image.new('RGBA',c.size);k=Image.new('RGBA',n.size,(26,4,44,255));k.putalpha(n.getchannel('A').point(lambda v:int(v*.75)));s.paste(k,(x,y+10),k);c=Image.alpha_composite(c,s.filter(ImageFilter.GaussianBlur(10)));T=Image.new('RGBA',c.size);T.paste(n,(x,y));c=Image.alpha_composite(c,T);c=c.crop(c.getbbox());print(c.size);c.save(O+'hero.webp',quality=90,method=6)
b=Image.new('RGB',c.size,'#9a6ad8');b.paste(c,(0,0),c);b.save('/tmp/h.png')

# ikona: veidas pasakų sodo fone, karūna ir gėlės iš logotipo
R=1024;yy,xx=np.mgrid[0:R,0:R]/R;d=np.hypot(xx-.5,yy-.42);t=np.clip(d/.75,0,1)[...,None];bg=np.array([255,170,226.])*(1-t)+np.array([84,28,140.])*t;I=Image.fromarray(bg.astype('uint8')).convert('RGBA')
f=base.crop((150,0,680,530)).resize((1060,1060),Image.LANCZOS);fa=np.asarray(f).astype(float);fy=np.mgrid[0:f.height,0:f.width][0]/f.height;f=Image.fromarray(fa.astype('uint8'),'RGBA');q=Image.new('RGBA',(R,R));q.paste(f,(-18,0),f);I=Image.alpha_composite(I,q)
kx=L.crop((85,0,262,132));kx=kx.resize((int(kx.width*2.0),int(kx.height*2.0)),Image.LANCZOS).rotate(4,expand=True,resample=3)
def pst(im,x,y):
    global I
    s=Image.new('RGBA',(R,R));k=Image.new('RGBA',im.size,(40,5,60,255));k.putalpha(im.getchannel('A').point(lambda v:int(v*.6)));s.paste(k,(x,y+10),k);I=Image.alpha_composite(I,s.filter(ImageFilter.GaussianBlur(10)));T=Image.new('RGBA',(R,R));T.paste(im,(x,y),im);I=Image.alpha_composite(I,T)
pst(kx,60,40)
def fl(o,b,s,x,y): im=o.crop(b);pst(im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS),x,y)
F=Image.open('/tmp/f.png').convert('RGBA') if 0 else None
from glob import glob
for n,s,x,y in(('z6',330,190,770),('z0',330,560,765),('z4',370,-30,700),('z1',360,710,700)):
    im=Image.open(O+n+'.webp').convert('RGBA');im.thumbnail((s,s));pst(im,x,y)
I=I.convert('RGB');P='/home/claude/mp/';I.resize((512,512),Image.LANCZOS).save(P+'icon-512.png',optimize=True);I.resize((192,192),Image.LANCZOS).save(P+'icon-192.png',optimize=True);b2=Image.new('RGB',(1420,790),'#222');b2.paste(b,(0,0));b2.paste(I.resize((512,512)),(904,0));b2.save('/tmp/h.png')
# smulkus žvaigždžių ir žiedadulkių raštas paviršiams
rng=np.random.default_rng(3);N=360;p=Image.new('RGBA',(N,N));dr=ImageDraw.Draw(p)
for i in range(46):
    x,y=rng.integers(0,N,2);r=float(rng.choice([.8,1.1,1.6]));col=[(255,255,255),(255,190,230),(255,220,140)][i%3];a_=int(rng.integers(50,150))
    if i%9==0:
        for dx,dy in((1,0),(0,1)): dr.line((x-dx*5,y-dy*5,x+dx*5,y+dy*5),fill=(*col,a_),width=1)
    dr.ellipse((x-r,y-r,x+r,y+r),fill=(*col,a_))
p.save(O+'3d/dulkes.webp',quality=90,method=6)
