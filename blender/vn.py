"""Viktorija pagal pozų lapą: kūnas, drabužiai ir plaukai ištempti pagal piešinio kontūrus (priekis, šonas, nugara), piešinys perkeltas ant formos."""
src=open('vk2.py').read().split('\n');i1=next(i for i,l in enumerate(src) if l.startswith("fh="));exec('\n'.join(src[:i1]))
# ---------- galva: tinklas pritaikomas prie portreto, portretas projektuojamas tiesiai ----------
iq=next(i for i,l in enumerate(src) if l.startswith('q=1.1636'));exec(src[iq]);K=np.array(K);KM=HC[:2]+(K[:,:2]-HC[:2])*HS;KI=K[:,2:]*q
eL,eR,cH=np.array([449,586.])*q,np.array([672,562.])*q,np.array([562,914.])*q;AF=np.linalg.solve(np.c_[np.array([eL,eR,cH]),np.ones(3)],np.array([[-.0375,1.4745],[.0375,1.4745],[-.001,1.3575]]));KT=np.c_[KI,np.ones(len(KI))]@AF
rbD=RBFInterpolator(np.r_[KM,[[-.2,1.45],[.2,1.45],[0,1.66],[0,1.25],[-.15,1.3],[.15,1.3]]],np.r_[KT-KM,np.zeros((6,2))],kernel='thin_plate_spline',smoothing=2e-5)
def warp(P_):
    w=(sm(1.335,1.365,P_[:,1])*sm(-.03,.05,P_[:,2]))[:,None];o=P_.copy();on_=w[:,0]>0;o[on_,:2]+=rbD(P_[on_,:2])*w[on_];o[:,0]*=1+w[:,0]*(.045*sm(1.40,1.44,P_[:,1])-.095*sm(1.432,1.385,P_[:,1]));return o
hh_=hw(body['P'],body['J'],body['W'])>.35;hw_=warp(body['P']);body['P']=np.where(hh_[:,None],hw_,body['P']);body['P']=lap(body['P'],body['F'],3,.35,fix=1-np.clip(hh_*sm(1.37,1.39,body['P'][:,1]),0,1))
AI=np.linalg.inv(AF[:2].T);w2i=lambda X,Y_:(np.stack([X-AF[2,0],Y_-AF[2,1]],-1)@AI.T) # pasaulis -> f1 pikseliai
TXW,TXC,TXT=.312,.0,1.655 # tekstūros langas: plotis, centras, viršus (kvadratas)
F1=np.asarray(Image.open('/home/claude/up/f1.png').convert('RGB')).astype(float)
def hairw(X,Y_): # kiek čia plaukų (0..1) pagal portreto plaukų liniją
    hx=np.array([-.12,-.085,-.073,-.066,-.054,-.036,-.012,.004,.022,.044,.060,.070,.078,.12]);hy=np.array([1.44,1.462,1.492,1.522,1.548,1.560,1.566,1.560,1.567,1.556,1.535,1.505,1.475,1.44]);return sm(-.004,.010,Y_-np.interp(X,hx,hy))
Pb=body['P'];nb=smn(Pb,body['F']);hq_=hairw(Pb[:,0],Pb[:,1])*(hw(Pb,body['J'],body['W'])>.5);earz=(abs(Pb[:,0])>.082)&(Pb[:,1]<1.51)&(Pb[:,1]>1.40)&(Pb[:,2]<.07)
Pb=Pb+nb*(hq_*(1-earz)*(.011+.006*sm(1.55,1.62,Pb[:,1])))[:,None];body['P']=Pb;nb=smn(Pb,body['F']);body['N']=nb
fh=(hw(Pb,body['J'],body['W'])>.5)[body['F']].all(1)&(Pb[:,1][body['F']].min(1)>1.352)&((nb[:,2][body['F']].min(1)>.10)|((nb[:,2][body['F']].min(1)>-.35)&(hq_[body['F']].min(1)>.5)))&(Pb[:,2][body['F']].min(1)>.0)&~earz[body['F']].any(1)&((nb[:,1][body['F']].min(1)>-.72)|(Pb[:,1][body['F']].min(1)>1.378))
#ve
HLx=[0,.03,.045,.052,.058,.066,.08];HLy=[1.531,1.526,1.507,1.482,1.458,1.449,1.449];HL=lambda x:np.interp(abs(x),HLx,HLy)
body['un']=un_;ve=sub(body,fh);body=sub(body,~fh);vx_=ve['P'][:,0];vh_=hairw(vx_,ve['P'][:,1])>.4;vx_=np.where(vh_,np.sign(vx_)*np.minimum(abs(vx_),.066+np.maximum(abs(vx_)-.066,0)*.35),vx_);ve['UV']=np.c_[(vx_-TXC)/TXW+.5,(TXT-ve['P'][:,1])/TXW]
sk=np.array([.922,.40,.232]);SKC=lambda q:np.c_[np.tile(sk,(len(q),1)),np.ones(len(q))]
bu=body['un'];cc=SKC(bu);hd2=hw(body['P'],body['J'],body['W'])>.4;cc[:,:3]*=(1-.40*hd2*sm(1.385,1.352,body['P'][:,1])*sm(.14,.07,body['P'][:,2]))[:,None]*np.where(hd2[:,None],[1,.96,.94],1.);ez=(abs(body['P'][:,0])>.083)&(body['P'][:,2]>-.01)&(body['P'][:,1]<1.492)&(body['P'][:,1]>1.39)
hq_=hairw(body['P'][:,0],body['P'][:,1])*hd2;hr_=(hd2&(body['P'][:,1]>np.where(body['P'][:,2]<.0,1.40,1.47))&~ez)|(hq_>.5)&~ez;cc[hr_,:3]=[.046,.020,.017];body['C']=cc
if len(body['UV']): body.pop('UV')
body.pop('un');ve.pop('un');add('oda',body);add('veidas',ve)
ia=next(i for i,l in enumerate(src) if l.startswith('def krast'));ib=next(i for i,l in enumerate(src) if l.startswith('one=lambda'));exec('\n'.join(src[ia:ib+1]))
OUT=[o for o in OUT if o[0]!='golfas'];U=.00275
V4=np.asarray(Image.open('/home/claude/up/V4.png').convert('RGB')).astype(float)
OR={k:v.copy() for k,v in R.items()}
R['pelvis'][:]=[0,.88,.022];R['spine_01'][:]=[0,.95,.018];R['spine_02'][:]=[0,1.02,.012];R['spine_03'][:]=[0,1.09,.012]
for s,q in(('l',1),('r',-1)):
    R['thigh_'+s][:]=[q*.080,.865,.022];R['calf_'+s][:]=[q*.074,.465,.030];d=np.array([q*.070,.066,.012])-R['foot_'+s];R['foot_'+s]+=d;R['ball_'+s]+=d
