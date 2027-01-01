import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
H='''<body style="margin:0"><canvas id=c style="width:100vw;height:100vh;display:block"></canvas><script src="js/sodas3d.js"></script><script>
const Q=new URLSearchParams(location.search);const P=[];for(let i=0;i<+(Q.get('n')||46);i++)P.push({i:(i*7)%60,k:(i*7+(i/20|0)*3)%20,g:Q.get('g')?i%4:i%9==0?i%3:3});
Sodas3D.mount(document.getElementById('c'),{glb:'pasaka.glb',base:'',img:n=>'img/'+n+'.webp',season:()=>Q.get('s')||'pasaka',hour:()=>+(Q.get('h')||13),deco:()=>true,plants:()=>P,calm:()=>false,onHole:i=>console.log('hole',i),onPlant:i=>console.log('plant',i),onPet:i=>console.log('pet',i)}).then(g=>{window.g=g;if(Q.get('o'))g.setHoles(true)}).catch(e=>console.error(e.stack||e))</script>'''
open('/home/claude/mp/g.html','w').write(H)

with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1400,'height':900})
    for n,q in(('bg-diena','h=13'),('bg-vakaras','h=18')):
        g.goto('http://localhost:8123/g.html?'+q);g.wait_for_function('window.g',timeout=60000);g.evaluate("g._.PT.forEach(p=>p.g.visible=false);g._.vg.visible=false;g._.VK.hair.meshes.forEach(m=>m.visible=false)");g.wait_for_timeout(9000);g.screenshot(path='/tmp/'+n+'.png');im=Image.open('/tmp/'+n+'.png').convert('RGB');im.save('/home/claude/mp/img/'+n+'.webp',quality=82,method=6)
    b.close()
s=Image.new('RGB',(1400,450));s.paste(Image.open('/tmp/bg-diena.png').convert('RGB').resize((700,450)));s.paste(Image.open('/tmp/bg-vakaras.png').convert('RGB').resize((700,450)),(700,0));s.save('/tmp/bg.png')
