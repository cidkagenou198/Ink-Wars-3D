# How long one picture takes to draw, same size and view, on a software renderer. python3 gen/gputime.py page.html [2 for Rich]
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':640,'height':360});g.on('pageerror',lambda e:print('ERR',str(e)[:900]));g.on('console',lambda m:m.type=='error' and print(m.text[:1500]))
    if len(sys.argv)>2:g.add_init_script("localStorage.ink3dGfx='2'")
    g.goto('file://'+sys.argv[1]+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=60000);g.click('#go')
    print(sys.argv[1][-30:],g.evaluate("""()=>{const gl=document.getElementById('c').getContext('webgl2'),B=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,B);let T=1000;for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}for(let i=0;i<500;i++){T+=16.7;ink.tick(T);ink.view('g')[24]=0}
     const o=[];for(const [y,p] of [[0,-.05],[2.4,-.3],[1,.25]]){ink.view('g')[16]=100;ink.view('g')[17]=205;ink.aim(y,p);let t=0;for(let i=0;i<14;i++){ink.res(.6);T+=16.7;fin();const a=performance.now();ink.draw(0,T);fin();if(i>5)t+=performance.now()-a}o.push((t/8).toFixed(0)+' ms')}return o.join(', ')+' at '+ink.stats().fw+'x'+ink.stats().fh}"""));b.close()