I1=lambda y,t:np.interp(y,*np.array(sorted(t)).T)
def smp(px,py): return np.stack([nd.map_coordinates(V4[...,c],[np.asarray(py)*4,np.asarray(px)*4],order=1,mode='nearest') for c in range(3)],-1)
def rect(tab,W_,ys,ins=.05,fx=None): # eilutės tarp kontūrų ištiesinamos į stačiakampį
    t=(np.arange(W_)+.5)/W_;t=ins+(1-2*ins)*t;y=np.asarray(ys)[:,None];a=I1(ys,[(q[0],q[1]) for q in tab])[:,None];b_=I1(ys,[(q[0],q[2]) for q in tab])[:,None];x=a+(b_-a)*t[None];y=np.broadcast_to(y,x.shape)
    if fx is not None: x,y=fx(x,y)
    return smp(x,y)
AT=np.zeros((1024,1024,3))+[110,150,210]
# ---------- džinsai: viena kojos juosta, abi kojos veidrodinės ----------
JB=[(228,515.7,477),(246,515.7,475.5),(252,515.7,474.5),(262,515.7,469.5),(280,515.7,463),(300,515.7,459),(320,516,458.7),(350,513.7,463),(375,511.5,467.7),(400,510,472.5),(422,509.5,472.5),(445,509.5,471.5),(465,509.5,469.5),(490,510,470),(520,511.5,474.5),(551,512.5,476)]
JP=[(238,144.8,177.5),(264,144.8,178.5),(265.5,141,179),(282,141,189.5),(300,141,194),(320,139,196),(330,139,196)]
JL=[(325,136,68.5),(350,140,75),(375,142,85),(400,143.5,94.5),(422,143,100),(450,139,96.5),(475,135.5,90),(500,133,90),(525,130.5,92),(551,129,92)]
Ytop,Ybot=1.022,.134;row=np.arange(1024);Yr=Ytop-(row+.5)/1024*(Ytop-Ybot)
yb=600-Yr/U;fr1=rect(JP,256,np.clip(613-Yr/U,238.5,330),.045);fr2=rect(JL,256,np.interp(Yr,[Ybot,.79],[544,325]),.05);k_=sm(.775,.72,Yr)[:,None,None];AT[:,:256]=fr1*(1-k_)+fr2*k_
AT[:,256:512]=rect(JB,256,np.clip(yb,229,545),.045,lambda x,y:(np.where(y<258,np.minimum(x,499),x),y))
def sect(cx,z0,w0,w1,f,bk,n,m): # taškai: priekis nuo vidaus į išorę, tada nugara nuo išorės į vidų
    t=np.linspace(0,1,m);x=(1-np.cos(t*np.pi))/2;e=np.clip(1-np.abs(2*x-1)**n,0,1)**(1/n);X=w0+(w1-w0)*x;return X,x,z0+f*e,z0-bk*e
