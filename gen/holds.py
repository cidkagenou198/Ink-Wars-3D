"""How each character holds each gun, close up. python3 gen/holds.py [out] [bare]"""
import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/holds'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':900,'height':700});g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.goto('file://'+__import__('os').path.abspath('web/index.html')+'#hold',wait_until='domcontentloaded');g.wait_for_function('window.ink&&ink.ready',timeout=60000);g.wait_for_function("!document.getElementById('hp0').hidden&&!document.getElementById('hp1').hidden",timeout=60000)
    g.evaluate("""()=>{window.STYLE=0;window.LOAD=0;window.shoot=(who,gun,view,aim,flash)=>{const B=ink.bench(),{SHOW,ARM,ARS,mm,mt,mr,mp,at4,unrig,spin,unit,hg,g3}=B,b=B.bodyOf(8,who);const W=440,H=330;g3.width=W;g3.height=H;
      for(let i=0;i<75;i++)B.moveBody(b,[0,0,Math.PI,aim||-.02,0,0,gun,LOAD,0,0,0,.0167,1,0,0,STYLE],true);
      const o=b.v('o'),R=unrig(o),M=at4(o,94),w=[(view.t??[0,-.4,0])].map(v=>[0,1,2].map(r=>M[r]*v[0]+M[4+r]*v[1]+M[8+r]*v[2]+M[12+r]))[0];
      if(view.full)w[0]=0,w[1]=.98,w[2]=0;const D=3,V=mm(mt(0,0,-D),mm(mr(0,view.p),mm(mr(1,view.y),mt(-w[0],-w[1],-w[2])))),VP=mm(mp((view.s||.24)/D,W/H,1.2,8),V);const e=[0,0,0],c=Math.cos(view.y),s=Math.sin(view.y);const f=[-s*Math.cos(view.p),Math.sin(view.p),c*Math.cos(view.p)];for(let k=0;k<3;k++)e[k]=w[k]+f[k]*D;
      const L=unit([f[0]*.6-.3,.8,f[2]*.6+.2]),q={VP,at:[0,0,0,1],eye:e,L,rim:[.5,.42,.5],sun:1};hg.disable(hg.SCISSOR_TEST);hg.viewport(0,0,W,H);hg.clearColor(.75,.78,.82,1);hg.clear(hg.COLOR_BUFFER_BIT|hg.DEPTH_BUFFER_BIT);SHOW.draw(b,q,0);(()=>{const G=window.GG||=ink.gearOf(),v=ink.gear(G,b.P.o,[.02,gun,0,0,0,0,0,0,0,0,0,LOAD,1,0,1,0,1,1,.8,0]);ARS.draw(gun,{VP,M,eye:e,L,U:[0,1,0],finish:gun%3,blue:null,fill:.8,fill0:.8,tilt:[0,1,0],q:v.subarray(16,220),q2:v.subarray(220,424),glow:v.subarray(520,537)})})();SHOW.draw(b,q,1);hg.clearColor(0,0,0,0);return g3.toDataURL()}}""")
    if len(sys.argv)>2:
        g.evaluate('STYLE=1');S=Image.new('RGB',(330*6,440*4))
        for who in (0,1):
            for k in range(6):
                for i,y in enumerate((.35,-.9)):S.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"shoot({who},{k},{{y:{y},p:.05,s:1.12,t:null,full:1}})").split(',')[1]))).convert('RGB').crop((55,0,385,330)).resize((330,330)),(k*330,(who*2+i)*330+0))
        S.crop((0,0,1980,1320)).save(out+'_style.png');b.close();sys.exit()
    V=[('left','{y:1.57,p:.05}'),('right','{y:-1.57,p:.05}'),('front','{y:.5,p:.25}'),('above','{y:.9,p:.95}')]
    for who in (0,1):
        S=Image.new('RGB',(440*4,330*6));d=ImageDraw.Draw(S)
        for k in range(6):
            for i,(n,v) in enumerate(V):S.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"shoot({who},{k},{v})").split(',')[1]))).convert('RGB'),(i*440,k*330));d.text((i*440+6,k*330+6),f'{k} {n}',fill='red')
        S.save(f'{out}{who}.png')
    b.close()
