"""Diuka ir Ryžė iš naujo: kūnas pagal šablono siluetą (SDF), kailis ir veidas iš šablono paveikslų, plaukų sruogos, savas skeletas."""
import numpy as np,json,gzip,sys,os
from scipy import ndimage as nd
from scipy.spatial import cKDTree as KD
from skimage.measure import marching_cubes
from PIL import Image,ImageFilter
AR='/home/claude/mp/img/';OUT='/home/claude/mp/'
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
unit=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def cone(p,a,b,ra,rb,sx=1):
    a,b=np.array(a,float),np.array(b,float);q=p.copy();q[:,0]=(q[:,0]-a[0])/sx+a[0];b=b.copy();b[0]=(b[0]-a[0])/sx+a[0]
    d=b-a;h=np.clip(((q-a)@d)/(d@d+1e-12),0,1);return np.linalg.norm(q-a-h[:,None]*d,axis=1)-(ra+(rb-ra)*h)
def ell(p,c,r,rx=0):
    q=p-np.array(c,float)
    if rx: co,si=np.cos(rx),np.sin(rx);q=np.stack([q[:,0],q[:,1]*co-q[:,2]*si,q[:,1]*si+q[:,2]*co],1)
    r=np.array(r,float);k=np.linalg.norm(q/r,axis=1);g=np.linalg.norm(q/r**2,axis=1);return k*(k-1)/np.maximum(g,1e-9)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def surf(f,lo,hi,h,tri,it=6):
    lo,hi=np.array(lo),np.array(hi);n=np.ceil((hi-lo)/h).astype(int)+1;g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).reshape(-1,3)
    v=np.concatenate([f(g[i:i+200000]) for i in range(0,len(g),200000)]).reshape(n);P,F,_,_=marching_cubes(v,0,spacing=(h,)*3);P=P+lo
    import bpy;bpy.ops.wm.read_factory_settings(use_empty=True);m=bpy.data.meshes.new('m');m.from_pydata(P.tolist(),[],F.tolist());o=bpy.data.objects.new('m',m);bpy.context.scene.collection.objects.link(o)
    s=o.modifiers.new('s','SMOOTH');s.iterations=it;s.factor=.5;d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,tri/len(F));t=o.modifiers.new('t','TRIANGULATE');e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    P=np.array([v.co for v in e.vertices]);F=np.array([list(p.vertices) for p in e.polygons]);return P,F
def norm(P,F):
    N=np.zeros_like(P);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);[np.add.at(N,F[:,i],f) for i in range(3)];return unit(N)
def orient(P,F,f):
    c=P[F].mean(1);n=unit(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]));s=(f(c+n*.003)-f(c-n*.003));return F[:,::-1] if s.mean()<0 else F
def art(n,W=None):
    a=Image.open(AR+n+'.webp').convert('RGBA')
    return np.asarray(a).astype(float)
def fill(a,er=5): # spalva išplečiama už silueto, kad kraštuose neatsirastų fono
    m=nd.binary_erosion(a[...,3]>200,iterations=er);i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);return a[tuple(i)][...,:3]