ZT=[(1.03,.030,.090,.090),(1.0,.030,.091,.091),(.955,.030,.096,.101),(.92,.030,.099,.116),(.88,.028,.100,.130),(.84,.026,.101,.131),(.80,.026,.100,.118),(.76,.026,.096,.099),(.70,.026,.088,.088),(.60,.027,.078,.080),(.46,.028,.064,.069),(.38,.024,.061,.071),(.30,.020,.060,.069),(.2,.016,.058,.062),(.13,.014,.059,.061)]
def jeans():
    Ys=np.r_[np.linspace(1.022,.80,16),np.linspace(.78,.134,24),.128,.150];m=11;P_=[];UV=[];F=[]
    for r_,y in enumerate(Ys):
        px=600-y/U;wi=(515.7-I1(px,[(a,b) for a,b,c in JB]))*U;wo=(515.7-I1(px,[(a,c) for a,b,c in JB]))*U;g_=sm(.80,.74,y);wi=wi+.006*g_;wo=wo+.006*g_;z0,f,bk=[I1(y,[(q[0],q[j]) for q in ZT]) for j in(1,2,3)];s_=.94 if r_==len(Ys)-1 else 1
        blt=.0045*(sm(.956,.962,y)*sm(1.014,1.009,y));wo+=blt;f+=blt;bk+=blt
        # virš tarpukojo – pusė dubens, žemiau – atskira koja
        k=sm(.835,.765,y);n=2.25;t=np.linspace(0,1,m);x=(1-np.cos(t*np.pi))/2;xx=wi+(wo-wi)*x;leg_=np.clip(1-np.abs(2*x-1)**n,0,1)**(1/n);pel=np.clip(1-np.abs(xx/max(wo,1e-6))**2.35,0,1)**(1/2.35)
        gl=1+.07*np.exp(-((xx-.075)/.045)**2)*np.exp(-((y-.86)/.05)**2);e=pel*(1-k)+leg_*k;cx=(wi+wo)/2;xs=cx+(xx-cx)*s_
        zf=z0+f*e*s_;zb=z0-bk*e*gl*s_
        v=np.clip((Ytop-y)/(Ytop-Ybot),0,1)
        for j in range(m): P_.append([xs[j],y,zf[j]]);UV.append([x[j]*.243+.0035,v])
        for j in range(m): P_.append([xs[j],y,zb[j]]);UV.append([.2535+x[j]*.243,v])
    P_=np.array(P_);UV=np.array(UV);N_=2*m
    for r_ in range(len(Ys)-1):
        a=r_*N_;b_=a+N_
        for j in range(m-1): F+=[(a+j,b_+j,b_+j+1),(a+j,b_+j+1,a+j+1),(a+m+j,b_+m+j+1,b_+m+j),(a+m+j,a+m+j+1,b_+m+j+1)]
    F=np.array(F);y=P_[:,1];L=[]
    for q,s in((1,'l'),(-1,'r')):
        X=P_*[q,1,1];wt=sm(.955,.80,y)*(.35+.65*sm(-.0,.05,P_[:,0]*1+.03*(y<.80)));wt=np.where(y<.78,1,wt);wc=sm(.525,.405,y)
        J=np.tile([JI['pelvis'],JI['thigh_'+s],JI['calf_'+s],0],(len(X),1));Wt=np.c_[1-wt,wt*(1-wc),wt*wc,0*wt];L.append(dict(P=X,F=F if q>0 else F[:,::-1],UV=UV,J=J,W=Wt))
    return L
def krastai(A,B_,w=.20): # priekio ir nugaros kraštai šone susilieja be juodo kontūro
    n=A.shape[1];t=(np.arange(n)+.5)/n;cl=int(n*.90);m=(A[:,cl-14:cl].mean(1)+B_[:,cl-14:cl].mean(1))/2;m=nd.gaussian_filter1d(m,9,axis=0,mode='nearest')[:,None];k=sm(1-w-.08,.93,t)[None,:,None];return A*(1-k)+m*k,B_*(1-k)+m*k
