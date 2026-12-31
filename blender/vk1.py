from glb import *
MW=dict(gender_female=1,proportions_ideal=.45,age_child=.10,weight_min=.12,face_eye_size_incr=.8,face_nose_width_decr=.35,face_jaw_width_decr=.15,face_chin_decr=.1,face_cheekbones_incr=.2,face_mouth_width_incr=.1,face_lips_incr=.15,blink_left=1,blink_right=1)
for a in list(MW):
    for b in list(MW): MW.setdefault(f'corr_{a}__{b}',MW[a]*MW[b]) if f'corr_{a}__{b}' else 0
def morph(f,mi=0):
    B=G(f);m=B.j['meshes'][mi];tn=(m.get('extras') or {}).get('targetNames') or B.j['meshes'][0]['extras']['targetNames'];o=[]
    for p in m['primitives']:
        P=B.a(p['attributes']['POSITION']).astype(float)
        for i,t in enumerate(p.get('targets',[])):
            w=MW.get(tn[i],0)
            if w: P=P+w*B.a(t['POSITION'])
        sk=[n for n in B.j['nodes'] if n.get('mesh')==mi][0].get('skin',0);jn=[B.j['nodes'][k]['name'] for k in B.j['skins'][sk]['joints']]
        o.append(dict(P=P,F=B.a(p['indices']).reshape(-1,3).astype(int),UV=B.a(p['attributes']['TEXCOORD_0']).astype(float),J=B.a(p['attributes']['JOINTS_0']).astype(int),W=B.a(p['attributes']['WEIGHTS_0']).astype(float),jn=jn,mat=p.get('material')))
    return B,o
def joints():
    j=json.load(open('cc/base_body.joints.json'));R={k:np.array(v,float) for k,v in j['bones'].items()}
    for n,w in MW.items():
        if n in j['morphs']:
            for k,v in j['morphs'][n].items():
                if k in R: R[k]=R[k]+w*np.array(v)
    return R
if __name__=='__main__':
    R=joints();print({k:R[k].round(3).tolist() for k in('pelvis','head','upperarm_l','lowerarm_l','hand_l','thigh_l','calf_l','foot_l','neck_01')})
    w=W()
    for f,i in(('cc/base_body.glb',0),('cc/clothing_jeans.glb',0),('cc/clothing_shoes.glb',0)):
        B,o=morph(f,i)
        for k,p in enumerate(o): w.mesh(f'{i}_{k}_'+f[3:-4],p['P'],p['F'],UV=p['UV'])
    B,o=morph('cc/base_body.glb',3)
    for k,p in enumerate(o): print('eye',k,p['P'][p['P'][:,0]>0].mean(0).round(4),p['P'][p['P'][:,0]>0].max(0).round(3))
    w.save("w/vk1.glb")
