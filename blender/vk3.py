from glb import *;from scipy.spatial.transform import Rotation as Ro
OUT,R,JN=np.load('w/vk_out.npy',allow_pickle=True);JI={n:i for i,n in enumerate(JN)}
U_='/home/claude/tilakpatell/tilakverse-assets/quaternius/universal-animation-library';S={1:G(U_+'/Unreal-Godot/UAL1.glb'),2:G(U_+'-2/Unreal-Godot/UAL2.glb')}
CL=[('stovi',1,'Idle_Loop'),('dairosi',1,'Idle_LookAround_Loop'),('kalba',1,'Idle_Talking_Loop'),('eina',1,'Walk_Formal_Loop'),('bega',1,'Jog_Fwd_Loop'),('laisto',2,'Farm_Watering'),('sodina',2,'Farm_PlantSeed'),('barsto',2,'Farm_ScatteringSeeds'),('skina',2,'Farm_Harvest'),('soka',1,'Dance_Loop'),('dziaugiasi',1,'Celebration'),('taip',2,'Yes'),('sedi',1,'Sitting_Idle_Loop'),('burtai',1,'Spell_Simple_Shoot'),('glosto',1,'PickUp_Kneeling')]
PAR={'pelvis':'Root','spine_01':'pelvis','spine_02':'spine_01','spine_03':'spine_02','neck_01':'spine_03','head':'neck_01','Root':None}
for s in 'lr':
    PAR.update({f'clavicle_{s}':'spine_03',f'upperarm_{s}':f'clavicle_{s}',f'lowerarm_{s}':f'upperarm_{s}',f'hand_{s}':f'lowerarm_{s}',f'thigh_{s}':'pelvis',f'calf_{s}':f'thigh_{s}',f'foot_{s}':f'calf_{s}',f'ball_{s}':f'foot_{s}'})
    for f in('thumb','index','middle','ring','pinky'): PAR.update({f'{f}_01_{s}':f'hand_{s}',f'{f}_02_{s}':f'{f}_01_{s}',f'{f}_03_{s}':f'{f}_02_{s}'})
SN=lambda n:{'head':'Head','Root':'root'}.get(n,n)
ORD=[];
def vis(n):
    if n in ORD: return
    if PAR[n]: vis(PAR[n])
    ORD.append(n)
for n in JN: vis(n)
def world(g,over=None,T=1):
    N=g.j['nodes'];par={c:i for i,n in enumerate(N) for c in n.get('children',[])};C={}
    def w(i):
        if i in C: return C[i]
        n=N[i];o=(over or {}).get(i,{});q=o.get('rotation',np.tile(n.get('rotation',[0,0,0,1]),(T,1)));t=o.get('translation',np.tile(n.get('translation',[0,0,0]),(T,1)));r=Ro.from_quat(q);t=np.asarray(t,float)
        if i in par: pr,pt,ps=w(par[i]);t=pr.apply(t*ps)+pt;r=pr*r
        else: ps=1.
        sc=np.mean(n.get('scale',[1,1,1]))*ps;C[i]=(r,t,sc);return C[i]
    return {n['name']:w(i) for i,n in enumerate(N) if 'name' in n}
def algn(a,b): a,b=a/np.linalg.norm(a),b/np.linalg.norm(b);return Ro.align_vectors([b],[a])[0]
CH={'upperarm':'lowerarm','lowerarm':'hand','thigh':'calf','calf':'foot','foot':'ball','clavicle':'upperarm'}
rest={k:world(g) for k,g in S.items()};AL={}
for k in S:
    w0=rest[k];A={}
    for n in ORD:
        A[n]=Ro.identity();b,sd=n.rsplit('_',1) if n[-2:] in('_l','_r') else (n,'')
        if b in CH: c=f'{CH[b]}_{sd}';A[n]=algn(R[c]-R[n],(w0[SN(c)][1]-w0[SN(n)][1])[0])
        elif b=='hand':
            f=lambda D,q:np.stack([D(f'middle_01_{sd}')-D(n),D(f'index_01_{sd}')-D(f'pinky_01_{sd}')]);t=f(lambda x:R[x],0);s_=f(lambda x:w0[SN(x)][1][0],0);A[n]=Ro.align_vectors(s_/np.linalg.norm(s_,axis=1,keepdims=True),t/np.linalg.norm(t,axis=1,keepdims=True),weights=[1,.6])[0]
        elif b[-3:] in('_01','_02') and b[:4]!='spin' and b!='neck_01': c=b[:-1]+str(int(b[-1])+1)+'_'+sd;A[n]=algn(R[c]-R[n],(w0[SN(c)][1]-w0[SN(n)][1])[0])
        elif b[-3:]=='_03' and b[:4]!='spin': A[n]=A[PAR[n]]
    AL[k]=A
w=W();idx={}
for n in ORD:
    p=PAR[n];w.j['nodes'].append(dict(name=n,translation=[float(v) for v in (R[n]-(R[p] if p else 0))]));idx[n]=len(w.j['nodes'])-1
    if p: w.j['nodes'][idx[p]].setdefault('children',[]).append(idx[n])
