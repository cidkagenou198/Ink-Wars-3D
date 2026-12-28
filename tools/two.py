# Plays several pages against each other. "room" stands in for Claude's live room, "peer" uses a local PeerJS server.
import sys,json,threading,http.server,functools,shutil
from playwright.sync_api import sync_playwright
kind=sys.argv[1]
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='web');H.log_message=lambda *a:None
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
MOCK='''(()=>{const id='p'+Math.random().toString(36).slice(2),mk=name=>{const ch=new BroadcastChannel(name),P=new Map([[id,{}]]),t=new Map;let dirty=true;ch.onmessage=e=>{const m=JSON.parse(e.data);if(m.bye){P.delete(m.id);return}P.set(m.id,m.p);t.set(m.id,Date.now())};
 const iv=setInterval(()=>{const s=JSON.stringify({id,p:P.get(id)});window.maxMsg=Math.max(window.maxMsg||0,s.length);if(Math.random()>.1)ch.postMessage(s)},33);
 return{name,connected:()=>true,onConnection:()=>()=>{},presence:async p=>{const n={...P.get(id),...p};for(const k in n)if(n[k]===null)delete n[k];if(JSON.stringify(n).length>4096)throw Error('big');P.set(id,n)},peers:()=>[...P].map(([k,v])=>({peer:k,sameTab:k===id,kind:'viewer',presence:v})),leave:async()=>{clearInterval(iv);ch.postMessage(JSON.stringify({id,bye:1}));ch.close()}}};
 const L=mk('lobby');L.join=async n=>mk(n);window.claude={use:async n=>n==='room'?L:null}})()'''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns'])
    c=b.new_context(viewport={'width':360,'height':560})
    if kind=='room':c.add_init_script(MOCK)
    else:c.add_init_script("window.INK_PEERJS='/peerjs.js';window.INK_PEER={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}}")
    def page(n):
        g=c.new_page();g.on('pageerror',lambda e:print(n,'ERR',e));g.on('console',lambda m:m.type=='error' and 'favicon' not in m.text and print(n,m.text[:300]))
        g.goto('http://127.0.0.1:8123/index.html');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.fill('#nm',n);return g
    S='''()=>{const g=ink.view('g'),N=ink.Net,o=[];for(let j=0;j<8;j++){const k=16+(j^N.seat)*40;o.push([Math.round(g[k]),Math.round(g[k+1]),Math.round(g[k+7]),g[k+28],g[k+12]])}const t=N.seat>3;return {seat:N.seat,code:N.code,n:N.r?.n,host:N.r?.host?.me,mode:ink.stats().mode,t:+g[0].toFixed(1),A:+(t?g[2]:g[1]).toFixed(3),B:+(t?g[1]:g[2]).toFixed(3),pl:o,tally:[...ink.tally].join(),shots:g[6],msg:window.maxMsg}}'''
    def st(*G):
        for g in G:print('  ',json.dumps(g.evaluate(S)))
    A=page('Asha');A.click('label:has(#h1)');A.click('#cod');A.click('#go');A.wait_for_function("ink.Net.on",timeout=20000);code=A.evaluate('ink.Net.code')
    B=page('Ravi <b>x');B.click('#cod');B.fill('#jc',code.lower());B.click('#join');B.wait_for_function("ink.Net.on&&ink.Net.r?.n==2",timeout=20000);A.wait_for_function("ink.Net.r?.n==2")
    B.wait_for_timeout(300);print('lobby');st(A,B);print('  B sees',B.inner_text('#slots').split('\n'),'|',B.inner_text('#go'));A.screenshot(path='/tmp/lobby.png')
    A.evaluate("document.getElementById('t60').checked=true");A.click('#go');B.wait_for_function("ink.stats().mode=='play'",timeout=5000);print('B followed the start')
    DR='''(s)=>{const K=c=>dispatchEvent(new KeyboardEvent('keydown',{code:c}));K('KeyF');K('KeyW');K('Digit4');let i=0;setInterval(()=>{i++;ink.aim((s?Math.PI:0)+Math.sin(i*.03)*1.6,-.1)},50)}'''
    A.evaluate(DR,0);B.evaluate(DR,1)
    for i in range(3):A.wait_for_timeout(7000);print('play',i);st(A,B)
    B.screenshot(path='/tmp/playb.png')
    C=page('Meera');C.click('#cod');C.fill('#jc',code);C.click('#join');C.wait_for_function("ink.stats().mode=='play'",timeout=20000);C.wait_for_timeout(2500);print('late joiner');st(A,B,C);print('  who is who, seen by A, B, C (0 Volt, 1 Ash)',[g.evaluate('[0,1,2,3,4,5,6,7].map(j=>ink.heroOf(j^ink.Net.seat))') for g in (A,B,C)])
    A.close();print('host left');B.wait_for_timeout(9000);st(B,C)
    B.evaluate("ink.view('g')[0]=2;ink.Net.r.host.me");C.evaluate("ink.view('g')[0]=2");C.wait_for_function("ink.stats().mode=='over'",timeout=40000);B.wait_for_timeout(1500);print('over');st(B,C)
    print(B.inner_text('#ttl'),'|',B.inner_text('#sub'));print(C.inner_text('#ttl'),'|',C.inner_text('#sub'),'|',C.inner_text('#slots').split('\n'));C.screenshot(path='/tmp/over.png')
    B.close();C.close()
    R=[page('R1'),page('R2')]
    for g in R:g.click('#rnd')
    for g in R:g.wait_for_function("ink.Net.on",timeout=30000)
    R[0].wait_for_function("ink.Net.r?.n==2",timeout=60000);print('random');st(*R);print('  ',R[1].inner_text('#go'));R[1].wait_for_function("ink.stats().mode=='play'",timeout=30000);R[1].wait_for_timeout(1000);st(*R)
    b.close()
