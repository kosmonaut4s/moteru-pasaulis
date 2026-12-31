import json,struct,numpy as np
CT={5120:('i1',127),5121:('u1',255),5122:('i2',32767),5123:('u2',65535),5125:('u4',1),5126:('f4',1)};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class G:
    def __init__(s,f):
        b=open(f,'rb').read();l=struct.unpack('<I',b[12:16])[0];s.j=json.loads(b[20:20+l]);s.b=b[28+l:]
    def raw(s,vi,t,n,cnt,off=0):
        v=s.j['bufferViews'][vi];o=v.get('byteOffset',0)+off;st=v.get('byteStride',0);sz=np.dtype(t).itemsize*n
        if st and st!=sz: return np.stack([np.frombuffer(s.b,t,n,o+i*st) for i in range(cnt)])
        return np.frombuffer(s.b,t,cnt*n,o).reshape(cnt,n)
    def a(s,i):
        a=s.j['accessors'][i];t,mx=CT[a['componentType']];n=NC[a['type']]
        r=(s.raw(a['bufferView'],t,n,a['count'],a.get('byteOffset',0)) if 'bufferView' in a else np.zeros((a['count'],n),t)).copy()
        if 'sparse' in a:
            q=a['sparse'];ix=s.raw(q['indices']['bufferView'],CT[q['indices']['componentType']][0],1,q['count'],q['indices'].get('byteOffset',0))[:,0];r[ix]=s.raw(q['values']['bufferView'],t,n,q['count'],q['values'].get('byteOffset',0))
        if a.get('normalized'): r=np.maximum(r.astype('f8')/mx,-1)
        return r
    def img(s,i):
        import io;from PIL import Image
        v=s.j['bufferViews'][s.j['images'][i]['bufferView']];return Image.open(io.BytesIO(s.b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]))
def nrm(P,F):
    N=np.zeros_like(P);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    for i in range(3): np.add.at(N,F[:,i],f)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
class W:
    def __init__(s): s.b=bytearray();s.j=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[],buffers=[{}])
    def acc(s,x,ct,ty,tgt=None,mm=False,norm=False):
        x=np.ascontiguousarray(x);s.b+=b'\0'*(-len(s.b)%4);v=dict(buffer=0,byteOffset=len(s.b),byteLength=x.nbytes)
        if tgt: v['target']=tgt
        s.b+=x.tobytes();s.j['bufferViews'].append(v);a=dict(bufferView=len(s.j['bufferViews'])-1,componentType=ct,count=len(x),type=ty)
        if norm: a['normalized']=True
        if mm: a['min']=np.atleast_1d(x.min(0)).tolist();a['max']=np.atleast_1d(x.max(0)).tolist()
        s.j['accessors'].append(a);return len(s.j['accessors'])-1
    def mesh(s,name,P,F,N=None,UV=None,C=None,J=None,Wt=None,mat=None,skin=None):
        N=nrm(P,F) if N is None else N;at=dict(POSITION=s.acc(P.astype('f4'),5126,'VEC3',34962,True),NORMAL=s.acc(N.astype('f4'),5126,'VEC3',34962))
        if UV is not None: at['TEXCOORD_0']=s.acc(UV.astype('f4'),5126,'VEC2',34962)
        if C is not None: at['COLOR_0']=s.acc((np.clip(C,0,1)*255).round().astype('u1'),5121,'VEC4',34962,norm=True)
        if J is not None:
            at['JOINTS_0']=s.acc(J.astype('u1'),5121,'VEC4',34962);w=(Wt/Wt.sum(1,keepdims=True)*255).round().astype(int);w[np.arange(len(w)),w.argmax(1)]+=255-w.sum(1);at['WEIGHTS_0']=s.acc(w.astype('u1'),5121,'VEC4',34962,norm=True)
        ms=[m['name'] for m in s.j['materials']];mat=mat or name
        if mat not in ms: s.j['materials'].append(dict(name=mat,pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=.7),doubleSided=True));ms.append(mat)
        s.j['meshes'].append(dict(name=name,primitives=[dict(attributes=at,indices=s.acc(F.reshape(-1).astype('u2' if len(P)<65536 else 'u4'),5123 if len(P)<65536 else 5125,'SCALAR',34963),material=ms.index(mat))]))
        n=dict(name=name,mesh=len(s.j['meshes'])-1)
        if skin is not None: n['skin']=skin
        s.j['nodes'].append(n);s.j['scenes'][0]['nodes'].append(len(s.j['nodes'])-1)
    def save(s,f):
        s.b+=b'\0'*(-len(s.b)%4);s.j['buffers'][0]['byteLength']=len(s.b);h=json.dumps({k:v for k,v in s.j.items() if v!=[]}).encode();h+=b' '*(-len(h)%4);open(f,'wb').write(struct.pack('<III',0x46546C67,2,28+len(h)+len(s.b))+struct.pack('<II',len(h),0x4E4F534A)+h+struct.pack('<II',len(s.b),0x4E4942)+bytes(s.b));print(f,(28+len(h)+len(s.b))//1024,'K')
