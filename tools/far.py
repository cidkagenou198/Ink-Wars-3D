# Four players, each in a browser program of its own, over WebRTC (what the game uses outside Claude); then
# six players in a stand-in for Claude's room with lag, jitter and lost messages. python3 tools/far.py peer|lag
import sys,threading,http.server,time
from playwright.sync_api import sync_playwright
kind=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        f='vendor/peerjs.min.js' if s.path.startswith('/peerjs') else __import__('os').path.abspath('web/index.html')
        b=open(f,'rb').read();s.send_response(200);s.send_header('content-type','text/javascript' if f.endswith('js') else 'text/html');s.end_headers();s.wfile.write(b)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
LAG='''(()=>{const id='p'+Math.random().toString(36).slice(2),mk=name=>{const ch=new BroadcastChannel(name),P=new Map([[id,{}]]);ch.onmessage=e=>setTimeout(()=>{const m=JSON.parse(e.data);if(m.bye){P.delete(m.id);return}P.set(m.id,m.p)},120+Math.random()*160);
 const iv=setInterval(()=>{if(Math.random()>.25)ch.postMessage(JSON.stringify({id,p:P.get(id)}))},50);
 return{name,connected:()=>true,onConnection:()=>()=>{},presence:async p=>{const n={...P.get(id),...p};for(const k in n)if(n[k]===null)delete n[k];if(JSON.stringify(n).length>4096)throw Error('big');P.set(id,n)},peers:()=>[...P].map(([k,v])=>({peer:k,sameTab:k===id,kind:'viewer',presence:v})),leave:async()=>{clearInterval(iv);ch.postMessage(JSON.stringify({id,bye:1}))}}};
 const L=mk('lobby');L.join=async n=>mk(n);window.claude={use:async n=>n==='room'?L:null}})()'''
PEER="window.INK_PEERJS='/peerjs.js';window.INK_PEER={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}}"
S="""()=>{const g=ink.view('g'),N=ink.Net,p=[];for(let j=0;j<8;j++){const k=16+(j^N.seat)*40;p.push([g[k],g[k+1]])}return{on:N.on,seat:N.seat,n:N.r?.n,host:!!N.r?.host?.me,mode:ink.stats().mode,t:+g[0].toFixed(1),o:+(N.seat>3?g[2]:g[1]).toFixed(3),b:+(N.seat>3?g[1]:g[2]).toFixed(3),p,x:[0,1,2,3].flatMap(i=>[g[1104+(10+i)*5],g[1105+(10+i)*5]]),kills:ink.tally.join()}}"""
def until(g,js,s=60):
    for i in range(s*4):
        if g.evaluate(js):return
        time.sleep(.25)
    raise SystemExit('never happened: '+js)
def show(G,t):
    R=[g.evaluate(S) for g in G];d=lambda k:max(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for r in R for a,b in zip(r[k],R[0][k]))
    bx=max(abs(a-b) for r in R for a,b in zip(r['x'],R[0]['x']))
    print(f"  {t}: seats {[r['seat'] for r in R]} hosts {sum(r['host'] for r in R)} clock {[r['t'] for r in R]} orange {[r['o'] for r in R]} players off by {d('p'):.1f} boxes off by {bx:.1f} score lists agree {len({r['kills'] for r in R})==1}");return R
with sync_playwright() as p:
    n=4 if kind=='peer' else 6;arg=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns']
    B=[p.chromium.launch(args=arg) for _ in range(n if kind=='peer' else 1)];C=None;G=[]
    for i in range(n):
        b=B[i%len(B)]
        if kind=='peer' or not C:C=b.new_context(viewport={'width':200,'height':200});C.add_init_script(PEER if kind=='peer' else LAG)
        g=C.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8125/#hold');g.wait_for_function('window.ink&&ink.ready',timeout=120000);g.evaluate("n=>document.getElementById('nm').value=n",'P%d'%(i+1))
        g.evaluate("""()=>{let l=performance.now(),a=0;setInterval(()=>{const n=performance.now();a=Math.min(a+n-l,100);l=n;while(a>16.6){ink.tick(n);a-=16.667}},16);const K=c=>dispatchEvent(new KeyboardEvent('keydown',{code:c}));let i=Math.random()*99|0;window.drive=()=>{K('KeyF');K('KeyW');setInterval(()=>{i++;ink.aim((ink.Net.seat>3?Math.PI:0)+Math.sin(i*.03)*1.6,-.1)},50)}}""");G.append(g)
    G[0].evaluate("document.getElementById('cod').click();document.getElementById('go').click()");until(G[0],'ink.Net.on');code=G[0].evaluate('ink.Net.code');print('room made')
    for g in G[1:]:g.evaluate("c=>{document.getElementById('cod').click();document.getElementById('jc').value=c;document.getElementById('join').click()}",code)
    for g in G:until(g,f'ink.Net.r?.n==={n}')
    print(n,'players in one room');G[0].evaluate("document.getElementById('go').click()")
    for g in G:until(g,"ink.stats().mode==='play'")
    for g in G:g.evaluate('drive()')
    for t in range(4):G[0].wait_for_timeout(8000);show(G,'playing')
    print('the host closes the game');G.pop(0).close();G[0].wait_for_timeout(9000);show(G,'after')
    for g in G:g.evaluate("ink.view('g')[0]=Math.min(ink.view('g')[0],1)")
    G[0].wait_for_timeout(5000);show(G,'end');print('  ',[g.inner_text('#ttl') for g in G])