w.j['scenes'][0]['nodes'].append(idx['Root']);I=np.tile(np.eye(4),(len(JN),1,1))
for i,n in enumerate(JN): I[i,3,:3]=-R[n]
w.j['skins']=[dict(joints=[idx[n] for n in JN],inverseBindMatrices=w.acc(I.reshape(-1,16).astype('f4'),5126,'MAT4'),skeleton=idx['Root'])]
for n,q,m in OUT: w.mesh(n,q['P'],q['F'],q['N'],q.get('UV'),q.get('C'),q['J'],q['W'],m,0)
w.j['animations']=[];FPS=20
for nm,k,src in CL:
    g=S[k];a=[x for x in g.j['animations'] if x['name']==src][0];D=max(g.j['accessors'][s['input']]['max'][0] for s in a['samplers']);T=int(round(D*FPS))+1;t=np.linspace(0,D,T);ov={}
    for c in a['channels']:
        s=a['samplers'][c['sampler']];x=g.a(s['input'])[:,0].astype(float);y=g.a(s['output']).astype(float);pth=c['target']['path']
        if pth=='scale': continue
        if pth=='rotation':
            for i in range(1,len(y)):
                if y[i]@y[i-1]<0: y[i]=-y[i]
        v=np.stack([np.interp(t,x,y[:,i]) for i in range(y.shape[1])],1)
        if pth=='rotation': v/=np.linalg.norm(v,axis=1,keepdims=True)
        ov.setdefault(c['target']['node'],{})[pth]=v
    W_=world(g,ov,T);w0=rest[k];ratio=(R['pelvis'][1])/w0['pelvis'][1][0][1];WR={};ti=w.acc(t.astype('f4'),5126,'SCALAR',mm=True);an=dict(name=nm,channels=[],samplers=[])
    for n in ORD:
        if n=='Root': WR[n]=Ro.from_quat(np.tile([0,0,0,1.],(T,1)));continue
        d=W_[SN(n)][0]*w0[SN(n)][0].inv();WR[n]=d*AL[k][n]
        if n[:5] in('thumb','index','middl','ring_','pinky') and nm not in('laisto','skina','glosto'): lq=(WR[PAR[n]].inv()*WR[n]);WR[n]=WR[PAR[n]]*Ro.from_rotvec(lq.as_rotvec()*.22)
        if nm in('stovi','dairosi','kalba','taip','burtai','barsto','dziaugiasi') and n[:4] in('thig','calf','foot','ball'):
            WR[n]=Ro.from_rotvec(WR[n].as_rotvec()*.38)
            if n[:4] in('thig','calf'): WR[n]=Ro.from_rotvec([0,0,(-1 if n[-1]=='l' else 1)*.030])*WR[n]
        if n=='pelvis' and nm in('stovi','dairosi','kalba','taip','burtai'): WR[n]=Ro.from_rotvec(WR[n].as_rotvec()*[1,.4,1])
        if nm in('stovi','dairosi','kalba','taip','burtai','dziaugiasi','soka','eina') and n in('pelvis','spine_01','spine_02','spine_03','neck_01','head'): # tiesi, moteriška laikysena: be kuprinimosi į priekį
            rv=WR[n].as_rotvec();m0=rv.mean(0);k_=.55 if nm!='soka' else .9;WR[n]=Ro.from_rotvec((rv-m0)*k_+m0*[.0,.6,.4]+[(-.035 if n in('spine_02','spine_03') else .02 if n=='head' else 0),0,0])
        q=(WR[PAR[n]].inv()*WR[n]).as_quat()
        for i in range(1,T):
            if q[i]@q[i-1]<0: q[i]=-q[i]
        if np.abs(q-q[0]).max()<.002: q=q[[0]];tt=w.acc(np.zeros(1,'f4'),5126,'SCALAR',mm=True)
        else: tt=ti
        an['samplers'].append(dict(input=tt,output=w.acc(np.round(q*32767).astype('i2'),5122,'VEC4',norm=True),interpolation='LINEAR'));an['channels'].append(dict(sampler=len(an['samplers'])-1,target=dict(node=idx[n],path='rotation')))
        if n=='pelvis':
            p=(W_['pelvis'][1]-w0['pelvis'][1])*ratio+R['pelvis']-R['Root'];
            GP=(p,ti,len(an['samplers']));an['samplers'].append(dict(input=ti,output=w.acc(p.astype('f4'),5126,'VEC3'),interpolation='LINEAR'));an['channels'].append(dict(sampler=len(an['samplers'])-1,target=dict(node=idx[n],path='translation')))
    fk={};
    for m_ in ORD:
        fk[m_]=(np.zeros((T,3)) if m_=='Root' else (GP[0]+R['Root'] if m_=='pelvis' else fk[PAR[m_]]+WR[PAR[m_]].apply(R[m_]-R[PAR[m_]])))
    low=np.minimum.reduce([fk[f'foot_{s_}'][:,1]-R[f'foot_{s_}'][1] for s_ in 'lr']+[fk[f'ball_{s_}'][:,1]-R[f'ball_{s_}'][1] for s_ in 'lr'])
    if nm not in('sedi',):
        p=GP[0].copy();p[:,1]-=low if nm not in('bega','dziaugiasi') else np.minimum(low.min(),low);a_=w.j['accessors'][an['samplers'][GP[2]]['output']];bv=w.j['bufferViews'][a_['bufferView']];w.b[bv['byteOffset']:bv['byteOffset']+bv['byteLength']]=p.astype('f4').tobytes()
    w.j['animations'].append(an);print(nm,round(D,2),end=' ')
w.save('w/v.glb')
