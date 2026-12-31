from PIL import Image
import numpy as np
from scipy import ndimage as N
from rembg import remove,new_session
V=0;O='/home/claude/mp/img/';B=Image.open('/home/claude/up/P4.png').convert('RGB');S=new_session('isnet-general-use')
cut={'d-sedi':(0,(40,4,228,266),.3),'d-kair':(0,(292,12,692,266),.3),'d-nug':(0,(710,8,872,266),.3),'d-des':(0,(880,12,1256,266),.3),'d-stov':(0,(1274,4,1500,272),.3),'d-dziaug':(0,(20,270,237,436),.3),'d-ziuri':(0,(256,268,448,438),.3),'d-ramus':(0,(464,270,674,437),.3),'d-juok':(0,(698,272,892,437),.3),'d-klaus':(0,(895,276,1086,439),.3),'d-ziov':(0,(1324,276,1500,430),.3),'d-bega':(0,(16,444,374,620),.3),'d-zaidz':(0,(424,450,692,620),.3),'d-guli':(0,(690,482,956,614),.3),'d-miega':(0,(690,482,956,614),.3),'d-voliojasi':(0,(962,450,1312,612),.3),'d-letena':(0,(1344,434,1512,625),.3),
'c-sedi':(0,(82,602,238,814),.3),'c-kair':(0,(302,620,662,812),.3),'c-nug':(0,(702,624,834,810),.3),'c-des':(0,(858,620,1246,812),.3),'c-eina':(0,(858,620,1246,812),.3),'c-34':(0,(1306,626,1466,814),.3),'c-ziuri':(0,(62,808,244,1020),.3),'c-murkia':(0,(282,810,448,1022),.3),'c-juok':(0,(462,820,608,1022),.3),'c-selina':(0,(708,810,836,946),.3),'c-miega':(0,(628,938,880,1020),.3),'c-voliojasi':(0,(894,812,1198,1020),.3),'c-razosi':(0,(1124,824,1236,942),.3),'c-lizo':(0,(1234,816,1470,1018),.3)}
import os
T=[]
for n,(_,b,th) in cut.items():
  if not os.path.exists(O+n+'.webp'): continue
  old=Image.open(O+n+'.webp').size
  im=B.crop(tuple(v*4 for v in b));k=min(1,1000/max(im.size));im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS);p=60;pad=Image.new('RGB',(im.width+2*p,im.height+2*p),(250,250,250));pad.paste(im,(p,p))
  o=remove(pad,session=S).crop((p,p,p+im.width,p+im.height));A=np.array(o).astype(float);a=A[...,3];l,c=N.label(a>70)
  if c>1: z=N.sum(a>70,l,range(1,c+1));bd=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);keep=np.isin(l,[i+1 for i,v in enumerate(z) if v>z.max()*th and (v==z.max() or i+1 not in bd)]);a=a*N.binary_dilation(keep,iterations=4)
  a=np.clip((a-50)*1.35,0,255);C=A[...,:3];d=N.distance_transform_edt(a>250);dd=N.distance_transform_edt(a>40);a=np.where(dd>14,255,a);e=(dd<4)|(a<250);_,ix=N.distance_transform_edt(e,return_indices=True);C=np.where(e[...,None],C[ix[0],ix[1]],C)
  o=Image.fromarray(np.dstack([C,a]).astype('uint8'),'RGBA');o=o.crop(o.getchannel('A').getbbox());o.thumbnail((760,900),Image.LANCZOS);o.save(O+n+'.webp',quality=86,method=6);T.append(o);print(n,old,o.size,flush=True)
s=Image.new('RGB',(7*260,((len(T)+6)//7)*260),(255,190,232))
for i,o in enumerate(T): o=o.copy();o.thumbnail((256,256));s.paste(o,(i%7*260,i//7*260),o)
s.save('/tmp/v.png')
