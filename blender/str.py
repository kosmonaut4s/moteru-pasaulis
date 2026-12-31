import sys,json;sys.argv=['x'];exec(open('pv.py').read().split("if __name__")[0])
from PIL import Image
PI=3.14159;O='/home/claude/mp/img/';C=340
ST={'d-eiti':('d','walk',.85,16,dict(ry=PI/2-.22,s=.52,cy=.32)),'d-begti':('d','run',.55,12,dict(ry=PI/2-.22,s=.54,cy=.34)),'d-stoveti':('d','idle',2,16,dict(ry=.5,s=.46,cy=.33)),'d-sedeti':('d','sit',2.4,16,dict(ry=.3,s=.44,cy=.36)),'d-miegoti':('d','sleep',3.2,16,dict(ry=.75,s=.48,cy=.24,up=.05)),'d-sokti':('d','jump',1.25,16,dict(ry=.45,s=.6,cy=.46)),'d-loti':('d','call',1.6,16,dict(ry=.4,s=.46,cy=.34)),
'c-eiti':('c','walk',.85,16,dict(ry=PI/2-.22,s=.48,cy=.28)),'c-stoveti':('c','idle_alt',2.8,16,dict(ry=-.45,s=.42,cy=.3)),'c-sedeti':('c','sit',2.4,16,dict(ry=-.3,s=.38,cy=.3)),'c-miegoti':('c','sleep',3.2,16,dict(ry=-.8,s=.46,cy=.22,up=.05)),'c-sokti':('c','jump',1.25,16,dict(ry=-.4,s=.56,cy=.42)),'c-loti':('c','call',1.6,16,dict(ry=-.4,s=.42,cy=.3))}
inf={};al=[]
for n,(k,a,T,N_,o) in ST.items():
    shot([dict(k=k,a=a,t=T*i/N_*.999,**o) for i in range(N_)],'/tmp/st.png',C,4,alpha=True);im=Image.open('/tmp/st.png').convert('RGBA');F=[im.crop((i%4*C,i//4*C,i%4*C+C,i//4*C+C)) for i in range(N_)]
    u=[f.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox() for f in F];x0,y0,x1,y1=min(b[0] for b in u),min(b[1] for b in u),max(b[2] for b in u),max(b[3] for b in u);w,h=x1-x0,y1-y0;s_=Image.new('RGBA',(w*N_,h));[s_.paste(f.crop((x0,y0,x1,y1)),(i*w,0)) for i,f in enumerate(F)];s_.save(O+'3d/'+n+'.webp',quality=82,method=6);inf[n]=[w,h,N_,round(T,2),round(o['s']*2/C*162,4)];al.append(F[N_//3]);print(n,inf[n],flush=True)
s=Image.new('RGB',(7*300,600),'#ffd3ee')
for i,c in enumerate(al): c=c.resize((300,300));s.paste(c,(i%7*300,i//7*300),c)
s.save('/tmp/spr.png')
import re;p='/home/claude/mp/js/pets.js';t=open(p).read();t=re.sub(r'const SP = \{.*?\};',lambda m:'const SP = '+json.dumps(inf)+';',t,1,re.S);open(p,'w').write(t);print('ok')
