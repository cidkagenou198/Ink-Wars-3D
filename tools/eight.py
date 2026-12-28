# A crowd of players at once, without drawing: random matches, then a full room with a code. python3 tools/eight.py
import json,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
MOCK='''(()=>{const id='p'+Math.random().toString(36).slice(2),mk=name=>{const ch=new BroadcastChannel(name),P=new Map([[id,{}]]),t=new Map;let dirty=true;ch.onmessage=e=>{const m=JSON.parse(e.data);if(m.bye){P.delete(m.id);return}P.set(m.id,m.p);t.set(m.id,Date.now())};
 const iv=setInterval(()=>{const s=JSON.stringify({id,p:P.get(id)});window.maxMsg=Math.max(window.maxMsg||0,s.length);if(Math.random()>.1)ch.postMessage(s)},33);
 return{name,connected:()=>true,onConnection:()=>()=>{},presence:async p=>{const n={...P.get(id),...p};for(const k in n)if(n[k]===null)delete n[k];if(JSON.stringify(n).length>4096)throw Error('big');P.set(id,n)},peers:()=>[...P].map(([k,v])=>({peer:k,sameTab:k===id,kind:'viewer',presence:v})),leave:async()=>{clearInterval(iv);ch.postMessage(JSON.stringify({id,bye:1}));ch.close()}}};
 const L=mk('lobby');L.join=async n=>mk(n);window.claude={use:async n=>n==='room'?L:null}})()'''
S="""()=>{const g=ink.view('g'),N=ink.Net,flip=N.seat>3;const pos=[];for(let j=0;j<8;j++){const k=16+(j^N.seat)*40;pos.push([Math.round(g[k]),Math.round(g[k+1])])}return{name:document.getElementById('nm').value,on:N.on,code:N.code,seat:N.seat,n:N.r?.n,host:!!N.r?.host?.me,mode:ink.stats().mode,t:+g[0].toFixed(1),orange:+(flip?g[2]:g[1]).toFixed(3),blue:+(flip?g[1]:g[2]).toFixed(3),pos,tally:ink.tally.join(),msg:window.maxMsg,say:document.getElementById('nsay').textContent,ok:[...g].every(Number.isFinite)}}"""
def table(P):
    R=[g.evaluate(S) for g in P]
    for r in R:print('   ',r['name'],'room',r['code'],'seat',r['seat'],'of',r['n'],'HOST' if r['host'] else '',r['mode'],r['t'],'orange',r['orange'],'blue',r['blue'],'msg',r['msg'],'' if r['ok'] else 'BAD NUMBERS',r['say'])
    return R
def apart(R):
    d=[]
    for r in R:
        for j in range(8):d.append(((r['pos'][j][0]-R[0]['pos'][j][0])**2+(r['pos'][j][1]-R[0]['pos'][j][1])**2)**.5)
    d.sort();print('    same player seen from different pages: half within',round(d[len(d)//2],1),'worst',round(d[-1],1),'steps apart, on a floor of 208 by 288')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':200,'height':200});c.add_init_script(MOCK)
    def page(n):
        g=c.new_page();g.on('pageerror',lambda e:print(n,'ERR',str(e)[:300]));g.goto('http://127.0.0.1:8124/index.html#hold');g.wait_for_function('window.ink&&ink.ready',timeout=120000);g.evaluate("n=>document.getElementById('nm').value=n",n)
        g.evaluate("""()=>{let l=performance.now(),a=0;setInterval(()=>{const n=performance.now();a=Math.min(a+n-l,100);l=n;while(a>16.6){ink.tick(n);a-=16.667}},16);const K=c=>dispatchEvent(new KeyboardEvent('keydown',{code:c}));let i=Math.random()*99|0;window.drive=()=>{K('KeyF');K('KeyW');setInterval(()=>{i++;ink.aim((ink.Net.seat>3?Math.PI:0)+Math.sin(i*.03)*1.6,-.1)},50)}}""");return g
    P=[page('P%d'%i) for i in range(1,10)];print('nine players press Random match')
    for g in P:g.evaluate("document.getElementById('rnd').click()");P[0].wait_for_timeout(900)
    P[-1].wait_for_function("ink.Net.on||document.getElementById('nsay').textContent",timeout=60000);P[0].wait_for_timeout(2500);R=table(P)
    rooms={}
    for r in R:rooms.setdefault(r['code'],[]).append(r['seat'])
    print('  rooms:',rooms,'| every seat used once:',all(len(set(v))==len(v) for v in rooms.values()))
    P[0].wait_for_function("ink.stats().mode=='play'",timeout=60000)
    for g in P:g.evaluate('drive()')
    for i in range(2):P[0].wait_for_timeout(11000);print(' playing');R=table(P);big=max(rooms,key=lambda k:len(rooms[k]));apart([r for r in R if r['code']==big])
    h=[i for i,r in enumerate(R) if r['host'] and r['code']==big][0];print('  the host leaves:',R[h]['name']);P[h].close();P.pop(h);P[0].wait_for_timeout(9000);table(P)
    for g in P:g.evaluate("ink.view('g')[0]=Math.min(ink.view('g')[0],1)")
    P[0].wait_for_timeout(9000);print(' end of the match');R=table(P);print('   ',[g.inner_text('#ttl') for g in P])
    for g in P:g.close()
    print('a room with a code, nine friends');P=[page('F%d'%i) for i in range(1,10)];P[0].evaluate("document.getElementById('cod').click()");P[0].evaluate("document.getElementById('go').click()");P[0].wait_for_function('ink.Net.on',timeout=30000);code=P[0].evaluate('ink.Net.code')
    for g in P[1:]:g.evaluate("c=>{document.getElementById('cod').click();document.getElementById('jc').value=c;document.getElementById('join').click()}",code);P[0].wait_for_timeout(700)
    P[0].wait_for_timeout(4000);table(P);b.close()
