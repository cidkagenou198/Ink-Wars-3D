"""Pictures of the game: lobby, the others in the yard at each moment."""
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
big=sys.argv[1:]==['big']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1280,'height':720});g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'fonts' not in m.text and print('LOG',m.text[:400]))
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold',wait_until='domcontentloaded');g.wait_for_function('window.ink&&ink.ready',timeout=60000)
    g.wait_for_function("!document.getElementById('hp0').hidden&&!document.getElementById('hp1').hidden",timeout=60000)
    g.evaluate("ink.res(.55);window.T=1000;window.go=(n)=>{for(let i=0;i<n;i++){T+=16.7;ink.frame(T)}}")
    g.evaluate("go(25)");g.screenshot(path='/tmp/v_lobby.png')
    g.click('label:has(#h1)');g.evaluate("go(25)");g.screenshot(path='/tmp/v_lobby2.png')
    b.close()
