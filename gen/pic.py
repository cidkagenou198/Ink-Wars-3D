from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1280,'height':720});g.on('pageerror',lambda e:print('ERR',e))
    g.add_init_script("localStorage.ink3dQ='3';localStorage.ink3dNight='1'");g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=60000);g.click('#go')
    g.evaluate("""()=>{let T=1000;for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}for(let i=0;i<1100;i++){T+=16.7;ink.tick(T);ink.view('g')[24]=0}ink.view('g')[16]=130;ink.view('g')[17]=205;ink.view('g')[24]=0;ink.aim(-.55,-.10);for(let i=0;i<20;i++){T+=16.7;ink.res(1);ink.draw(0,T)}}""");g.screenshot(path='/tmp/night.png');b.close()