B={} # kaulai: vardas -> (tėvas, taškas)
class Pet: pass
def build(kind):
    d=kind=='d';p=Pet()
    if d:
        U=1000.;X0,Y0=330,512;q=lambda px,py,x=0:(x/1000,(Y0-py)/U,(px-X0)/U)
        hx,fx=52,50
        J=dict(pelvis=(None,q(200,205)),spine=('pelvis',q(320,205)),chest=('spine',q(430,205)),neck=('chest',q(520,175)),head=('neck',q(610,112)),jaw=('head',q(655,128)),
            t1=('pelvis',q(128,185)),t2=('t1',q(86,222)),t3=('t2',q(52,270)),t4=('t3',q(30,322)))
        for s,x in(('L',1),('R',-1)):
            J.update({f'e1{s}':('head',q(620,38,x*48)),f'e2{s}':(f'e1{s}',q(606,78,x*80)),
             f'fu{s}':('chest',q(492,262,x*fx)),f'fl{s}':(f'fu{s}',q(478,352,x*fx)),f'ff{s}':(f'fl{s}',q(510,462,x*fx)),
             f'hu{s}':('pelvis',q(168,238,x*hx)),f'hl{s}':(f'hu{s}',q(222,335,x*hx)),f'hm{s}':(f'hl{s}',q(160,418,x*hx)),f'hf{s}':(f'hm{s}',q(182,486,x*hx))})
        def body(P):
            A=np.abs(P[:,0]);Q=P.copy();Q[:,0]=A
            f=cone(P,q(165,222),q(260,222),.078,.080,.92)
            for a,b,ra,rb in((q(260,222),q(350,232),.080,.083),(q(350,232),q(440,226),.083,.096),(q(440,226),q(515,228),.096,.086)): f=smin(f,cone(P,a,b,ra,rb,.88),.03)
            f=smin(f,ell(P,q(548,262),(.058,.066,.050)),.04)
            f=smin(f,cone(P,q(505,185),q(598,112),.074,.058,.92),.04)
            for a,b,ra,rb,k in((q(172,240,46),q(215,322,hx),.066,.040,.035),(q(215,322,hx),q(166,412,hx),.036,.021,.02),(q(162,414,hx),q(178,480,hx),.021,.0205,.012),(q(178,488,hx),q(214,494,hx),.023,.019,.014),
                (q(496,262,42),q(480,345,fx),.052,.034,.035),(q(480,345,fx),q(508,450,fx),.033,.0235,.02),(q(508,450,fx),q(516,484,fx),.0235,.024,.012),(q(516,488,fx),q(556,494,fx),.025,.020,.014)): f=smin(f,cone(Q,a,b,ra,rb),k)
            for c in((-15,),(0,),(15,)): # pirštai
                pass
            for a,b,ra,rb in((q(145,190),q(86,222),.030,.022),(q(86,222),q(52,270),.022,.021),(q(52,270),q(24,340),.021,.010)): f=smin(f,cone(P,a,b,ra,rb),.02)
            f=smin(f,ell(P,q(636,78),(.066,.062,.062)),.03) # kaukolė
            f=smin(f,ell(Q,q(640,108,34),(.036,.040,.048)),.02) # skruostai
            f=smin(f,ell(Q,q(672,52,24),(.024,.013,.022)),.014) # antakiai
            f=smin(f,cone(P,q(684,98),q(733,107),.036,.0265,1.02),.022) # snukis
            f=smin(f,ell(Q,q(728,116,13),(.019,.0165,.024)),.008) # lūpos
            for x in(33,): f=np.maximum(f,-ell(Q,q(692,75,x+2),(.0155,.0135,.013))+0) if 0 else f
            return f
        jaw=lambda P:smin(cone(P,q(662,136),q(712,137),.028,.0165,1.0),ell(P,q(714,136),(.0175,.0095,.014)),.01)
        lo,hi=(-.13,-.006,-.34),(.13,.52,.44);hd=1.30
        E=dict(p=q(682,76,34.5),r=.0162);nose=q(747,98);tri=15000
    else:
        U=900.;X0,Y0=430,376;q=lambda px,py,x=0:(x/900,(Y0-py)/U,(px-X0)/U)
        hx,fx=46,40
        J=dict(pelvis=(None,q(290,170)),spine=('pelvis',q(390,170)),chest=('spine',q(490,172)),neck=('chest',q(580,150)),head=('neck',q(655,112)),jaw=('head',q(690,116)),
            t1=('pelvis',q(222,140)),t2=('t1',q(178,190)),t3=('t2',q(136,240)),t4=('t3',q(80,285)))
        for s,x in(('L',1),('R',-1)):
            J.update({f'e1{s}':('head',q(655,42,x*46)),f'e2{s}':(f'e1{s}',q(650,22,x*58)),
             f'fu{s}':('chest',q(565,205,x*fx)),f'fl{s}':(f'fu{s}',q(545,275,x*fx)),f'ff{s}':(f'fl{s}',q(568,345,x*fx)),
             f'hu{s}':('pelvis',q(255,195,x*hx)),f'hl{s}':(f'hu{s}',q(290,262,x*hx)),f'hm{s}':(f'hl{s}',q(196,306,x*hx)),f'hf{s}':(f'hm{s}',q(205,355,x*hx))})
        def body(P):
            A=np.abs(P[:,0]);Q=P.copy();Q[:,0]=A
            f=cone(P,q(262,182),q(350,180),.072,.080,.92)
            for a,b,ra,rb in((q(350,180),q(440,190),.080,.080),(q(440,190),q(530,192),.080,.079),(q(530,192),q(590,180),.079,.072)): f=smin(f,cone(P,a,b,ra,rb,.86),.03)
            f=smin(f,ell(P,q(622,195),(.052,.060,.042)),.04)
            f=smin(f,cone(P,q(585,160),q(650,108),.068,.055,.92),.04)
            for a,b,ra,rb,k in((q(262,200,40),q(290,255,hx),.060,.038,.035),(q(286,255,hx),q(202,303,hx),.034,.021,.022),(q(200,306,hx),q(202,345,hx),.0205,.020,.012),(q(202,354,hx),q(228,359,hx),.0225,.0195,.012),
                (q(568,215,34),q(552,275,fx),.046,.029,.03),(q(552,275,fx),q(570,335,fx),.028,.0215,.018),(q(570,335,fx),q(572,352,fx),.0215,.0225,.01),(q(572,354,fx),q(598,359,fx),.0235,.0195,.012)): f=smin(f,cone(Q,a,b,ra,rb),k)
            for a,b,ra,rb in((q(240,145),q(178,190),.030,.026),(q(178,190),q(136,240),.026,.027),(q(136,240),q(80,285),.027,.028),(q(80,285),q(42,287),.028,.024)): f=smin(f,cone(P,a,b,ra,rb),.02)
            f=smin(f,ell(P,q(676,82),(.082,.064,.062)),.025) # galva
            f=smin(f,ell(Q,q(690,102,42),(.043,.036,.040)),.02) # skruostai
            f=smin(f,ell(P,q(720,104),(.030,.023,.030)),.016) # snukutis
            f=smin(f,ell(Q,q(735,108,10),(.0165,.0125,.0145)),.006)
            f=smin(f,ell(P,q(728,123),(.020,.012,.018)),.010) # smakras
            f=smin(f,cone(P,q(715,68),q(744,89),.018,.0085),.014) # nosies tiltas
            f=smin(f,cone(Q,q(664,50,44),q(650,2,69),.031,.0045),.010) # ausys
            f=np.maximum(f,-smin(cone(Q,q(692,44,54),q(664,9,71),.021,.003),ell(Q,q(690,50,46),(.001,.001,.001)),.001)-.0) # ausies įduba
            return f
        jaw=None;lo,hi=(-.13,-.006,-.47),(.13,.43,.40);hd=1.16
        E=dict(p=q(721,72,27.5),r=.0172);nose=q(757,90);tri=15000
    f=body;P,F=surf(f,lo,hi,.0048,tri);F=orient(P,F,f)
    p.J={k:(a,np.array(b,float)) for k,(a,b) in J.items()};p.q=q;p.E=E;p.kind=kind;p.nose=np.array(nose);p.hd=hd
    p.P,p.F,p.N=P,F,norm(P,F);p.jaw=None
    if jaw: a,b=surf(jaw,(-.05,.33,.28),(.05,.42,.42),.0032,1300,3);p.jaw=(a,orient(a,b,jaw))
    p.U,p.X0,p.Y0=U,X0,Y0;print(kind,len(P),len(F));return p
