"""Viktorija 3D: CC0 kūnas ir drabužiai (MakeHuman), veidas – projektuota šablono iliustracija, plaukai, golfas, diržas, laikrodis – sukurti čia; judesiai – Quaternius UAL (CC0)."""
from vk1 import *;from paint_util import bake,sm
from PIL import Image,ImageFilter;from scipy import ndimage as nd;from scipy.interpolate import RBFInterpolator;from scipy.sparse import coo_matrix
rng=np.random.default_rng(5);R=joints();JN=list(R);JI={n:i for i,n in enumerate(JN)}
HS=1.17;HC=np.array([0,1.352,.03]) # galva truputį didesnė
def remap(o): m=np.array([JI[n] for n in o['jn']]);return m[o['J']]
def wj(J,Wt,name): return (Wt*(J==JI[name])).sum(1)
def hw(P,J,Wt): return np.clip(wj(J,Wt,'head')+0*P[:,0],0,1)
def headscale(P,h): t=sm(1.335,1.375,P[:,1])*h;return P+(P-HC)*(HS-1)*t[:,None]
def lap(P,F,it,k=.5,fix=None):
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);u,inv=np.unique(P.round(6),axis=0,return_inverse=True);inv=inv.ravel();q=inv[e];A=coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),(len(u),len(u))).tocsr();A.data[:]=1;d=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None];X=u.copy();fx=None if fix is None else np.bincount(inv,fix,len(u))/np.bincount(inv,minlength=len(u))
    for _ in range(it): Y=A@X/d;kk=k if fx is None else k*(1-fx)[:,None];X=X+(Y-X)*kk
    return X[inv]
def smn(P,F): # bendri normaliai per UV siūles
    u,inv=np.unique(P.round(5),axis=0,return_inverse=True);inv=inv.ravel();return nrm(u,inv[F])[inv]
def sub(p,keepF,**ex):
    F=p['F'][keepF];ix=np.unique(F);m=-np.ones(len(p['P']),int);m[ix]=np.arange(len(ix));q={k:v[ix] for k,v in p.items() if isinstance(v,np.ndarray) and len(v)==len(p['P'])};q['F']=m[F];return q
OUT=[]
def add(name,q,mat=None): OUT.append((name,q,mat or name))
_,o=morph('cc/base_body.glb',0);b=o[0];b['J']=remap(b);b['N']=smn(b['P'],b['F']);P=b['P'];hd=hw(P,b['J'],b['W'])
arm=sum(wj(b['J'],b['W'],n) for n in JN if n[:5] in('upper','lower','hand_','index','middl','pinky','ring_','thumb'));leg=sum(wj(b['J'],b['W'],n) for n in JN if n[:4] in('thig','calf','foot','ball'))
# rankovė: iki 3/4 dilbio
def sleeve(P):
    s=np.sign(P[:,0]);e=np.stack([s*R['lowerarm_l'][0],0*s+R['lowerarm_l'][1],0*s+R['lowerarm_l'][2]],1);h=np.stack([s*R['hand_l'][0],0*s+R['hand_l'][1],0*s+R['hand_l'][2]],1);d=h-e;return ((P-e)*d).sum(1)/(d*d).sum(1)
sl=sleeve(P);cv=np.where(arm>.5,sl<.44,(P[:,1]<1.352-(P[:,2]-.02)*.12)&(hd<.6));cv&=~((leg>.5)&(arm<.5))
below=(P[:,1]<.86)&(arm<.5);fc=cv[b['F']].all(1);inn=np.where(arm>.5,sl<.33,P[:,1]<1.33);fi=inn[b['F']].all(1);fb=below[b['F']].any(1)
g=sub(b,fc&~(P[:,1][b['F']]<.83).any(1));body=sub(b,~fi&~fb&~((leg>.5)[b['F']].any(1)))
# golfas
Y=g['P'][:,1];ar=sum(wj(g['J'],g['W'],n) for n in('upperarm_l','upperarm_r','lowerarm_l','lowerarm_r'));tor=(1-ar)*sm(1.30,1.24,Y);X=lap(g['P'],g['F'],70,.6,fix=1-np.clip(tor*sm(.86,.95,Y),0,1));X=lap(X,g['F'],260,.6,fix=1-np.clip(tor*sm(.98,1.04,Y)*sm(1.26,1.20,Y)*sm(.0,.05,X[:,2])*sm(.13,.10,abs(X[:,0])),0,1));X=lap(X,g['F'],4,.5,fix=(sleeve(X)>.4)*(ar>.5)*1.);N=smn(X,g['F']);sg=sleeve(X)
off=.0075+.004*tor+.006*sm(.38,.44,sg)*(ar>.5)+.004*sm(1.30,1.325,Y)*(ar<.3)+.0022*np.sin(sg*60)*sm(.0,-.02,abs(sg)-.16)*(ar>.5);X=X+N*off[:,None];nk=(ar<.2)&(Y>1.30);X[nk,1]+=.012*sm(1.325,1.352,Y[nk]);X=headscale(X,hw(X,g['J'],g['W'])*0)

