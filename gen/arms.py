"""First-person pictures of the guns. python3 gen/arms.py out.png [reload moments...]  With none: standing, firing, running."""
import sys,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
out=sys.argv[1];F=[float(x) for x in sys.argv[2:]] ;guns=range(6)
if ',' in out:out,q=out.split(',');guns=[int(c) for c in q]
W,H=560,360
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={"width":W,"height":H});g.on('pageerror',lambda e:print('ERR',str(e)[:900]));g.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and print(m.text[:900]))
    g.goto('file://'+os.environ.get('PAGE',__import__('os').path.abspath('web/index.html'))+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000);g.click('#go')
    g.evaluate("""()=>{window.T=1000;ink.res(.12);const st=document.createElement('style');st.textContent='#game{opacity:0}';document.head.append(st);for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}window.go=(k,load,n,run)=>{const v=ink.view('g');ink.pick(k);ink.aim(.2,-.05);for(let i=0;i<n;i++){T+=16.7;const g=ink.view('g');g[16]=100;g[17]=205;g[18]=run?.12:0;g[19]=run?-.6:0;g[36]=0;g[35]=0;g[22]=load?.2:.75;g[16+31]=load?[138,150,174,120,144,180][k]*(1-load):0;g[16+8]=0;ink.res(.12);ink.draw(0,T)}}}""")
    J=[(0,60,0,None),(0,3,0,1),(0,26,1,None)] if not F else [(f,40 if i==0 else 14,0,None) for i,f in enumerate(F)]
    S=Image.new('RGB',(W*len(J),H*len(guns)))
    for a,k in enumerate(guns):
        g.evaluate(f'go({k},0,70,0)')
        for c,(f,n,run,shoot) in enumerate(J):
            if shoot:g.evaluate('ink.fired?.(1,1)')
            g.evaluate(f'go({k},{f},{n},{run})');S.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(W*c,H*a))
    print(g.evaluate('ink.gears?.()||0'));S.save(out);b.close()
