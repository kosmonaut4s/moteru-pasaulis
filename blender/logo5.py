"""Logotipo blizgesys ir dangus kaip paveikslai: telefono tamsusis režimas perspalvina CSS spalvas, bet ne nuotraukas."""
import numpy as np,json;from PIL import Image,ImageFilter;from scipy import ndimage as nd
O='/home/claude/mp/img/';P=json.load(open('w/logo-pos.json'));W,H=1200,1422;r=np.random.default_rng(12);A=np.zeros((H,W));L=np.zeros((H,W))
for n in('n-remas','n-pasaulis','n-moteru','n-kaspinas'):
    im=Image.open(O+n+'.webp').convert('RGBA');x,y,w=P[n];im=im.resize((round(w/100*W),round(im.height*w/100*W/im.width)));a=np.asarray(im).astype(float)/255;X,Y=round(x/100*W),round(y/100*H);h,ww=a.shape[:2];y0=max(0,Y);x0=max(0,X);h2=min(H-y0,h);w2=min(W-x0,ww);s=a[:h2,:w2];l=s[...,:3].mean(-1)*s[...,3];L[y0:y0+h2,x0:x0+w2]=np.where(s[...,3]>.5,l,L[y0:y0+h2,x0:x0+w2]);A[y0:y0+h2,x0:x0+w2]=np.maximum(A[y0:y0+h2,x0:x0+w2],s[...,3])
hi=np.argwhere((L>np.quantile(L[A>.9],.90))&(A>.9)&(np.mgrid[0:H,0:W][0]<H*.865))
for k in range(3):
    C=np.zeros((H,W,3));al=np.zeros((H,W));pts=[]
    def star(x,y,q,c,st=1):
        m=int(q*7);yy,xx=np.mgrid[max(0,y-m):min(H,y+m),max(0,x-m):min(W,x+m)];dx,dy=(xx-x)/q,(yy-y)/q;d=np.hypot(dx,dy);v=np.exp(-d*d*2.2)*1.25+np.clip(1/(1+(np.abs(dx*dy)*26)+(np.abs(dx)+np.abs(dy))*.95)-.17,0,1)*1.35+.20*np.exp(-d*d*.16);v*=st;s=(slice(max(0,y-m),min(H,y+m)),slice(max(0,x-m),min(W,x+m)));o=al[s];n=np.maximum(o,np.clip(v,0,1));w=(v>=o)[...,None];C[s]=np.where(w,np.array(c)*(1-np.clip(v,0,1)[...,None]**2*.0)+(1-np.array(c))*np.clip(v-.5,0,.5)[...,None]*2,C[s]);al[s]=n
    n=0
    while n<44:
        y,x=hi[r.integers(len(hi))]
        if any(np.hypot(x-a,y-b)<58 for a,b in pts): continue
        pts.append((x,y));star(x,y,r.uniform(6,19) if n>8 else r.uniform(20,30),[(1,.93,.62),(1,.80,.95),(.86,.88,1),(1,1,.92)][r.integers(4)]);n+=1
    for i in range(9): # aplink logotipą
        while True:
            x,y=int(r.uniform(30,W-30)),int(r.uniform(30,H*.72))
            if A[max(0,y-30):y+30,max(0,x-30):x+30].max()<.1 and np.hypot(x-W/2,y-W*.45)>W*.40: break
        star(x,y,r.uniform(10,22),[(1,.90,.55),(1,.82,.96),(1,1,1)][i%3])
    Image.fromarray((np.dstack([np.clip(C,0,1),al])*255).astype('uint8'),'RGBA').save(O+f'n-blizg{k+1}.webp',quality=82,method=6)
