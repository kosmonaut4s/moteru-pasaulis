from pm import *
import cv2
rng=np.random.default_rng(5)
MAP={'d':dict(face=('d-ramus',380,2778,[-20,10,75,103,127,150,200],[0,40,230,352,415,470,560],0),chest=('d-sedi',364,1800,[150,170,215,330,400,512],[280,320,375,690,760,890],0),top=('d-nug',252,2150,[640,560,500,120,40],[130,235,315,850,880],0)),
     'c':dict(face=('c-ziuri',217,2500,[-10,3,22,72,90,113,131,170],[8,14,65,226,294,335,384,420],.05),chest=('c-sedi',188,2080,[120,150,180,285,376],[322,372,405,600,815],0),top=('c-nug',232,2150,[700,600,540,230,150],[60,205,250,690,712],0))}
AT=(1536,1536);SLOT=dict(side=(0,0),face=(768,0),chest=(0,630),top=(768,840))
def clean(n,a,kind):
    r,g,b,al=[a[...,i] for i in range(4)];mx=a[...,:3].max(-1);mn=a[...,:3].min(-1);sat=(mx-mn)/np.maximum(mx,1)
    if kind=='d': m=(sat>.55)&(mx>70)&(r>g*1.25)
    else: m=(r>150)&(b>g*1.12)&(r-g>60)
    if 'des' in n and kind=='d': m[:,740:]=0
    if n=='d-ramus': m[:290]=0
    if n=='c-ziuri': m[:372]=0
    if n=='c-sedi': m[:300]=0
    if n=='c-des': m[:70]=0
    if n=='c-nug': m=(b>95)&(mx>170);m[:165]=0;m[230:]=0;m[165:215]|=al[165:215]>0 if 0 else False
    def R(x0,y0,x1,y1): m[y0:y1,x0:x1]=1
    if n=='c-ziuri': R(150,405,290,560);R(60,385,370,425)
    if n=='c-sedi': R(125,340,245,470);R(50,310,320,362)
    if n=='c-des': R(660,160,700,215)
    if n=='d-ramus': R(310,500,490,613)
    if n=='d-sedi': R(290,320,430,460)
    if n=='d-des': R(580,205,615,265)
    m=nd.binary_dilation(m,iterations=7);b_=a.copy();b_[...,3]=np.where(m,0,al);f=fill(b_,er=9 if kind=='d' else 5);f=cv2.inpaint(np.clip(f,0,255).astype('uint8'),m.astype('uint8'),5,cv2.INPAINT_TELEA);
    if m.any(): # įpiešta vieta gauna kailio raštą iš gretimo ruožo
        sh=np.roll(f,(-46 if 'nug' not in n else 40),0).astype(float);lo=cv2.GaussianBlur(sh,(0,0),9);w=nd.gaussian_filter(m.astype(float),2)[...,None];f=f+(sh-lo)*w*.9
    return np.clip(f,0,255)
