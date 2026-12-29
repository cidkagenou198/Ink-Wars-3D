from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    c=b.new_context(viewport={'width':420,'height':300});g=c.new_page();bad=[]
    g.on('pageerror',lambda e:bad.append(str(e)[:300]));g.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'fonts' not in m.text and 'ERR_' not in m.text and bad.append(m.text[:300]))
    g.add_init_script("if(!localStorage.ink3dWallet)localStorage.ink3dWallet=JSON.stringify({c:10,p:900,own:['g4','s1']});window.__s=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){__s.push(this.buffer.length);return o.apply(this,a)}")
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'',wait_until='domcontentloaded');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp0').hidden&&!document.getElementById('hp1').hidden",timeout=60000)
    print('old save turned into',g.evaluate('ink.bank()'))
    P=lambda:g.evaluate('({...ink.stats(),x:ink.view("g")[16],z:ink.view("g")[17],up:ink.view("g")[35],shots:ink.view("s")[1],t:ink.view("g")[0]})')
    g.click('#tabs [data-t=guns]');print('shop',[x.replace('\n',' ') for x in g.locator('#store button').all_inner_texts()])
    for k in(1,2,4,5): g.click(f'#store button[data-id=g{k}]')
    print('after buying',g.evaluate('ink.bank()'));g.click('#tabs [data-t=hero]');g.click('label:has(#h1)');g.click('#go');g.wait_for_function('ink.view("g")[0]<119.9',timeout=60000);a=P()
    keep='ink.view("g")[24]=0;ink.view("g")[23]=7;ink.view("g")[25]=1e4;'
    g.keyboard.down('w');g.wait_for_timeout(1500);g.keyboard.up('w');d=P();print('moved',round(a['z']-d['z'],1),'ms a frame here',round(d['ema']))
    for k in '123456':
        g.evaluate(keep+'ink.view("g")[37]=0;ink.view("g")[22]=1');g.keyboard.press(k);g.wait_for_timeout(400);s0=P()['shots'];n0=g.evaluate('__s.length');g.mouse.move(210,150);g.mouse.down();g.wait_for_timeout(1300);g.mouse.up();s1=P()['shots']
        g.evaluate(keep+'ink.view("g")[37]=0;ink.view("g")[22]=.3');g.keyboard.press('r');g.wait_for_timeout(300);r=g.evaluate('ink.view("g")[47]');g.wait_for_function('ink.view("g")[47]===0',timeout=15000);print(g.inner_text('#gn'),g.evaluate('ink.view("g")[44]'),'shots',s1-s0,'sounds',g.evaluate('__s.length')-n0,'reload steps left',round(r),'ink',round(g.evaluate('ink.view("g")[22]'),2),g.inner_text('#am'))
    g.evaluate(keep);m=0;g.keyboard.press('Space')
    for i in range(12):g.wait_for_timeout(70);m=max(m,P()['up'])
    print('jump',round(m,1));g.evaluate(keep+'ink.view("g")[34]=1');g.keyboard.press('q');g.wait_for_timeout(500);print('burst',g.is_visible('#boom'))
    g.evaluate(keep+'ink.view("g")[37]=0;ink.view("g")[48]=0;ink.view("g")[16]=30;ink.view("g")[17]=241;ink.view("g")[35]=0;ink.aim(.6,.2)');g.wait_for_timeout(300);tip=g.is_visible('#ride');g.keyboard.press('e');g.wait_for_timeout(500);on=g.evaluate('ink.view("g")[48]');g.mouse.down();g.wait_for_timeout(1500);g.mouse.up();print('cannon: tip',tip,'on',on,'shots',g.evaluate('ink.view("s")[13]'),g.inner_text('#gn'),g.inner_text('#an'));g.screenshot(path='/tmp/ph5.png');g.keyboard.press('e');g.wait_for_timeout(400);print('off',g.evaluate('ink.view("g")[48]'))
    g.evaluate(keep+'ink.view("g")[37]=400;ink.view("g")[47]=0');g.keyboard.press('5');g.wait_for_timeout(500);g.mouse.down();q=[]
    for i in range(14):g.wait_for_timeout(60);q.append(g.evaluate('ink.kicks()'))
    g.mouse.up();print('burst with pistols, both kick: left',round(max(a for a,b in q),2),'right',round(max(b for a,b in q),2));g.evaluate('ink.view("g")[37]=0')
    g.evaluate('ink.tally[0]=3;ink.view("g")[0]=.3');g.wait_for_function('ink.stats().mode=="over"',timeout=20000);print(g.inner_text('#ttl'),'|',g.inner_text('#earn').split('\n'))
    print('numbers ok',g.evaluate('[...ink.view("g")].every(Number.isFinite)&&[...ink.bodies.values()].every(b=>[...b.v("m")].every(Number.isFinite)&&[...b.v("out")].every(Number.isFinite))'))
    g.set_viewport_size({'width':390,'height':800});g.click('#quit');g.wait_for_timeout(1500);g.screenshot(path='/tmp/ph1.png');g.click('#tabs [data-t=guns]');g.wait_for_timeout(600);g.screenshot(path='/tmp/ph2.png')
    print('problems',bad);c.close()
    c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+__import__('os').path.abspath('web/index.html')+'',wait_until='domcontentloaded');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=60000);g.wait_for_timeout(1500);g.screenshot(path='/tmp/ph3.png');g.click('#go');g.wait_for_function('ink.view("g")[0]<118.5',timeout=60000);g.evaluate('ink.view("g")[16]=30;ink.view("g")[17]=241;ink.view("g")[24]=0;ink.aim(.25,.08);ink.res(1)');g.wait_for_timeout(700);print('touch: cannon button',g.is_visible('#te'));g.screenshot(path='/tmp/ph4.png')
    y0=g.evaluate('ink.stats().yaw');g.evaluate('''()=>{const c=document.getElementById('c'),e=(t,x,y,id)=>c.dispatchEvent(new PointerEvent(t,{pointerType:'touch',pointerId:id,clientX:x,clientY:y,bubbles:true,cancelable:true}));e('pointerdown',120,280,5);e('pointermove',120,235,5);e('pointerdown',500,150,6);e('pointermove',560,150,6)}''');z0=g.evaluate('ink.view("g")[17]');g.wait_for_timeout(700);print('touch: walked',round(z0-g.evaluate('ink.view("g")[17]'),1),'turned',round(g.evaluate('ink.stats().yaw')-y0,2))
    g.evaluate('''()=>{const c=document.getElementById('c');for(const id of [5,6])c.dispatchEvent(new PointerEvent('pointerup',{pointerType:'touch',pointerId:id,bubbles:true}))}''');g.evaluate('ink.view("g")[16]=30;ink.view("g")[17]=241;ink.view("g")[24]=0');g.wait_for_timeout(400);g.tap('#te');g.wait_for_timeout(500);g.screenshot(path='/tmp/ph6.png');print('touch: on cannon',g.evaluate('ink.view("g")[48]'));b.close()
from PIL import Image
W=Image.new('RGB',(390*2+844,1200));[W.paste(Image.open(f'/tmp/ph{i}.png').convert('RGB').resize(s),xy) for i,s,xy in((1,(390,800),(0,0)),(2,(390,800),(390,0)),(3,(844,390),(780,0)),(4,(844,390),(780,400)),(6,(844,390),(780,800)))];W.save('/tmp/ph.png')