u_,iv=np.unique(g['P'].round(5),axis=0,return_inverse=True);iv=iv.ravel();ed=np.sort(np.concatenate([iv[g['F'][:,[0,1]]],iv[g['F'][:,[1,2]]],iv[g['F'][:,[2,0]]]]),1);ue,ct=np.unique(ed,axis=0,return_counts=True);bd=np.zeros(len(u_),bool);bd[ue[ct==1].ravel()]=1;bd=bd[iv]
q_=bd&nk;X[q_,1]=1.360-(X[q_,2]-.02)*.16;q_=bd&(ar>.5);s_=np.sign(X[:,0]);h_=np.stack([s_*R['hand_l'][0],0*s_+R['hand_l'][1],0*s_+R['hand_l'][2]],1);e_=np.stack([s_*R['lowerarm_l'][0],0*s_+R['lowerarm_l'][1],0*s_+R['lowerarm_l'][2]],1);X[q_]+=((.45-sleeve(X))[:,None]*(h_-e_))[q_]
rib=(np.sin(np.arctan2(X[:,0],X[:,2]-.0)*46)*.5+.5);dk=np.where(nk,.82+.18*rib,np.where((ar>.5)&(sg>.385),.84,1.));c=np.array([.245,.010,.108])*dk[:,None];c=c*(.86+.14*sm(.85,1.1,Y))[:,None];g.update(P=X,N=smn(X,g['F']),C=np.c_[c,np.ones(len(c))]);add('golfas',g)
# oda ir veidas
body['P']=headscale(body['P'],hw(body['P'],body['J'],body['W']));nh=(hw(body['P'],body['J'],body['W'])<.6)&(body['P'][:,1]>1.2)&(abs(body['P'][:,0])<.1);body['P'][nh]-=body['N'][nh]*.002;un_=(body['P']-HC)/HS+HC;mw=np.exp(-((un_[:,0]/.034)**4+((un_[:,1]-1.396)/.017)**4))*(un_[:,2]>.10)*.85;Nm=np.stack([un_[:,0]*14,0*un_[:,0]-.05,0*un_[:,0]+1],1);Nm/=np.linalg.norm(Nm,axis=1,keepdims=True);body['N']=body['N']*(1-mw[:,None])+Nm*mw[:,None];ew=np.maximum(np.exp(-(((abs(un_[:,0])-.028)/.021)**4+((un_[:,1]-1.4575)/.017)**4)),0)*(un_[:,2]>.07);Nf=np.stack([un_[:,0]*7,0*un_[:,0]+.02,0*un_[:,0]+1],1);Nf/=np.linalg.norm(Nf,axis=1,keepdims=True);body['N']=body['N']*(1-ew[:,None])+Nf*ew[:,None];
fh=(hw(body['P'],body['J'],body['W'])>.5)[body['F']].all(1)&(un_[:,1][body['F']].min(1)>1.366)&(un_[:,2][body['F']].min(1)>.06)&(nrm(body['P'],body['F'])[body['F']][:,:,2].min(1)>.06)&(abs(un_[:,0])[body['F']].max(1)<.064)
body['un']=un_;ve=sub(body,fh);body=sub(body,~fh);ve['UV']=np.c_[ve['un'][:,0]/.136+.5,(1.562-ve['un'][:,1])/.204]
sk=np.array([.855,.392,.254]);SKC=lambda q:np.c_[np.tile(sk,(len(q),1)),np.ones(len(q))]
bu=body['un'];cc=SKC(bu);hd2=hw(body['P'],body['J'],body['W'])>.4;cc[:,:3]*=(1-.28*hd2*sm(1.40,1.355,bu[:,1])*sm(.12,.07,bu[:,2]))[:,None];mo=hd2&(abs(bu[:,0])<.03)&(abs(bu[:,1]-1.395)<.026)&(bu[:,2]>.075);cc[mo,:3]=[.32,.05,.06];ea=hd2&(abs(bu[:,0])>.062)&(bu[:,1]<1.47)&(bu[:,1]>1.41);cc[ea,:3]*=[1.0,.86,.84];HLx=[0,.03,.045,.052,.058,.066,.08];HLy=[1.531,1.526,1.507,1.482,1.458,1.449,1.449];HL=lambda x:np.interp(abs(x),HLx,HLy)
hr_=hd2&(bu[:,1]>HL(bu[:,0])-.0)&~((bu[:,2]<.075)&(bu[:,1]<1.468)&(abs(bu[:,0])>.06));cc[hr_,:3]=[.03,.012,.010];body['C']=cc
if len(body['UV']): body.pop('UV')
body.pop('un');ve.pop('un');add('oda',body);add('veidas',ve)
_,o=morph('cc/clothing_jeans.glb',0);j=o[0];j['J']=remap(j);Y=j['P'][:,1];N=smn(j['P'],j['F']);j['P']=j['P']+N*(.003+.004*sm(.45,.1,Y))[:,None];top=Y>.862;j['P'][top,1]=.862+(j['P'][top,1]-.862)*.55;j['N']=smn(j['P'],j['F']);add('dzinsai',j)
_,o=morph('cc/clothing_shoes.glb',0);h=o[0];h['J']=remap(h);Y=h['P'][:,1];N=smn(h['P'],h['F']);sole=sm(.040,.030,Y);h['P']=h['P']+N*(.004+.005*sole)[:,None]*np.array([1,.3,1]);h['P'][:,1]=np.maximum(h['P'][:,1],0);h['N']=smn(h['P'],h['F']);c=np.where(Y[:,None]<.034,[.80,.77,.80],[.96,.94,.95]);tg=(Y>.075)[:,None];h['C']=np.c_[np.where(tg,[.90,.87,.90],c),np.ones(len(c))];h.pop('UV');add('batai',h)
def krast(P,F,it=26): # plaukų linija be „laiptelių“: išlyginamas krašto kontūras
    k=np.round(P,5);_,w=np.unique(k,axis=0,return_inverse=True);w=w.ravel();E={}
    for f in w[F]:
        for a,b in ((0,1),(1,2),(2,0)): e=tuple(sorted((f[a],f[b])));E[e]=E.get(e,0)+1
    nb={}
    for (a,b),c in E.items():
        if c==1: nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
    Q=np.zeros((w.max()+1,3));Q[w]=P
    ks=[a for a in nb if len(nb[a])==2 and Q[a,2]>-.02];n=np.array([nb[a] for a in ks]);ks=np.array(ks)
    for i in range(it): Q[ks]=.4*Q[ks]+.3*(Q[n[:,0]]+Q[n[:,1]])
    return Q[w]
