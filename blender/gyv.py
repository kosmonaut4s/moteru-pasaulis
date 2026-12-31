"""Diuka ir Ryžė pagal pozų lapą: kūnas ištemptas pagal šoninį kontūrą, veidas – pagal portretą, piešinys perkeltas ant formos, griaučiai ir judesiai sukurti čia."""
from glb import *;import sys,math;from PIL import Image,ImageFilter;from scipy import ndimage as nd;from scipy.spatial.transform import Rotation as Ro
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1));I4=np.asarray(Image.open('/home/claude/up/P4.png').convert('RGB')).astype(np.float32)
DOG=dict(k='d',u=.58/245,o=(290,0),foot=262.5,axis=640/3,tors=[(226,345,455,16),(238,315,490,30),(262,285,525,39),(305,255,558,45),(350,232,572,47),(400,226,578,46),(455,240,574,44),(520,256,568,42),(600,256,556,40),(680,241,532,39),(760,236,520,42),(840,238,535,46),(905,250,550,47),(955,272,550,43),(988,305,530,33),(1006,345,480,18)],
 neck=[((362,205),(212,330),34),((330,150),(196,270),35),((300,95),(180,225),35)],
 head=[(19,152,183,4),(26,146,192,9),(42,141,208,13),(62,138,220,15.5),(84,128,240,18),(104,104,252,24),(126,82,258,30),(150,66,260,34.5),(180,57,262,37),(215,53,264,38),(255,58,268,36),(290,75,262,31),(318,100,240,22),(332,130,210,11)],
 face=dict(c=136,eye=(326,130),chin=(400,262),k=.607),ear=[((13,24),268,26,4.5),((26,18.5),268,46,6),((38,22),270,58,6.5),((46,36),272,64,6),((49,53),274,60,5),((48,69),276,44,4),((45,82),278,14,2)],
 fl=[(400,392,520,22),(450,395,532,20),(520,412,536,17.5),(600,428,540,16),(660,436,534,15.5),(715,434,526,15.5),(748,408,522,17),(772,388,517,18),(787,392,512,16)],fx=25,
 bl=[(330,800,985,25),(420,800,1002,25),(490,835,1005,22),(550,868,1012,19),(600,898,1030,16.5),(650,928,1036,14.5),(700,952,1042,14),(745,955,1048,15.5),(770,940,1048,17),(787,945,1040,15)],bx=25,
 tail=[((955,262),(985,345),13),((1000,300),(1005,430),17),((1046,350),(1060,512),20),((1090,350),(1130,500),21),((1105,325),(1180,430),19),((1082,290),(1185,350),15),((1072,262),(1130,285),9),((1068,252),(1080,256),3)],
 jf=[(462,430),(474,570),(478,715)],jb=[(890,400),(950,585),(995,700)],hips=(880,340),spine=(620,350),neckj=(345,320),headj=(285,205),tailj=[(965,300),(1040,410),(1130,400)],earj=(18,18),furl=1.0,tag=(113,408,159,434))
CAT=dict(k='c',u=.46/183,o=(300,620),foot=188.5,axis=600/3,tors=[(160,215,305,12),(172,185,340,21),(192,163,365,29),(230,142,388,35),(280,139,398,36),(330,151,400,34),(390,155,402,33),(450,148,404,33),(520,131,400,34),(600,123,388,35),(670,127,380,36.5),(725,143,382,34),(760,168,372,26),(778,205,330,14)],
 neck=[((262,138),(150,250),27),((225,100),(128,232),28),((190,72),(110,218),29)],
 head=[(27,160,182,3.5),(33,146,192,9),(44,122,203,16),(60,98,209,22.5),(80,78,212,28.5),(102,65,215,33),(128,58,220,35.5),(155,58,226,35.5),(182,68,228,32),(205,88,220,24),(220,115,200,12)],
 face=dict(c=124,eye=(868,135),chin=(908,208),k=.63),ear=[((20,31),132,15.5,6),((24,21),134,12.5,4.5),((28.5,12),136,7.5,3),((32,4),137,1.4,1.2)],
 fl=[(330,262,392,16),(400,272,388,15),(460,283,370,13.5),(510,290,354,12.5),(540,276,347,13),(556,264,340,13.5),(567,268,334,12)],fx=18,
 bl=[(250,600,768,20),(330,610,772,20),(395,640,768,17),(440,672,766,14),(490,690,762,12.5),(530,684,757,13),(552,660,752,13.5),(565,662,746,12)],bx=19,
 tail=[((735,150),(745,225),9),((790,190),(772,262),10.5),((838,250),(795,320),11),((878,325),(822,378),11),((925,395),(872,445),10.5),((985,440),(945,490),10.5),((1035,440),(1005,505),10.5),((1062,460),(1052,490),5)],
 jf=[(325,345),(325,430),(322,515)],jb=[(700,300),(735,420),(727,510)],hips=(690,230),spine=(460,240),neckj=(245,225),headj=(180,165),tailj=[(745,190),(815,285),(915,425)],earj=(15,24),furl=.55,tag=(107,922,139,952))
