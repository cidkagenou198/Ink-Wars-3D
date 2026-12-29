# Same scene, every graphics level, sunset and night: pictures and drawing time.
from playwright.sync_api import sync_playwright
from PIL import Image
import sys
S={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    for f,l in [('/tmp/nomirror.html',2)]*(len(sys.argv)<2)+[(__import__('os').path.abspath('web/index.html'),l) for l in (1,2,3)]:
        c=b.new_context(viewport={'width':640,'height':360});g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]));g.on('console',lambda m:m.type=='error' and 'fonts' not in m.text and 'ERR_' not in m.text and print(m.text[:1500]))
        g.add_init_script(f"localStorage.ink3dQ='{l}'");g.goto('file://'+f+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=60000);g.click('#go')
        g.evaluate("""()=>{let T=1000;for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}for(let i=0;i<900;i++){T+=16.7;ink.tick(T);ink.view('g')[24]=0}window.T=T;const st=document.createElement('style');st.textContent='#feed,.tag,#bar{opacity:0}';document.head.append(st)}""")
        for night in ((0,) if 'nomirror' in f else (0,1)):
            if 'nomirror' not in f:g.evaluate(f'ink.setNight({night})');g.wait_for_timeout(300);g.wait_for_function('ink.stats().ready!==false',timeout=60000)
            for v,(x,z,y,q) in enumerate([(100,205,0,-.05),(60,150,1.2,-.28)]):
                r=g.evaluate(f"""()=>{{const gl=document.getElementById('c').getContext('webgl2'),B=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,B);ink.view('g')[16]={x};ink.view('g')[17]={z};ink.view('g')[24]=0;ink.aim({y},{q});let t=0;for(let i=0;i<12;i++){{ink.res(.7);T+=16.7;fin();const a=performance.now();ink.draw(0,T);fin();if(i>3)t+=performance.now()-a}}for(let i=0;i<3;i++){{ink.res(1);ink.draw(0,T)}}return (t/8).toFixed(0)+' ms '+ink.stats().fw+'x'+ink.stats().fh}}""")
                print(f[-12:],'level',l,'night' if night else 'sunset','view',v,r);g.screenshot(path='/tmp/x.png');S[('nomirror' in f,l,night,v)]=Image.open('/tmp/x.png').convert('RGB')
        c.close()
    b.close()
W=Image.new('RGB',(1280*1,360*7))
k=[(True,2,0)]+[(False,l,n) for n in (0,1) for l in (1,2,3)]
for i,q in enumerate(k):
    for v in (0,1):
        im=S.get((*q,v)); im and W.paste(im,(v*640,i*360))
W.save('/tmp/light.png')
