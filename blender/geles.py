"""12 sodo gėlių, hortenzija ir levanda: žiedlapiai su gysliukais (UV), švelniais perėjimais ir užlenktais kraštais."""
from glb import *
from scipy.spatial.transform import Rotation as Ro
r=np.random.default_rng(4);S2L=lambda c:np.where((c:=np.array(c,float)/255)<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def H(h): h=h.lstrip('#');return S2L([int(h[i:i+2],16) for i in(0,2,4)])
class M:
    def __init__(s): s.P=[];s.F=[];s.C=[];s.U=[];s.n=0
    def add(s,P,F,C,U): s.P.append(P);s.F.append(F+s.n);s.C.append(C);s.U.append(U);s.n+=len(P)
    def petal(s,L,wd,c0,c1,c2=None,at=(0,0,0),yaw=0,tilt=.6,curl=.8,cup=.25,ruf=0,tipn=0,sharp=1.,nu=5,nv=7,roll=0,wp=.62,sp=None,R0=None):
        """L ilgis, wd pusplotis, tilt 0=stačias..1.57=gulsčias, curl – papildomas linkis į galą"""
        v=np.linspace(0,1,nv);u=np.linspace(-1,1,nu);prof=np.sin(np.pi*np.clip(v**wp,0,1))**sharp*.92+.08*(1-v);prof[-1]=np.clip(.02+1.15*(1-sharp),.02,.55);an=tilt+curl*v**1.6;ds=L/(nv-1);y=np.r_[0,np.cumsum(np.cos((an[1:]+an[:-1])/2))*ds];z=np.r_[0,np.cumsum(np.sin((an[1:]+an[:-1])/2))*ds];X=np.zeros((nv,nu,3));ph=r.uniform(0,6)
        for i in range(nv):
            w=wd*prof[i];n=np.array([0,np.sin(an[i]),-np.cos(an[i])]);q=cup*(u**2)*w*1.3*(1-.35*v[i])+ruf*L*np.sin(u*4.2+ph+v[i]*3)*v[i]**2;ext=-tipn*L*np.abs(u)**1.5*(v[i]>.7)*(v[i]-.7)/.3+(.10*L*(1-np.abs(u))*(i==nv-1) if sharp>1 else 0);X[i]=np.c_[u*w,0*u+y[i]+ext*np.cos(an[i]),0*u+z[i]+ext*np.sin(an[i])]+n[None]*q[:,None]
        k=np.arange(nv-1)[:,None]*nu+np.arange(nu-1)[None];F=np.concatenate([np.stack([k,k+1,k+nu+1],-1).reshape(-1,3),np.stack([k,k+nu+1,k+nu],-1).reshape(-1,3)]);t=np.repeat(v,nu)[:,None];a=np.abs(np.tile(u,nv))[:,None];c0,c1=np.asarray(c0),np.asarray(c1);c2=c1 if c2 is None else np.asarray(c2);C=(c0*(1-t)+c1*t)*(1-a**3*.5*t)+c2*(a**3*.5*t);C=C*(.80+.26*t)
        if sp is not None: d=(np.sin(t*42)*np.sin(np.tile(u,nv)[:,None]*17)>.72)*(t>.15)*(t<.62);C=np.where(d,sp,C)
        Q=Ro.from_euler('y',yaw)*(Ro.from_euler('z',roll) if roll else Ro.identity())
        if R0 is not None: Q=R0*Q
        s.add(Q.apply(X.reshape(-1,3))+at,F,C*r.uniform(.94,1.05),np.c_[np.tile(u,nv)*.5+.5,t[:,0]])
    def tube(s,p,rad,c0,c1,seg=6):
        p=np.array(p,float);t=np.linspace(0,1,len(p));T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a_=np.cross(T,[.3,.1,1]);a_/=np.linalg.norm(a_,axis=1,keepdims=True)+1e-9;b=np.cross(T,a_);g=np.arange(seg)/seg*2*np.pi;rad=np.broadcast_to(rad,len(p));X=p[:,None]+a_[:,None]*np.cos(g)[None,:,None]*rad[:,None,None]+b[:,None]*np.sin(g)[None,:,None]*rad[:,None,None];n=len(p);k=np.arange(n-1)[:,None]*seg;j=np.arange(seg)[None];j2=(j+1)%seg;F=np.concatenate([np.stack([k+j,k+seg+j2,k+j2],-1).reshape(-1,3),np.stack([k+j,k+seg+j,k+seg+j2],-1).reshape(-1,3)]);C=np.repeat(np.asarray(c0)[None]*(1-t[:,None])+np.asarray(c1)*t[:,None],seg,0);s.add(X.reshape(-1,3),F,C,np.c_[np.full(n*seg,-1.),np.repeat(t,seg)])
    def ball(s,c,rd,col,sq=1.,nu=8,nv=5):
        a=np.linspace(0,np.pi,nv);p=np.array([[0,-np.cos(x)*rd*sq,0] for x in a])+c;s.tube(p,np.maximum(np.sin(a)*rd,1e-4),np.asarray(col)*.7,np.asarray(col)*1.15,nu)
    def stamens(s,at,n,L,col,tip,spread=.35,R0=None,rd=.003):
        for i in range(n): a=i/n*2*np.pi+r.uniform(-.2,.2);d=np.array([np.sin(a)*spread,1,np.cos(a)*spread]);d/=np.linalg.norm(d);d=R0.apply(d) if R0 is not None else d;p=np.array([np.array(at)+d*L*q for q in(0,.5,1)]);s.tube(p,rd,col,col,4);s.ball(p[-1],rd*2.8,tip,.9,5,4)
    def stem(s,h,bend=.03,rd=.011,lv=3,lw=.045,LL=.26,col='#2f8f4a',col2='#7fd06a'):
        t=np.linspace(0,1,8);p=np.c_[bend*np.sin(t*2.6),t*h,bend*.6*np.sin(t*2)];s.tube(p,rd*(1.15-.35*t),H('#2a7a42'),H('#6cc25c'))
        for i in range(lv): k=.10+.42*i/max(lv,1);s.petal(LL*r.uniform(.85,1.1),lw,H(col)*.75,H(col2),H('#b8f08a'),at=[np.interp(k,t,p[:,0]),k*h,np.interp(k,t,p[:,2])],yaw=i*2.4+.4,tilt=.35,curl=1.35,cup=-.35,nu=5,nv=8,sharp=1.15,wp=.75)
        return p[-1]
def sepals(m,at,n=5,L=.06,R0=None):
    for i in range(n): m.petal(L,.016,H('#3f9a50'),H('#8fd870'),at=at,yaw=i/n*6.283,tilt=.5,curl=.9,nu=3,nv=4,sharp=1.2,R0=R0)
def rose(m,at,k,c0,c1,c2,N=30,s=1.,ruf=.02,R0=None):
    for i in range(N): t=i/(N-1);m.petal((.075+.085*t**.8)*s,(.036+.052*t)*s,c0,c1,c2,at=np.array(at)+[0,.012*(1-t)*s,0],yaw=i*2.39996,tilt=.06+.95*t**1.5,curl=.15+1.05*t**1.3,cup=.75-.45*t,ruf=ruf*t,sharp=.72,nu=5,nv=6,wp=.55,tipn=.08*t,R0=R0)
B={}
m=B['f0']=M();p=m.stem(.52,lv=5,lw=.03,LL=.24)
for i in range(6): m.petal(.27,.062 if i%2 else .048,H('#ffe9a8'),H('#ff8fc6'),H('#fff0f8'),at=p,yaw=i*1.0472,tilt=.62,curl=1.55,cup=.4,ruf=.018,sharp=1.25,nu=7,nv=10,wp=.8,sp=H('#d02a7c'))
m.stamens(p,6,.17,H('#c8f0a0'),H('#c05a18'),.28);sepals(m,p,3,.03)
m=B['f1']=M();p=m.stem(.50,lv=4,lw=.05,LL=.19)
for w in range(6):
    for i in range(6): t=w/5;m.petal(.055+.10*t,.034+.042*t,H('#d8186a'),H('#ff6fa8'),H('#ffd0e2'),at=p+[0,.014*(1-t),0],yaw=i*1.047+w*.52,tilt=.12+1.0*t,curl=.1+.55*t,cup=.55-.2*t,sharp=.6,nu=5,nv=6,wp=.52)
sepals(m,p)
m=B['f2']=M();p=m.stem(.54,lv=4,lw=.045,LL=.17);rose(m,p,0,H('#8a0830'),H('#f0285e'),H('#ff9ab8'));sepals(m,p,5,.09)
m=B['f3']=M();p=m.stem(.40,.05,.008,5,.055,.17)
for j,(dx,dy,dz,sz) in enumerate(((0,0,0,1),(.12,-.07,.05,.8),(-.11,-.05,.07,.82),(.02,-.10,-.11,.75))):
    q=p+[dx,dy,dz];m.tube([p*[.5,.45,.5],p+[dx*.6,dy-.06,dz*.6],q],.006,H('#2a7a42'),H('#6cc25c'),5);R0=Ro.from_euler('xz',[.5+dz*2,-dx*3])
    for i in range(5): m.petal(.125*sz,.055*sz,H('#ffe070') if i<1 else H('#e8dcff'),H('#6a3cf0'),H('#b49cff'),at=q,yaw=i*1.2566,tilt=1.15,curl=.45,cup=.18,ruf=.03,sharp=.62,nu=5,nv=6,wp=.5,R0=R0)
    m.ball(q+R0.apply([0,.012,0]),.016*sz,H('#ffb81c'),.7)
m=B['f4']=M();p=m.stem(.50,.02,.013,5,.05,.23)
for i in range(58): t=i/57;m.petal(.07+.115*t**.7,.028+.052*t,H('#ff5fae') if t<.55 else H('#ff86c4'),H('#ffc4e2'),H('#fff2f9'),at=p+[0,.03*(1-t),0],yaw=i*2.39996,tilt=.05+1.22*t**1.35,curl=.15+.45*t,cup=.6-.35*t,ruf=.055,sharp=.62,nu=5,nv=5,wp=.5,tipn=.12)
sepals(m,p)
m=B['f5']=M();p=m.stem(.58,.05,.014,2,.05,.2,'#4a7a3a')
for w,(n,t_) in enumerate(((3,.12),(3,.42),(4,.85))):
    for i in range(n): m.petal(.23-.01*w,.072,H('#c23a94'),H('#ffe2f2'),H('#ffffff'),at=p,yaw=i/n*6.283+w*.5,tilt=t_,curl=.12+.42*w,cup=.62,sharp=.8,nu=7,nv=8,wp=.6)
m.ball(p+[0,.03,0],.022,H('#e8f0a0'),1.6)
m=B['f6']=M();p=m.stem(.55,.02,.013,4,.05,.2)
for w in range(8):
    n=9+w*2
    for i in range(n): t=w/7;m.petal(.05+.125*t,.018+.013*t,H('#7a1cc0'),H('#c46aff'),H('#ffc4ff'),at=p+[0,.022*(1-t),0],yaw=(i+.5*(w%2))/n*6.283,tilt=.1+1.38*t,curl=.05+.25*t,cup=1.35,sharp=.85,nu=3,nv=5,wp=.62)
sepals(m,p)
m=B['f7']=M();t=np.linspace(0,1,12);p=np.c_[.22*t**2.2,.62*np.sin(t*1.75)/np.sin(1.75)*1.0,.03*np.sin(t*3)];m.tube(p,.009,H('#4a7a3a'),H('#8fc060'))
for i in range(4): m.petal(.27,.055,H('#1f7a48'),H('#5fbf6a'),H('#a0e890'),yaw=i*1.57+.5,tilt=.7,curl=1.1,cup=-.3,nu=5,nv=8,sharp=.8)
for j,k in enumerate((5,7,9,11)):
    q=p[k]+[0,-.02,.05];sz=1.05-.1*j;m.tube([p[k],q],.004,H('#6a9a4a'),H('#c090c0'),4);R0=Ro.from_euler('xy',[1.25,(-.35+.2*j)])
    for i,(yw,L,w) in enumerate(((0,.095,.034),(2.094,.09,.032),(4.19,.09,.032),(1.05,.10,.062),(5.24,.10,.062))): m.petal(L*sz,w*sz,H('#ffd0f4'),H('#f07ae0'),H('#fff0ff'),at=q,yaw=yw+3.14,tilt=1.3,curl=.35,cup=.2,ruf=.02,sharp=.62,nu=5,nv=6,wp=.5,R0=R0)
    m.petal(.055*sz,.028*sz,H('#ffe070'),H('#c01880'),H('#e040a8'),at=q,yaw=0,tilt=.6,curl=1.6,cup=.9,nu=5,nv=6,sharp=.6,R0=R0);m.ball(q+R0.apply([0,.015,0]),.010*sz,H('#ffe8b0'))
m=B['f8']=M();p=m.stem(.54,lv=4,lw=.045,LL=.17);rose(m,p,0,H('#ff5a1c'),H('#ffa04a'),H('#ffe0a0'),32,1.02,.03);sepals(m,p,5,.09)
m=B['f9']=M();p=m.stem(.52,.015,.013,3,.05,.36)
for w in range(2):
    for i in range(3): m.petal(.215,.082,H('#ffd84a'),H('#ff4a6a') if w else H('#ff6a7a'),H('#ffc48a'),at=p,yaw=i*2.094+w*1.047,tilt=.42-.1*w,curl=-.42+.2*w,cup=.75,sharp=.68,nu=7,nv=9,wp=.58)
m.stamens(p,5,.07,H('#f0f0a0'),H('#3a1a3a'),.25)
m=B['f10']=M();p=m.stem(.46,.05,.009,3,.05,.16)
for w in range(2):
    for i in range(6): m.petal(.165-.02*w,.062,H('#fff4ff') if w<2 else 0,H('#3c6cf5'),H('#a8ccff'),at=p+[0,.006*w,0],yaw=i*1.047+w*.52,tilt=1.02-.18*w,curl=.12,cup=.32,ruf=.016,sharp=.7,nu=5,nv=7,wp=.52)
m.ball(p+[0,.016,0],.028,H('#1a1048'),.75);m.stamens(p+[0,.01,0],16,.05,H('#2a1c70'),H('#120a38'),1.1,rd=.002)
m=B['f11']=M();p=m.stem(.56,.0,.016,4,.04,.36)
for j in range(3):
    a=j*2.094+.3;q=p+[np.sin(a)*.07,.02,np.cos(a)*.07];m.tube([p,q],.009,H('#4a9a4a'),H('#8fc060'));R0=Ro.from_euler('y',a)*Ro.from_euler('x',1.12)
    for i in range(6): m.petal(.19,.052,H('#d8f090'),H('#f01c3c'),H('#ff9a9a'),at=q,yaw=i*1.047,tilt=.5,curl=.95,cup=.35,ruf=.012,sharp=1.1,nu=5,nv=8,wp=.72,R0=R0)
    m.stamens(q,5,.13,H('#ffd0c0'),H('#ffd040'),.22,R0)
m=B['daigas']=M()
for i in range(2): m.petal(.13,.034,H('#5fbf4a'),H('#b8f58a'),at=[0,.05,0],yaw=i*3.14,tilt=.75,curl=.6,cup=.4,nu=5,nv=6,sharp=.8)
m.tube([[0,0,0],[0,.06,0]],.008,H('#d8f0b0'),H('#8fd870'))
m=B['pumpuras']=M();p=m.stem(.38,.02,.010,3,.04,.17)
for w in range(2):
    for i in range(4): m.petal(.13,.044,H('#ff6fb0'),H('#ffb8dc'),at=p,yaw=i*1.57+w*.78,tilt=.18,curl=-.28,cup=.8,nu=5,nv=6,sharp=.7)
sepals(m,p,5,.085)
def hydr(c0,c1):
    m=M()
    for i in range(26): a=i*2.4;k=np.sqrt(i/26)*.26;m.petal(.20,.062,H('#256f45'),H('#5fbf62'),H('#a8e88a'),at=[np.sin(a)*k,.06+.22*r.uniform(.2,1),np.cos(a)*k],yaw=a,tilt=.75,curl=.8,cup=-.25,nu=3,nv=5,sharp=.9)
    for j in range(8):
        a=j*2.39996;k=.30*np.sqrt((j+.3)/8);c=np.array([np.sin(a)*k,.50-.42*k**1.4*1.6+r.uniform(-.02,.02),np.cos(a)*k]);m.ball(c,.085,H('#7a4a9a'),.9,7,5)
        for i in range(20):
            y=1-1.6*(i+.5)/20;q=np.sqrt(max(0,1-y*y));th=i*2.4;n=np.array([q*np.cos(th),y,q*np.sin(th)]);R0=Ro.align_vectors([n],[[0,1,0]])[0];cc=np.array(c0)*(1-i/28)+np.array(c1)*(i/28)
            for g in range(4): m.petal(.054,.030,cc*.9,cc*1.05,H('#ffffff')*.6+cc*.4,at=c+n*.095,yaw=g*1.571,tilt=1.25,curl=.2,cup=.2,nu=3,nv=3,sharp=.55,wp=.5,R0=R0)
    return m
B['K_hortA']=hydr(H('#ff7ac0'),H('#ffc0e4'));B['K_hortB']=hydr(H('#7a8cff'),H('#d0b0ff'))
m=B['K_levanda']=M()
for i in range(24):
    a=i*2.4;k=.20*np.sqrt(i/24);d=np.array([np.sin(a),0,np.cos(a)]);h=.42+.14*r.uniform();b=d*k*.4;e=d*k*1.5+[0,h,0];m.tube([b,(b+e)/2+[0,.03,0],e],.004,H('#5a8a6a'),H('#8fb890'),3)
    for j in range(7): t=.62+.42*j/7;q=b*(1-t)+e*t;m.ball(q+r.uniform(-.004,.004,3),.0185*(1.25-.8*j/7),H('#8a5cf0') if j%2 else H('#b48cff'),1.2,4,3)
for i in range(26): m.petal(.24,.012,H('#5f8f78'),H('#b0d8b0'),yaw=i*2.4,tilt=.35+.4*r.uniform(),curl=.5,nu=3,nv=5)
w=W()
for n,m in B.items():
    P,F,C,U=np.concatenate(m.P),np.concatenate(m.F),np.concatenate(m.C),np.concatenate(m.U);w.mesh(n,P,F,UV=U,C=np.c_[C,np.ones(len(C))],mat='petal');print(n,len(F),end=' ')
w.save('w/geles.glb')
