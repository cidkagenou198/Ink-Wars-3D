# What being shot at in burst mode costs. python3 gen/burst.py [page] [level]
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1] if len(sys.argv)>1 else __import__('os').path.abspath('web/index.html');lv=sys.argv[2] if len(sys.argv)>2 else '3'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':640,'height':360});g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.ink3dQ='%s';window.__s=0;const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){__s++;return o.apply(this,a)}"%lv)
    g.goto('file://'+f+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("document.getElementById('hp1').src",timeout=60000);g.click('#go')
    print(g.evaluate("""async()=>{const G=()=>ink.view('g');let T=performance.now();const cv=document.getElementById('c'),gl=cv.getContext('webgl2'),px=new Uint8Array(4),out={};for(let i=0;i<200;i++){T+=16.7;ink.tick(T)}
     const pose=(hot)=>{const g=G();g[16]=104;g[17]=230;g[35]=0;g[24]=0;g[23]=7;g[25]=0;ink.aim(0,0);for(let k=1;k<8;k++){const o=16+k*40;g[o+8]=0;ink.view('inp')[k*8+7]=9;if(k<4){g[o]=10+k*8;g[o+1]=275}else{g[o]=80+(k-4)*16;g[o+1]=205;g[o+2]=g[o+3]=0;g[o+4]=Math.PI;g[o+7]=7;g[o+28]=0;g[o+21]=hot?300:0}}};
     const shoot=()=>{for(let k=4;k<8;k++)for(let j=0;j<2;j++){const g=G(),o=16+k*40,x=g[o],z=g[o+1]+5,dx=104-x+(Math.random()-.5)*5,dz=230-z,l=Math.hypot(dx,dz);let i=0;const SH=336;while(i<96&&g[SH+i*8+6]>0)i++;if(i<96){g.set([x,7,z,dx/l*2.6,.1,dz/l*2.6,.9,k],SH+i*8)}}};window.SHOK=1;
     for(const hot of [0,1]){let tick=0,draw=0,wt=0,wd=0,n=0,s0=__s,sh=0,dom=0,hits=ink.view('s')[3];for(let i=0;i<150;i++){pose(hot);if(hot&&i%3===0)shoot();T+=16.7;let a=performance.now();ink.tick(T);let b=performance.now();tick+=b-a;wt=Math.max(wt,b-a);if(i%10===9){ink.res(.5);a=performance.now();ink.draw(0,T);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);b=performance.now();if(i>30){draw+=b-a;wd=Math.max(wd,b-a);n++}}dom=Math.max(dom,document.getElementById('visor').childElementCount);await new Promise(r=>setTimeout(r,3))}
      out[hot?'under burst fire':'calm']={tick:+(tick/150).toFixed(2),worstTick:+wt.toFixed(1),draw:+(draw/n).toFixed(0),worstDraw:+wd.toFixed(0),soundsPerSecond:Math.round((__s-s0)/2.5),blots:dom,hits:ink.view('s')[3]-hits}}return JSON.stringify(out)}""").replace('},','},\n'));b.close()
