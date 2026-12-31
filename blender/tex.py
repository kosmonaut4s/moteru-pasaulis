from PIL import Image
import os
O='/home/claude/mp/img/3d/';os.makedirs(O,exist_ok=True);K='kit/'
def sv(im,n,q=84): im.save(O+n+'.webp',quality=q,method=6,exact=True);print(n,im.size,os.path.getsize(O+n+'.webp')//1024)
for n,f in(('leaf_CherryBlossom','Leaves_CherryBlossom'),('leaf_TwistedTree','Leaves_TwistedTree'),('leaf_TallThick','Leaves_TallThick'),('leaf_GiantPine','Leaves_GiantPine'),('leaf_normaltree','Leaves_NormalTree')):
    m=Image.open(K+f+'.png').convert('RGBA');a=m.getchannel('A').resize((256,256),Image.LANCZOS);l=m.convert('L').resize((256,256),Image.LANCZOS);o=Image.merge('RGBA',(l,l,l,a));sv(o,n)
m=Image.open(K+'Leaves.png').convert('RGBA');print(m.size);sv(m.resize((512,512),Image.LANCZOS),'leaf_Leaves')
sv(Image.open(K+'Flowers.png').convert('RGBA').resize((512,512),Image.LANCZOS),'flow')
for n,f in(('bark','Bark_NormalTree'),('rock','Rocks_Diffuse'),('path','PathRocks_Diffuse'),('mush','Mushrooms')): sv(Image.open(K+f+'.png').convert('RGB').resize((512,512) if n!='bark' else (256,512),Image.LANCZOS),n,78)
