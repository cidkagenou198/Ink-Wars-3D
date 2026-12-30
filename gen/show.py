"""A short film of the six guns at work, first person, straight out of the game. python3 gen/show.py out.mp4 [still]"""
import sys,subprocess,base64
from playwright.sync_api import sync_playwright
W,H,FPS=960,540,30;still=len(sys.argv)>2
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.add_init_script("localStorage.ink3dQ='2'")
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000);g.click('#go')
    g.evaluate("""()=>{const s=document.createElement('style');s.textContent='#game{opacity:0}#cap{position:fixed;left:32px;bottom:26px;font:400 34px/1 var(--show);color:#fff;-webkit-text-stroke:7px #2a0913;paint-order:stroke fill;z-index:99}';document.head.append(s);const c=document.createElement('div');c.id='cap';document.body.append(c);window.T=1000;for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}
      window.fr=(k,name,f)=>{c.textContent=name;const S=f/30;for(let i=0;i<2;i++){T+=1000/60;const g=ink.view('g'),t=S+i/60;g[24]=0;g[23]=7;if(f===0)g[47]=0;ink.pick(k);
          // look about, shoot, run and look, jump, reload
          const run=t>1.5&&t<2.5;ink.aim(.2+(t>1.5?Math.sin((t-1.5)*4.2)*.5*Math.min(1,(t-1.5)*3)*(t<3?1:Math.max(0,1-(t-3)*2)):0),.02);if(f===0&&!i){g[16]=100;g[17]=205;g[37]=0}g[22]=t<3?1:g[22];if(run){g[18]=.25*Math.sin(t*5);g[19]=-.45}ink.trigger(t>.35&&t<1.45);if(t>2.9&&t<3&&!g[47])g[47]=[138,150,174,120,144,180][k];ink.tick(T)}
        ink.res(.55);ink.draw(0,T)}}""")
    N=['Amp-Fire','Street Riot','Bass Cannon','Cyber-Pulse','Dual Sync','Synth-Wave'];L=[2.3,2.5,2.9,2.0,2.4,3.0]
    if still:
        from PIL import Image;import io
        S=Image.new('RGB',(W*3,H*2))
        for k in(0,1):
            for f in range(48):
                g.evaluate(f"fr({k},'{N[k]}',{f})") 
                if f in(4,14,46):S.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))),((4,14,46).index(f)*W,k*H))
        S.save(sys.argv[1]);sys.exit()
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]+'.tmp.mp4'],stdin=subprocess.PIPE)
    for k in range(6):
        for f in range(int((3.0+L[k]+.25)*FPS)):g.evaluate(f"fr({k},'{N[k]}',{f})");ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        print(N[k],flush=True)
    ff.stdin.close();ff.wait();subprocess.run(['mv',sys.argv[1]+'.tmp.mp4',sys.argv[1]]);b.close()
