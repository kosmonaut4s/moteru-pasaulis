"""Vika – animacinio filmo herojė: minkštai nulipdyta galva, sukuosenos kepurė, veido aukščių žemėlapis mimikai. Vienetai: galvos aukštis = 1."""
from pm import *
C0=np.array([0,1.528,.045]);SC=.315
EYE=(.152,.035,.255,.128)
def sA(P): Q=P.copy();Q[:,0]=np.abs(Q[:,0]);return Q
def base(P):
    Q=sA(P);f=ell(P,(0,.115,-.03),(.385,.385,.425))
    f=smin(f,ell(P,(0,-.105,.10),(.332,.315,.285)),.14)
    f=smin(f,ell(Q,(.165,-.115,.185),(.135,.125,.135)),.09) # skruostai
    f=smin(f,ell(P,(0,-.375,.205),(.088,.075,.085)),.10) # smakras
    f=smin(f,ell(Q,(.13,.205,.275),(.13,.06,.075)),.09) # antakių lankas
    f=-smin(-f,ell(Q,(.158,.03,.435),(.125,.095,.085)),.06) # akiduobės
    f=smin(f,cone(P,(0,.07,.352),(0,-.085,.432),.030,.037),.055) # nosis
    f=smin(f,ell(P,(0,-.100,.442),(.045,.037,.039)),.022);f=smin(f,ell(Q,(.034,-.108,.408),(.026,.023,.028)),.016)
    f=smin(f,ell(P,(0,-.235,.325),(.115,.075,.085)),.07) # burnos pagalvėlė
    e=ell(Q,(.372,-.045,-.03),(.030,.088,.058),.0);e=np.maximum(e,-ell(Q,(.405,-.035,-.012),(.022,.055,.034)));f=smin(f,e,.018)
    f=smin(f,cone(P,(0,-.30,-.045),(0,-.70,-.125),.142,.156,1.0),.07) # kaklas
    return f
def hairline(P): # >0 ten, kur veidas atviras
    x,y,z=np.abs(P[:,0]),P[:,1],P[:,2];top=.385-.55*np.maximum(0,x-.10)**1.35*1.6+.012*np.cos(x*40)*(x<.12)
    return np.minimum(top-y,z-(.02+.10*ss(.0,-.25,y)-.0*x))
def cap(P):
    Q=sA(P);f=ell(P,(0,.135,-.045),(.425,.418,.462));f=smin(f,ell(Q,(.24,.06,-.13),(.19,.25,.25)),.1);f=smin(f,ell(P,(0,.46,-.18),(.16,.10,.15)),.12)
    f=smin(f,ell(P,(0,-.10,-.23),(.33,.30,.22)),.1)
    v=np.array([0,.50,-.22]);d=P-v;a=np.arctan2(d[:,0],-d[:,1]*.9+.0001);r=np.linalg.norm(d,axis=1);g=(np.sin(a*22+np.sin(a*9)*1.4+r*3)*.0075+np.sin(a*10+1)*.008)*ss(.12,.36,r)*ss(-.03,.05,hairline(P)*-1)
    f=f+g;h=hairline(P);return -smin(-f,-(h)*.75,.045)
def col_head(P,N):
    x,y,z=np.abs(P[:,0]),P[:,1],P[:,2];c=np.tile([250,200,170],(len(P),1)).astype(float);m=lambda c,k,t:c+(np.array(k,float)-c)*np.clip(t,0,1)[:,None];g=lambda cx,cy,rx,ry:np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))*(z>.1)
    c=m(c,(238,126,112),g(.215,-.115,.095,.075)*.62);c=m(c,(240,140,118),g(0,-.10,.05,.04)*.42);c=m(c,(238,150,130),ss(.33,.38,x)*(y<.06)*(y>-.15)*.5)
    c=m(c,(214,128,120),g(.158,.10,.115,.045)*.55);c=m(c,(226,150,122),ss(-.36,-.50,y)*.55);c=m(c,(255,214,182),g(0,.02,.03,.12)*.35);c=m(c,(255,212,180),g(.0,.25,.22,.08)*.3);c=m(c,(210,120,104),g(0,-.158,.05,.012)*.45);c=m(c,(214,120,104),g(.030,-.128,.012,.008)*.8)
    c=m(c,(120,72,52),ss(-.03,.02,-(hairline(P)))*(y>-.1)*.55);return c
def col_cap(P,N):
    v=np.array([0,.50,-.22]);d=P-v;a=np.arctan2(d[:,0],-d[:,1]*.9+.0001);r=np.linalg.norm(d,axis=1);s=.5+.5*np.sin(a*22+np.sin(a*9)*1.4+r*3);t=.5+.5*np.sin(a*7+r*5+1.3)
    A,B_,C_=np.array([40,19,17.]),np.array([78,40,29.]),np.array([122,68,46.]);c=A+(B_-A)*s[:,None];c=c+(C_-c)*(t*s*.55)[:,None];b=np.exp(-((r-.42)/.10)**2)*.5;return np.clip(c+(np.array([158,98,70])-c)*(b*s)[:,None],0,255)
if __name__=='__main__':
    out={};buf=b''
    def put(n,X,t):
        global buf;X=np.ascontiguousarray(np.asarray(X).astype(t));buf+=b'\0'*(-len(buf)%4);out[n]=[len(buf),X.size,t];buf+=X.tobytes()
    for n,f,c,b,h,tri in(('h',base,col_head,((-.45,-.75,-.5),(.45,.55,.52)),.0135,15000),('k',cap,col_cap,((-.55,-.62,-.62),(.55,.66,.5)),.0115,17000)):
        P,F=surf(f,*b,h,tri,3 if n=='k' else 4);F=orient(P,F,f)
        if n=='h': keep=P[F].mean(1);F=F[~((np.linalg.norm((keep-[0,.12,-.05])/[.37,.37,.41],axis=1)<1.06)&(keep[:,1]>.2)&(keep[:,2]<.05))] # po plaukais nereikia
        N=norm(P,F);u,i=np.unique(F,return_inverse=True);P,N,F=P[u],N[u],i.reshape(-1,3);co=c(P,N);w=np.ones(len(P));
        if n=='h': w=ss(-.62,-.44,P[:,1]) # kaklas -> galva
        put(n+'p',C0+P*SC,'f4');put(n+'n',np.round(np.c_[N,0*w]*127),'i1');put(n+'c',np.c_[co,w*255],'u1');put(n+'f',F,'u2');print(n,len(P),len(F))
    X,Y=np.meshgrid(np.linspace(0,.36,37),np.linspace(-.48,.42,91));z=np.full(X.size,.5);p=np.c_[X.ravel(),Y.ravel(),z]
    for _ in range(90): d=base(p);p[:,2]-=np.clip(d,-.01,.05)*.7
    H=p[:,2].reshape(X.shape);H=nd.gaussian_filter(H,.6);put('H',H,'f4');meta=dict(c=C0.tolist(),s=SC,eye=EYE,arr=out,H=[37,91,0,.36,-.48,.42]);print(H[50,0],H[25,0])
    h=json.dumps(meta).encode();h+=b' '*(-len(h)%4);o=gzip.compress(len(h).to_bytes(4,'little')+h+buf,9);open(OUT+'v.gyv','wb').write(o);print(len(o))
