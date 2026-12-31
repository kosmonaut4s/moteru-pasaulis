from gy import *
from PIL import Image
import re
PX=237.5 # taškų vienetui scenoje
def S(k,p,N,T,ry,s,cy,**o): return dict(k=k,p=p,N=N,T=T,ry=ry,s=s,cy=cy,**o)
Q=PI/2-.22
ST={'d-eiti':S('d','stand',16,.72,Q,.46,.26,v=.78),'d-begti':S('d','stand',12,.40,Q,.48,.26,v=2.5),'d-stoveti':S('d','stand',16,2.4,.45,.40,.27,o={'pant':1},wag=1),'d-sedeti':S('d','sit',16,2.4,.35,.36,.26,o={'pant':1}),'d-miegoti':S('d','sleep',16,3.7,.7,.42,.18),'d-sokti':S('d','stand',16,1.0,.35,.44,.32,a='jump'),'d-loti':S('d','stand',16,1.3,.45,.42,.27,a='bark'),
'c-eiti':S('c','stand',16,.68,Q,.46,.22,v=.62),'c-stoveti':S('c','stand',16,2.4,-.45,.42,.22),'c-sedeti':S('c','sit',16,2.4,-.35,.36,.22),'c-miegoti':S('c','sleep',16,3.7,-.7,.42,.16),'c-sokti':S('c','stand',16,1.0,-.35,.44,.28,a='jump'),'c-loti':S('c','sit',16,1.6,-.35,.36,.22,a='meow')}
O='/home/claude/mp/img/3d/';out={}
for n,q in ST.items():
    q=dict(q);N,T=q.pop('N'),q.pop('T');C=300;J=[]
    for i in range(N):
        j=dict(q)
        if 'v' in q: j['ph']=i/N
        elif 'a' in q: j['at']=i/N
        else: j['fr']=max(1,i);j['fd']=T/N
        J.append(j)
    shot(J,'/tmp/st.png',C,4,alpha=True);im=Image.open('/tmp/st.png').convert('RGBA');F=[im.crop((i%4*C,i//4*C,i%4*C+C,i//4*C+C)) for i in range(N)]
    u=[f.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox() for f in F];x0,y0,x1,y1=min(b[0] for b in u),min(b[1] for b in u),max(b[2] for b in u),max(b[3] for b in u);w,h=x1-x0,y1-y0;s=Image.new('RGBA',(w*N,h));[s.paste(f.crop((x0,y0,x1,y1)),(i*w,0)) for i,f in enumerate(F)];s.save(O+n+'.webp',quality=84,method=6);out[n]=[w,h,N,T,round(PX*2*q['s']/C*(1.06 if n[0]=='c' else 1),4)]
f='/home/claude/mp/js/pets.js';t=open(f).read();t=re.sub(r'const SP = \{.*?\};','const SP = '+json.dumps(out)+';',t,count=1);open(f,'w').write(t);print(out)
