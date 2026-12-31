
import sys;sys.argv=['x'];exec(open('pv.py').read().split("if __name__")[0])
from PIL import Image
PI=3.14159
B=dict(s=.36,cy=.3)
D={'sedi':dict(a='sit',t=1,ry=.35),'kair':dict(a='walk',t=.25,ry=-PI/2,s=.55),'des':dict(a='walk',t=.25,ry=PI/2,s=.55),'nug':dict(a='sit',t=1,ry=PI-.3,s=.42),'stov':dict(a='idle',t=.6,ry=.75,s=.5),'dziaug':dict(a='call',t=.55,ry=.25,s=.4),'ziuri':dict(a='idle_alt',t=1,ry=-.5,s=.44),'ramus':dict(a='idle',t=0,ry=0),'juok':dict(a='call',t=.4,ry=-.35,s=.4),'klaus':dict(a='sit',t=1,ry=.1,b={'Head':[0,0,.38]}),'ziov':dict(a='call',t=.7,ry=.5,s=.42),'bega':dict(a='run',t=.12,ry=PI/2-.25,s=.55),'zaidz':dict(a='eat',t=.9,ry=.8,s=.5),'miega':dict(a='sleep',t=1.5,ry=.15,s=.42,cy=.22,up=.0),'voliojasi':dict(a='jump',t=.6,ry=.5,roll=2.5,py=.5,s=.62,cy=.33),'letena':dict(a='sit',t=1,ry=.3,b={'FrontUpperLeg_L':[-1.9,0,.3]}),'guli':dict(a='sleep',t=.3,ry=-.45,s=.44,cy=.24),
'murkia':dict(a='sleep',t=.8,ry=-.3,s=.36,cy=.2,up=-.02),'34':dict(a='sit',t=.5,ry=-.6),'lizo':dict(a='eat',t=1,ry=.6,s=.4,cy=.26),'eina':dict(a='walk',t=.05,ry=PI/2-.2,s=.44),'selina':dict(a='walk',t=.5,ry=PI/2-.5,s=.44),'razosi':dict(a='jump',t=.45,ry=1.0,s=.46)}
N={'d':'sedi kair nug des stov dziaug ziuri ramus juok klaus ziov bega zaidz miega voliojasi letena guli'.split(),'c':'sedi kair nug des 34 ziuri murkia juok miega voliojasi lizo eina selina razosi'.split()}
O='/home/claude/mp/img/';J=[];nm=[]
for k in 'dc':
    for n in N[k]: J.append({**B,**D[n],'k':k});nm.append(f'{k}-{n}')
al=[]
for q in range(0,len(J),6):
    shot(J[q:q+6],'/tmp/sp.png',620,3,alpha=True);im=Image.open('/tmp/sp.png').convert('RGBA')
    for i,n in enumerate(nm[q:q+6]):
        c=im.crop((i%3*620,i//3*620,i%3*620+620,i//3*620+620));bb=c.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox();c=c.crop(bb);c.thumbnail((520,520),Image.LANCZOS);c.save(O+n+'.webp',quality=86,method=6);al.append(c)
s=Image.new('RGB',(8*200,4*200),'#5a2a86')
for i,c in enumerate(al): c=c.copy();c.thumbnail((190,190));s.paste(c,(i%8*200+5,i//8*200+5),c)
s.save('/tmp/spr.png')

import json
ST={'d-eiti':('d','walk',.7917,16,dict(ry=PI/2-.22,s=.5,cy=.3,cx=.0)),'d-begti':('d','run',.5,12,dict(ry=PI/2-.22,s=.5,cy=.3)),'d-stoveti':('d','idle',2,16,dict(ry=.35,s=.44,cy=.32)),'d-sedeti':('d','sit',2,16,dict(ry=.3,s=.42,cy=.31)),'d-miegoti':('d','sleep',3,16,dict(ry=.15,s=.46,cy=.24,up=.05)),'d-sokti':('d','jump',1.3333,16,dict(ry=.2,s=.56,cy=.42)),'d-loti':('d','call',1.5833,16,dict(ry=.25,s=.44,cy=.32)),
'c-eiti':('c','walk',.7917,16,dict(ry=PI/2-.22,s=.46,cy=.28)),'c-stoveti':('c','idle_alt',2.375,16,dict(ry=-.3,s=.42,cy=.32)),'c-sedeti':('c','sit',2,16,dict(ry=-.3,s=.4,cy=.31)),'c-miegoti':('c','sleep',3,16,dict(ry=-.35,s=.44,cy=.24,up=.05)),'c-sokti':('c','jump',1.3333,16,dict(ry=-.2,s=.56,cy=.42)),'c-loti':('c','call',1.5833,16,dict(ry=-.25,s=.44,cy=.32))}
inf={}
for n,(k,a,T,N_,o) in ST.items():
    shot([dict(k=k,a=a,t=T*i/N_,**o) for i in range(N_)],'/tmp/st.png',230,4,alpha=True);im=Image.open('/tmp/st.png').convert('RGBA');F=[im.crop((i%4*230,i//4*230,i%4*230+230,i//4*230+230)) for i in range(N_)]
    u=[f.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox() for f in F];x0,y0,x1,y1=min(b[0] for b in u),min(b[1] for b in u),max(b[2] for b in u),max(b[3] for b in u);w,h=x1-x0,y1-y0;s_=Image.new('RGBA',(w*N_,h));[s_.paste(f.crop((x0,y0,x1,y1)),(i*w,0)) for i,f in enumerate(F)];s_.save(O+'3d/'+n+'.webp',quality=80,method=6);inf[n]=[w,h,N_,round(T,2),round(o['s']*2/230,5)]
json.dump(inf,open('strips.json','w'));print('STRIPS',json.dumps(inf))
