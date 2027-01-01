"""gėlių ikonos ir lentelių atlasas: python3 gi.py [save]"""
import sys,base64,io
from playwright.sync_api import sync_playwright as P
from PIL import Image
import numpy as np
import json;IC=json.load(open('/tmp/ic.json'));save='save' in sys.argv;mode=save or 'ic' in sys.argv;O='/home/claude/mp/img/'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':640,'height':640});g.set_default_timeout(170000);g.on('pageerror',lambda e:print('PE',e));g.on('console',lambda m:print(m.text[:900]) if m.type=='error' else None)
    g.goto('http://localhost:8123/g.html?h=13&n=0');g.wait_for_function('window.g',timeout=90000);g.wait_for_timeout(600);I=[]
    L=['f%d'%i for i in range(20)]+([] if save else ['daigas','daigas1','daigas1b','daigas1c','pumpuras','pumpurasb','m12','m14'])
    for n in L[:3]+L:
        R=[]
        for bg in('#000000','#ffffff'):
            r=g.evaluate('''([n,bg,ic])=>{const _=window.g._,T=_.T,sc=_.sc;sc.children.forEach(o=>{if(!o.isLight)o.visible=false});sc.fog.near=90;sc.fog.far=100;sc.background=new T.Color(bg);const q=window.__q;if(q)sc.remove(q);const o=window.__q=_.put(n,0,0,0,1,0);o.position.set(0,20,0);o.traverse(m=>m.receiveShadow=false);const bb=new T.Box3().setFromObject(o),c=bb.getCenter(new T.Vector3()),s=bb.getSize(new T.Vector3()),k=ic?ic[3]:Math.max(s.x,s.y)*.56;if(ic)c.set(ic[0],20+ic[1],ic[2]);const cam=new T.PerspectiveCamera(20,1,.1,50);cam.position.set(c.x,c.y+k*(ic?3.4:2.0),c.z+k/Math.tan(.1745)*1.02);cam.lookAt(c);cam.updateMatrixWorld();const re=_.re,tm=re.toneMapping;re.setPixelRatio(1);re.setSize(640,640,false);re.render(sc,cam);return re.domElement.toDataURL()}''',[n,bg,IC.get(n[1:]) if n[0]=='f' and mode else None]);R.append(np.asarray(Image.open(io.BytesIO(base64.b64decode(r.split(',')[1]))).convert('RGB'),float))
        k,w=R;a=np.clip(1-(w-k).mean(2)/255,0,1);c=np.where(a[...,None]>.02,k/np.maximum(a[...,None],.02),0);I.append(Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype('uint8')))
    b.close();I=I[3:]
if save:
    S=Image.new('RGBA',(640,512))
    t=(np.arange(640)+.5)/640;f=np.clip(np.minimum(t,1-t)/.13,0,1);f=f*f*(3-2*f);yy=np.clip((1-t)/.16,0,1);yy=yy*yy*(3-2*yy);mk=f[None]*yy[:,None]
    for i,a in enumerate(I):
        a=np.asarray(a,float).copy();a[...,3]*=mk;a=Image.fromarray(a.astype('uint8'));q=a.resize((208,208),Image.LANCZOS);q.save(O+'zg%d.webp'%i,quality=84,method=6);S.paste(a.resize((128,128),Image.LANCZOS),(i%5*128,i//5*128))
    bg=Image.new('RGBA',S.size,(255,244,226,255));bg.alpha_composite(S);bg.save(O+'3d/zenkliukai.webp',quality=86,method=6)
s=Image.new('RGB',(7*300,4*300),'#3a2c4a')
for i,a in enumerate(I): q=a.resize((300,300),Image.LANCZOS);s.paste(q,(i%7*300,i//7*300),q)
s.save('/tmp/gi.png')