AT[:,:256],AT[:,256:512]=krastai(AT[:,:256],AT[:,256:512])
# ---------- golfas ----------
TF=[(140,136,181),(150,136,183.5),(165,136.5,186),(184,137,189),(200,137,186),(215,136,180),(240,135.5,174)]
ys=np.r_[np.linspace(126,141,64),np.linspace(143,239,448)];tf=rect(TF,256,np.maximum(ys,141),.03);col=rect([(120,136,154.5),(145,136,156)],256,ys,.05);pl=smp([[160]],[[152]])[0,0]
tf[:64]=col[:64];k_=sm(150,143,ys)[64:,None,None];tf[64:]=tf[64:]*(1-k_)+(pl*.98)*k_;tf[62:66]=[38,6,26]
x_=np.linspace(0,1,256)[None,:,None];bk_=np.broadcast_to(np.array([112,16,72.])*(1-.34*x_**3),(512,256,3))*(1-.16*np.linspace(0,1,512)[:,None,None]**2);bk_=bk_.copy();bk_[:64]=col[:64]*.96;bk_[62:66]=[38,6,26];tf,bk_=krastai(tf,bk_,.10);AT[:512,512:768]=tf;AT[:512,768:]=bk_
TR=[(.970,.108,.078,.078,.030),(1.0,.111,.081,.081,.030),(1.03,.112,.082,.080,.030),(1.06,.114,.084,.081,.030),(1.09,.120,.087,.083,.030),(1.12,.131,.091,.086,.029),(1.15,.139,.094,.088,.028),(1.18,.143,.094,.089,.027),(1.21,.144,.088,.088,.026),(1.235,.139,.079,.083,.024),(1.256,.122,.069,.076,.021),(1.272,.098,.061,.068,.019),(1.286,.076,.055,.061,.017),(1.297,.0625,.0515,.056,.015),(1.306,.0575,.050,.053,.014),(1.322,.057,.050,.053,.013),(1.354,.0585,.053,.054,.015),(1.361,.056,.051,.052,.015),(1.349,.050,.045,.046,.015)]
def torso():
    m=14;A=np.array(TR);k=np.linspace(0,len(A)-3,33);k=np.r_[k,len(A)-2,len(A)-1];A=np.stack([np.interp(k,np.arange(len(A)),nd.gaussian_filter1d(A[:,j],.6,mode='nearest') if j else A[:,0]) for j in range(5)],1);P_=[];UV=[];F=[]
    for y,w_,f,bk,z0 in A:
        t=np.linspace(-1,1,2*m-1);x=np.sin(t*np.pi/2);n=2.35;e=np.clip(1-np.abs(x)**n,0,1)**(1/n);X=x*w_
        yy=y-1.152;g=np.exp(-(yy/(.060 if yy>0 else .040))**2);bu=.043*g*(np.exp(-((np.abs(X)-.062)/.043)**2)+.30*np.exp(-(X/.05)**2));bu*=e**.5
        px=613-y/U if y<1.287 else 0;v=(64+np.clip((613-y/U-143)/96,0,1)*446)/1024 if y<1.292 else (62-np.clip((y-1.292)/.05,0,1)*60)/1024
        for s,zz,u0 in((1,z0+f*e+bu,.5035),(-1,z0-bk*e,.7535)):
            for j in range(2*m-1): P_.append([X[j],y,zz[j]]);UV.append([u0+abs(x[j])*.243,v])
    P_=np.array(P_);n_=2*m-1;N_=2*n_
    for r_ in range(len(A)-1):
        a=r_*N_;b_=a+N_
        for j in range(n_-1): F+=[(a+j,a+j+1,b_+j+1),(a+j,b_+j+1,b_+j),(a+n_+j,b_+n_+j+1,a+n_+j+1),(a+n_+j,b_+n_+j,b_+n_+j+1)]
    y=P_[:,1];a0=1-sm(.96,1.0,y);a1=sm(.96,1.0,y)*(1-sm(1.0,1.05,y));a2=sm(1.0,1.05,y)*(1-sm(1.06,1.13,y));a3=sm(1.06,1.13,y)*(1-sm(1.285,1.33,y)*.55);nk=sm(1.06,1.13,y)-a3;cl=sm(.07,.135,abs(P_[:,0]))*sm(1.14,1.22,y)*.45
    Q=np.c_[a0,a1,a2,a3*(1-cl),nk,a3*cl];nm=['pelvis','spine_01','spine_02','spine_03','neck_01'];J=np.tile([JI[n] for n in nm]+[0],(len(P_),1));J[:,5]=np.where(P_[:,0]>0,JI['clavicle_l'],JI['clavicle_r']);o=np.argsort(-Q,1)[:,:4];return dict(P=P_,F=np.array(F),UV=np.array(UV),J=np.take_along_axis(J,o,1),W=np.take_along_axis(Q,o,1))
