"""20 pasakiškų gėlių, daigai, pumpurai, hortenzijos ir levandos. UV.u = 2*langelis + u (žr. ziedai.py), stiebai u=-1; spalva = šešėliavimas."""
from glb import *
from scipy.spatial.transform import Rotation as Ro
r=np.random.default_rng(5);S2L=lambda c:np.where((c:=np.array(c,float)/255)<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def H(h): h=h.lstrip('#');return S2L([int(h[i:i+2],16) for i in(0,2,4)])
I0=Ro.identity();E=Ro.from_euler;PI=np.pi;GA=2.39996
LEAF,STRAP,HORT,PEARL,LIP,DISK,FERN,SEP=20,21,22,23,24,25,26,27
class M:
    def __init__(s): s.P=[];s.F=[];s.C=[];s.U=[];s.n=0
    def add(s,P,F,C,U): s.P.append(P);s.F.append(F+s.n);s.C.append(np.broadcast_to(C,(len(P),3)));s.U.append(U);s.n+=len(P)
    def petal(s,L,wd,cell,at=(0,0,0),yaw=0,tilt=.6,curl=.8,cup=.25,ruf=0,pk=.58,tip=.5,q=2.,base=.25,crease=0,twist=0,nu=5,nv=7,ao=.55,tint=1.,R0=I0,roll=0,lob=0,cp=1.6):
        """pk – plačiausia vieta, tip .5 apvalus … 1 smailas, lob – įkirptas galas"""
        v=1-(1-np.linspace(0,1,nv))**1.3;u=np.linspace(-1,1,nu);t=np.clip((v-pk)/(1-pk),0,1);w=np.where(v<pk,base+(1-base)*np.sin(PI/2*np.clip(v/pk,0,1))**.95,np.clip(1-t**q,0,1)**tip);w[-1]=max(w[-1],.52 if tip<.6 else .03)
        an=tilt+curl*v**cp;ds=np.diff(v)*L;y=np.r_[0,np.cumsum(np.cos((an[1:]+an[:-1])/2)*ds)];z=np.r_[0,np.cumsum(np.sin((an[1:]+an[:-1])/2)*ds)];ph=r.uniform(0,6);X=np.zeros((nv,nu,3))
        for i in range(nv):
            W_=wd*w[i];n=np.array([0,np.sin(an[i]),-np.cos(an[i])]);d=np.array([0,np.cos(an[i]),np.sin(an[i])]);k=cup*u**2*W_*1.3*(1-.3*v[i])+ruf*L*np.sin(u*4.6+ph+v[i]*3.2)*np.abs(u)**1.2*v[i]**1.5-crease*W_*(1-np.abs(u))**2
            ext=-(.17*L*np.abs(u)**2.1*t[i]**1.6 if tip<.6 else 0)+(0 if not lob else lob*L*(np.sin(PI*np.abs(u))-.55*(1-np.abs(u)))*max(0,(v[i]-.72)/.28)**1.5)
            tw=twist*v[i];ux=np.c_[np.cos(tw)*u*W_,0*u,0*u]+np.outer(np.sin(tw)*u*W_,n);X[i]=ux+np.array([0,y[i],z[i]])+np.outer(k,n)+np.outer(np.broadcast_to(ext,u.shape),d)
        k=np.arange(nv-1)[:,None]*nu+np.arange(nu-1)[None];F=np.concatenate([np.stack([k,k+1,k+nu+1],-1).reshape(-1,3),np.stack([k,k+nu+1,k+nu],-1).reshape(-1,3)])
        vv=np.repeat(v,nu)[:,None];uu=np.tile(u,nv);C=(ao+(1-ao)*np.clip(vv*1.5,0,1)**.8)*np.asarray(tint)*r.uniform(.94,1.04)*np.ones(3);Q=R0*E('y',yaw)*E('z',roll)
        s.add(Q.apply(X.reshape(-1,3))+at,F,C,np.c_[cell*2+.015+.97*(uu*.5+.5),np.clip(vv[:,0],.01,.99)])
    def tube(s,p,rad,c0,c1,seg=6,cell=None):
        p=np.array(p,float);t=np.linspace(0,1,len(p));T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a_=np.cross(T,[.3,.1,1]);a_/=np.linalg.norm(a_,axis=1,keepdims=True)+1e-9;b=np.cross(T,a_);sg=seg+(cell is not None);g=np.arange(sg)/seg*2*PI;rad=np.broadcast_to(rad,(len(p),))
        P=(p[:,None]+rad[:,None,None]*(np.cos(g)[None,:,None]*a_[:,None]+np.sin(g)[None,:,None]*b[:,None])).reshape(-1,3);F=[]
        for i in range(len(p)-1):
            for j in range(seg): k=j+1 if cell is not None else (j+1)%seg;F+=[[i*sg+j,(i+1)*sg+j,i*sg+k],[i*sg+k,(i+1)*sg+j,(i+1)*sg+k]]
        tt=np.repeat(t,sg)[:,None];s.add(P,np.array(F),np.asarray(c0)*(1-tt)+np.asarray(c1)*tt,np.c_[np.full(len(P),-1.) if cell is None else cell*2+.015+.97*np.tile(np.arange(sg)/seg,len(p)),np.clip(tt[:,0],.01,.99)])
    def ball(s,c,rd,col,sq=1.,nu=8,nv=5,R0=I0,cell=None):
        a=np.linspace(0,PI,nv);p=np.array([R0.apply([0,-np.cos(x)*rd*sq,0]) for x in a])+c;s.tube(p,np.maximum(np.sin(a)*rd,1e-4),np.asarray(col)*.65,np.asarray(col)*1.15,nu,cell)
    def stamens(s,at,n,L,col,tip,spread=.35,R0=I0,rd=.0026,sz=2.6):
        for i in range(n): a=i/n*2*PI+r.uniform(-.25,.25);k=spread*r.uniform(.7,1.2);d=R0.apply(np.array([np.sin(a)*k,1,np.cos(a)*k])/np.hypot(1,k));p=np.array([np.array(at)+d*L*r.uniform(.85,1.1)*q for q in(0,.5,1)]);s.tube(p,rd,col,col,3);s.ball(p[-1],rd*sz,tip,1.5,5,4,R0)
G0,G1=H('#1f6a38'),H('#5cb858')
def stem(m,to,frm=(0,0,0),rd=.009,bow=.25,seg=7,c0=G0,c1=G1,n=9):
    """lenktas stiebas; grąžina galo tašką ir kryptį"""
    a=np.array(frm,float);b=np.array(to,float);t=np.linspace(0,1,n)[:,None];c=np.array([a[0]+(b[0]-a[0])*bow,a[1]+(b[1]-a[1])*.62,a[2]+(b[2]-a[2])*bow]);p=(1-t)**2*a+2*t*(1-t)*c+t*t*b;m.tube(p,rd*(1.2-.45*t[:,0]),c0,c1,seg);d=p[-1]-p[-2];return p[-1],d/np.linalg.norm(d),p
def look(d,k=1.): d=np.array(d,float)*[k,1,k];d/=np.linalg.norm(d);return Ro.align_vectors([d],[[0,1,0]])[0]
def skirt(m,n,L,w,cell=LEAF,tilt=.75,curl=.9,h=.0,rr=.02,nu=5,nv=7,**k): # pamatinė lapų kupeta
    for i in range(n):
        a=i*GA+.3;t=i/max(n-1,1);o=dict(cup=-.25,crease=.28,pk=.45,tip=1.,q=1.7,base=.16,ao=.5,cp=1.3);o.update(k);m.petal(L*(1.05-.35*t)*r.uniform(.9,1.1),w*(1.05-.3*t),cell,at=[np.sin(a)*rr,h+.03*t,np.cos(a)*rr],yaw=a,tilt=tilt*(1.15-.75*t),curl=curl*r.uniform(.8,1.15),nu=nu,nv=nv,**o)
def sleaf(m,p,ks,L,w,cell=LEAF,tilt=.65,**k):
    for i,q in enumerate(ks): j=int(q*(len(p)-1));o=dict(curl=1.,cup=-.25,crease=.25,pk=.42,tip=1.,q=1.7,base=.14,nu=5,nv=6,ao=.6,cp=1.3);o.update(k);m.petal(L*(1.1-.5*q),w*(1.1-.4*q),cell,at=p[j],yaw=i*GA+p[j][0]*40+1,tilt=tilt,**o)
def sep(m,at,R0,n=5,L=.05,w=.016,tilt=1.0,curl=.9): 
    for i in range(n): m.petal(L,w,SEP,at=at,yaw=i/n*2*PI,tilt=tilt,curl=curl,nu=3,nv=4,pk=.35,tip=1.,q=1.6,R0=R0)
B={};FN={};HD={};FR={19:.15,3:.1,9:.12,17:0,13:.5,14:.45,10:.35}
def plant(k,heads,fn,leaves,rd=.009,bow=.25,sl=None,**sk):
    m=B['f%d'%k]=M();FN[k]=fn;HD[k]=heads[0]
    for j,(x,y,z,s) in enumerate(heads): p,d,c=stem(m,(x,y,z),(x*.12,0,z*.12),rd*(.75+.25*s),bow);R0=E('x',FR.get(k,.42) if j==0 else FR.get(k,.42)*.75)*look(d,1.3);sleaf(m,c,*(sl or ((.35,.55,.72)[:3 if j==0 else 2],.15,.036)));fn(m,p,R0,s,j>0)
    leaves(m);return m
def q_(a,b): return lambda lo:b if lo else a
# 0 lelija
def f(m,p,R0,s,lo):
    for i in range(6): o=i%2;m.petal(.185*s,(.046 if o else .035)*s,0,at=p,yaw=i*PI/3,tilt=.55,curl=1.55,cup=.35,crease=.22,ruf=.018,pk=.5,tip=.9,q=1.8,nu=7,nv=8 if lo else 11,R0=R0,cp=1.5)
    m.stamens(p,6,.115*s,H('#d6f5a8'),H('#a8400c'),.34,R0,.0026,3.2);m.stamens(p,1,.14*s,H('#d6f5a8'),H('#e85a9a'),.05,R0,.0034,2.4)
plant(0,[(.01,.56,.02,1),(.115,.43,.07,.78),(-.10,.47,.05,.82)],f,lambda m:skirt(m,9,.25,.020,STRAP,.5,1.1,crease=.1),sl=((.3,.45,.6,.75),.11,.014,STRAP))
# 1 kamelija
def f(m,p,R0,s,lo):
    W=5 if lo else 6
    for w in range(W):
        t=w/(W-1);n=5 if w<2 else 6
        for i in range(n): m.petal((.040+.072*t)*s,(.026+.034*t)*s,1,at=p+R0.apply([0,.016*(1-t)*s,0]),yaw=i/n*2*PI+w*.55,tilt=.10+1.08*t,curl=.05+.45*t,cup=.62-.3*t,pk=.62,tip=.42,q=2.4,nu=7 if w>W-3 and not lo else 5,nv=7,ao=.34+.36*t,R0=R0,lob=.05*t)
    sep(m,p,R0)
plant(1,[(.0,.47,.03,1.05),(.13,.36,.05,.8),(-.12,.38,.0,.82)],f,lambda m:skirt(m,10,.17,.047),sl=((.35,.5,.65,.8),.12,.036))
# 2 ir 8 rožės
def rose(c,N,ruf):
    def f(m,p,R0,s,lo):
        n_=int(N*.62) if lo else N
        for i in range(n_): t=i/(n_-1);m.petal((.060+.052*t**.9)*s,(.024+.040*t)*s,c,at=p+R0.apply([0,.012*(1-t)*s,0]),yaw=i*GA,tilt=.02+.98*t**1.55,curl=.05+1.15*t**1.5,cup=.95-.55*t,ruf=ruf*t,pk=.60,tip=.45,q=2.3,nu=7 if t>.45 and not lo else 5,nv=7,ao=.30+.34*t,R0=R0,cp=2.4)
        sep(m,p,R0,5,.07,.013,1.2,1.1)
    return f
rl=((.3,.45,.6,.74,.86),.105,.030)
plant(2,[(.0,.52,.02,1.05),(.12,.40,.06,.8),(-.11,.43,.04,.84)],rose(2,30,.012),lambda m:skirt(m,9,.15,.040),sl=rl)
plant(8,[(.01,.50,.02,1.1),(.12,.37,.05,.82),(-.12,.41,.03,.84)],rose(8,32,.022),lambda m:skirt(m,9,.15,.040),sl=rl)
# 3 žibutė
def f(m,p,R0,s,lo):
    R1=R0*E('x',.75)
    for i,(y,L,w) in enumerate(((0,.082,.040),(1.16,.074,.034),(-1.16,.074,.034),(2.62,.082,.039),(-2.62,.082,.039))): m.petal(L*s,w*s,3,at=p,yaw=y,tilt=1.2,curl=.5,cup=.12,ruf=.03,pk=.66,tip=.42,q=3.,nu=7,nv=8,R0=R1)
    m.ball(p+R1.apply([0,.006,0]),.0095*s,H('#ffb81c'),.9,7,5)
plant(3,[(np.sin(a)*k,y,np.cos(a)*k,s) for a,k,y,s in((.2,.02,.36,1.15),(1.4,.10,.30,1.05),(2.7,.09,.29,1),(4.0,.11,.31,1.05),(5.2,.10,.28,1),(.6,.15,.22,.95),(3.3,.16,.21,.95))],f,lambda m:skirt(m,16,.17,.052,LEAF,.9,.7,pk=.5,tip=.7,q=2.,rr=.03),rd=.006,bow=.15,sl=((),.1,.03))
# 4 bijūnas
def f(m,p,R0,s,lo):
    N=34 if lo else 56
    for i in range(N): t=i/(N-1);m.petal((.048+.078*t**.8)*s,(.017+.042*t)*s,4,at=p+R0.apply([0,.026*(1-t)*s,0]),yaw=i*GA,tilt=.03+1.25*t**1.4,curl=.05+.45*t,cup=.75-.45*t,ruf=.05,pk=.66,tip=.42,q=2.5,nu=7 if t>.6 and not lo else 5,nv=6 if t>.6 else 5,ao=.36+.34*t,R0=R0,lob=.07)
    sep(m,p,R0,5,.06,.018)
plant(4,[(.0,.48,.03,1.15),(.13,.36,.03,.84)],f,lambda m:skirt(m,13,.21,.036,LEAF,.8,.9),rd=.010)
# 5 magnolija
def f(m,p,R0,s,lo):
    for w,(n,t_,c) in enumerate(((3,.05,.18),(3,.30,.35),(4,.68,.62))):
        for i in range(n): m.petal((.145-.004*w)*s,.050*s,5,at=p,yaw=i/n*2*PI+w*.5,tilt=t_,curl=c,cup=.72-.1*w,pk=.58,tip=.5,q=2.2,nu=7,nv=8,R0=R0)
    m.ball(p+R0.apply([0,.022,0]),.014*s,H('#d8e88a'),1.9,7,6,R0)
wd=dict(c0=H('#4a3626'),c1=H('#7a6a48'))
m=B['f5']=M()
for x,y,z,s,fr in((.02,.56,.02,1.05,(0,0,0)),(.15,.42,.05,.85,(.01,.20,.005)),(-.13,.46,.03,.88,(-.005,.16,.0)),(.02,.34,.15,.75,(0,.14,.01))):
    p,d,c=stem(m,(x,y,z),fr,.010,.45,7,**wd);R0=look(d);f(m,p,R0,s,0);sleaf(m,c,(.45,.62,.8),.11,.034);sep(m,p,R0,3,.04,.016)
skirt(m,7,.16,.05)
# 6 jurginas
def f(m,p,R0,s,lo):
    W=6 if lo else 8
    for w in range(W):
        t=w/(W-1);n=7+int(11*t)
        for i in range(n): m.petal((.030+.090*t)*s,(.010+.011*t)*s,6,at=p+R0.apply([0,.030*(1-t)*s,0]),yaw=(i+.5*(w%2))/n*2*PI,tilt=.05+1.42*t,curl=.02+.2*t,cup=1.25,pk=.5,tip=.7,q=1.9,nu=3,nv=5,ao=.35+.35*t,R0=R0)
    sep(m,p,R0,6,.05,.017)
plant(6,[(.0,.52,.03,1.15),(.13,.39,.05,.84),(-.12,.42,.02,.84)],f,lambda m:skirt(m,11,.19,.045),sl=((.35,.55,.72),.13,.036))
# 7 orchidėja
m=B['f7']=M()
for sx,hh in((1,.58),(-1,.48)):
    t=np.linspace(0,1,14);p=np.c_[sx*.17*t**2.1,hh*np.sin(t*1.85)/np.sin(1.571),.05*t+.02*np.sin(t*3)];m.tube(p,.0062,H('#3a6a34'),H('#7fb060'),6)
    for j,k in enumerate((6,8,10,12) if sx>0 else (7,9,11)):
        s=1.05-.09*j;q=p[k]+[sx*.01*(-1)**j,-.012,.042];m.tube([p[k],(p[k]+q)/2+[0,.008,0],q],.003,H('#6a9a4a'),H('#b890b0'),4);R0=E('xyz',[1.3,sx*(-.25+.16*j),.1*(-1)**j])
        for yw,L,w in((0,.066,.024),(2.2,.062,.022),(-2.2,.062,.022),(1.12,.070,.046),(-1.12,.070,.046)): m.petal(L*s,w*s,7,at=q,yaw=yw+PI,tilt=1.35,curl=.25,cup=.15,ruf=.02,pk=.6,tip=.48,q=2.2,nu=5,nv=7,R0=R0)
        m.petal(.042*s,.019*s,LIP,at=q,yaw=0,tilt=.7,curl=1.5,cup=.9,pk=.6,tip=.5,nu=5,nv=6,R0=R0);m.ball(q+R0.apply([0,.010,0]),.0065*s,H('#fff0c0'),1.2,6,5,R0)
    for e,k in enumerate((13,)): m.ball(p[k]+[sx*.006,-.008,.0],.010,H('#d890d0'),1.3,7,5)
skirt(m,7,.24,.043,LEAF,.95,.75,pk=.55,tip=.6,q=2.2)
# 9 tulpė
def f(m,p,R0,s,lo):
    for w in range(2):
        for i in range(3): m.petal(.128*s,.052*s,9,at=p,yaw=i*2.094+w*1.047,tilt=.50-.07*w,curl=-.52+.13*w,cup=.72,pk=.52,tip=.62,q=2.1,nu=7,nv=9,R0=R0,cp=.9,base=.45)
    m.stamens(p,6,.045*s,H('#f0f0a0'),H('#2a1230'),.28,R0,.003)
plant(9,[(.0,.50,.02,1.1),(.10,.41,.07,.95),(-.10,.43,.05,.98),(.03,.36,-.09,.9)],f,lambda m:skirt(m,10,.34,.034,STRAP,.22,.75,cup=.55,crease=0),rd=.0095,bow=.5,sl=((),.1,.02))
# 10 plukė
def f(m,p,R0,s,lo):
    for w in range(2):
        for i in range(6 if w else 7): m.petal((.108-.014*w)*s,(.038-.003*w)*s,10,at=p+R0.apply([0,.005*w,0]),yaw=i/(6+(1-w))*2*PI+w*.5,tilt=.98-.15*w,curl=.25,cup=.3,ruf=.018,pk=.66,tip=.42,q=3.,nu=7 if not w else 5,nv=8 if not w else 6,R0=R0)
    m.ball(p+R0.apply([0,.010,0]),.017*s,H('#15103c'),.8,8,5,R0);m.stamens(p+R0.apply([0,.008,0]),15,.032*s,H('#2a1c70'),H('#0e0830'),1.2,R0,.0016,2.4)
plant(10,[(.0,.46,.02,1.1),(.12,.36,.05,.95),(-.11,.39,.03,.95),(.0,.30,.14,.85)],f,lambda m:skirt(m,16,.17,.022,FERN,.75,.9),rd=.0062,sl=((.72,.72,.72),.07,.014,FERN))
# 11 amarilis
m=B['f11']=M();p,d,c=stem(m,(.0,.53,.0),rd=.014,bow=.5,c1=H('#7fc060'))
for j in range(4):
    a=j*PI/2+.35;q=p+[np.sin(a)*.045,.012+.01*(j%2),np.cos(a)*.045];m.tube([p,(p+q)/2+[0,.012,0],q],.006,H('#4a9a4a'),H('#8fc060'),5);R0=E('y',a)*E('x',1.05+.15*(j%2))
    for i in range(6): m.petal(.132,.036 if i%2 else .029,11,at=q,yaw=i*PI/3,tilt=.45,curl=1.05,cup=.3,crease=.15,ruf=.012,pk=.52,tip=.85,q=1.9,nu=5,nv=8,R0=R0)
    m.stamens(q,6,.085,H('#ffd8c8'),H('#ffcf3a'),.2,R0,.0022,2.8)
skirt(m,9,.34,.026,STRAP,.38,1.1,cup=.3,crease=0)
# 12 mėnulio varpelis
def bell(m,c,q,R1,s,nu=5,nv=8):
    for i in range(6): m.petal(.080*s,.026*s,c,at=q,yaw=i*PI/3,tilt=.72,curl=.55,cup=.55,pk=.55,tip=.75,q=1.8,nu=nu,nv=nv,R0=R1,cp=5.,base=.75,ao=.8)
    m.stamens(q,3,.062*s,H('#e8fbff'),H('#fff6b0'),.1,R1,.0022,3.4)
m=B['f12']=M()
for a,hh,n in((.5,.56,5),(2.7,.46,4),(4.6,.40,3)):
    t=np.linspace(0,1,14);dx,dz=np.sin(a),np.cos(a);k=.20*t**2.3;p=np.c_[dx*(k+.01),hh*np.sin(t*1.95),dz*(k+.01)];m.tube(p,.0068*(1.15-.5*t),H('#23605a'),H('#6fb8a8'),6);ds=(13,11,9,7,5)[:n]
    for j,i in enumerate(ds):
        s=.72+.13*j;sd=(-1)**j;q=p[i]+np.array([dz*sd*.022,-.030,-dx*sd*.022]);m.tube([p[i],(p[i]+q)/2+[0,.010,0],q],.0026,H('#4a9a8a'),H('#9fd8e8'),4);bell(m,12,q,E('x',PI)*E('y',j*.5)*E('z',.12*sd),s);sep(m,q,E('x',PI),5,.018,.006,.9,.6)
skirt(m,10,.27,.032,STRAP,.45,1.0,cup=.4,crease=0,tint=(.75,.95,1.15))
# 13 žvaigždžių lelija
def f(m,p,R0,s,lo):
    for w in range(2):
        for i in range(5): m.petal((.150-.035*w)*s,(.040-.010*w)*s,13,at=p+R0.apply([0,.006*w,0]),yaw=i*2*PI/5+w*PI/5,tilt=1.02-.38*w,curl=.55-.1*w,cup=.35,crease=.30,pk=.38,tip=1.,q=1.25,nu=7,nv=10,R0=R0,base=.45)
    m.stamens(p,9,.060*s,H('#a8f4ff'),H('#fff3a0'),.45,R0,.0022,3.2);m.ball(p+R0.apply([0,.012,0]),.011*s,H('#d8fbff'),1.,7,5)
plant(13,[(.0,.53,.03,1.1),(.13,.40,.05,.84),(-.12,.44,.02,.86)],f,lambda m:skirt(m,10,.25,.022,STRAP,.5,1.05,crease=.1,tint=(.7,.9,1.25)),sl=((.35,.5,.65,.8),.10,.015,STRAP))
# 14 vaivorykštės ramunė
def disk(m,p,R0,rd,h):
    k=np.array([p+R0.apply([0,h*np.sqrt(max(0,1-x*x)),0]) for x in(.02,.3,.55,.78,.93,1)]);T=np.array([.02,.3,.55,.78,.93,1]);m.tube(k,T*rd,[1,1,1],[1,1,1],14,DISK)
def f(m,p,R0,s,lo):
    for w in range(2):
        n=13
        for i in range(n): m.petal((.108-.022*w)*s*r.uniform(.95,1.04),.0165*s,14,at=p+R0.apply([0,.004*w,0]),yaw=(i+.5*w)/n*2*PI,tilt=1.28-.30*w,curl=.22,cup=.35,crease=.2,pk=.66,tip=.5,q=2.4,nu=5,nv=7,R0=R0,lob=.05)
    disk(m,p,R0,.027*s,.018*s);sep(m,p,R0,7,.035,.009,1.35,.2)
plant(14,[(.0,.50,.03,1.15),(.12,.40,.06,.92),(-.12,.43,.03,.95),(.02,.32,.14,.8)],f,lambda m:skirt(m,13,.18,.026,FERN,.75,.8),rd=.007,sl=((.3,.5,.68),.09,.016,FERN))
# 15 paparčio žiedas
def fern(m,L,a,tilt,curl,n=11,w=.060,h=0):
    t=np.linspace(0,1,n+1);an=tilt+curl*t**1.3;y=np.r_[0,np.cumsum(np.cos(an[1:])*L/n)];z=np.r_[0,np.cumsum(np.sin(an[1:])*L/n)];R1=E('y',a);p=R1.apply(np.c_[0*y,y+h,z+.012]);m.tube(p,.0042*(1.1-.8*t),H('#2a5a34'),H('#86c860'),4)
    for i in range(1,n+1):
        W_=w*np.sin(PI*(.12+.86*t[i]**.75))**.8+.008
        for sd in(-1,1): m.petal(W_,.0135*(1.1-.5*t[i]),FERN,at=p[i],yaw=0,tilt=.25,curl=.5,cup=-.3,pk=.35,tip=.9,q=1.5,nu=3,nv=4,ao=.7,R0=R1*E('x',an[i])*E('z',-sd*1.15))
m=B['f15']=M()
for i in range(9): fern(m,.36-.05*(i%3),i*GA,.35+.12*(i%3),1.25,10 if i%3 else 12)
p,d,c=stem(m,(.0,.50,.02),rd=.009,bow=.6,c0=H('#3a6a30'),c1=H('#d8a040'));R0=E('x',.3)*look(d)
for w,(n,L,t_,cu) in enumerate(((5,.105,.12,.3),(6,.150,.42,.75),(7,.180,.85,1.0))):
    for i in range(n): m.petal(L,.038+.004*w,15,at=p,yaw=i/n*2*PI+w*.45,tilt=t_,curl=cu,cup=.45,ruf=.035,pk=.48,tip=.95,q=1.5,nu=5,nv=9,twist=.35,R0=R0,ao=.9)
m.stamens(p,11,.130,H('#ffe88a'),H('#ffd24a')*1.3,.30,R0,.0022,3.4)
for a in(1.2,3.4,5.3): q=np.array([np.sin(a)*.10,.30,np.cos(a)*.10]);p_,d_,_=stem(m,q,rd=.005,bow=.3);[m.petal(.048,.015,15,at=p_,yaw=i*PI/2+w*.78,tilt=.12,curl=-.1,cup=.7,pk=.5,tip=.9,q=1.6,nu=3,nv=5,R0=look(d_),ao=.9) for w in(0,1) for i in range(4)];sep(m,p_,look(d_),4,.026,.009,.4,.2)
# 16 krištolo rožė
def f(m,p,R0,s,lo):
    n_=16 if lo else 26
    for i in range(n_): t=i/(n_-1);m.petal((.060+.062*t**.9)*s,(.022+.034*t)*s,16,at=p+R0.apply([0,.014*(1-t)*s,0]),yaw=i*GA,tilt=.04+1.0*t**1.3,curl=.1+.55*t,cup=.5-.2*t,crease=.35,pk=.5,tip=.95,q=1.35,nu=5,nv=6,ao=.62+.25*t,R0=R0)
    sep(m,p,R0,5,.07,.013,1.2,1.)
plant(16,[(.0,.51,.02,1.1),(.12,.39,.05,.84),(-.12,.42,.03,.86)],f,lambda m:skirt(m,9,.15,.040,tint=(.75,1.,1.3)),sl=((.3,.45,.6,.74,.86),.105,.030,LEAF,.65))
# 17 fėjų pūkas
def f(m,p,R0,s,lo):
    N=34 if lo else 58;m.ball(p,.014*s,H('#c8b070'),1.,7,5)
    for i in range(N):
        y=1-1.72*(i+.5)/N;q=np.sqrt(max(0,1-y*y));d=np.array([q*np.cos(i*GA),y,q*np.sin(i*GA)]);R1=look(d);e=p+d*.082*s;m.tube([p+d*.012*s,e],.0009,H('#d8c8b0'),H('#ffffff'),3);m.petal(.008*s,.0028*s,DISK,at=p+d*.012*s,nu=3,nv=3,R0=R1,tilt=0,curl=0)
        for k in range(5): m.petal(.030*s,.0052*s,17,at=e,yaw=k*2*PI/5,tilt=.98,curl=.25,cup=.2,pk=.72,tip=.6,nu=3,nv=3,R0=R1,ao=1.,base=.1)
plant(17,[(.0,.50,.02,1.15),(.13,.38,.05,.9),(-.11,.42,.04,.95)],f,lambda m:skirt(m,14,.21,.026,LEAF,.95,.55,ruf=.05,pk=.68,tip=.8),rd=.0056,sl=((),.1,.02))
# 18 širduolė
def heart(m,c,q,R1,s):
    for sd in(-1,1):
        for fc in(0,PI): m.petal(.060*s,.026*s,c,at=q+R1.apply([0,.0,0]),yaw=fc,tilt=.32,curl=-.85,cup=-.35,pk=.34,tip=.95,q=1.5,base=.62,nu=5,nv=7,R0=R1*E('z',sd*.36),ao=.85,cp=.8)
    m.petal(.030*s,.008*s,PEARL,at=q+R1.apply([0,.046*s,0]),tilt=.1,curl=.5,nu=3,nv=4,R0=R1,ao=1.,pk=.4);m.petal(.030*s,.008*s,PEARL,at=q+R1.apply([0,.046*s,0]),yaw=PI,tilt=.1,curl=.5,nu=3,nv=4,R0=R1,ao=1.,pk=.4)
m=B['f18']=M()
for a,hh,n in((.9,.52,6),(3.1,.46,5),(5.1,.40,4)):
    t=np.linspace(0,1,16);dx,dz=np.sin(a),np.cos(a);k=.26*t**1.9;p=np.c_[dx*k,hh*np.sin(t*2.0),dz*k];m.tube(p,.0062*(1.15-.6*t),H('#7a3a44'),H('#c86a80'),6)
    for j in range(n): i=15-j*2;s=.62+.12*j;q=p[i]+[0,-.026-.004*j,0];m.tube([p[i],q],.0018,H('#b85a70'),H('#e88aa8'),3);heart(m,18,q,E('y',a)*E('x',PI),s)
skirt(m,15,.20,.038,LEAF,.7,.9)
# 19 auksinė saulėgrąža
def f(m,p,R0,s,lo):
    R1=R0*E('x',.55)
    for w in range(2):
        n=17
        for i in range(n): m.petal((.108-.016*w)*s*r.uniform(.92,1.06),.0185*s,19,at=p+R1.apply([0,.004*w,0]),yaw=(i+.5*w)/n*2*PI,tilt=1.30-.28*w,curl=.25,cup=.3,crease=.3,pk=.45,tip=.95,q=1.6,nu=5,nv=7,R0=R1,twist=.15)
    disk(m,p+R1.apply([0,.002,0]),R1,.046*s,.018*s);sep(m,p,R1,11,.055,.013,1.45,.1)
plant(19,[(.0,.58,.03,1.15),(.13,.42,.05,.78),(-.13,.46,.02,.8)],f,lambda m:skirt(m,8,.18,.058,LEAF,.85,.8,pk=.38),rd=.011,sl=((.32,.5,.66,.82),.15,.050))
# mažos laukinės gėlytės aplink sodą: vienas žiedas, mažai trikampių
for k,hh,sc in((3,.26,1.),(10,.34,.95),(14,.38,.95),(13,.40,.85),(16,.36,.8)):
    m=B['m%d'%k]=M();p,d,c=stem(m,(.02,hh,.02),rd=.0062,bow=.3,seg=5,n=6);FN[k](m,p,look(d,1.5),sc,True);skirt(m,5,.15,.030,tilt=.8,nu=3,nv=5)
m=B['m12']=M();t=np.linspace(0,1,11);p=np.c_[.14*t**2.3,.42*np.sin(t*1.95),.0*t];m.tube(p,.0062*(1.15-.5*t),H('#23605a'),H('#6fb8a8'),5)
for j,i in enumerate((10,8,6)): q=p[i]+[0,-.03,.012*(-1)**j];m.tube([p[i],q],.0026,H('#4a9a8a'),H('#9fd8e8'),3);bell(m,12,q,E('x',PI),.8+.1*j,3,6)
skirt(m,5,.20,.026,STRAP,.5,1.0,nu=3,nv=5,tint=(.75,.95,1.15))
# daigai: 0 – ką tik išlindęs, 1 – jaunas augalėlis (platus, juostinis, paparčio)
m=B['daigas']=M();m.tube([[0,0,0],[.004,.035,0],[0,.075,0]],[.0075,.0065,.006],H('#e8f0c8'),H('#8fd870'),7)
for i in range(2): m.petal(.078,.027,LEAF,at=[0,.072,0],yaw=i*PI,tilt=.72,curl=.75,cup=.3,crease=.1,pk=.56,tip=.5,nu=5,nv=7,ao=.85,base=.2,tint=(1.15,1.2,.95))
for i in range(2): m.petal(.040,.011,LEAF,at=[0,.073,0],yaw=i*PI+1.57,tilt=.18,curl=.35,cup=.3,pk=.5,tip=.8,nu=3,nv=5,ao=.95,tint=(1.3,1.35,1.))
def seed(nm,cell,L,w,**k):
    m=B[nm]=M();p,d,c=stem(m,(.004,.20,.0),rd=.0078,bow=.5,c1=H('#8fd870'))
    for j,y in enumerate((.03,.075,.12,.165)):
        for i in range(2 if j<3 else 3): m.petal(L*(1.1-.19*j),w*(1.1-.17*j),cell,at=[.002,y,0],yaw=i*PI*(1 if j<3 else .667)+j*1.57+.3,tilt=.95-.2*j,curl=.6,cup=-.1,crease=.22,nu=5,nv=7,ao=.7,**{**dict(pk=.45,tip=.85,q=1.8,base=.15),**k})
    for i in range(3): m.petal(.055,.012,cell,at=p,yaw=i*2.1,tilt=.12,curl=.2,cup=.4,nu=3,nv=5,ao=1.,tint=(1.25,1.3,1.),pk=.5,tip=.9)
seed('daigas1',LEAF,.15,.040)
m=B['daigas1b']=M()
for i in range(9): m.petal(.25-.014*i,.018,STRAP,at=[np.sin(i*GA)*.008,0,np.cos(i*GA)*.008],yaw=i*GA,tilt=.62-.055*i,curl=.85-.05*i,cup=.5,pk=.45,tip=.95,q=1.5,nu=5,nv=8,ao=.55,base=.4)
m=B['daigas1c']=M()
for i in range(6): fern(m,.22-.012*i,i*GA,.5-.05*i,1.0,8,.040)
q=[[0,0,0],[0,.11,0]]+[[.0,.125+.020*np.sin(a),.020*(1-np.cos(a))] for a in np.linspace(.4,4.6,9)];m.tube(q,np.linspace(.006,.003,len(q)),H('#4a7a34'),H('#b8e070'),6)
# pumpurai (langelis 0 pakeičiamas augalo spalva)
def bud(nm,lv,hs):
    m=B[nm]=M()
    for x,y,z,s in hs:
        p,d,c=stem(m,(x,y,z),(x*.1,0,z*.1),.008*(.7+.3*s),.3);R0=look(d,1.3);
        if lv is not STRAP: sleaf(m,c,(.35,.55,.75),.12,.030,FERN if lv==FERN else LEAF)
        for w in range(2):
            for i in range(4): m.petal(.085*s,.027*s,0,at=p,yaw=i*PI/2+w*.78,tilt=.34-.06*w,curl=-.52,cup=.75,pk=.46,tip=.8,q=1.8,nu=5,nv=7,R0=R0,cp=.9,ao=.75,base=.5,twist=.25)
        sep(m,p,R0,5,.055*s,.017*s,.50,-.25)
    skirt(m,9 if lv!=STRAP else 10,.17 if lv==LEAF else .27 if lv==STRAP else .19,.040 if lv==LEAF else .022,lv,.75 if lv!=STRAP else .45,.9)
T3=[(.0,.42,.02,1.1),(.10,.30,.05,.8),(-.09,.33,.03,.85)]
bud('pumpuras',LEAF,T3);bud('pumpurasb',STRAP,T3);bud('pumpurasc',FERN,T3)
def hydr(c0,c1):
    m=M()
    for i in range(26): a=i*2.4;k=np.sqrt(i/26)*.26;m.petal(.20,.060,LEAF,at=[np.sin(a)*k,.06+.22*r.uniform(.2,1),np.cos(a)*k],yaw=a,tilt=.75,curl=.8,cup=-.2,crease=.2,nu=3,nv=5,pk=.5,tip=.7,ao=.6)
    for j in range(8):
        a=j*GA;k=.30*np.sqrt((j+.3)/8);c=np.array([np.sin(a)*k,.50-.42*k**1.4*1.6+r.uniform(-.02,.02),np.cos(a)*k]);m.ball(c,.085,H('#6a4a9a'),.9,7,5)
        for i in range(20):
            y=1-1.6*(i+.5)/20;q=np.sqrt(max(0,1-y*y));th=i*2.4;n=np.array([q*np.cos(th),y,q*np.sin(th)]);R0=look(n);cc=np.array(c0)*(1-i/28)+np.array(c1)*(i/28)
            for g in range(4): m.petal(.054,.030,HORT,at=c+n*.095,yaw=g*1.571,tilt=1.25,curl=.2,cup=.2,nu=3,nv=3,pk=.6,tip=.45,R0=R0,tint=cc*1.1,ao=.8)
    return m
B['K_hortA']=hydr(H('#ff7ac0'),H('#ffc0e4'));B['K_hortB']=hydr(H('#7a8cff'),H('#d0b0ff'))
m=B['K_levanda']=M()
for i in range(24):
    a=i*2.4;k=.20*np.sqrt(i/24);d=np.array([np.sin(a),0,np.cos(a)]);h=.42+.14*r.uniform();b=d*k*.4;e=d*k*1.5+[0,h,0];m.tube([b,(b+e)/2+[0,.03,0],e],.004,H('#5a8a6a'),H('#8fb890'),3)
    for j in range(7): t=.62+.42*j/7;q=b*(1-t)+e*t;m.ball(q+r.uniform(-.004,.004,3),.0185*(1.25-.8*j/7),H('#8a5cf0') if j%2 else H('#b48cff'),1.2,4,3)
for i in range(26): m.petal(.24,.012,STRAP,yaw=i*2.4,tilt=.35+.4*r.uniform(),curl=.5,nu=3,nv=5,tint=(1.2,1.1,1.5),pk=.4,tip=.9)
import json
IC={k:[*HD[k][:3],.15] for k in HD};IC.update({5:[.02,.60,.02,.15],7:[.10,.50,.10,.19],11:[0,.58,.03,.17],12:[.10,.45,.08,.20],15:[0,.52,.04,.20],18:[.14,.40,.1,.20],17:[0,.5,.02,.13],3:[.03,.33,.06,.17],9:[0,.56,.02,.14],14:[0,.5,.03,.155]});json.dump(IC,open('/tmp/ic.json','w'))
w=W()
for n,m in B.items():
    P,F,C,U=np.concatenate(m.P),np.concatenate(m.F),np.concatenate(m.C),np.round(np.concatenate(m.U)*1024)/1024;w.mesh(n,P,F,UV=U,C=np.c_[np.clip(C*.72,0,1),np.ones(len(C))],mat='petal');print(n,len(F),'%.2f'%P[:,1].max(),end=' | ')
w.save('w/geles.glb')
