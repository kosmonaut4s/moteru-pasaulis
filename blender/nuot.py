from PIL import Image,ImageDraw,ImageFilter
import numpy as np
im=Image.open('mood.png').convert('RGB');k=im.width/2576;X=[(8,296),(333,621),(655,943),(977,1265),(1299,1586),(1623,1918),(1953,2243),(2275,2563)];N='puiki linksma rami svajinga nustebusi pavargusi jautri pikta'.split();T=[]
for n,(a,b) in zip(N,X):
    c=im.crop((int((a+3)*k),int(13*k),int((b-3)*k),int(312*k)));w,h=c.size;S=3;m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,-0,w,h+200),radius=int(31*k),fill=255);bg=Image.new('RGB',c.size);p=np.asarray(c).astype(float)
    y=np.mgrid[0:h,0:w][0]/h;top=np.array([255,205,245.]);q=np.broadcast_to(top,(h,w,3)).astype('uint8');c=Image.composite(c,Image.fromarray(q),m.filter(ImageFilter.GaussianBlur(2)));c=c.resize((520,int(520*h/w)),Image.LANCZOS);T.append((n,c))
if __name__=='__main__':
    s=Image.new('RGB',(4*420,2*420));
    for i,(n,c) in enumerate(T): s.paste(c.resize((420,int(420*c.height/c.width))),(i%4*420,i//4*420))
    s.save('/tmp/m.png')
    I={'svajinga':[(293,231,20),(384,186,19)],'nustebusi':[(270,262,21),(376,233,20)]};z=[]
    for n,c in T:
        if n in I:
            p=np.asarray(c).astype(float);yy,xx=np.mgrid[0:c.height,0:c.width]
            for x,y,r in I[n]:
                m=np.clip((r-np.hypot(xx-x,yy-y))/3,0,1);l=p.mean(-1);sat=p[...,0]-p[...,2];m=m*np.clip((60-sat)/25,0,1)*np.clip((205-l)/25,0,1);q=np.dstack([l*.62+18,l*.34+8,l*.27+8]);p=p*(1-m[...,None])+q*m[...,None]
            c=Image.fromarray(p.astype('uint8'));z+=[c.crop((220,150,440,300)).resize((880,600),Image.LANCZOS)]
        c.save(f'/home/claude/mp/img/n-{n}.webp',quality=88,method=6)
    s=Image.new('RGB',(1760,600));[s.paste(q,(i*880,0)) for i,q in enumerate(z)];s.save('/tmp/m.png')
