"""Touch layouts in the real game at phone size: python3 tools/pads.py [outdir]"""
import sys,json
from playwright.sync_api import sync_playwright
O=sys.argv[1] if len(sys.argv)>1 else '/tmp/pads';import os;os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,is_mobile=True,has_touch=True);g=c.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)[:300]));g.add_init_script("localStorage.ink3dQ='1'")
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000);print('ready')
    print('settings shown',g.evaluate("!document.getElementById('padF').hidden"));g.click('#go');g.wait_for_timeout(1500)
    draw="()=>{const G=ink.view('g');for(let i=0;i<3;i++){window.T0=(window.T0||performance.now())+16.7;ink.draw(0,T0)}}"
    for i,n in enumerate(['beginner','left','pro']):
        g.evaluate(f"padPick({i});ink.pick(5);document.getElementById('te').hidden=false;document.getElementById('tz').hidden=false;document.getElementById('tb').classList.remove('off');document.getElementById('tb').style.setProperty('--f',.7);gunTag()");g.evaluate(draw);g.screenshot(path=f'{O}/{n}.png')
    print(err);b.close()
