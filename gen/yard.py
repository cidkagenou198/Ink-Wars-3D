from playwright.sync_api import sync_playwright
from PIL import Image
import sys
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=b.new_page(viewport={'width':640,'height':480});g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'fonts' not in m.text and print('LOG',m.text[:400]))
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold',wait_until='domcontentloaded');g.wait_for_function('window.ink&&ink.ready',timeout=60000)
    g.wait_for_function("!document.getElementById('hp0').hidden&&!document.getElementById('hp1').hidden",timeout=60000)
    g.click('#go')
    g.evaluate("""ink.res(.9);window.T=1000;for(let i=0;i<190;i++){T+=16.7;ink.frame(T)}
    const st=document.createElement('style');st.textContent='#game,.top,#say,#count,#panel{display:none!important}';document.head.append(st);
    // two people in front of the eye: me at 72,150 looking at -z
    window.scene=(o)=>{const g=ink.view('g'),P=(k,q)=>{const a=16+k*40;const d={0:q.x,1:q.z,2:q.vx||0,3:q.vz||0,4:q.yaw??Math.PI,5:q.pitch||0,6:.8,7:q.hp??7,8:q.gone||0,9:0,10:q.cd||0,16:1,17:q.flash||0,19:q.up||0,20:q.vup||0,21:0,28:q.gun,31:q.load||0,32:q.seat||0,33:q.hand||0};for(const i in d)g[a+ +i]=d[i]};
      P(0,{x:o.ex??104,z:o.ez??92,gun:o.my??0,load:o.myload||0,seat:o.post||0,hand:o.hand||0});ink.aim(o.yaw||0,o.pitch??-.10);P(1,o.a);P(5,o.b);if(o.c)P(4,o.c);else P(4,{x:20,z:20,gone:100,gun:0});for(const k of [2,3,6,7])P(k,{x:20,z:20,gone:100,gun:0});for(let i=0;i<96;i++)g[336+i*8+6]=0}
    window.run=(o,n,dt=16.7)=>{for(let i=0;i<n;i++){scene(typeof o==='function'?o(i):o);T+=dt;ink.draw(0,T)}}""")
    S=[]
    def shot(js,n): g.evaluate(js); g.screenshot(path='/tmp/y.png'); S.append(Image.open('/tmp/y.png').convert('RGB'))
    sel=sys.argv[1]
    if sel=='guns':
        for k in range(6): shot(f"run({{my:{k},a:{{x:98,z:74,gun:{k},yaw:{0.9+0.0}}},b:{{x:111,z:74,gun:{k},yaw:3.6}}}},14)",0)
    if sel=='close':
        g.set_viewport_size({'width':640,'height':640})
        for k in range(6): shot(f"document.getElementById('g3').style.display='none';run({{ex:104,ez:84,pitch:-.12,a:{{x:100.6,z:73,gun:{k},yaw:2.5}},b:{{x:107.6,z:73,gun:{k},yaw:3.9}}}},40)",0)
    if sel=='move':
        shot("run(i=>({a:{x:98,z:74,gun:0,yaw:1.57,vx:.7,vz:0},b:{x:111,z:74,gun:3,yaw:2.6,vx:-.35,vz:.6}}),40)",0)
        shot("run(i=>({a:{x:98,z:74,gun:1,yaw:3.0,vx:.0,vz:-.7},b:{x:111,z:74,gun:5,yaw:3.14,vx:.7}}),47)",0)
        shot("run(i=>({a:{x:98,z:74,gun:2,yaw:2.2,up:5,vup:.5},b:{x:111,z:74,gun:4,yaw:3.6,up:5,vup:-.6}}),20)",0)
        shot("run(i=>({a:{x:98,z:74,gun:0,yaw:2.6,load:138*(1-i/120)},b:{x:111,z:74,gun:1,yaw:3.8,load:150*(1-i/120)}}),62)",0)
        shot("""for(const [k,x,bl] of [[1,66,1],[5,79,0]]){const b=ink.bodies.get(k*2+ink.heroOf(k));for(const [y,t,r] of [[1.2,.3,2],[.9,-.2,1.2],[1.5,.5,1],[.5,0,1.5],[1.3,-.9,1]]){const F=new Float32Array(1);b.st=1;ink.stain(b,[Math.sin(t)*.2,y,Math.cos(t)*.2],r,bl)}};run({a:{x:98,z:74,gun:0,yaw:3.0},b:{x:111,z:74,gun:3,yaw:3.3}},30)""",0)
        shot("run(i=>({a:{x:98,z:74,gun:0,yaw:3.0,gone:180-i*1.0},b:{x:111,z:74,gun:3,yaw:3.3,gone:180-i*1.7}}),34)",0)
    if sel=='dual':
        g.set_viewport_size({'width':640,'height':400})
        g.evaluate("ink.pick(4)")
        for f in (.05,.10,.18,.26,.32,.42,.50,.60,.70,.76,.80,.86): shot(f"run({{my:4,myload:144*(1-{f}),pitch:-.02,a:{{x:98,z:78,gun:4,yaw:2.9,load:144*(1-{f})}},b:{{x:111,z:76,gun:4,yaw:4.6,load:144*(1-{f})}}}},6)",0)
    if sel=='kick':
        g.evaluate("ink.pick(4)")
        for i in range(6): shot("ink.view('g')[16+33]=%d;ink.kick(%d,.0);run({my:4,hand:%d,pitch:-.02,a:{x:98,z:78,gun:4,yaw:2.9,hand:%d,cd:%d},b:{x:111,z:76,gun:4,yaw:4.6,hand:%d,cd:%d}},%d)"%(i//3,i//3,i//3,i//3,20,i//3,20,1+i%3*2),0)
    if sel=='arena':
        g.evaluate("window.free=(x,z,y,p,post)=>{const s=ink.view('g');s[16]=x;s[17]=z;s[35]=0;s[24]=0;s[48]=post||0;ink.aim(y,p);for(let i=0;i<4;i++){T+=16.7;ink.res(1);ink.draw(0,T)}};0")
        g.evaluate("for(let i=0;i<420;i++){T+=16.7;ink.tick(T);ink.view('g')[24]=0}")
        for a in ("104,276,0,-.02","60,150,.7,-.05","24,125,0,-.1","24,119,1.0,.12,1","172,72,-.5,-.1","104,196,3.14,0"): shot("free(%s)"%a,0)
        g.evaluate("document.querySelector('style:last-of-type').remove()");shot("free(24,119,1.0,.3,1);ink.frame(T+=17)",0)
        g.evaluate("window.ink.view('g')[0]=.01");g.evaluate("for(let i=0;i<90;i++){T+=16.7;ink.frame(T)}");shot("0",0)
    if sel=='mine':
        LO=[138,150,174,120,144,180]
        for k in range(6): shot(f"document.querySelector('#w{k}').checked=true;ink.pick({k});run({{my:{k},pitch:-.02,a:{{x:98,z:72,gun:0,yaw:2.9}},b:{{x:120,z:66,gun:3,yaw:3.6}}}},30)",0)
        for k in range(6): shot(f"ink.pick({k});run({{my:{k},myload:{LO[k]}*.62,pitch:-.02,a:{{x:98,z:72,gun:0,yaw:2.9}},b:{{x:120,z:66,gun:3,yaw:3.6}}}},12)",0)
    W=Image.new('RGB',(1920,S[0].height*((len(S)+2)//3)));[W.paste(im,(i%3*640,i//3*im.height)) for i,im in enumerate(S)];W.save(f'/tmp/y_{sel}.png');b.close()
