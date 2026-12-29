# Pictures of the lobby. python3 gen/menu.py wide|phone|land
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
W,H,mob={'wide':(1280,720,False),'phone':(390,800,True),'land':(844,390,True)}[sys.argv[1]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':W,'height':H},has_touch=mob,is_mobile=mob);g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    if len(sys.argv)>2:g.add_init_script(sys.argv[2])
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("document.getElementById('hp1').src&&document.getElementById('hp0').src",timeout=60000);S=[]
    for t in ('play','hero','guns','paint','set'):
        g.click(f'#tabs [data-t={t}]');g.wait_for_timeout(1300);g.screenshot(path='/tmp/q.png');S.append(Image.open('/tmp/q.png').convert('RGB'))
        o=g.evaluate("[...document.querySelectorAll('#panel button,#panel b,#panel span,#panel small')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline').map(e=>(e.id||e.textContent).slice(0,24)).join(', ')");o and print(t,'too wide:',o)
    b.close()
n=2 if W>H else 5;R=Image.new('RGB',(W*n,H*((5+n-1)//n)))
for i,im in enumerate(S):R.paste(im,(i%n*W,i//n*H))
R.save(f'/tmp/menu_{sys.argv[1]}.png')
