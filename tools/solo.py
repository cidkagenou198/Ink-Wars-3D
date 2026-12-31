"""A match and a room with nobody else in it. Needs the local PeerJS server on 9123. python3 tools/solo.py"""
import http.server,threading
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8127),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
HERE="[...Array(8).keys()].filter(k=>{const g=ink.view('g'),o=16+k*40;return !(g[o+8]>0&&g[o+27]===8)}).length"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns'])
    def new():
        c=b.new_context(viewport={'width':390,'height':844});c.add_init_script("window.INK_PEERJS='/peerjs.js';window.INK_PEER={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}};if(!localStorage.ink3dQ)localStorage.ink3dQ='1'")
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8127/index.html');g.wait_for_function('window.ink&&!!ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('rnd').disabled",timeout=60000);return g
    A=new();A.click('#tmB');A.click('#solo');print('home:',A.inner_text('#go'),'|',A.inner_text('#solo'));A.screenshot(path='/tmp/solo.png');A.click('#go');A.wait_for_function("ink.stats().mode==='play'&&ink.view('g')[0]<119",timeout=90000);print('alone, players here:',A.evaluate(HERE))
    A.evaluate("ink.view('g')[0]=.2");A.wait_for_function("ink.stats().mode==='over'",timeout=20000);print('end:',A.inner_text('#ttl'));A.click('#edT');A.wait_for_timeout(300);A.click('#solo');print('back:',A.inner_text('#go'))
    A.click('#cod');A.click('#go');A.wait_for_function('ink.Net.on',timeout=20000);A.wait_for_timeout(1500)
    if not A.is_visible('#solo'):A.click('#tmB')
    A.click('#solo');A.wait_for_timeout(300);print('room:',A.inner_text('#go'),A.is_disabled('#go'));code=A.evaluate('ink.Net.code');A.click('#go');A.wait_for_function("ink.stats().mode==='play'&&ink.view('g')[0]<119",timeout=90000);print('room alone, players here:',A.evaluate(HERE))
    B=new();B.click('#cod');B.fill('#jc',code);B.click('#join');B.wait_for_function('ink.Net.on&&ink.Net.r?.n===2',timeout=30000);A.wait_for_timeout(6000);print('a friend joins, players here:',A.evaluate(HERE));b.close()
