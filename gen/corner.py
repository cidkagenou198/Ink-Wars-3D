# A blob of ink against a box's corner, a face, an edge and the floor, moment by moment. python3 gen/corner.py [page] [out]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
f=sys.argv[1] if len(sys.argv)>1 else __import__('os').path.abspath('web/index.html');out=sys.argv[2] if len(sys.argv)>2 else '/tmp/corner.png';W,H=560,360
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.ink3dQ='3'");g.goto('file://'+f+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("document.getElementById('hp1').src",timeout=60000);g.click('#go');g.add_style_tag(content='#game,.top,#say,#g3{display:none!important}')
    g.evaluate("""()=>{window.T=1000;for(let i=0;i<200;i++){T+=16.7;ink.tick(T)}window.clean=()=>{const D3=ink.view("g")[1900];for(const k of ['a','b','u','v','wa','wb','d'])ink.view(k).fill(0);const G=ink.view('g');for(let i=0;i<96;i++)G[336+i*8+6]=0;ink.view("d")[3]=D3;ink.view("d")[0]=G[1704]};window.pin=c=>{const G=ink.view('g');for(let k=1;k<8;k++){G[16+k*40]=200;G[17+k*40]=10+k*4;G[16+k*40+8]=0;ink.view('inp')[k*8+7]=9}G[16]=c[0];G[17]=c[2];G[35]=c[1];G[36]=0;G[18]=G[19]=0;G[24]=0;G[23]=7;G[7]=0;G[0]=100};window.go=(n,c)=>{for(let i=0;i<n;i++){T+=16.7;pin(c);ink.tick(T)}};window.shot=c=>{ink.res(1);ink.aim(c[3],c[4]);pin(c);for(let i=0;i<2;i++){T+=.01;ink.draw(0,T)}}}""")
    # box 0: x 84..124, z 232..242, height 8. Seen from the front left corner.
    cam=[68,6,262,.66,-.22];S=[]
    scenes={'corner':[60,5,266,84.3,5,242.3],'face':[100,6,275,100,5,242],'top edge':[92,14,275,92,7.6,242],'floor':[72,16,275,74,0,250]}
    for n,(x,y,z,tx,ty,tz) in scenes.items():
        g.evaluate("c=>{clean();go(2,c);clean()}",cam)
        g.evaluate("""([x,y,z,a,b,c])=>{const G=ink.view('g'),l=Math.hypot(a-x,b-y,c-z),v=5.2;G.set([a-(a-x)/l*14,b-(b-y)/l*14,c-(c-z)/l*14,(a-x)/l*v,(b-y)/l*v,(c-z)/l*v,1.95,0],336)}""",[x,y,z,tx,ty,tz])
        at=0
        for t in (3,5,8,14,60):
            g.evaluate("([n,c])=>{go(n,c);shot(c)}",[t-at,cam]);at=t;g.screenshot(path='/tmp/q.png');S.append(Image.open('/tmp/q.png').convert('RGB'))
    b.close()
R=Image.new('RGB',(W*5,H*4))
for i,im in enumerate(S):R.paste(im,(i%5*W,i//5*H))
R.save(out)