def atlas(kind):
    A=np.zeros((AT[1],AT[0],3))
    for s,n in dict(side=kind+'-des',**{k:v[0] for k,v in MAP[kind].items()}).items():
        f=clean(n,art(n),kind);sc=1
        if s in('chest','top'): sc=min(1,(AT[1]-SLOT[s][1])/f.shape[0]);f=cv2.resize(f,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
        x,y=SLOT[s];h,w=f.shape[:2];h=min(h,AT[1]-y);w=min(w,AT[0]-x);
        # fono užpildas
        H=(630 if s=='side' else 840 if s=='face' else AT[1]);A[y:H,x:min(AT[0],x+768)]=cv2.copyMakeBorder(f[:h,:w],0,H-y-h,0,768-w,cv2.BORDER_REPLICATE);MAP[kind].setdefault('sc',{})[s]=sc
    if kind=='d': pass
    return A
def uv(kind,s,P,p):
    px=P[:,2]*p.U+p.X0;py=p.Y0-P[:,1]*p.U;x0,y0=SLOT[s];sc=MAP[kind]['sc'][s]
    if s=='side': u,v=np.clip(px,3,757),np.clip(py,3,508 if kind=='d' else 372)
    else:
        n,cx,k,a,b,sh=MAP[kind][s];u=cx+P[:,0]*k
        if s=='top':
            i=np.argsort(a);v=np.interp(px,np.array(a)[i],np.array(b)[i])
        else: v=np.interp(py,a,b)+sh*(u-cx)
        im=Image.open(AR+n+'.webp').size;u=np.clip(u,3,im[0]-4);v=np.clip(v,3,im[1]-4)
    return np.stack([(u*sc+x0)/AT[0],(v*sc+y0)/AT[1]],1)
def ears(p): # plokščios nulinkusios ausys
    R,C=10,9;Ps=[];Fs=[]
    for sg in(1,-1):
        g=[]
        for r in range(R+1):
            t=r/R;w=.036+.018*np.sin(np.pi*min(1,t*.8+.12));w*=1 if t<.75 else np.sqrt(max(.05,1-((t-.75)/.26)**2))
            c=np.array(p.q(618-8*t,22+16*t+84*t*t,(46+60*np.sin(t*1.45)**.75)))
            for s in range(C+1):
                a=(s/C-.5)*2;side=np.array([-.45*(1-t*.3),0,1]);side/=np.linalg.norm(side);o=c+side*a*w;o[0]+=.010*(1-a*a)*(1-.3*t);o[1]-=.010*a*a*(1-t);g.append([o[0]*sg,o[1],o[2]])
        f=[]
        for r in range(R):
            for s in range(C): i=r*(C+1)+s;f+=[[i,i+1,i+C+2],[i,i+C+2,i+C+1]]
        g=np.array(g);f=np.array(f);n=norm(g,f)
        if n[(R//2)*(C+1)+C//2][0]*sg<0: f=f[:,::-1]
        Ps.append(g);Fs.append(f+len(g)*len(Ps[:-1]))
    P=np.concatenate(Ps);F=np.concatenate(Fs);return P,F,np.tile(np.repeat(np.arange(R+1)/R,C+1),2)
def flow(p,P,N,part,W,n):
    J=p.J;d=np.tile([0,-.45,-1.],(len(P),1)).astype(float);dom=np.array(n)[W.argmax(1)];hz=J['head'][1]
    leg=np.array([k[:2] in('fl','ff','hl','hm','hf') for k in dom]);up=np.array([k[:2] in('fu','hu') for k in dom]);tail=np.array([k[0]=='t' for k in dom]);head=np.isin(dom,['head','jaw','e1L','e1R','e2L','e2R'])
    d[leg]=[0,-1,-.28];d[up]=[0,-1,-.55];b=(N[:,1]<-.3)&~head&~leg;d[b]=[0,-.9,-.8];c=(N[:,2]>.45)&~head&~leg;d[c]=[0,-1,-.05]
    for a,k in((J['t1'][1],J['t2'][1]),(J['t2'][1],J['t3'][1]),(J['t3'][1],J['t4'][1])): pass
    ts=[J[f't{i}'][1] for i in range(1,5)];ts.append(ts[-1]+(np.array([0,-.035,-.012]) if p.kind=='d' else np.array([0,-.002,-.045])))
    for i in np.where(tail)[0]: k=int(dom[i][1])-1;d[i]=unit(ts[k+1]-ts[k])+N[i]*.25*(p.kind=='d')
    h=np.where(head)[0];v=unit(P[h]-(p.nose-[0,0,.01]));v[:,1]-=.25*ss(.02,.05,np.abs(P[h,0]));d[h]=v
    d=d-(d*N).sum(1)[:,None]*N*.92;return unit(d),dict(leg=leg,up=up,tail=tail,head=head)
def length(p,P,N,M):
    k=p.kind;A=np.abs(P[:,0]);L=np.full(len(P),.020 if k=='d' else .0125);px=P[:,2]*p.U+p.X0;py=p.Y0-P[:,1]*p.U
    if k=='d':
        L+=.018*ss(-.2,-.8,N[:,1])*~M['leg'];L=np.where(M['up'],.027,L);L=np.where(M['leg'],.013+.022*ss(.0,-.8,N[:,2])*ss(480,430,py)*ss(.0,1,1),L);L=np.where(M['leg']&(py>470),.007,L)
        L=np.where(M['tail'],.052+.034*ss(190,320,py),L);ch=(N[:,2]>.35)&~M['head']&(py<340);L=np.where(ch,.034,L)
        hd=.007+.024*ss(690,630,px)+.012*ss(100,150,py)*ss(680,640,px);hd=np.where(px>690,.0045+.004*ss(110,125,py),hd);L=np.where(M['head'],hd,L)
    else:
        L+=.010*ss(-.2,-.8,N[:,1])*~M['leg'];L=np.where(M['leg'],.006,L);L=np.where(M['leg']&(py>340),.003,L);L=np.where(M['tail'],.022,L);ch=(N[:,2]>.35)&~M['head']&(py<290);L=np.where(ch,.021,L)
        hd=.005+.007*ss(720,680,px)+.010*ss(95,125,py)*ss(.03,.07,A);hd=np.where((px>722)&(A<.03),.0025,hd);hd=np.where(py<44,.0035,hd);L=np.where(M['head'],hd,L)
    c=np.array(p.q(552,162) if k=='d' else p.q(630,136));ax=unit(np.array(p.q(598,112) if k=='d' else p.q(655,112))-np.array(p.q(505,190) if k=='d' else p.q(590,165)));q=np.abs((P-c)@ax);nk=(q<.05)&~M['leg']&~M['up'];L=np.where(nk,L*(.42+.58*ss(.012,.045,q)),L)
    return L
def main(kind):
    p=build(kind);A=atlas(kind);d=kind=='d';P,F,N=p.P,p.F,p.N;W,n=weights(p,P);W=lap(W,F,5)
    part=np.zeros(len(P))
    if p.jaw:
        P2,F2=p.jaw;w=np.zeros((len(P2),len(n)));w[:,n.index('jaw')]=1;F=np.r_[F,F2+len(P)];N=np.r_[N,norm(P2,F2)];P=np.r_[P,P2];W=np.r_[W,w];part=np.r_[part,np.ones(len(P2))]
    earT=np.zeros(len(P))
    if d:
        P2,F2,t=ears(p);w=np.zeros((len(P2),len(n)));h=len(P2)//2
        for i in range(len(P2)): s='L' if i<h else 'R';a=ss(0,.16,t[i]);b=ss(.35,.7,t[i]);w[i,n.index('head')]=1-a;w[i,n.index('e1'+s)]=a*(1-b);w[i,n.index('e2'+s)]=a*b
        F=np.r_[F,F2+len(P)];N=np.r_[N,norm(P2,F2)];P=np.r_[P,P2];W=np.r_[W,w];part=np.r_[part,np.full(len(P2),2)];earT=np.r_[earT,t]
    dirs,M=flow(p,P,N,part,W,n);dom=np.array(n)[W.argmax(1)];L=length(p,P,N,M)
    er=part==2
    if d: L[er]=.020+.030*earT[er];s=np.sign(P[er,0]);dirs[er]=unit(np.stack([s*.38*(1-earT[er]),-1+0*s,-.12+0*s],1))
    # antra projekcija kiekvienam trikampiui
    fc=P[F].mean(1);fn=unit(N[F].mean(1));px=fc[:,2]*p.U+p.X0;py=p.Y0-fc[:,1]*p.U;hd=M['head'][F].mean(1)>.5;hd|=part[F[:,0]]>0
    ty=np.where(hd,np.where((px<(655 if d else 668))&(fn[:,2]<.15)&(part[F[:,0]]==0),2,0),np.where((fn[:,1]>.5)&(px<(560 if d else 600)),2,1))
    vn={};nv=[];NF=np.zeros_like(F)
    for i,f in enumerate(F):
        for j,v in enumerate(f):
            k=(v,ty[i])
            if k not in vn: vn[k]=len(nv);nv.append(k)
            NF[i,j]=vn[k]
    nv=np.array(nv);vi,vt=nv[:,0],nv[:,1]
    P_,N_,W_=P[vi],N[vi],W[vi];us=uv(kind,'side',P_,p);ub=np.zeros_like(us);wb=np.zeros(len(vi))
    for t,s in enumerate(('face','chest','top')):
        m=vt==t;ub[m]=uv(kind,s,P_[m],p)
        x=N_[m];q=P_[m][:,2]*p.U+p.X0;y=p.Y0-P_[m][:,1]*p.U
        wb[m]=[ss(.18,.55,x[:,2]+.25*ss(700,740,q)),ss(.42,.8,x[:,2])*ss(150 if d else 128,185 if d else 160,y),ss(.5,.85,x[:,1])][t]
        if s=='face': e=part[vi][m];wb[m]=np.where(e==2,1,wb[m])
    # galva šiek tiek didesnė – kaip priekiniame šablone
    hz=p.J['head'][1]
    hs=np.where(part>0,1,W[:,[i for i,k in enumerate(n) if k in('head','jaw') or k[0]=='e']].sum(1));grow=lambda X,h:X+(X-hz)*(p.hd-1)*h[:,None]
    G=grow(P,hs);J={k:(a,(hz+(b-hz)*p.hd if k in('jaw','e1L','e1R','e2L','e2R') else b)) for k,(a,b) in p.J.items()}
    # sruogos
    ar=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)/2;fl=L[F].mean(1);dens=(1/np.maximum(fl,.010))**1.35;dens*=np.where(part[F[:,0]]==2,2.6,1)*np.where(part[F[:,0]]==1,.6,1);eye=np.array(p.E['p'])
    ed=np.linalg.norm(np.stack([np.abs(fc[:,0])-eye[0],fc[:,1]-eye[1],fc[:,2]-eye[2]],1),axis=1);nd_=np.linalg.norm(fc-p.nose,axis=1);dens*=(ed>(.026 if d else .024))*(nd_>(.026 if d else .024));dens*=np.where(fl<.0036,0,1)
    if not d: dens*=~((py<48)&hd&(fn[:,2]>.0)) # ausų vidus be sruogų
    n_=int(sys.argv[1]) if len(sys.argv)>1 else 5200;pr=ar*dens;fi=rng.choice(len(F),n_,p=pr/pr.sum());b=rng.dirichlet((1,1,1),n_);
    mixv=lambda X:(X[F[fi]]*b[...,None]).sum(1);R0=mixv(G);RN=unit(mixv(N));RD=mixv(dirs);RD=unit(RD-(RD*RN).sum(1)[:,None]*RN*.9+rng.normal(size=(n_,3))*.13);RL=(L[F[fi]]*b).sum(1)*rng.uniform(.75,1.3,n_);RW=mixv(W);rp=part[F[fi,0]];rs=(hs[F[fi]]*b).sum(1);RL*=1+(p.hd-1)*rs
    # projekcija šaknims: tas pats tipas kaip trikampio
    P0=mixv(P);cus=uv(kind,'side',P0,p);cub=np.zeros_like(cus);cw=np.zeros(n_)
    lut={}
    for j in range(3): cub+=ub[NF[fi,j]]*b[:,[j]];cw+=wb[NF[fi,j]]*b[:,j]
    sd=unit(np.cross(RD,RN));wd=np.clip(RL*.42,.006,.017)*rng.uniform(.8,1.25,n_);lift=np.where(rp==2,.10,.20)+rng.uniform(-.05,.10,n_);grav=np.where(rp==2,.05,.18)
    cp=[];cn=[];cu=[];cf=[];var=rng.integers(0,4,n_);sh=rng.uniform(.86,1.16,n_)
    for r,(t,wq) in enumerate(((-.12,.8),(.5,1.),(1.05,.75))):
        c=R0+RD*(RL*t)[:,None]+RN*(RL*lift*(np.sin(max(t,0)*1.9)))[:,None]-RN*.0015*(r==0);c[:,1]-=RL*grav*max(t,0)**2
        for s in(-1,1): cp.append(c+sd*(wd*wq*s*.5)[:,None]);cn.append(unit(RN+RD*.15*t));cu.append(np.stack([(var+.5+s*.48)/4,np.full(n_,1-max(0,(t+.12)/1.17))],1))
    cp=np.stack(cp,1).reshape(-1,3);cn=np.stack(cn,1).reshape(-1,3);cu=np.stack(cu,1).reshape(-1,2);o=np.arange(n_)*6
    cf=np.concatenate([np.stack([o+a,o+b_,o+c],1) for a,b_,c in((0,1,3),(0,3,2),(2,3,5),(2,5,4))]);rep=lambda X:np.repeat(X,6,axis=0)
    print(kind,'v',len(P_),'t',len(NF),'cards v',len(cp),'t',len(cf))
    # akis: paviršius toje vietoje
    e=eye.copy();T=KD(P[part==0]);
    def z_at(x,y): m=(part==0);s=P[m];g=(np.hypot(s[:,0]-x,s[:,1]-y)<.007)&(N[m][:,2]>.05);return s[g][:,2].max() if g.any() else e[2]
    zf=z_at(e[0],e[1]);nn=N[part==0][T.query([e[0],e[1],zf])[1]];r=p.E['r'];e=np.array([e[0],e[1],zf])-nn*r*.62
    e=hz+(e-hz)*p.hd;ns=hz+(p.nose-hz)*p.hd;meta=dict(kind=kind,bones=[[k,n.index(J[k][0]) if J[k][0] else -1,*np.round(J[k][1],5).tolist()] for k in n],eye=[*np.round(e,5).tolist(),r*p.hd],eyen=np.round(nn,4).tolist(),nose=np.round(ns,5).tolist(),hd=p.hd)
    if d: jb=p.jaw[0];meta['jawTop']=np.round(hz+(np.array(p.q(700,122))-hz)*p.hd,5).tolist()
    def skin(W): i=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,i,1);w/=w.sum(1,keepdims=True);w=np.round(w*255).astype(int);w[:,0]+=255-w.sum(1);return i.astype('u1'),np.clip(w,0,255).astype('u1')
    buf=b'';arr={}
    def put(name,X,t):
        nonlocal buf;X=np.ascontiguousarray(X.astype(t));buf+=b'\0'*(-len(buf)%4);arr[name]=[len(buf),X.size,t,X.shape[1] if X.ndim>1 else 1];buf+=X.tobytes()
    Q=lambda X:np.round(X*32767/.8);n8=lambda X:np.pad(np.round(X*127),((0,0),(0,1)));u16=lambda X:np.round(np.clip(X,0,1)*65535)
    i4,w4=skin(W_);G_=grow(P_,hs[vi]);p4=lambda X:np.pad(Q(X),((0,0),(0,1)))
    for a,b_,t in(('p',p4(G_),'i2'),('n',n8(N_),'i1'),('u',u16(np.c_[us,ub]),'u2'),('w',np.round(np.stack([wb,np.clip(L[vi]/.06,0,1),part[vi]/2,0*wb],1)*255),'u1'),('j',i4,'u1'),('k',w4,'u1'),('f',NF,'u2')): put('b'+a,b_,t)
    ci,cw4=skin(RW)
    for a,b_,t in(('p',p4(cp),'i2'),('n',n8(cn),'i1'),('u',u16(rep(np.c_[cus,cub])),'u2'),('w',np.round(np.stack([rep(cw),np.clip(rep(sh)*.5,0,1),cu[:,0],cu[:,1]],1)*255),'u1'),('j',rep(ci),'u1'),('k',rep(cw4),'u1'),('f',cf,'u2')): put('c'+a,b_,t)
    meta['arr']=arr;h=json.dumps(meta).encode();h+=b' '*(-len(h)%4);raw=len(h).to_bytes(4,'little')+h+buf;o=gzip.compress(raw,9);open(OUT+kind+'.gyv','wb').write(o);print('bin',len(raw),len(o))
    im=Image.fromarray(np.clip(A,0,255).astype('uint8'));im.save(OUT+f'img/3d/kailis-{kind}.webp',quality=88,method=6);print('tex',os.path.getsize(OUT+f'img/3d/kailis-{kind}.webp'));im.resize((768,768)).save(f'/tmp/at-{kind}.png')
def tuft():
    S=4;Wd,H=128*S//2,256*S//2;o=np.zeros((H,Wd*4,2))
    for v in range(4):
        g=np.zeros((H,Wd),'uint8');br=np.zeros((H,Wd),'uint8');r=np.random.default_rng(v+3)
        for i in range(70):
            x0=Wd*(.5+r.uniform(-.40,.40));x1=Wd*(.5+(x0/Wd-.5)*r.uniform(.25,.85)+r.uniform(-.10,.10));top=H*r.uniform(.02,.42)*(1+.8*abs(x0/Wd-.5));c=r.uniform(-.09,.09)*Wd;b=int(r.uniform(120,255));r_=r.uniform(.80,1.);pt=[]
            t=np.linspace(0,1,26);X=x0+(x1-x0)*t+c*np.sin(t*np.pi);Y=(H-1)*r_+(top-H*r_)*t
            for k in range(25): w=max(1,int(min(1,t[k]*3.2+.12)*(1-t[k])**.75*Wd*.030)+1);a,b2=(int(X[k]),int(Y[k])),(int(X[k+1]),int(Y[k+1]));cv2.line(g,a,b2,255,w,cv2.LINE_AA);cv2.line(br,a,b2,b,w,cv2.LINE_AA)
        o[:,v*Wd:(v+1)*Wd,0]=br;o[:,v*Wd:(v+1)*Wd,1]=g
    a=np.dstack([o[...,0]]*3+[o[...,1]]).astype('uint8');Image.fromarray(a,'RGBA').resize((512,256),Image.LANCZOS).save(OUT+'img/3d/sruoga.webp',quality=90,method=6)
if __name__=='__main__': tuft();[main(k) for k in 'dc']
