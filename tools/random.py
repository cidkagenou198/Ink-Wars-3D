# Two strangers press Random match and must land in the same room. Needs the local PeerJS server on 9123. python3 tools/random.py
import http.server,threading
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns']);G=[]
    for n,skin in(('Asha',1),('Ravi',2)):
        c=b.new_context(viewport={'width':320,'height':300});c.add_init_script("window.INK_PEERJS='/peerjs.js';window.INK_PEER={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}};localStorage.ink3dQ='1';localStorage.ink3dSkin='%d';localStorage.ink3dWallet=JSON.stringify({v:4,c:0,g:0,p:0,own:['s1','s2']})"%skin)
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8124/index.html');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('rnd').disabled",timeout=60000);g.fill('#nm',n);G.append(g)
    for g in G:g.click('#rnd');g.wait_for_timeout(1500)
    for g in G:g.wait_for_function('ink.Net.on&&ink.Net.r?.n===2',timeout=60000)
    print([(g.evaluate('ink.Net.code'),g.evaluate('ink.Net.r.n'),g.evaluate('ink.Net.r.list.map(x=>x.name)'),g.evaluate('ink.Net.r.list.map(x=>x.d&&x.d.sk)'),g.evaluate('ink.stats().mode')) for g in G])
    for g in G:g.wait_for_function("ink.stats().mode==='play'",timeout=60000)
    G[0].wait_for_timeout(4000);print('both playing, clocks',[round(g.evaluate("ink.view('g')[0]"),1) for g in G]);b.close()