SEG=lambda J:{k:[(J[k][1],J[c][1]) for c in J if J[c][0]==k and not(k=='head' and c!='x') and not(k in('pelvis','chest') and c[0] in 'hft')] or [(J[k][1],J[k][1])] for k in J}
def weights(p,P):
    J=p.J;S=SEG(J);n=list(J);S['head']=[(J['head'][1],p.nose)];d=p.kind=='d'
    ext=lambda k,v:S.__setitem__(k,[(J[k][1],J[k][1]+np.array(v))])
    ext('t4',(0,-.035,-.012) if d else (0,-.002,-.045));
    for s in 'LR': ext('ff'+s,(0,-.03,.045));ext('hf'+s,(0,-.012,.034));ext('e2'+s,((.02 if s=='L' else -.02),(-.09 if d else .03),0))
    R=dict(pelvis=.085,spine=.085,chest=.09,neck=.065,head=.07,jaw=.0001,t1=.03,t2=.026,t3=.026,t4=.028);W=np.zeros((len(P),len(n)))
    for i,k in enumerate(n):
        r=R.get(k,{'fu':.05,'fl':.03,'ff':.026,'hu':.058,'hl':.034,'hm':.022,'hf':.024,'e1':.02,'e2':.02}.get(k[:2],.03));D=1e9
        for a,b in S[k]: e=b-a;h=np.clip((P-a)@e/(e@e+1e-12),0,1);D=np.minimum(D,np.linalg.norm(P-a-h[:,None]*e,axis=1))
        W[:,i]=1/np.maximum(D/r,.12)**6
        if k[-1] in 'LR' and k[0] in 'fhe' and len(k)==3: W[:,i]*=ss(-.012,.012,P[:,0]*(1 if k[-1]=='L' else -1))
        if k[:2]=='fu': W[:,i]*=ss(J[k][1][1]+.06,J[k][1][1]-.05,P[:,1])
        if k[:2]=='hu': W[:,i]*=ss(J[k][1][1]+.07,J[k][1][1]-.05,P[:,1])
        if k[:2] in('e1','e2'): W[:,i]=0 if d else W[:,i]*ss(p.q(0,48)[1],p.q(0,34)[1],P[:,1])*20
        if k=='jaw': W[:,i]=0
    hz=J['head'][1];hs=ss(-.03,.03,(P-hz)@unit(np.array([0,.35,1.])));i=n.index('head');W/=W.sum(1,keepdims=True)
    e=[n.index(k) for k in n if k[0]=='e'];keep=W[:,e].sum(1);hw=hs*(P[:,1]>hz[1]-.09);W*=(1-hw)[:,None]*(1-0);W[:,e]+=0;W[:,i]+=hw
    if not d:
        for s,sg in(('L',1),('R',-1)): m=ss(p.q(0,50)[1],p.q(0,26)[1],P[:,1])*(P[:,0]*sg>0);j=n.index('e1'+s);W*=(1-m)[:,None];W[:,j]+=m
    return W,n
def lap(W,F,it):
    from scipy.sparse import coo_matrix;n=len(W);e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();A.data[:]=1;dg=np.asarray(A.sum(1)).ravel();dg[dg==0]=1
    for _ in range(it): W=.5*W+.5*(A@W)/dg[:,None]
    return W