def tube(pts,rad,seg,col,wJ,flat=1.,twist=0.,cap=True):
    n=len(pts);T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;u=np.cross(T[0],[0.3,.1,1]);u/=np.linalg.norm(u);U=[]
    for i in range(n): u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u)+1e-9;U.append(u)
    U=np.array(U);V=np.cross(T,U);a=np.arange(seg)/seg*2*np.pi;tw=twist*np.arange(n)[:,None]/n;ca,sa=np.cos(a[None]+tw),np.sin(a[None]+tw);r=np.broadcast_to(np.asarray(rad),(n,))[:,None];X=pts[:,None]+(U[:,None]*(ca*r)[...,None]+V[:,None]*(sa*r*flat)[...,None]);F=[]
    i=np.arange(n-1)[:,None]*seg;k=np.arange(seg)[None];k2=(k+1)%seg;A=np.stack([i+k,i+k2,i+seg+k2],-1).reshape(-1,3);B_=np.stack([i+k,i+seg+k2,i+seg+k],-1).reshape(-1,3);F=np.concatenate([A,B_]);C=np.broadcast_to(col(np.arange(n)/(n-1),a),(n,seg,3)) if callable(col) else np.broadcast_to(np.asarray(col,float),(n,seg,3))
    J,Wt=wJ(pts);return dict(P=X.reshape(-1,3),F=F,C=np.c_[C.reshape(-1,3),np.ones(n*seg)],J=np.repeat(J,seg,0),W=np.repeat(Wt,seg,0))
