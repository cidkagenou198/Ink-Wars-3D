# Names: on the loading page, in a room with a code, and in a random match. Needs the local PeerJS server on 9123. python3 tools/names.py
import http.server,threading,time
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='site',**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns'])
    def new(n):
        c=b.new_context(viewport={'width':390,'height':780});c.add_init_script("window.INK_PEER={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}};if(!localStorage.ink3dQ)localStorage.ink3dQ='1'")
        g=c.new_page();c.route('**/*.bin',lambda r:(time.sleep(.5),r.continue_()));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8125/',wait_until='commit');g.click('#n');g.fill('#n',n);g.wait_for_selector('#g:not([hidden])',timeout=60000);g.screenshot(path='/tmp/n0.png');g.press('#n','Enter');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('rnd').disabled",timeout=60000);print('loading page kept',g.input_value('#nm'),'| guns to pick',g.evaluate("document.querySelectorAll('#guns label:not(.no)').length"));return g
    A=new('Asha');B=new('Ravi');A.click('#cod');A.click('#go');A.wait_for_function('ink.Net.on',timeout=20000);code=A.evaluate('ink.Net.code');B.click('#cod');B.fill('#jc',code);B.click('#join');B.wait_for_function('ink.Net.on&&ink.Net.r?.n===2',timeout=30000)
    B.fill('#nm','Kakashi');B.press('#nm','Enter');A.wait_for_function("document.getElementById('slots').innerText.includes('Kakashi')",timeout=10000);print('Asha sees',A.inner_text('#slots').split('\n')[:4],'| Ravi sees',B.inner_text('#slots').split('\n')[:4]);B.screenshot(path='/tmp/n1.png')
    B.click('#nm');B.keyboard.type(' R');A.click('#go');B.wait_for_function("ink.stats().mode==='play'",timeout=20000);A.wait_for_timeout(500);print('match started while typing; field focused:',B.evaluate("document.activeElement.id"),'saved',B.evaluate('localStorage.ink3dName'))
    for w in ('{"v":4,"c":50,"g":0,"p":9,"own":["g1","g2","g4","g5","s1"]}','{"v":3,"c":10,"g":0,"p":9,"own":["g2","g5","g1","g4","s2"]}','{"v":2,"c":5,"p":9,"own":["g1"]}'):
        g=b.new_page();g.add_init_script("if(!sessionStorage.x){localStorage.ink3dWallet='%s';sessionStorage.x=1}"%w);g.goto('http://127.0.0.1:8125/');g.wait_for_function('window.ink&&ink.bank',timeout=60000);print(w,'->',g.evaluate('ink.bank()'));g.close()
    b.close()
