"""Eight players, all Volt, everybody running, firing and jumping: milliseconds of Blood in one picture. python3 gen/bench8.py page.html"""
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':300,'height':200});g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.goto('file://'+sys.argv[1]+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000)
    r=g.evaluate("""()=>{const B=[];for(const[k,b]of ink.bodies)if(!b.id&&B.length<8)B.push(b);const n=B.length,O={players:n};
      const run=(fps,guns,soft,cloth)=>{const D=1/fps;let best=1e9;for(let r=0;r<4;r++){let t0=performance.now();for(let f=0;f<240;f++)for(let i=0;i<n;i++){const b=B[i],q=(f*D+i*.1)%1.2,up=Math.max(0,10.7*q-16*q*q);ink.move(b,(a=>ink.gear?a:a.slice(0,17))([.1,-.6,f*.01,0,up>0?1:0,up>0?.5:0,i%6,0,0,0,f%8===i?1:0,D,1,0,0,0,0,up,soft,0]),cloth&&i<2);
        if(guns&&ink.gear){const G=b.G||=ink.gearOf();ink.gear(G,b.P.o,[D,i%6,f%8===i?1:0,0,1,0,1,.2,0,up>0?1:0,0,0,i===0?2:i<guns?(i<3?2:1):0,0,1,0,1,3,0,0])}}best=Math.min(best,(performance.now()-t0)/240)}return +best.toFixed(4)};
      run(60,0,0);for(const fps of[30,60,120])O[fps+' fps']={bodies:run(fps,0,0),'+soft':run(fps,0,1),'+guns High':run(fps,6,1),'+guns Medium':run(fps,3,1)};return O}""")
    for k,v in r.items():print(k,v)
    b.close()
