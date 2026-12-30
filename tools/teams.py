# The team editor: alone, then in a room with a friend. Needs the local PeerJS server on 9123. python3 tools/teams.py
import http.server,threading
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8126),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
ALL="[...Array(8).keys()].map(k=>{const g=ink.view('g'),o=16+k*40;return g[o+8]>0&&g[o+27]===8?'-':Math.round(g[o])+','+Math.round(g[o+1])+' gun'+g[o+28]+' lv'+g[o+27]})"
T=lambda g:g.inner_text('#slots').replace('\n',' / ')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns'])
    def new(n,w=390,h=844):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script("window.INK_PEERJS='/peerjs.js';window.INK_PEER={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}};if(!localStorage.ink3dQ)localStorage.ink3dQ='1'")
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8126/index.html');g.wait_for_function('window.ink&&!!ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('rnd').disabled",timeout=60000);g.fill('#nm',n);return g
    A=new('Asha');print('closed:',A.inner_text('#tmB').replace('\n',' | '),A.is_visible('#slots'));A.click('#tmB');A.click('#size label:nth-of-type(2)');print('2 a side:',T(A));A.screenshot(path='/tmp/t0.png')
    A.click('#slots button:has-text("Bot"):nth-of-type(1)') if 0 else A.locator('#slots button.b:not(.none)').first.click();A.click('#seL label:nth-of-type(4)');A.click('#seC label:nth-of-type(3)');A.select_option('#seG','2');print('one bot changed:',T(A));A.locator('#seat').scroll_into_view_if_needed();A.screenshot(path='/tmp/t1.png')
    A.click('#seD');A.fill('#tn0','Samurai');A.fill('#tn1','Ronin');A.click('#go');A.wait_for_function("ink.stats().mode==='play'");A.wait_for_function("ink.view('g')[0]<118",timeout=90000);print('alone, playing:',A.evaluate(ALL));A.screenshot(path='/tmp/t2.png')
    A.evaluate("ink.view('g')[0]=.2");A.wait_for_function("ink.stats().mode==='over'",timeout=20000);print('end:',A.inner_text('#ttl'),'|',T(A));A.screenshot(path='/tmp/t3.png');A.click('#edT');A.wait_for_timeout(300);print('back to the editor:',A.inner_text('#tmB').replace('\n',' | '))
    # remove every rival
    while A.locator('#slots button.b:not(.none)').count():A.locator('#slots button.b:not(.none)').first.click();A.click('#seR')
    print('no rivals:',A.inner_text('#go'),A.is_disabled('#go'));A.click('#size label:nth-of-type(1)');print('1 a side:',T(A));A.reload();A.wait_for_function('window.ink&&!!ink.ready',timeout=90000);A.wait_for_function("!document.getElementById('rnd').disabled",timeout=60000);print('kept after a reload:',A.inner_text('#tmB').replace('\n',' | '))
    A.click('#cod');A.click('#go');A.wait_for_function('ink.Net.on',timeout=20000);code=A.evaluate('ink.Net.code');B=new('Ravi');B.click('#cod');B.fill('#jc',code);B.click('#join');B.wait_for_function('ink.Net.on&&ink.Net.r?.n===2',timeout=30000);A.wait_for_function('ink.Net.r?.n===2');B.wait_for_timeout(400)
    print('room, Asha:',T(A));print('room, Ravi:',T(B),'| names',B.input_value('#tn0'),B.input_value('#tn1'),'| can edit',B.evaluate("!document.getElementById('tn0').readOnly"))
    A.click('#size label:nth-of-type(3)');B.wait_for_timeout(500);print('host makes it 3 a side, Ravi sees:',T(B));B.screenshot(path='/tmp/t4.png')
    B.locator('#slots button.b').first.click();B.wait_for_timeout(600);print('Ravi sits in the other team:',T(B));B.click('#side');B.wait_for_timeout(600)
    A.click('#size label:nth-of-type(1)');B.wait_for_timeout(400);A.click('#go');B.wait_for_function("ink.stats().mode==='play'",timeout=20000);[x.wait_for_function("ink.view('g')[0]<118",timeout=90000) for x in (A,B)];print('1 against 1:',A.evaluate(ALL),B.evaluate(ALL));b.close()