def cat(L):
    o={k:np.concatenate([q[k] for q in L]) for k in L[0] if k!='F'};n=0;F=[]
    for q in L: F.append(q['F']+n);n+=len(q['P'])
    o['F']=np.concatenate(F);o['N']=nrm(o['P'],o['F']);return o
one=lambda n:(lambda p:(np.tile([JI[n],0,0,0],(len(p),1)),np.tile([1.,0,0,0],(len(p),1))))
# diržas
ang=np.linspace(0,2*np.pi,49)[:-1];Q=np.concatenate([j['P'][(abs(j['P'][:,1]-.866)<.012)],g['P'][(abs(g['P'][:,1]-.868)<.014)&(abs(g['P'][:,0])<.2)]]);c0=np.array([0,Q[:,2].mean()]);qa=np.arctan2(Q[:,0],Q[:,2]-c0[1]);qr=np.hypot(Q[:,0],Q[:,2]-c0[1]);rr=np.array([np.quantile(qr[abs(np.angle(np.exp(1j*(qa-a))))<.16],  .72) for a in ang]);rr=nd.gaussian_filter1d(rr,1.2,mode='wrap')+.0035
gy=sm(.955,.880,g['P'][:,1])*(abs(g['P'][:,0])<.22)*(arm_:=np.where(abs(g['P'][:,0])<.2,1.,0.));ga=np.arctan2(g['P'][:,0],g['P'][:,2]-c0[1]);gr=np.hypot(g['P'][:,0],g['P'][:,2]-c0[1]);tr=np.interp(ga%(2*np.pi),np.r_[ang,2*np.pi],np.r_[rr,rr[0]])-.002;nr_=gr+(np.maximum(tr,gr*.97)-gr)*gy;g['P'][:,0]*=nr_/np.maximum(gr,1e-6);g['P'][:,2]=c0[1]+(g['P'][:,2]-c0[1])*nr_/np.maximum(gr,1e-6);g['N']=smn(g['P'],g['F'])
L=[];hh=[-.017,-.015,.015,.017];ro=[0,.0045,.0045,0];V=np.array([[ (rr[i]+ro[k])*np.sin(a),.868+hh[k],c0[1]+(rr[i]+ro[k])*np.cos(a)] for i,a in enumerate(ang) for k in range(4)]);F=[]
for i in range(48):
    for k in range(3): a,b_,c_,d=i*4+k,((i+1)%48)*4+k,((i+1)%48)*4+k+1,i*4+k+1;F+=[(a,b_,c_),(a,c_,d)]
L.append(dict(P=V,F=np.array(F),C=np.tile([.035,.03,.04,1],(192,1)),J=np.tile([JI['pelvis'],JI['spine_01'],0,0],(192,1)),W=np.tile([.6,.4,0,0],(192,1))));z0=c0[1]+rr[0]+.006
sq=lambda w,h,z:np.array([[-w,.868-h,z],[w,.868-h,z],[w,.868+h,z],[-w,.868+h,z],[-w,.868-h,z]]);L.append(tube(np.concatenate([np.linspace(a,b_,5)[:-1] for a,b_ in zip(sq(.019,.017,z0),sq(.019,.017,z0)[1:])]+[sq(.019,.017,z0)[:1]]),.0028,6,[.86,.84,.88],one('pelvis')))
# laikrodis ir auskarai
hp,ep=R['hand_l'],R['lowerarm_l'];d=(ep-hp)/np.linalg.norm(ep-hp);cw=hp+d*.028;u=np.cross(d,[0,1,0]);u/=np.linalg.norm(u);v=np.cross(d,u);t=np.linspace(0,2*np.pi,25);wr=(b['P']-cw);on=(abs(wr@d)<.012)&(np.linalg.norm(wr,axis=1)<.06);rw=np.quantile(np.linalg.norm(wr[on]-np.outer(wr[on]@d,d),axis=1),.8)+.002;cw=cw+(wr[on]-np.outer(wr[on]@d,d)).mean(0)
L.append(tube(cw+rw*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v),.009,6,[.04,.04,.05],one('lowerarm_l'),.35));L.append(tube(np.array([cw+v*s*(rw+k) for s in(-1,) for k in(0,.006)]) if v[1]<0 else np.array([cw+v*(rw+k) for k in(0,.006)]),.013,10,[.05,.05,.07],one('lowerarm_l')))
for s in(1,-1): e=headscale(np.array([[s*.0745,1.4165,.045]]),np.ones(1))[0];L.append(tube(np.array([e+[0,-.004,.004],e+[s*.001,0,.006],e+[0,.004,.004]]),[.002,.0055,.002],8,[.03,.03,.035],one('head')))
add('daiktai',cat(L))
# ---------- plaukai ----------
HB=np.array([.066,.103,.028]);sc=lambda p:headscale(np.atleast_2d(p),np.ones(len(np.atleast_2d(p))))
def hcol(i):
    r=np.random.default_rng(i);k=r.uniform(.75,1.3);tip=np.array([.150,.062,.036])*r.uniform(.8,1.5);root=np.array([.040,.016,.013])*k
    return lambda t,a:(root*(1-t[:,None,None]**1.1)+tip*t[:,None,None]**1.1)*(.6+.55*np.cos(a*2+r.uniform(0,6))[None,:,None]**2)
