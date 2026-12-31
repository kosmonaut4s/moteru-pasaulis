from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy.ndimage import distance_transform_edt as dt,gaussian_filter as gf
c=np.asarray(Image.open('/tmp/h4.png')).astype(float);h,w=c.shape[:2];yy,xx=np.mgrid[0:h,0:w]
a=c[...,3].copy();a[:,1108:]=0
lum=c[...,:3].mean(-1);solid=(a>250)&((lum<150)|(c[...,0]-c[...,2]>50))
d=dt(a>250);edge=(d<9)&(lum>95)&(c[...,0]-c[...,2]<70) # šviesus apvadas -> plaukų spalva
_,ix=dt(edge|(a<250),return_indices=True);col=c[...,:3][ix[0],ix[1]];mix=((edge|(a<250))[...,None]).astype(float);C=c[...,:3]*(1-mix)+col*mix
a=np.clip((a-60)/170,0,1)*255;a*=np.clip((1150-yy)/120,0,1)**.8
a*=np.where(yy>640,np.clip((1107-xx)/34,0,1),1);from scipy.ndimage import label
L,n=label(a>40);sz=np.bincount(L.ravel());big=sz[1:].argmax()+1;a*=(L==big)|(a<=40)*(gf((L==big).astype(float),4)>.1)
H=Image.fromarray(np.dstack([np.clip(C,0,255),a]).astype('uint8'),'RGBA')
# užmerktos akys
K=4;o=(520,480);E=Image.new('RGBA',(w*2,h*2));dr=ImageDraw.Draw(E);P=lambda l:[((x+o[0])*2,(y+o[1])*2) for x,y in l]
def q(p0,p1,p2,n=24): t=np.linspace(0,1,n)[:,None];p0,p1,p2=map(np.array,(p0,p1,p2));return [tuple(v) for v in (1-t)**2*p0+2*t*(1-t)*p1+t*t*p2]
base=np.array(C)
def eye(l,r,up,lo,skin,dark):
    poly=q(l,up,r)+q(r,lo,l);m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).polygon(P(poly),fill=255);m=m.filter(ImageFilter.GaussianBlur(5));y0=min(p[1] for p in P(poly));y1=max(p[1] for p in P(poly));Y=np.mgrid[0:h*2,0:w*2][0];t=np.clip((Y-y0)/(y1-y0),0,1)[...,None];s=np.array(skin)*(1-t)+np.array(dark)*t
    im=Image.fromarray(np.dstack([s,np.asarray(m)]).astype('uint8'),'RGBA');global E;E=Image.alpha_composite(E,im);dr=ImageDraw.Draw(E)
    cu=q(l,lo,r);n=len(cu)
    for i in range(n-1): k=i/(n-1);wd=int(3+10*np.sin(np.pi*min(1,k*.9+.1))**.6);dr.line(P([cu[i],cu[i+1]]),fill=(26,10,14,255),width=wd);x,y=P([cu[i]])[0];dr.ellipse((x-wd/2,y-wd/2,x+wd/2,y+wd/2),fill=(26,10,14,255))
    return cu
def lash(cu,ix,ln):
    dr=ImageDraw.Draw(E)
    for i,(dx,dy) in zip(ix,ln):
        x,y=cu[i];pts=q((x,y),(x+dx*.4,y+dy*.9),(x+dx,y+dy),10)
        for j in range(9): dr.line(P([pts[j],pts[j+1]]),fill=(26,10,14,255),width=max(1,int(7*(1-j/9))))
S=(236,160,128);D=(214,132,106)
c1=eye((58,160),(222,148),(140,62),(142,216),S,D);lash(c1,(0,2,4,7,10),((-20,-6),(-20,8),(-15,16),(-9,19),(-4,18)))
c2=eye((322,122),(446,60),(368,4),(404,142),S,D);lash(c2,(23,21,19,16,13),((18,-10),(20,2),(17,11),(12,16),(6,17)))
E=E.resize((w,h),Image.LANCZOS)
F=Image.alpha_composite(H,E);b=Image.new('RGB',(w*2,h),'#ffc4ea');b.paste(H,(0,0),H);b.paste(F,(w,0),F);b.resize((w,h//2)).save('/tmp/h.png')
bb=H.getbbox();print(bb);H.crop(bb).save('/tmp/lh.png');E.crop(bb).save('/tmp/le.png');print(E.crop(bb).getbbox())
