import sys,json
from playwright.sync_api import sync_playwright as P
PI=3.14159
def shot(J,out='/tmp/s.png',cell=400,cols=4,bg='#c9b8e8',alpha=False,pre=''):
    with P() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':cols*cell,'height':cell*((len(J)-1)//cols+1)});g.on('pageerror',lambda e:print('PE',e));g.on('console',lambda m:print(m.text[:1500]) if m.type in('error','warning') and 'GL Driver' not in m.text else None);g.goto('http://localhost:8123/gy.html');g.set_default_timeout(280000);pre and g.evaluate(pre);print(g.evaluate('([j,c,n,b])=>gyShot(j,c,n,b)',[J,cell,cols,None if alpha else bg]));g.screenshot(path=out,omit_background=alpha,timeout=120000);b.close()
