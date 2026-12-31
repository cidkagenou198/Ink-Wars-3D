"""The layout editor and the controls with real fingers (several at once). python3 tools/pads2.py"""
from playwright.sync_api import sync_playwright
O='/tmp/pads/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,is_mobile=True,has_touch=True);g=c.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)[:300]));g.add_init_script("localStorage.ink3dQ='1';Element.prototype.requestFullscreen=undefined")
    D=c.new_cdp_session(g);T=lambda t,*pts:D.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[dict(x=x,y=y,id=i) for i,x,y in pts]))
    mid=lambda i:g.evaluate(f"(()=>{{const r=document.getElementById('{i}').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width]}})()")
    P=lambda:g.evaluate('ink.pads()')
    U='file://'+__import__('os').path.abspath('web/index.html')+'';g.goto(U);g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000)
    # from the settings page of the menu
    g.evaluate("document.querySelector('#tabs [data-t=set]').click()");g.wait_for_timeout(300);g.evaluate("document.getElementById('padE').scrollIntoView()");g.screenshot(path=O+'set.png');g.tap('#padE');g.wait_for_timeout(300);g.tap('#peP label:nth-of-type(3)');g.wait_for_timeout(200);g.screenshot(path=O+'edit0.png')
    a=mid('tj');T('touchStart',(0,a[0],a[1]));[T('touchMove',(0,a[0]-k*14,a[1]-k*4)) for k in range(1,11)];g.screenshot(path=O+'edit1.png');T('touchEnd');z=mid('tj');print('jump moved',round(z[0]-a[0]),round(z[1]-a[1]))
    q=mid('peG');T('touchStart',(0,q[0],q[1]));[T('touchMove',(0,q[0]+k*4,q[1]+k*4)) for k in range(1,7)];T('touchEnd');w=mid('tj');print('jump size',round(z[2]),'->',round(w[2]));g.screenshot(path=O+'edit2.png')
    # onto the fire button: warning
    f=mid('tf');n=mid('tr');T('touchStart',(0,n[0],n[1]));[T('touchMove',(0,n[0]+(f[0]-n[0])*k/8,n[1]+(f[1]-n[1])*k/8)) for k in range(1,9)];T('touchEnd');print('says:',g.inner_text('#peS'));g.screenshot(path=O+'edit3.png');g.tap('#peU');print('after undo:',g.inner_text('#peS'))
    m=mid('map');T('touchStart',(0,m[0],m[1]));T('touchEnd');g.tap('#peH');print('map hidden',P()['my'][2]['map'][6])
    g.tap('#peD');print('closed',g.evaluate("[document.getElementById('pe').hidden,document.body.className,document.getElementById('touch').hidden,document.getElementById('panel').hidden]"))
    g.reload();g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000);print('kept',P()['on'],P()['my'][2]['jump'],P()['my'][2]['map'][6],P()['my'][0])
    # play: stick, fire with the other hand and second fire together
    g.evaluate("document.querySelector('#tabs [data-t=play]').click()");g.tap('#go');g.wait_for_timeout(800);g.wait_for_timeout(4500)
    s=mid('st');T('touchStart',(0,s[0],s[1]));T('touchMove',(0,s[0],s[1]-60));print('stick',P()['stick']);f=mid('tf');f2=mid('tf2')
    T('touchStart',(0,s[0],s[1]-60),(1,f[0],f[1]));y0=P()['yaw'];T('touchMove',(0,s[0],s[1]-60),(1,f[0]-60,f[1]));print('fire',P()['fire'],'aimed',P()['yaw']!=y0,'still moving',bool(P()['stick']))
    T('touchStart',(0,s[0],s[1]-60),(1,f[0]-60,f[1]),(2,f2[0],f2[1]));T('touchEnd',(0,s[0],s[1]-60),(2,f2[0],f2[1]));print('one fire finger up, still firing',P()['fire']);T('touchEnd');print('all up: fire',P()['fire'],'stick',P()['stick'],'home again',[round(x) for x in mid('st')[:2]]==[round(x) for x in s[:2]])
    G0=P()['gun'];g.tap('#tgB');a=P()['gun'];g.tap('#tgA');print('gun',G0,a,P()['gun'],g.inner_text('#tgN'))
    g.evaluate('padPick(1)');s=mid('st');T('touchStart',(0,s[0]-20,s[1]));print('left-handed: right side moves',bool(P()['stick']));T('touchEnd');T('touchStart',(0,240,120));print('left side aims',P()['aim'] and not P()['stick']);T('touchEnd')
    g.tap('#tj');print('jump asked',P()['jump']);g.tap('#pause');g.wait_for_timeout(300);print('mode',P()['mode']);g.evaluate("document.getElementById('padE').click()");g.wait_for_timeout(200);g.screenshot(path=O+'edit4.png');g.tap('#peD');print('back to pause',P()['mode'],g.evaluate("document.getElementById('panel').hidden"))
    print('ERR',err);b.close()