SF=[(144,183,195.5),(172,187.5,203),(196,186.5,204),(214,181,205),(238,184,207.6),(265,190,212.3)];SB=[(150,557,584),(174,560,587),(192,562,588),(210,564,588.5),(228,566,591),(246,569,595),(263,572,597)]
AT[512:,512:640]=rect(SF,128,np.linspace(146,262,512),.10);AT[512:,640:768]=rect(SB,128,np.linspace(152,261,512),.14)
def sleeve_():
    S_,E,H_=OR['upperarm_l'],OR['lowerarm_l'],OR['hand_l'];up=(E-S_)/np.linalg.norm(E-S_);S0=S_-up*.052+[-.004,.0,.0];C_=H_-E;pts=np.concatenate([S0+(E-S0)*np.linspace(0,.86,13)[:,None],[E*.94+S0*.03+(E+C_*.06)*.03],E+C_*np.linspace(.10,.47,9)[:,None]]);pts=nd.gaussian_filter1d(pts,.8,axis=0,mode='nearest');pts=np.concatenate([pts,pts[-1:]+C_*.0,pts[-1:]-C_*.05])
    n=len(pts);s=np.r_[np.linspace(0,1,n-2),1,.97];ra=np.interp(s,[0,.08,.2,.35,.55,.68,.8,.93,1],[.036,.049,.0520,.048,.0425,.0405,.040,.0405,.0415]);ra[-2]*=.93;ra[-1]*=.88;Tn=np.gradient(pts,axis=0);Tn[-2:]=Tn[-3];Tn/=np.linalg.norm(Tn,axis=1,keepdims=True);fz=np.array([0,0,1.]);m=9;P_=[];UV=[];F=[]
    for i in range(n):
        o_=np.cross(fz,Tn[i]);o_/=np.linalg.norm(o_);o_=o_ if o_[1]>0 or o_[0]>0 else -o_;fr=np.cross(Tn[i],o_);fr=fr if fr[2]>0 else -fr;v=.5+.5*np.clip(s[i],0,1)*.995
        for sg,u0 in((1,.503),(-1,.628)):
            for a in np.linspace(-1,1,m): x=np.sin(a*np.pi/2);P_.append(pts[i]+o_*x*ra[i]+fr*sg*np.sqrt(max(0,1-x*x))*ra[i]);UV.append([u0+(x+1)/2*.119,v])
    N_=2*m
    for r_ in range(n-1):
        a=r_*N_;b_=a+N_
        for j in range(m-1): F+=[(a+j,a+j+1,b_+j+1),(a+j,b_+j+1,b_+j),(a+m+j,b_+m+j+1,a+m+j+1),(a+m+j,b_+m+j,b_+m+j+1)]
    P_=np.array(P_);F=np.array(F);UV=np.array(UV);ss=np.repeat(s,N_);we=sm(.60,.74,ss);wb=(1-sm(.0,.26,ss))*.62;L=[]
    # kryptis: normaliai į išorę
    c=np.repeat(pts,N_,0);nn=nrm(P_,F)
    if ((P_-c)*nn).sum()<0: F=F[:,::-1]
    for q,sd in((1,'l'),(-1,'r')): J=np.tile([JI['clavicle_'+sd],JI['upperarm_'+sd],JI['lowerarm_'+sd],0],(len(P_),1));L.append(dict(P=P_*[q,1,1],F=F if q>0 else F[:,::-1],UV=UV,J=J,W=np.c_[wb,(1-wb)*(1-we),(1-wb)*we,0*we]))
    return L
def fixo(q): # normaliai į išorę nuo ašies + bendri per siūles
    q['N']=smn(q['P'],q['F']);return q
def join(L): o={k:np.concatenate([q[k] for q in L]) for k in L[0] if k!='F'};n=0;F=[]
def cat2(L):
    o={k:np.concatenate([q[k] for q in L]) for k in L[0] if k!='F'};n=0;F=[]
    for q in L: F.append(q['F']+n);n+=len(q['P'])
    o['F']=np.concatenate(F);return o
JN_=[fixo(q) for q in jeans()];add('dzinsai',cat2(JN_));add('golfas',cat2([fixo(torso())]+[fixo(q) for q in sleeve_()]))
# ---------- batai, kulkšnys, laikrodis, auskarai ----------
_,o=morph('cc/clothing_shoes.glb',0);h=o[0];h['J']=remap(h);h['P']=np.where(h['P'][:,:1]>0,h['P']+R['foot_l']-OR['foot_l'],h['P']+R['foot_r']-OR['foot_r']);t_=sm(.075,.10,h['P'][:,1]);h['P'][:,1]=np.minimum(h['P'][:,1],.085+(h['P'][:,1]-.085)*np.where(h['P'][:,1]>.085,.35,1));Y=h['P'][:,1];N=smn(h['P'],h['F']);sole=sm(.040,.030,Y);h['P']=h['P']+N*(.005+.006*sole)[:,None]*np.array([1,.3,1]);h['P'][:,1]=np.maximum(h['P'][:,1],0);h['N']=smn(h['P'],h['F']);c=np.where(Y[:,None]<.034,[.86,.76,.76],[.98,.92,.91]);h['C']=np.c_[c*(1-.10*sm(.03,.0,Y))[:,None],np.ones(len(c))];h.pop('UV');add('batai',h)
SK=sk;L=[]
for q,s in((1,'l'),(-1,'r')):
    pt=np.array([[q*.069,.045,.008],[q*.069,.09,.010],[q*.069,.13,.012],[q*.069,.17,.014]]);L.append(tube(pt,[.034,.031,.032,.036],14,SK,one('calf_'+s) if 0 else one('foot_'+s)))
an=cat(L)
for n_,q_,_ in OUT:
    if n_=='oda':
        m_=cat([{k:v for k,v in q_.items() if k in('P','F','C','J','W')},{k:v for k,v in an.items() if k in('P','F','C','J','W')}]);m_['N'][:len(q_['P'])]=q_['N'];q_.clear();q_.update(m_)
