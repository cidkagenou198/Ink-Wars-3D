"""Other screen shapes, with a notch, and a round of play. python3 tools/pads3.py"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,w,h in(('tall',390,844),('pad',1024,768),('small',667,375),('long',932,390)):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,is_mobile=True,has_touch=True);g=c.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)[:300]));g.add_init_script("localStorage.ink3dQ='1';Element.prototype.requestFullscreen=undefined;localStorage.ink3dPads='{\"on\":2}'")
        g.goto('file://'+__import__('os').path.abspath('web/index.html')+'');g.wait_for_function('window.ink&&ink.ready',timeout=90000);g.wait_for_function("!document.getElementById('hp1').hidden",timeout=90000);g.tap('#go');g.wait_for_timeout(6500 if n=='long' else 1200)
        bad=g.evaluate("(()=>{const R=['st','tf','tf2','tj','tr','tz','tb','te','tg','mi','map','pause'].map(i=>[i,document.getElementById(i).getBoundingClientRect()]).filter(x=>x[1].width);const o=[];R.forEach(([i,a],k)=>{if(a.left<0||a.top<0||a.right>innerWidth||a.bottom>innerHeight)o.push(i+' off screen');R.slice(k+1).forEach(([j,q])=>{if(a.left<q.right-6&&q.left<a.right-6&&a.top<q.bottom-6&&q.top<a.bottom-6)o.push(i+'/'+j)})});return o})()")
        g.screenshot(path=f'/tmp/pads/{n}.png');print(n,bad,err);c.close()
    b.close()
