from playwright.sync_api import sync_playwright
from PIL import Image
import sys
S=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=b.new_page(viewport={'width':800,'height':450});g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'fonts' not in m.text and 'ERR_' not in m.text and print('LOG',m.text[:900]))
    g.add_init_script("localStorage.ink3dQ='%s'"%(sys.argv[2] if len(sys.argv)>2 else '2'))
    g.goto('file://'+(__import__('os').path.abspath(sys.argv[1]) if len(sys.argv)>1 else __import__('os').path.abspath('web/index.html'))+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=60000);g.click('#go')
    g.evaluate("""()=>{const st=document.createElement('style');st.textContent='#game,.top,#say,#count,#feed,.tag,#bar,#g3{display:none!important}';document.head.append(st);window.T=1000;for(let i=0;i<190;i++){T+=16.7;ink.tick(T)}
     window.hide=()=>{const g=ink.view('g');for(let k=1;k<8;k++){g[16+k*40+8]=9999}g[24]=0;g[23]=7};
     window.go=(n,at,gun)=>{const g=ink.view('g');for(let i=0;i<n;i++){hide();g[16]=at[0];g[17]=at[1];g[18]=g[19]=0;ink.tick(T);T+=16.7}}
     window.shot=(x,y,z,vx,vy,vz,r,who)=>{const g=ink.view('g');for(let i=0;i<96;i++){const o=336+i*8;if(!(g[o+6]>0)){[x,y,z,vx,vy,vz,r,who].forEach((v,j)=>g[o+j]=v);return}}}
     window.look=(yaw,p)=>{ink.aim(yaw,p);ink.res(1);for(let i=0;i<4;i++){ink.res(1);ink.draw(0,T)}}}""")
    def shot(js):
        g.evaluate(js);g.screenshot(path='/tmp/i.png');S.append(Image.open('/tmp/i.png').convert('RGB'))
    A="[104,262]"
    # floor: a stream, then a cannon ball, moment by moment; then the wall
    g.evaluate("()=>{for(let k=0;k<26;k++){shot(92+k*.95,6,240+Math.sin(k*.7)*5,0,-1,0,k%%3?1:1.5,k<13?0:5);go(3,%s)}go(50,%s)}"%(A,A));shot("look(0,-.34)")
    g.evaluate("()=>{shot(104,9,246,0,-1.1,-.5,4.2,0);go(9,%s)}"%A);shot("look(0,-.34)")
    for n in (6,8,14,60): g.evaluate("go(%d,%s)"%(n,A));shot("look(0,-.34)")
    W="[24,262]"
    g.evaluate("()=>{go(2,%s);for(let k=0;k<7;k++){shot(12,9+k%%3*4,250+k*3.2,-1.5,.1,0,k%%2?1.5:1,k<5?0:5);go(5,%s)}}"%(W,W));shot("look(-1.45,.0)")
    for n in (25,50,120): g.evaluate("go(%d,%s)"%(n,W));shot("look(-1.45,.0)")
    # shots in the air
    g.evaluate("()=>{go(1,%s);[[94,8,244,1.2,.2,-.6,1],[108,10,240,1.6,.5,.2,1.5],[100,13,238,-.6,.8,.3,4.2],[116,7,246,-1.8,.3,0,.8],[112,14,236,.3,-1,0,2]].forEach((q,i)=>shot(...q,i%%2?5:0));go(3,%s)}"%(A,A));shot("look(0,-.10)")
    b.close()
n=len(S);W=Image.new('RGB',(1600,450*((n+1)//2)))
for i,im in enumerate(S):W.paste(im,(i%2*800,i//2*450))
W.save('/tmp/ink.png')