hp,ep=OR['hand_l'],OR['lowerarm_l'];d=(ep-hp)/np.linalg.norm(ep-hp);cw=hp+d*.030;u=np.cross(d,[0,1,0]);u/=np.linalg.norm(u);v=np.cross(d,u);t=np.linspace(0,2*np.pi,25);wr=(b['P']-cw);on=(abs(wr@d)<.012)&(np.linalg.norm(wr,axis=1)<.06);rw=np.quantile(np.linalg.norm(wr[on]-np.outer(wr[on]@d,d),axis=1),.8)+.003;cw=cw+(wr[on]-np.outer(wr[on]@d,d)).mean(0);L=[]
L.append(tube(cw+rw*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v),.010,6,[.035,.03,.04],one('lowerarm_l'),.4));vv=-v if v[1]<0 else v;L.append(tube(np.array([cw+vv*(rw-.001),cw+vv*(rw+.007),cw+vv*(rw+.0075)]),[.0145,.0145,.011],10,[.03,.03,.045],one('lowerarm_l')))
for s in(1,-1): e=headscale(np.array([[s*.0775,1.4165,.046]]),np.ones(1))[0];L.append(tube(np.array([e+[0,-.005,.004],e+[s*.001,0,.007],e+[0,.005,.004]]),[.003,.0068,.003],8,[.02,.02,.025],one('head')))
add('daiktai',cat(L))
# ---------- plaukai ----------
i2=next(i for i,l in enumerate(src) if l.startswith('HB=np'));i3=next(i for i,l in enumerate(src) if l.startswith('CB=[];comb()'));k=0;exec('\n'.join(src[i2:i3+1]))
def wh(p):
    t=np.clip((1.42-p[:,1])/.42,0,1)*.82;J=np.tile([JI['head'],JI['spine_03'],0,0],(len(p),1));return J,np.c_[1-t,t,0*t,0*t]
HT_=np.zeros((1024,1024,3))
BK=[(8,498,520),(12,494,524),(20,487,532),(30,481,537),(48,472,545),(66,470,551),(84,464,551),(102,460,558),(120,458,557),(138,462,559),(156,463,558),(174,465,558),(192,468,556),(210,472,554),(228,479,552),(238,486,546)]
SDZ=[(8,304,326),(12,299,331),(20,293,331),(30,290,330),(48,283,328),(66,279,326),(84,274,327),(102,272,328),(120,269,326),(138,266,322),(156,267,319),(174,269,317),(192,268,317),(210,274,316),(228,281,315),(238,290,313)]
FL=[(31,100,126),(36,86,122),(42,76,118),(52,68,110),(63,66,110),(93,60,111),(114,55,115),(138,53,114),(160,57,111),(184,62,105),(214,66,95),(232,72,92)]
FR=[(31,162,144),(36,168,148),(42,174,152),(63,178,160),(93,183,168),(123,188,160),(139,188,157)]
def shade(t): return t
HT_[:,:512]=rect(BK,512,np.linspace(9,237,1024),.03);HT_[:,512:768]=rect(FL,256,np.linspace(30,230,1024),.12);HT_[:,768:]=smp(np.broadcast_to(490+np.arange(256)/256*34,(1024,256)),np.broadcast_to((58+np.abs(((np.arange(1024)/512)%2)-1)*120)[:,None],(1024,256)))
bad=(HT_.mean(2)>118)|((HT_[...,0]-HT_[...,1]>55)&(HT_[...,1]<45));bad=nd.binary_dilation(bad,iterations=3);_,ix=nd.distance_transform_edt(bad,return_indices=True);HT_=HT_[ix[0],ix[1]]*[.94,.97,1.06]
def loft(rings,m,uv,rid=0,seed=0): # rings: centras, a (dešinė), b (gylis)
    r=np.random.default_rng(seed);ph=r.uniform(0,6.28,6);P_=[];UV=[];F=[];n=len(rings);an=np.linspace(0,2*np.pi,m+1)
    for i,(c,a,bb) in enumerate(rings):
        s=i/(n-1);w=1+rid*(.6*np.sin(an*9+5*np.sin(s*11+ph[0])+ph[1])+.4*np.sin(an*17+4*np.sin(s*17+ph[2])+ph[3]))*min(1,s*4,1)
        X=c[0]+np.sin(an)*a*w;Z=c[2]+np.cos(an)*bb*w
        for j in range(m+1): P_.append([X[j],c[1],Z[j]]);UV.append(uv(np.sin(an[j]),np.cos(an[j]),s))
    for i in range(n-1):
        for j in range(m): a=i*(m+1)+j;b_=a+m+1;F+=[(a,b_,b_+1),(a,b_+1,a+1)]
    # dangteliai
    for i,fl in((0,1),(n-1,0)):
        c=len(P_);P_.append([rings[i][0][0],rings[i][0][1]+(.006 if fl else -.02),rings[i][0][2]]);UV.append(UV[i*(m+1)])
        for j in range(m): a=i*(m+1)+j;F.append((c,a,a+1) if fl else (c,a+1,a))
    P_=np.array(P_);F=np.array(F);J,W_=wh(P_);q=dict(P=P_,F=F,UV=np.array(UV),J=J,W=W_);N=smn(P_,F);cc=np.repeat(np.array([c for c,_,_ in rings]),m+1,0)
    if ((P_[:len(cc)]-cc)*N[:len(cc)]).sum()<0: q['F']=F[:,::-1];N=-N
    fl=q['F'];nf=len(rings)-1;cp_=np.arange(len(fl))>=nf*m*2;fn=np.cross(P_[fl[:,1]]-P_[fl[:,0]],P_[fl[:,2]]-P_[fl[:,0]])[:,1];top=cp_&(np.arange(len(fl))<nf*m*2+m);bot=cp_&~top;fx=(top&(fn<0))|(bot&(fn>0));fl=fl.copy();fl[fx]=fl[fx][:,::-1];q['F']=fl;q['N']=smn(P_,fl);return q
