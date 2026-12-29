# The scope and the pose behind it. python3 gen/scope.py
import io
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1280,'height':720});g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.ink3dQ='3';localStorage.ink3dWallet=JSON.stringify({v:3,c:0,g:0,p:0,own:['g5']});localStorage.ink3dGun2='5'")
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("document.getElementById('hp1').src",timeout=60000);g.click('#go')
    g.evaluate("""()=>{window.T=1000;window.still=()=>{const g=ink.view('g'),I=ink.view('inp');for(let k=1;k<8;k++){g[16+k*40+8]=0;g[16+k*40+7]=7}g[23]=7;g[24]=0;g[25]=1e4};window.go=n=>{for(let i=0;i<n;i++){T+=16.7;still();ink.tick(T)}};go(200);ink.view('g')[16]=40;ink.view('g')[17]=262;ink.view('g')[35]=0;ink.aim(.42,-.03);ink.res(1);for(let i=0;i<3;i++){T+=16.7;ink.draw(0,T)}}""")
    def shot(n): g.evaluate("()=>{for(let i=0;i<8;i++){T+=16.7;ink.draw(0,T)}}");g.screenshot(path=f'/tmp/s_{n}.png')
    shot('hip');g.keyboard.press('z');g.evaluate('go(30)');shot('aim');g.keyboard.down('f');g.evaluate('go(3)');shot('fire');g.keyboard.up('f');g.evaluate('go(45)');shot('line')
    g.keyboard.press('z');g.evaluate('go(30);ink.view("g")[16]=30;ink.view("g")[17]=230;ink.aim(1.0,-.18)');shot('after')
    # somebody else at the scope, from three sides, then taking the shot
    J="""([id,ang,aim,kick])=>{const {SHOW,ARM,mm,mt,mr,mp,at4,unrig,spin,unit,hg,g3,bodyOf,moveBody}=ink.bench(),W=460,H=640;const b=bodyOf(8,id),w=k=>[0,0,Math.PI,-.03,0,0,5,0,0,0,k,.016,1,0,0,0,aim];for(let i=0;i<90;i++)moveBody(b,w(0),true);if(kick)for(let i=0;i<2;i++)moveBody(b,w(i?0:1),true);
      g3.width=W;g3.height=H;hg.viewport(0,0,W,H);hg.disable(hg.SCISSOR_TEST);hg.clearColor(.5,.52,.56,1);hg.clear(hg.COLOR_BUFFER_BIT|hg.DEPTH_BUFFER_BIT);const near=aim===2?1:0,V=mm(mp(.20,W/H,1,20),mm(mt(0,-1.02,-6),mr(1,ang))),L=unit([-.45,.6,.65]),q={VP:V,at:[0,0,0,1],eye:[-Math.sin(ang)*6,1,Math.cos(ang)*6],L,rim:[.5,.42,.5],sun:1};SHOW.draw(b,q,0);const o=b.v('o'),R=unrig(o),M=at4(o,94);ARM.draw(5,{VP:V,M,eye:q.eye,L,U:[0,1,0],skin:null,fill:.8,fill0:.8,tilt:unit(spin(M,[0,1,0])),parts:R.parts,mag2:R.mag2});SHOW.draw(b,q,1);const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(g3,0,g3.height-H,W,H,0,0,W,H);hg.clearColor(0,0,0,0);return c.toDataURL()}"""
    import base64
    S=Image.new('RGB',(460*5,1280))
    for id in (0,1):
        for i,(ang,aim,k) in enumerate(((.7,0,0),(.7,1,0),(1.57,1,0),(-.5,1,0),(.7,1,1))):
            S.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate(J,[id,ang,aim,k]).split(',')[1]))).convert('RGB'),(i*460,id*640))
    S.save('/tmp/s_pose.png');b.close()
W=Image.new('RGB',(1280*2,1440))
for i,n in enumerate(('hip','aim','fire','after')):W.paste(Image.open(f'/tmp/s_{n}.png').convert('RGB'),(i%2*1280,i//2*720))
W.resize((1920,1080)).save('/tmp/s_view.png')
