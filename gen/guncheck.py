"""All six guns in a real match: pull the trigger, count shots, watch the springs; then what it costs. python3 gen/guncheck.py [old page]"""
import sys,json
from playwright.sync_api import sync_playwright
A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];NEW=__import__('os').path.abspath('web/index.html')
def page(b,f):
    g=b.new_page(viewport={'width':160,'height':120});g.add_init_script("localStorage.ink3dQ='1'");g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.goto('file://'+f+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000);g.click('#go');g.evaluate("window.T=1000;for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}");return g
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=page(b,NEW)
    for k,n in enumerate(['Amp-Fire','Street Riot','Bass Cannon','Cyber-Pulse','Dual Sync','Synth-Wave']):
        r=[]
        for fps in(30,60,120):
            r.append(g.evaluate("""([k,fps])=>{const v=()=>ink.view('g'),me=16;let acc=0;ink.pick(k);ink.aim(.2,.1);const go=(n,f)=>{for(let i=0;i<n;i++){T+=1000/fps;const g=v();g[me+8]=0;g[me+7]=7;g[me+6]=1;g[me+31]=0;g[me]=100;g[me+1]=205;f&&f(i);for(acc+=60/fps;acc>=.999;acc--)ink.tick(T);ink.res(.05);ink.draw(0,T)}};
              go(fps/2);const s0=v()[me+6],hit=[];let shots=0,cd=0,back=0,lift=0;document.dispatchEvent(new Event('x'));
              dispatchEvent(new MouseEvent('mousedown',{button:0}));ink.trigger?.(true);go(fps,()=>{const g=v();if(g[me+10]>cd+.5)shots++;cd=g[me+10];const w=ink.gears().view;back=Math.max(back,w[2]);lift=Math.max(lift,w[5])});ink.trigger?.(false);go(fps);const w=ink.gears().view;return{shots,back:+back.toFixed(3),lift:+lift.toFixed(3),rest:+Math.hypot(w[2],w[5]).toFixed(4)}}""",[k,fps]))
        print(n.ljust(12),flush=True) or print('  ',' '.join(f"{f} fps {json.dumps(x)}" for f,x in zip((30,60,120),r)))
    cost="""()=>{const O=[];const b=ink.bodies.values().next().value,G=ink.gearOf();for(const lv of[2,1,0])for(let k=0;k<6;k++){let t=1e9;for(let r=0;r<5;r++){const a=performance.now();for(let i=0;i<4000;i++)ink.gear(G,b.P.o,[.0167,k,i%8?0:1,0,2,0,1,.3,0,0,0,0,lv,0,1,0,1,7,.8,lv===2?1:0]);t=Math.min(t,(performance.now()-a)/4000)}O.push(+(t*1000).toFixed(1))}return O}"""
    c=g.evaluate(cost);print('microseconds a picture, own gun:',c[:6],' other near:',c[6:12],' far:',c[12:]);b.close()