# besisukantys spinduliai
n=720;Y,X=np.mgrid[0:n,0:n]/n*2-1;d=np.hypot(X,Y);a=np.arctan2(Y,X);ra=np.clip(np.sin(a*16)*3+.4,0,1)*np.clip((d-.1)/.4,0,1)*np.clip((1-d)/.35,0,1);c=np.dstack([np.ones_like(d),.93+.05*np.sin(a*3),.86+.12*np.cos(a*5),ra*.42]);Image.fromarray((np.clip(c,0,1)*255).astype('uint8'),'RGBA').save(O+'n-spind.webp',quality=80)
# širdelė su blizgesiu
n=440;Y,X=np.mgrid[0:n,0:n]/n*2.7-1.35;y=-Y+.12;f=(X*X+y*y-1)**3-X*X*y**3;m=f<0;di=nd.distance_transform_edt(m)/n*2.7;hgt=np.sqrt(np.clip(1-(1-np.clip(di/.55,0,1))**2,0,1))*.5;gy,gx=np.gradient(nd.gaussian_filter(hgt,4));k=n/2.7;nz=1/np.sqrt((gx*k)**2+(gy*k)**2+1);nx,ny=-gx*k*nz,-gy*k*nz;df=np.clip(-.4*nx-.6*ny+.7*nz,0,1);sp=np.clip(-.22*nx-.42*ny+.88*nz,0,1)**60;g=r.normal(size=(n,n));t=np.clip((Y+1)/2,0,1)[...,None];c=(np.array([1,.62,.82])*(1-t)+np.array([.93,.16,.52])*t)*(.55+.62*df)[...,None]+sp[...,None]*.9+.05*nd.gaussian_filter(g,1.2)[...,None]*3+.12*((nx**2+ny**2)[...,None]);al=nd.gaussian_filter(m.astype(float),1.2)
Image.fromarray((np.clip(np.dstack([c,al]),0,1)*255).astype('uint8'),'RGBA').resize((220,220),Image.LANCZOS).save(O+'n-sirdis.webp',quality=88)
# vakaro dangus
w,h=900,1500;Y,X=np.mgrid[0:h,0:w].astype(float);t=Y/h;st=[(0,(112,84,214)),(.35,(158,112,232)),(.62,(206,146,240)),(1,(236,178,240))];c=np.dstack([np.interp(t,[s[0] for s in st],[s[1][i] for s in st]) for i in range(3)])
def fb(sx,sy,s): q=np.zeros((h,w));[q.__iadd__(nd.gaussian_filter(np.random.default_rng(s+i).normal(size=(h,w)),(sy/2**i,sx/2**i),mode='wrap')*(sx*sy)**.5/2**i*.55**i*2) for i in range(4)];return q/q.std()
cl=np.clip(fb(120,34,3)*.5-.15,0,1)*np.clip(t*2.2-.1,0,1);c=c*(1-cl[...,None]*.5)+np.array([255,214,246])*cl[...,None]*.5
for i in range(150): x,y,q=r.integers(20,w-20),r.integers(20,int(h*.75)),r.uniform(1.0,3.2);m=int(q*7);s=(slice(max(0,y-m),y+m),slice(max(0,x-m),x+m));dx,dy=(X[s]-x)/q,(Y[s]-y)/q;v=np.clip(1/(1+np.abs(dx*dy)*9+(np.abs(dx)+np.abs(dy))*.9)-.14,0,1);c[s]+=(255-c[s])*v[...,None]
al=np.clip((1-t)/.16,0,1);Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype('uint8'),'RGBA').save(O+'dangus.webp',quality=84,method=6)
s=Image.new('RGB',(1500,900),(70,40,130));q=Image.new('RGBA',(1000,1185))
for n in('n-remas','n-pasaulis','n-moteru','n-kaspinas'): im=Image.open(O+n+'.webp').convert('RGBA');x,y,w=P[n];im=im.resize((round(w*10),round(im.height*w*10/im.width)));q.alpha_composite(im,(round(x*10),max(0,round(y*11.85))))
b=Image.open(O+'n-blizg1.webp').resize((1000,1185));q.alpha_composite(b);q=q.resize((760,900));s.paste(q,(0,0),q);z=Image.open(O+'dangus.webp').resize((460,766));s.paste(z,(770,0),z);z=Image.open(O+'n-sirdis.webp');s.paste(z,(1250,20),z);z=Image.open(O+'n-spind.webp').resize((240,240));s.paste(z,(1250,260),z);s.save('/tmp/a.png')