FPS=20
def build(D):
    u=D['u'];ox,oy=D['o'];zof=D['axis'];Y=lambda y:(D['foot']-y/3)*u;Z=lambda x:(zof-x/3)*u
    bn=['Root','Hips','Spine','Neck','Head','Ear_L','Ear_R','Tail_1','Tail_2','Tail_3'];par=dict(Root=None,Hips='Root',Spine='Hips',Neck='Spine',Head='Neck',Ear_L='Head',Ear_R='Head',Tail_1='Hips',Tail_2='Tail_1',Tail_3='Tail_2');R={'Root':np.zeros(3)};pt=lambda p,x=0:np.array([x*u,Y(p[1]),Z(p[0])])
    R['Hips']=pt(D['hips']);R['Spine']=pt(D['spine']);R['Neck']=pt(D['neckj']);R['Head']=pt(D['headj'])
    ez=Z(D['ear'][0][1])
    for s,q in(('L',1),('R',-1)): R['Ear_'+s]=np.array([q*D['earj'][0]*u,Y(D['earj'][1]*3),ez])
    for i,p in enumerate(D['tailj']): R[f'Tail_{i+1}']=pt(p)
    for s,q in(('L',1),('R',-1)):
        for a,jn,x,pr in(('F',D['jf'],D['fx'],'Spine'),('B',D['jb'],D['bx'],'Hips')):
            for i,p in enumerate(jn): n=f'{a}{i+1}_{s}';bn.append(n);R[n]=pt(p,q*x);par[n]=pr if i==0 else f'{a}{i}_{s}'
    JI={n:i for i,n in enumerate(bn)};S=2048;AT=np.zeros((S,S,4),np.float32);AT[...,3]=255;A2=np.zeros((S,S,3),np.float32);OUT=[];smp=lambda px,py:np.stack([nd.map_coordinates(I4[...,c],[py*4,px*4],order=1,mode='nearest') for c in range(3)],-1)
    def spl(A,n): # glodus žiedų interpoliavimas
        A=np.asarray(A,float);t=np.linspace(0,len(A)-1,n);from_=np.interp;O=np.stack([np.interp(t,np.arange(len(A)),A[:,j]) for j in range(A.shape[1])],1);g=max(.6,n/len(A)*.38);E=nd.gaussian_filter1d(O,g,axis=0,mode='nearest');E[0],E[-1]=O[0],O[-1];return E
    def loft(rings,rect,wf,W_,n=26,m=11,sq=2.15,x0=0,both=True,fur=1.,pull=.93,fw=None,close=True,ch=None):
        """rings: (T_z,T_y,B_z,B_y,w) metrais; pusė žiedo iki veidrodžio, jei x0=0; kitaip pilnas žiedas ties x0"""
        A=spl(rings,n);full=x0!=0;ph=np.linspace(0,2*np.pi if full else np.pi,(2*m-1) if full else m);c=np.cos(ph);s=np.sin(ph);e=2/sq;cx=np.sign(c)*np.abs(c)**e;sx=np.sign(s)*np.abs(s)**e
        def pos(A,cx,sx): mid=(A[:,None,0:2]+A[:,None,2:4])/2;h=(A[:,None,0:2]-A[:,None,2:4])/2;q=mid+h*cx[None,:,None];return np.stack([x0+A[:,None,4]*sx[None],q[...,1],q[...,0]],-1),mid
        P,_=pos(A,cx,sx);vf=(np.minimum(ph,2*np.pi-ph)/np.pi);(rx,ry,rw,rh)=rect;UV=np.stack(np.broadcast_arrays(((rx+3+(rw-6)*np.linspace(0,1,n))/S)[:,None],((ry+3+(rh-6)*vf)/S)[None]),-1)
        # kepimas
        nB,mB=rw,rh;Ab=np.stack([np.interp(np.linspace(0,n-1,nB),np.arange(n),A[:,j]) for j in range(5)],1);pb=np.linspace(0,np.pi,mB);cb,sb=np.cos(pb),np.sin(pb);Pb,mid=pos(Ab,np.sign(cb)*np.abs(cb)**e,np.sign(sb)*np.abs(sb)**e);Pb=Pb.transpose(1,0,2);mid=np.broadcast_to(mid.transpose(1,0,2),Pb.shape[:2]+(2,))
        N=np.cross(np.gradient(Pb,axis=0),np.gradient(Pb,axis=1));N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-12;N*=np.sign((N[...,0]*(Pb[...,0]-x0)).sum()+1e-9)
        zy=mid+(np.stack([Pb[...,2],Pb[...,1]],-1)-mid)*pull;px=(zof-zy[...,0]/u)+ox;py=D['foot']-zy[...,1]/u+oy;col=smp(px,py);al=np.full(col.shape[:2],255.)
        if wf is not None:
            f=D['face'];k_=f['k'];fx=f['c']+(Pb[...,0]/u)/k_*(1 if D['k']=='d' else 1);fy=f['eye'][0]+(D['foot']-Pb[...,1]/u-f['eye'][1]/3)*(f['chin'][0]-f['eye'][0])/((f['chin'][1]-f['eye'][1])/3);cf=(smp(fx,fy)+smp(2*f['c']-fx,fy))/2 if 0 else smp(2*f['c']-fx,fy);w=wf(Pb,N)[...,None];col=col*(1-w)+cf*w;al=fw(fx-f['c'],fy) if fw else al
        if ch: # krūtinė iš priekinio vaizdo
            f_c,y0,y1,i0,i1,kx=ch;wc=sm(.22,.62,N[...,2]);yy=(D['foot']-Pb[...,1]/u)*3;tq=np.clip((yy-y0)/(y1-y0),0,1);cc_=smp(f_c-(Pb[...,0]-x0)/u*kx,i0+(i1-i0)*tq);col=col*(1-wc[...,None])+cc_*wc[...,None]
        lu=col.mean(2);pt_=np.ptp(col,axis=2);bad=(lu>150)&(pt_<26) if D['k']=='d' else (lu>160)&(pt_<14)
        if D['k']=='d': bad&=~((Pb[...,2]>Z(330))&(Pb[...,1]<Y(400))&(Pb[...,1]>Y(545)))
        if ch: bad&=~(N[...,2]>.35)
        if wf is None: ye=(col[...,0]-col[...,2]>95)&(col[...,0]>120) if D['k']=='d' else (col[...,0]-col[...,1]>95)&(col[...,2]>col[...,1]+8);bad|=nd.binary_dilation(ye,iterations=9)
        if bad.any() and not bad.all(): bad=nd.binary_dilation(bad,iterations=3);_,ix=nd.distance_transform_edt(bad,return_indices=True);col=col[ix[0],ix[1]]
        AT[ry:ry+rh,rx:rx+rw,:3]=col;AT[ry:ry+rh,rx:rx+rw,3]=al
        if fw is not None: # užmerktos akys
            sx=28 if D['k']=='d' else 18;dx=np.abs(fx-f['c'])-sx;dy=fy-f['eye'][0];ex,ey_=(9.5,8.5) if D['k']=='d' else (9.5,9.);m=(1-sm(.95,1.18,np.hypot(dx/ex,dy/ey_)))[...,None];c2=smp(2*f['c']-fx,f['eye'][0]-ey_*1.35+0*fy+dy*.12);cu=np.abs(dy-(3.2-5.2*(dx/ex)**2))<1.15;cu=(nd.gaussian_filter((cu&(np.abs(dx)<ex*.95)).astype(float),1.2))[...,None];A2[ry:ry+rh,rx:rx+rw,:3]=(col*(1-m*w)+c2*m*w)*(1-cu*w)+np.array([24,12,12.])*cu*w
        F=[];k=P.shape[1]
        for i in range(n-1):
            for j in range(k-1): a=i*k+j;b=a+k;F+=[(a,b,b+1),(a,b+1,a+1)]
        caps=[];P=P.reshape(-1,3);UV=UV.reshape(-1,2);F=np.array(F);cen=np.repeat(np.stack([np.full(n,x0),(A[:,1]+A[:,3])/2,(A[:,0]+A[:,2])/2],1),k,0)
        if full: Ls=[(P,1)]
        else: Ls=[(P,1),(P*[-1,1,1],-1)]
        ff=np.full(len(P),fur) if np.isscalar(fur) else fur(P)
        if close:
            for i in(0,n-1):
                a0=i*k;c_=cen[a0].copy();nx=cen[(1 if i==0 else n-2)*k];d_=c_-nx;d_/=np.linalg.norm(d_)+1e-9;P_=np.r_[Ls[0][0],[c_+d_*min(.006,A[i,4]*.35)]];z_=len(P_)-1;Ls=[(P_,1)] if full else [(P_,1),(P_*[-1,1,1],-1)];UV=np.r_[UV,[UV[a0+k//2]]];cen=np.r_[cen,[c_]];ff=np.r_[ff,[ff[a0]]];T_=np.array([(a0+j,a0+j+1,z_) for j in range(k-1)]);fn=np.cross(P_[T_[:,1]]-P_[T_[:,0]],P_[T_[:,2]]-P_[T_[:,0]]);fl=(fn@d_).sum()<0;caps.append((T_[:,::-1] if fl else T_))
        res=[]
        for P_,q in Ls:
            F_=F.copy();n_=nrm(P_,F_);o=((P_-cen*[q if not full else 1,1,1])*n_).sum()
            if o<0: F_=F_[:,::-1]
            if caps: cc=np.concatenate(caps);F_=np.r_[F_,cc if (full or q>0) else cc[:,::-1]]
            res.append([P_,F_,UV,ff])
        if full:
            q=res[0];res=[q,[q[0]*[-1,1,1],q[1][:,::-1],q[2],q[3]]]
        for i,(P_,F_,UV_,f_) in enumerate(res):
            J,Wt=W_(P_);OUT.append(dict(P=P_,F=F_,UV=UV_,C=f_,J=J,W=Wt))
    def W(*L): # [(kaulas, svoris)]
        def f(P):
            w=np.stack([np.broadcast_to(g(P),len(P)) if callable(g) else np.full(len(P),g) for _,g in L],1);o=np.argsort(-w,1)[:,:4];w_=np.take_along_axis(w,o,1);w_=np.maximum(w_,0);J=np.array([JI[b] if isinstance(b,str) else 0 for b,_ in L])[o]
            if J.shape[1]<4: J=np.pad(J,((0,0),(0,4-J.shape[1])));w_=np.pad(w_,((0,0),(0,4-w_.shape[1])))
            return J,w_/w_.sum(1,keepdims=True)
        return f
    ring=lambda L:[(Z(x),Y(t),Z(x),Y(b_),w*u) for x,t,b_,w in L];zS=R['Spine'][2];zH=R['Hips'][2];zN=R['Neck'][2];L_=zS-zH
    fr=lambda P:sm(zH+L_*.15,zH+L_*1.0,P[:,2]);nk=lambda P:sm(zN-.02,zN+.10,P[:,2])*.45
    loft(ring(D['tors']),(0,0,1300,820),None,W(('Hips',lambda P:1-fr(P)),('Spine',lambda P:fr(P)*(1-nk(P))),('Neck',lambda P:fr(P)*nk(P))),n=34,m=13,sq=2.2,fur=lambda P:.55+.35*sm(Y(400),Y(560),P[:,1]),ch=(148,330,545,137,212,.92) if D['k']=='d' else (124,190,350,956,1003,.95))
    nr=[(Z(a[0]),Y(a[1]),Z(b_[0]),Y(b_[1]),w*u) for a,b_,w in D['neck']];r0=np.array(nr[0]);n0=r0.copy();n0[0]-=.02;n0[2]-=.03;n0[4]*=.95
    d_=lambda P:sm(0,1,((P-R['Neck'])@(R['Head']-R['Neck']))/((R['Head']-R['Neck'])@(R['Head']-R['Neck'])));loft([n0]+nr,(1300,0,740,520),None,W(('Spine',lambda P:(1-d_(P))*.55),('Neck',lambda P:.45+.35*(1-abs(2*d_(P)-1))),('Head',lambda P:d_(P))),n=12,m=12,fur=.7,ch=(100,230,350,392,404,.2) if D['k']=='d' else (124,150,260,957,968,.6))
    mxz=Z(D['head'][0][0]);xe=Z(D['head'][5][0]);hs=D['k']=='d'
    def wf(P,N): return sm(.10,.48,N[...,2]+.10*sm(xe-.03,xe+.02,P[...,2]))*sm(Z(D['head'][9 if hs else 7][0]),xe,P[...,2]-.0)
    def eyes(dx,y): # akys, nosis ir burna – be kailio
        e=D['face']['eye'][0];sx=28 if hs else 18;m=np.hypot((np.abs(dx)-sx)/(9.5 if hs else 8.5),(y-e)/(8.5 if hs else 8.))<1;no=np.hypot(dx/(13 if hs else 6),(y-(e+(24 if hs else 19)))/(9 if hs else 5))<1;mo=(np.abs(dx)<(15 if hs else 0))&(y>e+(41 if hs else 99))&(y<e+70);return np.where(m|no|mo,60.,255.)
    zz=lambda P:sm(Z(D['head'][4][0]),Z(D['head'][8][0]),P[:,2]);loft([(Z(x),Y(t),Z(x+ (0)),Y(b_),w*u) for x,t,b_,w in D['head']],(0,820,1100,1000),wf,W(('Head',1.)),n=34,m=17,sq=2.25,fur=lambda P:(.12+.62*(1-sm(Z(D['head'][9][0]),Z(D['head'][3][0]),P[:,2]))) if hs else (.06+.5*(1-sm(Z(D['head'][9][0]),Z(D['head'][4][0]),P[:,2]))),pull=.95,fw=eyes)
    # ausys
    E=[(z_,y_,x_,hw_,th) for (x_,y_),z_,hw_,th in D['ear']];
    def ear():
        A=spl([(x_*u,(D['foot']-y_)*u,Z(z_),hw_/3*u*(1 if hs else 1),th*u) for z_,y_,x_,hw_,th in E],14);T=np.gradient(A[:,:2],axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);m=16;ph=np.linspace(0,2*np.pi,m+1);P=[];UV=[];rx,ry,rw,rh=1110,1330,440,480;xs=A[:,0]/u;f=D['face']
        for i in range(14):
            n_=np.array([T[i,1],-T[i,0]]);
            for a in ph: # ausies plokštuma: x-y kryptis T, plotis – z (šuo) arba skersai x (katė)
                if hs: q=np.array([A[i,0]+n_[0]*np.sin(a)*A[i,4]*1.3,A[i,1]+n_[1]*np.sin(a)*A[i,4]*1.3,A[i,2]+np.cos(a)*A[i,3]])
                else: q=np.array([A[i,0]+np.cos(a)*A[i,3]*1.55*.8,A[i,1]+np.cos(a)*A[i,3]*-.45,A[i,2]+np.sin(a)*A[i,4]-.0])
                P.append(q);UV.append((i/13,.5+.5*np.sin(a) if hs else (.25+.25*np.cos(a) if np.sin(a)>-1e-6 else .75-.25*np.cos(a))))
        P=np.array(P);UV=np.array(UV);k=m+1;F=np.array([t for i in range(13) for j in range(m) for t in((i*k+j,(i+1)*k+j,(i+1)*k+j+1),(i*k+j,(i+1)*k+j+1,i*k+j+1))]);cen=np.repeat(A[:,:3],k,0)
        if ((P-cen)*nrm(P,F)).sum()<0: F=F[:,::-1]
        if hs: g=np.mgrid[0:rh,0:rw];s_=g[1]/rw;t_=g[0]/rh;yy=np.interp(s_,[0,1],[66,222]);l_=np.interp(yy,[60,90,140,190,225],[212,214,226,240,258]);r_=np.interp(yy,[60,90,140,190,225],[290,330,338,316,276]);fx=(l_+(r_-l_)*(.08+.84*t_))/3+ox;fy=yy/3+oy
        else:
            g=np.mgrid[0:rh,0:rw];s_=g[1]/rw;t_=g[0]/rh;fr_=t_<.5;q_=np.where(fr_,t_*4-1,3-t_*4);wi=np.interp(s_,[0,.35,.75,1],[13.5,12,6.5,1.2])*.86;fx=np.interp(s_,[0,1],[90,74.5])-q_*wi;fy=np.interp(s_,[0,1],[849,817])+q_*wi*.42;fx=np.where(fr_,fx,105+q_*8);fy=np.where(fr_,fy,845+s_*8)
        col=smp(fx,fy);lu=col.mean(2);bad=(lu>(150 if hs else 215))&(np.ptp(col,axis=2)<(26 if hs else 24))
        if bad.any() and not bad.all(): bad=nd.binary_dilation(bad,iterations=4);_,ix=nd.distance_transform_edt(bad,return_indices=True);col=col[ix[0],ix[1]]
        AT[ry:ry+rh,rx:rx+rw,:3]=col;uv=np.stack([(rx+4+(rw-8)*UV[:,0])/S,(ry+4+(rh-8)*UV[:,1])/S],1);t=np.repeat(np.linspace(0,1,14),k);wt=sm(.02,.45,t)*(1 if hs else .85)
        for q,s in((1,'L'),(-1,'R')): J=np.tile([JI['Head'],JI['Ear_'+s],0,0],(len(P),1));OUT.append(dict(P=P*[q,1,1],F=F if q>0 else F[:,::-1],UV=uv,C=np.full(len(P),.95 if hs else .22),J=J,W=np.c_[1-wt,wt,0*t,0*t]))
    ear()
    # kojos ir uodega
    def leg(L,x,a,pr,rect):
        y1,y2=R[f'{a}2_L'][1],R[f'{a}3_L'][1];yt=Y(L[0][0]);wb=lambda P:(1-sm(0,(yt-y1)*.62,yt-P[:,1]))*.9;w2=lambda P:sm(y1+.022,y1-.022,P[:,1]);w3=lambda P:sm(y2+.016,y2-.016,P[:,1])
        def Wq(P): s='L' if P[:,0].mean()>0 else 'R';return W((pr,lambda P:wb(P)),(f'{a}1_{s}',lambda P:(1-wb(P))*(1-w2(P))),(f'{a}2_{s}',lambda P:(1-wb(P))*w2(P)*(1-w3(P))),(f'{a}3_{s}',lambda P:(1-wb(P))*w3(P)))(P)
        rr=[(Z(f),Y(y),Z(b_),Y(y),w*u) for y,f,b_,w in L];y,f,b_,w=L[-1];rr+=[(Z(f+(b_-f)*.12),Y(y+2.0),Z(b_-(b_-f)*.12),Y(y+2.0),w*u*.7)];loft(rr,rect,None,Wq,n=22,m=8,sq=2.2,x0=x*u,fur=lambda P:(.15+.55*sm(.03,.16,P[:,1])),pull=.80 if hs else .60)
    leg(D['fl'],D['fx'],'F','Spine',(1300,520,370,400));leg(D['bl'],D['bx'],'B','Hips',(1670,520,370,400))
    tj=[R[f'Tail_{i}'] for i in(1,2,3)];tr=[(Z(a[0]),Y(a[1]),Z(b_[0]),Y(b_[1]),w*u) for a,b_,w in D['tail']];nT=20
    def tw(P): # svoris pagal žiedą
        k=(len(P)-2)//nT;s=np.r_[np.repeat(np.linspace(0,1,nT),k),0,1];a=sm(.0,.10,s);b_=sm(.24,.42,s);c=sm(.55,.75,s);J=np.tile([JI['Hips'],JI['Tail_1'],JI['Tail_2'],JI['Tail_3']],(len(P),1));return J,np.c_[1-a,a*(1-b_),b_*(1-c),c]
    loft(tr,(1300,930,740,390),None,tw,n=nT,m=9,fur=1.0 if hs else .6,pull=.90)
    body={k:np.concatenate([o[k] for o in OUT]) for k in('P','UV','C','J','W')};n=0;F=[]
    for o in OUT: F.append(o['F']+n);n+=len(o['P'])
    body['F']=np.concatenate(F);key=np.round(body['P'],5);un,iv=np.unique(key,axis=0,return_inverse=True);iv=iv.ravel();body['N']=nrm(un,iv[body['F']])[iv];body['C']=np.clip(body['C']*D['furl'],0,1)
    # antkaklis ir pakabukas
    TX=D['tag'];tg=smp(*np.meshgrid(np.linspace(TX[0],TX[2],400),np.linspace(TX[1],TX[3],240)));AT[1810:2040+10,1110:1510,:3]=np.asarray(Image.fromarray(np.clip(tg,0,255).astype('uint8')).resize((400,238),Image.LANCZOS))[:238]
    r=np.array(nr[0])*.55+np.array(nr[1])*.45 if hs else np.array(nr[0])*.62+np.array(nr[1])*.38;ph=np.linspace(0,2*np.pi,41);b2=np.linspace(0,2*np.pi,9);mid=np.array([0,(r[1]+r[3])/2,(r[0]+r[2])/2]);h=np.array([0,(r[1]-r[3])/2,(r[0]-r[2])/2]);hn=h/np.linalg.norm(h);ax=np.cross([1,0,0],hn);P=[];C=[];rc=[.0072*u/.00237*1.6,.0115*u/.00237*1.3];kk=1.05
    for a in ph:
        o=mid+h*np.cos(a)*kk+np.array([r[4],0,0])*np.sin(a)*kk;dr=(o-mid)/np.linalg.norm(o-mid)
        for b_ in b2: P.append(o+dr*np.cos(b_)*rc[0]*.55+ax*np.sin(b_)*rc[1]);C.append([.55,.008,.015,1] if hs else [.80,.035,.26,1])
    F=np.array([t for i in range(40) for j in range(8) for t in((i*9+j,(i+1)*9+j,(i+1)*9+j+1),(i*9+j,(i+1)*9+j+1,i*9+j+1))]);P=np.array(P)
    if ((P-np.repeat(P.reshape(41,9,3).mean(1),9,0))*nrm(P,F)).sum()<0: F=F[:,::-1]
    col_=dict(P=P,F=F,C=np.array(C),J=np.tile([JI['Neck'],JI['Spine'],0,0],(len(P),1)),W=np.tile([.75,.25,0,0],(len(P),1)))
    bt=mid-h*kk;tw_,th_=(TX[2]-TX[0])*D['face']['k']*u*.62,(TX[3]-TX[1])*D['face']['k']*u*.62;ct=bt+np.array([0,-th_*1.0,.016]);
    gx,gy=np.meshgrid(np.linspace(-1,1,9),np.linspace(1,-1,7));zb=.010*np.sqrt(np.clip(1-(gx**2+gy**2)*.45,0,1));tP=np.stack([ct[0]+gx*tw_,ct[1]+gy*th_,ct[2]+zb],-1).reshape(-1,3);tU=np.stack([(1114+(gx+1)/2*392)/S,(1814+(1-gy)/2*230)/S],-1).reshape(-1,2);tF=np.array([t for i in range(6) for j in range(8) for t in((i*9+j,(i+1)*9+j,(i+1)*9+j+1),(i*9+j,(i+1)*9+j+1,i*9+j+1))]);tag=dict(P=tP,F=tF,UV=tU,J=np.tile([JI['Neck'],JI['Spine'],0,0],(len(tP),1)),W=np.tile([.75,.25,0,0],(len(tP),1)))
    # ženkliuko kaukė
    t=AT[1810:2048,1110:1510];lu=t[...,:3].mean(2);ok=(t[...,0]-t[...,2]>70);ok=nd.binary_fill_holes(nd.binary_opening(ok,iterations=3));l,c_=nd.label(ok);
    if c_: z=nd.sum(ok,l,range(1,c_+1));ok=l==(np.argmax(z)+1)
    t[...,3]=np.where(ok,255,0);AT[1810:2048,1110:1510]=t
    return dict(A2=A2,D=D,R=R,bn=bn,par=par,JI=JI,body=body,col=col_,tag=tag,AT=AT)
# ---------- judesiai: visi kampai pasaulio x ašyje (neigiamas – pirmyn/aukštyn) ----------
def clips(M):
    R,par,D=M['R'],M['par'],M['D'];dog=D['k']=='d';A0={}
    def rest(a,b_): v=R[b_]-R[a];return math.atan2(-v[2],-v[1]) # kampas nuo „žemyn“, + atgal
    for a in 'FB':
        for i in(1,2): A0[f'{a}{i}']=rest(f'{a}{i}_L',f'{a}{i+1}_L')
        A0[f'{a}3']=0
    def make(nm,T,fn,ground=True):
        n=int(round(T*FPS))+1;t=np.linspace(0,1,n);G={};q=fn(t);WX={'Root':np.zeros(n)};L={}
        for b in M['bn']:
            if b=='Root': continue
            g=q.get(b,0);p=par[b]
            if b[0] in 'FB' and b[1] in '123': wa=np.broadcast_to(g,n)-(A0[b[:2]] if b[1]!='3' else 0);wx=wa if b in q else WX[p] # pasaulio posūkis
            else: wx=WX[p]+np.broadcast_to(g,n)
            WX[b]=np.asarray(wx,float);y=np.broadcast_to(q.get(b+'_y',0),n);z=np.broadcast_to(q.get(b+'_z',0),n);L[b]=Ro.from_euler('YXZ',np.stack([y,WX[b]-WX[p],z],1))
        hy=np.broadcast_to(q.get('y',0),n).astype(float).copy();hz=np.broadcast_to(q.get('z',0),n).astype(float);pos={'Root':(np.zeros((n,3)),Ro.identity(n))}
        for b in M['bn'][1:]:
            p=par[b];pp,pr=pos[p];o=R[b]-R[p];o=np.broadcast_to(o,(n,3))+(np.stack([0*hy,hy,hz],1) if b=='Hips' else 0);pos[b]=(pp+pr.apply(o),pr*L[b])
        if ground: # letenos liečia žemę
            lo=np.full(n,9.)
            for s in 'LR':
                for a in 'FB':
                    pp,pr=pos[f'{a}3_{s}'];h=R[f'{a}3_L'][1]
                    for off in((0,-h,.0),(0,-h,.05),(0,-h,-.03)): lo=np.minimum(lo,(pp+pr.apply(np.array(off)))[:,1])
            if ground=='body': lo=np.minimum(lo,q['low'](pos))
            hy-=nd.gaussian_filter1d(lo,1.,mode='wrap' if nm not in('sit','sleep') else 'nearest')
        G['L']=L;G['h']=np.stack([0*hy,hy,hz],1)+R['Hips'];return nm,T,n,G
    S_=lambda t,p=0,f=1:np.sin(2*np.pi*(t*f+p));up=lambda x:np.maximum(0,x);k=1. if dog else .92
    def wag(t,a,f): return {'Tail_1_y':a*S_(t,0,f),'Tail_2_y':a*.8*S_(t,-.12,f),'Tail_3_y':a*.8*S_(t,-.24,f)}
    def gait(t,am,li,ph,sp=1.):
        q={}
        for s,a,p in ph:
            w=S_(t,p);c=np.cos(2*np.pi*(t+p));bend=up(c)
            if a=='F': q[f'F1_{s}']=A0['F1']-am*w-.10*bend;q[f'F2_{s}']=A0['F2']-am*.8*w+li*bend;q[f'F3_{s}']=.0+li*1.2*bend-am*.2*w
            else: q[f'B1_{s}']=A0['B1']-am*.9*w-li*.35*bend;q[f'B2_{s}']=A0['B2']-am*.8*w+li*.75*bend;q[f'B3_{s}']=li*.7*bend-am*.1*w
        return q
    def idle(t): return {'Spine':.012*S_(t),'Neck':-.02*S_(t,.1),'Head':.03*S_(t,.2),'Head_z':.05*S_(t,.3),'Ear_L_z':.05*S_(t,.1,2),'Ear_R_z':-.05*S_(t,.1,2),**wag(t,.42 if dog else .20,3 if dog else 1),**{f'{a}{i}_{s}':A0[f'{a}{i}'] for a in 'FB' for i in(1,2,3) for s in 'LR'}}
    def alt(t): q=idle(t);e=sm(0,.18,t)*(1-sm(.8,1,t));q['Head_z']=.36*e*(1 if dog else -1);q['Head_y']=.35*e*S_(t,.05);q['Neck']=-.10*e;return q
    WK=[('L','F',0),('R','B',.08),('R','F',.5),('L','B',.58)]
    def walk(t): return {**gait(t,.42*k,.62,WK),'Neck':.05*S_(t,0,2),'Head':-.05*S_(t,.05,2),'Hips_z':.035*S_(t,.2),'Spine_z':-.05*S_(t,.2),'Hips_y':.05*S_(t),'Spine_y':-.07*S_(t),'y':.006*S_(t,0,2),**wag(t,.30,2),'Ear_L_z':.10*S_(t,0,2),'Ear_R_z':-.10*S_(t,0,2)}
    def run(t): q=gait(t,.85*k,.9,[('L','F',0),('R','F',.09),('L','B',.46),('R','B',.55)]);b=S_(t,.12);q.update({'Hips':-.20*b,'Spine':.32*b,'Neck':-.18*b-.05,'Head':.06*b+.12,'y':.05*S_(t,.33),**{f'Tail_{i}':-.25+.18*S_(t,-.1*i) for i in(1,2,3)},'Ear_L_z':.35+.3*S_(t,.2),'Ear_R_z':-.35-.3*S_(t,.2)});return q
    def jump(t):
        c=sm(0,.18,t)*(1-sm(.18,.34,t))+sm(.66,.76,t)*(1-sm(.80,1,t));f=sm(.24,.38,t)*(1-sm(.56,.70,t));q={'Hips':-.28*f+.10*c,'Spine':.05*f,'Neck':-.15*f+.12*c,'Head':.18*f,**wag(t,.5,4),'Ear_L_z':.7*f-.1*c,'Ear_R_z':-.7*f+.1*c}
        for s in 'LR': q.update({f'F1_{s}':A0['F1']-.25*c-.95*f,f'F2_{s}':A0['F2']+.35*c+.05*f,f'F3_{s}':.8*f,f'B1_{s}':A0['B1']-.45*c+.75*f,f'B2_{s}':A0['B2']+.45*c+.75*f,f'B3_{s}':.9*f})
        q['hop']=.26*np.sin(np.pi*np.clip((t-.24)/.46,0,1));return q
    def eat(t): e=np.ones_like(t);n_=.05*S_(t,0,6);q=idle(t);q.update({'Spine':.16*e,'Neck':.95*e,'Head':-.10+n_,'Head_z':0,**{f'F1_{s}':A0['F1']-.10 for s in 'LR'}});return q
    def sit_(t):
        q={'Hips':-.82,'Spine':.04+.012*S_(t),'Neck':.26-.02*S_(t,.1),'Head':.50+.03*S_(t,.2),'Head_z':.10*S_(t,.25),'Tail_1':.85 if dog else .78,'Tail_2':.10 if dog else .05,'Tail_3':0. if dog else -.05,**wag(t,.42 if dog else .25,3 if dog else 1),'Ear_L_z':.04*S_(t,0,2),'Ear_R_z':-.04*S_(t,0,2)}
        for i,s in enumerate('LR'): q.update({f'F1_{s}':.06,f'F2_{s}':-.04,f'F3_{s}':0.,f'B1_{s}':-1.42,f'B2_{s}':1.02,f'B3_{s}':-.02,f'B1_{s}_z':(.22 if s=='L' else -.22)})
        return q
    def sleep(t):
        b=.02*S_(t);q={'Hips':.02,'Spine':.05+b,'Neck':.62-b,'Head':-.42,'Head_z':.12,'Tail_1':.75,'Tail_1_y':.5,'Tail_2_y':.7,'Tail_3_y':.7,'Tail_2':-.35,'Ear_L_z':-.05,'Ear_R_z':.05}
        for s in 'LR': q.update({f'F1_{s}':.55,f'F2_{s}':-1.50,f'F3_{s}':-1.35,f'B1_{s}':-1.25,f'B2_{s}':1.25,f'B3_{s}':-.05,f'B1_{s}_z':.2 if s=='L' else -.2})
        q['low']=lambda pos:np.full(len(t),9.);return q
    def call(t): e=up(S_(t,0,2))**.7;q=idle(t);q.update({'Neck':-.12-.10*e,'Head':-.28*e+.05,'Head_z':0,'Spine':-.03*e,**wag(t,.55 if dog else .3,4 if dog else 1),'Ear_L_z':.25*e,'Ear_R_z':-.25*e});return q
    sit=sit_
    # sėdint priekinės ir galinės letenos turi liesti tą pačią žemę
    def paws(an):
        q0=dict(sit(np.linspace(0,1,2)));q0['Hips']=an;return q0
    best=(9,-.8)
    for an in np.linspace(-1.0,-.30,36):
        _,_,_,G=make('x',.05,lambda t,an=an:{k:(np.asarray(v).flat[0] if np.ndim(v) else v) for k,v in paws(an).items()},False);L=G['L'];hy=0
        def fk(ch):
            p=np.zeros(3);r=Ro.identity();pr='Root'
            for b in ch: p=p+r.apply(R[b]-R[pr]);r=r*L[b][0];pr=b
            return min((p+r.apply([0,-R[ch[-1]][1],z]))[1] for z in(0,.05,-.03))
        d=abs(fk(['Hips','Spine','F1_L','F2_L','F3_L'])-fk(['Hips','B1_L','B2_L','B3_L']))
        if d<best[0]: best=(d,an)
    print('sėdi',D['k'],best);s0=sit;sit=lambda t:{**s0(t),'Hips':best[1],'Neck':s0(t)['Neck']+(-.82-best[1])*.45,'Head':s0(t)['Head']+(-.82-best[1])*.5}
    C=[make('idle',2.,idle),make('idle_alt',2.8,alt),make('walk',.85,walk),make('run',.55,run),make('jump',1.25,jump),make('eat',2.4,eat),make('sit',2.4,sit),make('sleep',3.2,sleep),make('call',1.6,call)]
    for nm,T,n,G in C:
        if nm=='jump': G['h'][:,1]+=jump(np.linspace(0,1,n))['hop']
        if nm=='run': G['h'][:,1]+=.03*np.maximum(0,np.sin(2*np.pi*(np.linspace(0,1,n)+.30)))
        if nm=='sleep': G['h'][:,1]=(R['Hips'][1]-Y0(D))+.004 # pilvas ant žemės
    return C
Y0=lambda D:(D['foot']-max(b for _,_,b,_ in D['tors'])/3)*D['u']
for D in(DOG,CAT):
    M=build(D);w=W();bn,R,par=M['bn'],M['R'],M['par'];idx={}
    for n in bn: p=par[n];w.j['nodes'].append(dict(name=n,translation=[float(v) for v in (R[n]-(R[p] if p else 0))]));idx[n]=len(w.j['nodes'])-1;p and w.j['nodes'][idx[p]].setdefault('children',[]).append(idx[n])
    w.j['scenes'][0]['nodes'].append(idx['Root']);I=np.tile(np.eye(4),(len(bn),1,1))
    for i,n in enumerate(bn): I[i,3,:3]=-R[n]
    w.j['skins']=[dict(joints=[idx[n] for n in bn],inverseBindMatrices=w.acc(I.reshape(-1,16).astype('f4'),5126,'MAT4'),skeleton=idx['Root'])]
    b=M['body'];w.mesh('kunas',b['P'],b['F'],b['N'],b['UV'],np.c_[b['C'],0*b['C'],0*b['C'],0*b['C']+1],b['J'],b['W'],'kailis',0);c=M['col'];w.mesh('daiktai',c['P'],c['F'],None,None,c['C'],c['J'],c['W'],'daiktai',0);t=M['tag'];w.mesh('zenklas',t['P'],t['F'],None,t['UV'],None,t['J'],t['W'],'zenklas',0);w.j['animations']=[]
    for nm,T,n,G in clips(M):
        ti=w.acc(np.linspace(0,T,n).astype('f4'),5126,'SCALAR',mm=True);an=dict(name=nm,channels=[],samplers=[])
        for bb,r in G['L'].items():
            q=r.as_quat()
            for i in range(1,n):
                if q[i]@q[i-1]<0: q[i]=-q[i]
            an['samplers'].append(dict(input=ti,output=w.acc(np.round(q*32767).astype('i2'),5122,'VEC4',norm=True),interpolation='LINEAR'));an['channels'].append(dict(sampler=len(an['samplers'])-1,target=dict(node=idx[bb],path='rotation')))
        an['samplers'].append(dict(input=ti,output=w.acc(G['h'].astype('f4'),5126,'VEC3'),interpolation='LINEAR'));an['channels'].append(dict(sampler=len(an['samplers'])-1,target=dict(node=idx['Hips'],path='translation')));w.j['animations'].append(an)
    k=D['k'];w.save(f'w/{k}.glb');print(k,len(b['F']),'tri');im=Image.fromarray(np.clip(M['AT'],0,255).astype('uint8'),'RGBA');im.save(f'w/kailis-{k}.png');im.save(f'w/kailis-{k}.webp',quality=90,exact=True)
    A=M['AT'].copy();z=M['A2'].sum(2)>0;A[z,:3]=M['A2'][z];Image.fromarray(np.clip(A,0,255).astype('uint8'),'RGBA').save(f'w/kailis-{k}2.webp',quality=90,exact=True);im.convert('RGB').resize((1024,1024)).save(f'/tmp/at-{k}.png')