Z=lambda px:(px-348)*U+.040;HV=[]
yy=np.r_[8,10,13,17,np.linspace(22,238,34)];R1=[]
for y in yy: l,r_=[I1(y,[(q[0],q[j]) for q in BK]) for j in(1,2)];za,zb=[Z(I1(y,[(q[0],q[j]) for q in SDZ])) for j in(1,2)];R1.append((np.array([-(l+r_)/2*0+((l+r_)/2-510)*U,(606-y)*U,(za+zb)/2]),(r_-l)/2*U,(zb-za)/2))
HV.append(loft(R1,40,lambda x,z,s:[.25+(x*.245),.004+s*.99],.055,1))
def side_(tab,zc,th,sg,seed):
    y0,y1=tab[0][0],tab[-1][0];R2=[]
    for i,y in enumerate(np.linspace(y0-6,y1+6,26)):
        a,c=[I1(y,[(q[0],q[j]) for q in tab]) for j in(1,2)];tp=np.clip(min((i+.6)/4,(26-i-.4)/7),0,1)**.6;R2.append((np.array([((a+c)/2-141)*U,(613-y)*U,I1(y,zc)]),abs(c-a)/2*U*tp,I1(y,th)*tp))
    return loft(R2,24,(lambda x,z,s:[.625-x*sg*.118,.004+s*.99]),.06,seed)
HV.append(side_(FL,[(31,-.055),(42,-.03),(93,.006),(114,.030),(138,.062),(160,.090),(184,.108),(214,.110),(232,.100)],[(31,.026),(42,.045),(93,.052),(138,.044),(184,.036),(232,.026)],-1,2))
HV.append(side_(FR,[(31,-.055),(42,-.03),(93,-.016),(139,-.040)],[(31,.026),(42,.040),(93,.044),(139,.034)],1,3))
# atskiros garbanos kontūre
def garb(p0,p1,p2,p3,amp,frq,rad,n=24,seg=6,seed=0):
    global k;k+=1;q,r_=curl(k,*map(np.array,(p0,p1,p2,p3)),amp,frq,rad,n);t=tube(q,r_,seg,[1,1,1],wh,.7,1.2);r=np.random.default_rng(k);u0=.76+r.uniform(0,.12);v0=r.uniform(0,.4);a=np.arange(seg)/seg;a=np.minimum(a,1-a)*2;t['UV']=np.stack([np.tile(u0+a*.11,n),np.repeat(v0+np.linspace(0,1,n)*.55,seg)],1);t.pop('C');t['N']=nrm(t['P'],t['F']);HV.append(t)
rg=np.random.default_rng(11)
for i in range(46): # nugara ir šonai
    a=rg.uniform(-1,1) if i>12 else rg.choice([-1,1])*rg.uniform(.8,1);y0=rg.uniform(20,120) if i%3 else rg.uniform(110,175);y1=min(252,y0+rg.uniform(70,130));f_=lambda y,o=1.:(lambda l,r_,za,zb:np.array([((l+r_)/2-510)*U+a*(r_-l)/2*U*o,(606-y)*U,(za+zb)/2-np.sqrt(max(0,1-a*a))*(zb-za)/2*o]))(*[I1(min(y,236),[(q[0],q[j]) for q in BK]) for j in(1,2)],*[Z(I1(min(y,236),[(q[0],q[j]) for q in SDZ])) for j in(1,2)])
    garb(f_(y0,.9),f_(y0*.67+y1*.33,1.04),f_(y0*.33+y1*.67,1.08),f_(y1,1.10),rg.uniform(.008,.015),rg.uniform(1.6,2.8),rg.uniform(.007,.0115))
for i in range(22): # priekyje per petį
    a=rg.uniform(-1,1);y0=rg.uniform(45,130);y1=min(247,y0+rg.uniform(70,120));zc=[(41,.01),(114,.055),(138,.085),(160,.112),(184,.130),(214,.130),(245,.115)];f_=lambda y:np.array([(I1(min(y,232),[(q[0],q[1]) for q in FL])*(1-a)/2+I1(min(y,232),[(q[0],q[2]) for q in FL])*(1+a)/2-141)*U,(613-y)*U,I1(y,zc)+.022*(1-a*a)-.01]);garb(f_(y0),f_(y0*.67+y1*.33),f_(y0*.33+y1*.67),f_(y1),rg.uniform(.007,.013),rg.uniform(1.6,2.6),rg.uniform(.006,.0095))