# kepurė: galvos paviršius be veido, sruogos link uodegos pagrindo
hv=hw(P,b['J'],b['W'])>.7;yy=P[:,1];ax_=abs(P[:,0]);hl=np.where(P[:,2]>.03,HL(P[:,0])+.004,np.maximum(1.449-(.03-P[:,2])*.75,1.40));ear=(ax_>.0665)&(yy<1.468)&(P[:,2]<.07)
cap=sub(b,(hv&(yy>hl)&~ear)[b['F']].all(1));cap['P']=krast(cap['P'],cap['F']);cp=cap['P'];BUN=np.array([0,1.562,.008]);dv=cp-np.array([0,1.47,.04]);th=.006+.010*sm(1.50,1.56,cp[:,1])+.004*sm(.06,-.02,cp[:,2]);e=np.array([hl[0]]);NN=cap['N'];cp2=cp+NN*th[:,None];cap['P']=cp2;az=np.arctan2(cp[:,0],cp[:,2]-.02)
str_=.5+.5*np.sin(az*38+3*np.sin(az*7)+cp[:,1]*18);cap['C']=np.c_[np.array([.045,.018,.015])*(.55+.8*str_[:,None])*(.85+.3*sm(1.46,1.55,cp[:,1]))[:,None],np.ones(len(cp))];cap['UV']=np.c_[az*1.7,.05+.5*np.linalg.norm(cp-BUN,axis=1)/.2];cap['C']=np.c_[np.tile([.058,.024,.019],(len(cp),1)),np.ones(len(cp))];cap['P']=sc(cap['P']);cap['N']=smn(cap['P'],cap['F'])
H=[]
def wh(p): # viršus su galva, galai minkštai seka pečius
    t=np.clip((1.40-p[:,1])/.45,0,1)*.72;J=np.tile([JI['head'],JI['spine_03'],0,0],(len(p),1));return J,np.c_[1-t,t,0*t,0*t]
