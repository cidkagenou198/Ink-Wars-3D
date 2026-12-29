from playwright.sync_api import sync_playwright
from PIL import Image
import sys
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=b.new_page(viewport={'width':640,'height':480});g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'fonts' not in m.text and print('LOG',m.text[:400]))
    g.goto('file://'+(sys.argv[1] if len(sys.argv)>1 else __import__('os').path.abspath('web/index.html'))+'#hold',wait_until='domcontentloaded');g.wait_for_function('window.ink&&ink.ready',timeout=60000)
    g.wait_for_function("!document.getElementById('hp0').hidden&&!document.getElementById('hp1').hidden",timeout=60000)
    g.click('#go')
    g.evaluate("""ink.res(.9);window.T=1000;for(let i=0;i<190;i++){T+=16.7;ink.frame(T)}
    const st=document.createElement('style');st.textContent='#game,.top,#say,#count,#panel{display:none!important}';document.head.append(st);
    // two people in front of the eye: me at 72,150 looking at -z
    window.scene=(o)=>{const g=ink.view('g'),P=(k,q)=>{const a=16+k*40;const d={0:q.x,1:q.z,2:q.vx||0,3:q.vz||0,4:q.yaw??Math.PI,5:q.pitch||0,6:.8,7:q.hp??7,8:q.gone||0,9:0,10:q.cd||0,16:1,17:q.flash||0,19:q.up||0,20:q.vup||0,21:0,28:q.gun,31:q.load||0,32:q.seat||0,33:q.hand||0};for(const i in d)g[a+ +i]=d[i]};
      P(0,{x:o.ex??104,z:o.ez??92,gun:o.my??0,load:o.myload||0,seat:o.post||0,hand:o.hand||0});ink.aim(o.yaw||0,o.pitch??-.10);P(1,o.a);P(6,o.b);for(const k of [2,3,4,5,7])P(k,{x:20,z:20,gone:100,gun:0});for(let i=0;i<96;i++)g[336+i*8+6]=0}
    window.run=(o,n,dt=16.7)=>{for(let i=0;i<n;i++){scene(typeof o==='function'?o(i):o);T+=dt;ink.draw(0,T)}}""")
    S=[]
    def shot(js,n): g.evaluate(js); g.screenshot(path='/tmp/y.png'); S.append(Image.open('/tmp/y.png').convert('RGB'))
    sel='x'

    print(g.evaluate('[1,2,3,4,5,6,7].map(k=>k+":"+ink.heroOf(k)).join()'))
    g.set_viewport_size({'width':440,'height':440});g.evaluate("document.getElementById('g3').style.display='none'")
    for yaws in ((2.6,3.7),(4.3,1.9)):
        for f in (0,.05,.10,.16,.3,.45,.6,.75,.93):
            shot(f"localStorage.x=1;run({{ex:104,ez:262,pitch:-.08,a:{{x:102,z:254,gun:2,yaw:{yaws[0]},load:{174*(1-f) if f else 0}}},b:{{x:106.2,z:254,gun:2,yaw:{yaws[1]},load:{174*(1-f) if f else 0}}}}},30)",0)
    b.close()
W=Image.new('RGB',(440*6,440*3))
for k,im in enumerate(S): W.paste(im,(k%6*440,k//6*440))
W.resize((1980,990)).save('/tmp/bass.png')