for i in range(9):
    a=rg.uniform(-1,1);y0=rg.uniform(45,90);y1=min(160,y0+rg.uniform(50,80));f_=lambda y:np.array([(I1(min(y,139),[(q[0],q[1]) for q in FR])*(1-a)/2+I1(min(y,139),[(q[0],q[2]) for q in FR])*(1+a)/2-141)*U,(613-y)*U,I1(y,[(41,.0),(139,-.03)])+.03*(1-a*a)]);garb(f_(y0),f_(y0*.67+y1*.33),f_(y0*.33+y1*.67),f_(y1),rg.uniform(.007,.012),rg.uniform(1.4,2.2),rg.uniform(.006,.009))
# uodegos „bangos“ virš galvos
for i in range(18):
    a=(i/17*2-1);s_=1 if a>0 else -1;top_=np.array([a*.012,1.590,-.020]);garb(top_,top_+[a*.045+s_*.014,.052-.022*a*a,-.002],top_+[a*.075+s_*.018,.040-.045*a*a,-.045],top_+[a*.090+s_*.012,-.10,-.085+.04*abs(a)],.004,1.2,.0165,18,7)
hq=cat2(HV);add('plaukai',hq)
t=np.linspace(0,2*np.pi,17);tie=tube(np.array([0,1.612,-.012])+np.c_[.022*np.cos(t),.004*np.sin(t),.022*np.sin(t)],.0075,6,[.09,.03,.05],one('head'));tie['N']=nrm(tie['P'],tie['F']);add('gumyte',tie,'daiktai')
for n,q,_ in OUT: print(n,len(q['F']),'tri')
np.save('w/vk_out.npy',np.array([OUT,R,JN],dtype=object),allow_pickle=True)
Image.fromarray(np.clip(AT,0,255).astype('uint8')).save('w/vika-kunas.png');Image.fromarray(np.clip(HT_,0,255).astype('uint8')).save('w/vika-garbanos.png')
# ---------- portreto tekstūra ----------
q=1.1636;import os;TS=int(os.environ.get('TS',2048));big='/home/claude/up/f1x.png';FX=np.asarray(Image.open(big if os.path.exists(big) else '/home/claude/up/f1.png').convert('RGB')).astype(np.float32);kx=FX.shape[1]/1000
from PIL import ImageDraw
l2s=lambda c:np.where(c<.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)*255;skin=l2s(sk);S=TS;BN=int(os.environ.get('BAND',-1));yy_,xx_=(np.mgrid[0:S,0:S] if BN<0 else np.mgrid[BN*S//4:(BN+1)*S//4,0:S]).astype(np.float32);X_=((xx_+.5)/S-.5)*TXW+TXC;Y_=TXT-(yy_+.5)/S*TXW;uv=w2i(X_,Y_)
T=np.stack([nd.map_coordinates(FX[...,c],[uv[...,1]*kx,uv[...,0]*kx],order=1,mode='nearest') for c in range(3)],-1)
pm=Image.new('L',(1000,1280));ImageDraw.Draw(pm).polygon([(a*q,c*q) for a,c in((322,566),(334,650),(352,724),(378,796),(414,836),(462,866),(512,884),(565,886),(618,872),(666,828),(708,775),(730,700),(738,620),(742,540),(900,520),(900,0),(0,0),(0,540),(300,560))],fill=255);pm=np.asarray(pm.filter(ImageFilter.GaussianBlur(9))).astype(float)/255;pv=nd.map_coordinates(pm,[uv[...,1],uv[...,0]],order=1,mode='nearest')[...,None]
bgm=(T.min(2)>170)&((np.ptp(T,axis=2)<34))&((Y_>1.50)|(abs(X_)>.066));bgm=nd.binary_dilation(bgm,iterations=max(3,S//300));_,ix=nd.distance_transform_edt(bgm,return_indices=True) if bgm.any() else (0,None);T=T[ix[0],ix[1]] if ix is not None else T
hz_=(sm(.3,.95,hairw(X_,Y_))*sm(.048,.064,-X_)*sm(80,130,T.mean(2)))[...,None];T=T*(1-.72*hz_)+np.array([44,26,24.])*.72*hz_;fd=(sm(.056,.071,abs(X_))*sm(1.478,1.455,Y_))[...,None];pv=pv*(1-fd);tex=skin*(1-pv)+T*pv;bl=tex.copy()
for s_,(ix_,iy_) in((-1,(-.0375,1.4745)),(1,(.0375,1.4745))):
    dx,dy=X_-ix_,Y_-iy_;dy=dy-dx*(-.02);eye=sm(1.12,.92,np.hypot(dx/.0225,(dy-.0006)/.0125));mm_=(abs(dx)<.010)&(abs(dy-.0150)<.0015);lc=(np.median(tex[mm_],0) if mm_.any() else skin)*.75+skin*.25;bl=bl*(1-eye[...,None])+lc*eye[...,None];cu=-.0052+.0060*(dx/.020)**2;ln=sm(.0017,.0007,abs(dy-cu))*sm(.0218,.0190,abs(dx));bl=bl*(1-ln[...,None])+np.array([38,16,20.])*ln[...,None]
for n,t_ in(('vika-oda',tex),('vika-oda2',bl)): Image.fromarray(np.clip(t_,0,255).astype('uint8')).save(f'w/{n}.png' if BN<0 else f'/tmp/{n}-{BN}.png')