def curl(i,p0,p1,p2,p3,amp,frq,rad,n=30):
    r=np.random.default_rng(i+77);t=np.linspace(0,1,n)[:,None];B_=(1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3;f=r.uniform(0,6.3);T=np.gradient(B_,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);s=np.cross(T,[0,0,1.]);s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9;q=np.cross(T,s);a=amp*np.minimum(1,t*3.2)*(1+.25*t);ph=frq*2*np.pi*t**1.05+f;return B_+s*a*np.cos(ph)+q*a*np.sin(ph),rad*np.clip(np.minimum(t[:,0]*9+.45,(1-t[:,0])*3.4+.10),0,1)
top=sc(BUN)[0];k=0
from scipy.spatial import cKDTree
HT=cKDTree(P[hv]);HP,HN=P[hv],b['N'][hv]
def comb(): # sušukuotos sruogos nuo plaukų linijos iki uodegos
    global k
    for i in range(120):
        u=i/119*2-1;az_=u*2.5
        if abs(az_)<1.15: x0=.0605*np.sin(az_)/np.sin(1.15);p0=np.array([x0,HL(x0)-.003+rng.uniform(-.004,.002),.12])
        else: f=(abs(az_)-1.15)/1.35;p0=np.array([np.sign(az_)*(.068-.055*f**1.6),1.458-.05*f,.055-.105*f])
        n=16;t=np.linspace(0,1,n)[:,None];q=p0*(1-t)+(BUN+[0,-.004,0])*t;d,ii_=HT.query(q,4);w_=1/(d+1e-4);w_/=w_.sum(1,keepdims=True);nn_=(HN[ii_]*w_[...,None]).sum(1);nn_/=np.linalg.norm(nn_,axis=1,keepdims=True);sf=(HP[ii_]*w_[...,None]).sum(1);t_=t[:,0];q=np.where((t<.93),q-nn_*((q-sf)*nn_).sum(1,keepdims=True)+nn_*(.0035+.0095*np.sin(np.clip(t_*1.15,0,1)*np.pi*.55)+rng.uniform(0,.003))[:,None],q)
        q=nd.gaussian_filter1d(q,1.0,axis=0,mode='nearest');T=np.gradient(q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);b_=np.cross(T,nn_);b_/=np.linalg.norm(b_,axis=1,keepdims=True);w=.0092*np.clip(np.minimum(t_*5+.55,1.25-t_*.55),0,1);X=sc(np.stack([q-b_*w[:,None],q+b_*w[:,None]],1).reshape(-1,3));k_=np.arange(n-1)*2;F=np.concatenate([np.stack([k_,k_+1,k_+3],1),np.stack([k_,k_+3,k_+2],1)]);k+=1;u_=(k%4)/4;UV=np.stack([np.stack([np.full(n,u_+.01),.72-.70*t_],1),np.stack([np.full(n,u_+.24),.72-.70*t_],1)],1).reshape(-1,2);C=np.tile(np.array([.066,.028,.022])*rng.uniform(.75,1.35),(2*n,1));CB.append(dict(P=X,F=F,UV=UV,C=np.c_[C,np.ones(2*n)],J=np.tile([JI['head'],0,0,0],(2*n,1)),W=np.tile([1.,0,0,0],(2*n,1)),NN=np.repeat(nn_,2,0)))
CB=[];comb()
def lock(p0,p1,p2,p3,amp,frq,rad,n=30,seg=5):
    global k;k+=1;q,r_=curl(k,*map(np.array,(p0,p1,p2,p3)),amp,frq,rad,n);H.append(tube(q,r_,seg,hcol(k),wh,.62,1.5))
# uodegos kaskada nugara ir šonais
RB=[]
def rib_(i,p0,p1,p2,p3,amp,frq,wd,n=30): # plokščia banguota sruoga su plauko tekstūra
    r=np.random.default_rng(i+999);c_,_=curl(i,*map(np.array,(p0,p1,p2,p3)),amp,frq,1.,n);T=np.gradient(c_,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);cen=np.array([0,0,.0])+c_*[0,1,0]+[0,0,.0];o_=c_-cen;o_/=np.linalg.norm(o_,axis=1,keepdims=True)+1e-9;b_=np.cross(T,o_);b_/=np.linalg.norm(b_,axis=1,keepdims=True)+1e-9;t=np.linspace(0,1,n);an=.45*np.sin(t*frq*6.28+r.uniform(0,6));b_=b_*np.cos(an)[:,None]+np.cross(T,b_)*np.sin(an)[:,None];w=wd*np.clip(np.minimum(t*7+.5,(1-t)*2.6+.18),0,1);X=np.stack([c_-b_*w[:,None],c_+b_*w[:,None]],1).reshape(-1,3);k_=np.arange(n-1)*2;F=np.concatenate([np.stack([k_,k_+1,k_+3],1),np.stack([k_,k_+3,k_+2],1)]);u=r.integers(0,4)/4;UV=np.stack([np.stack([np.full(n,u+.01),t],1),np.stack([np.full(n,u+.24),t],1)],1).reshape(-1,2);kk=r.uniform(.75,1.45);C=np.array([.052,.021,.017])*kk*(1-t[:,None]**1.3)+np.array([.175,.074,.044])*kk*t[:,None]**1.3;J,Wt=wh(c_);RB.append(dict(P=X,F=F,UV=UV,C=np.c_[np.repeat(C,2,0),np.ones(2*n)],J=np.repeat(J,2,0),W=np.repeat(Wt,2,0)))
def path(kind):
    if kind=='nug':
        a=rng.uniform(-1,1);ph=np.pi+a*1.62;out=rng.uniform(.045,.125)*(1-.12*abs(a));L_=rng.uniform(.38,.60)*(1-.12*abs(a)**2);up=rng.uniform(.012,.05);d=np.array([np.sin(ph),0,np.cos(ph)]);bk=np.array([0,0,-.035]);return top+d*.012+[0,rng.uniform(-.006,.006),0],top+d*(out*.75)+[0,up,0],top+d*(out*1.12+.02)+[0,-L_*.45,0]+bk*.6,top+d*(out*.98+.035)+[0,-L_,0]+bk
    if kind=='vir':
        a=rng.uniform(0,2*np.pi);d=np.array([np.sin(a),0,np.cos(a)]);z=.55 if np.cos(a)>.2 else 1;return top+d*.01,top+d*.034*z+[0,.05,0],top+d*.07*z+[0,.03,-.025],top+d*.085*z+[0,-.06,-.07]
    s_=-1 if kind=='kai' else 1;o_=rng.uniform(0,1);z=.03+.05*o_;L_=(.50 if s_<0 else .42)*rng.uniform(.75,1.06);return top+[s_*.03,-.012,0],top+[s_*rng.uniform(.085,.108),-.012,.01],np.array([s_*rng.uniform(.095,.13),1.34,z]),np.array([s_*rng.uniform(.08,.14),top[1]-L_-.06,.085+.05*o_])
for kind,nt,nr in(('nug',34,150),('vir',7,34),('kai',8,46),('des',5,30)):
    for i in range(nt): lock(*path(kind),rng.uniform(.006,.010),rng.uniform(3,4.6),rng.uniform(.006,.009),22,4)
    for i in range(nr): k+=1;f_=1.2 if kind=='vir' else 1;rib_(k,*path(kind),rng.uniform(.007,.0135)/f_,rng.uniform(3.4,5.6)/f_**4,rng.uniform(.008,.0135),18 if kind=='vir' else 32)
for s_ in(-1,1):
    q=sc(np.array([[s_*.055,1.512,.085]]))[0]
    for m_ in range(3): k+=1;rib_(k,q,q+[s_*(.014+.004*m_),-.03,.006],q+[s_*.014,-.09,.0],q+[s_*(.018+.006*m_),-.15-.03*m_,-.012],.004,2.4,.0045,24)
t=np.linspace(0,2*np.pi,17);H.append(tube(top+np.c_[.021*np.cos(t),.004*np.sin(t)-.004,.021*np.sin(t)],.007,6,[.10,.03,.09],one('head')))

def vol(q,m):
    ax=np.array([0,0,-.01]);d=q['P']-np.c_[0*q['P'][:,0],np.minimum(q['P'][:,1],top[1]-.02),0*q['P'][:,0]]-ax;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;n=q['N']*np.sign((q['N']*d).sum(1,keepdims=True)+1e-6);n=n*(1-m)+d*m;q['N']=n/np.linalg.norm(n,axis=1,keepdims=True);return q
add('kepure',cap);NN_=np.concatenate([q.pop('NN') for q in CB]);cb=cat(CB);cb['N']=NN_;add('sukuosena',cb);add('kuodas',vol(cat(H),.55));add('plaukai',vol(cat(RB),.72))
for n,q,_ in OUT: print(n,len(q['F']),'tri')
np.save('w/vk_out.npy',np.array([OUT,R,JN],dtype=object),allow_pickle=True)
# ---------- tekstūros ----------
q=1.1636;K=[(-.028,1.4575,449,586),(-.0435,1.4555,388,584),(-.0125,1.455,512,597),(-.028,1.466,446,554),(-.028,1.4505,452,614),(.028,1.4575,672,562),(.0125,1.455,615,578),(.0435,1.4555,731,547),(.028,1.466,668,531),(.028,1.4505,674,590),(0,1.427,583,700),(0,1.4185,575,738),(-.0145,1.422,516,713),(.0145,1.422,633,697),(-.0225,1.3990,484,789),(.0225,1.3990,662,770),(0,1.3965,577,801),(0,1.3835,584,829),(0,1.403,574,776),(0,1.364,562,914),(-.045,1.39,382,836),(.045,1.39,716,790),(-.057,1.4575,322,600),(.057,1.4575,752,558),(-.012,1.4745,512,534),(-.043,1.4735,362,536),(.012,1.4745,613,525),(.043,1.4735,740,490),(0,1.522,550,300),(-.042,1.505,360,440),(.042,1.505,716,400),(0,1.455,565,590)]
K=np.array(K);I=np.asarray(Image.open('/home/claude/up/f1.png').convert('RGB')).astype(float);rb=RBFInterpolator(K[:,:2],K[:,2:]*q,kernel='thin_plate_spline',smoothing=1e-9)
from PIL import ImageDraw
S=1024;yy_,xx_=np.mgrid[0:S,0:S];x=((xx_+.5)/S-.5)*.136;y=1.562-(yy_+.5)/S*.204;l2s=lambda c:np.where(c<.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)*255
uv=rb(np.c_[x.ravel(),y.ravel()]);T=np.stack([nd.map_coordinates(I[...,c],[uv[:,1],uv[:,0]],order=1,mode='nearest') for c in range(3)],-1).reshape(S,S,3)
pm=Image.new('L',(I.shape[1],I.shape[0]));ImageDraw.Draw(pm).polygon([(a*q,c*q) for a,c in((338,560),(330,640),(348,720),(374,798),(412,838),(460,868),(512,886),(565,888),(618,874),(668,830),(712,775),(735,700),(742,620),(742,540),(735,470),(728,390),(700,300),(660,215),(560,170),(450,190),(375,260),(328,350),(318,470))],fill=255);pm=np.asarray(pm.filter(ImageFilter.GaussianBlur(11))).astype(float)/255;pv=nd.map_coordinates(pm,[uv[:,1],uv[:,0]],order=1,mode='constant').reshape(S,S,1)
skin=l2s(sk);r=np.random.default_rng(3);sg_=nd.gaussian_filter1d(r.uniform(0,1,4000),2.2);sg_=(sg_-sg_.min())/np.ptp(sg_);an_=np.arctan2(x,y-1.40);sr=sg_[((an_+3.2)/6.4*3999).astype(int)];hc=np.array([52,32,31.])+sr[...,None]*np.array([64,42,36.]);hz=sm(-.004,.004,y-HL(x)-.004*(sr-.5))[...,None];bg=skin*(1-hz)+hc*hz
fc_=T.copy();low=np.array([1.0,1.0,1.0]);tex=bg*(1-pv)+fc_*pv
bl=tex.copy()
for s_ in(-1,1):
    dx,dy=x-s_*.028,y-1.4575;eye=sm(1.14,.94,np.hypot(dx/.0185,dy/.0108));lc=np.median(tex[(abs(dx)<.008)&(abs(dy-.0145)<.0012)],0)*.6+skin*.4;bl=bl*(1-eye[...,None])+lc*eye[...,None];cu=-.0045+.0052*(dx/.016)**2;ln=sm(.0015,.0006,abs(dy-cu))*sm(.0178,.0155,abs(dx));bl=bl*(1-ln[...,None])+np.array([38,16,20.])*ln[...,None]
for n,t_ in(('vika-oda',tex),('vika-oda2',bl)): Image.fromarray(np.clip(t_,0,255).astype('uint8')).save(f'w/{n}.png')
B=G('cc/clothing_jeans.glb');m=B.j['materials'][0]['pbrMetallicRoughness']['baseColorTexture']['index'];im=B.img(B.j['textures'][m]['source']).convert('L').resize((512,512),Image.LANCZOS);l=np.asarray(im).astype(float);l=l/np.median(l[l>20]);jc=np.array([98,142,214.])*np.clip(.45+.55*l,.35,1.5)[...,None];Image.fromarray(np.clip(jc,0,255).astype('uint8')).save('w/vika-dzinsai.png')

r=np.random.default_rng(2);W_,H_=256,256;st=np.zeros((H_,W_,4));xx=np.arange(W_)/W_*4%1;base=nd.gaussian_filter1d(r.uniform(0,1,W_),.8,mode='wrap');base=(base-base.min())/np.ptp(base)
for y_ in range(H_): t=y_/H_;e_=np.minimum(xx,1-xx)*2;al=np.clip((e_+ .55*base-(.28+.30*t+.55*max(0,t-.8)*5*(.5+base)))*5,0,1);st[y_]=np.c_[np.tile((.45+.75*base)[:,None]*(.9+.1*np.sin(t*9+xx*20))[:,None],(1,3)),al]
Image.fromarray(np.clip(st*[200,200,200,255],0,255).astype('uint8'),'RGBA').save('w/vika-plaukai.png')
