"""Pictures of the six guns in their finishes, by themselves. python3 gen/finish.py out.png [yaw] [gun,gun]"""
import sys,base64,io,re
from playwright.sync_api import sync_playwright
from PIL import Image
R='';g=open(R+'web/guns.js').read();s=open(R+'web/index.src.html').read()
i=g.index('const mm=');math=g[i:g.index(';',g.index(' mp=',i))+1]+'\n'.join(l for l in s.split('\n') if l.startswith('const spin='))
h='<canvas id=c width=900 height=560></canvas><script id=gunp type=x>'+base64.b64encode(open(R+'gen/guns.pack','rb').read()).decode()+'</script><script>const $=i=>document.getElementById(i),wait=t=>new Promise(r=>setTimeout(r,t));'+math+open(R+'web/arsenal.js').read()+"""
const gl=$('c').getContext('webgl2',{antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true});window.go=unpackGuns().then(()=>{window.A=arsenal(gl)});
window.shot=(i,f,y,p,z,line,fill,cx,cy)=>{gl.viewport(0,0,900,560);gl.clearColor(.62,.72,.84,1);gl.clear(16640);const m=A.mesh(i),mid=cx??(m.lo+m.hi)/2,M=mm(mt(0,0,-30),mm(mr(0,p),mm(mr(1,y),mt(-mid,-(cy??-.2),0)))),U=spin(M,[0,1,0]);A.draw(i,{VP:mp(z/30,900/560,1,60),M,eye:[0,0,0],L:[-.45/1.0,.75,.5],U:[0,1,0],finish:f,one:1,line,fill,fill0:fill,tilt:U});return $('c').toDataURL()}</script>"""
open('/tmp/fin.html','w').write(h)
def main(out,yaw=.35,guns=range(6),fin=range(3),z=None,p=.12,line=.05):
    with sync_playwright() as pw:
        b=pw.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);q=b.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:1500]));q.on('console',lambda m:print(m.text[:900]) if m.type!='log' else 0);q.goto('file:///tmp/fin.html');q.evaluate('go')
        guns=list(guns);S=Image.new('RGB',(900*len(fin),560*len(guns)))
        for a,i in enumerate(guns):
            for f in fin:S.paste(Image.open(io.BytesIO(base64.b64decode(q.evaluate(f'shot({i},{f},{yaw},{p},{z or [4.6,5.2,5.0,4.6,3.4,4.2][i]},{line},.62)').split(',')[1]))).convert('RGB'),(900*(f-fin[0]),560*a))
        S.save(out);b.close()
if __name__=='__main__':main(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else .35,[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(6))
