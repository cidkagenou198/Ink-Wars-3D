from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    def page(w,h,mob,init,hold=''):
        c=b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob);g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.on('console',lambda m:m.type=='error' and 'fonts' not in m.text and 'ERR_' not in m.text and print(m.text[:900]))
        g.add_init_script(init);g.goto('file://'+__import__('os').path.abspath('web/index.html')+''+hold);g.wait_for_function('window.ink&&ink.ready',timeout=90000);return g
    st=lambda g:g.evaluate("(()=>{const s=ink.stats();return [s.lev,s.auto,s.ready,s.fw+'x'+s.fh,s.ema.toFixed(0),document.getElementById('gfxL').textContent].join(' | ')})()")
    # pretends to have been High: Auto must come down by itself in the middle of a match
    g=page(960,540,False,"localStorage.ink3dAuto='3'");print('start',st(g));g.click('#go')
    for i in range(9): g.wait_for_timeout(5000);print(st(g))
    # choosing each level by hand while the menu runs, then day and night
    g=page(844,390,True,"");print('phone',st(g))
    for q in (1,2,3,0): g.evaluate(f"document.getElementById('q{q}').click()");g.wait_for_timeout(300);g.wait_for_function('ink.stats().ready',timeout=60000);g.wait_for_timeout(700);print('pick',q,st(g))
    for q in ('sky1','q3','sky0','q1'): g.evaluate(f"document.getElementById('{q}').click()")
    g.wait_for_timeout(6000);print('fast clicks',st(g))
    g=page(1100,800,False,"localStorage.ink3dNight='1';localStorage.ink3dQ='2'")
    for sel in ('#set','#settings','[data-to=set]'):
        if g.query_selector(sel): print('settings button',sel)
    g.wait_for_timeout(1500);g.evaluate("document.getElementById('gfx').scrollIntoView({block:'center'})");g.screenshot(path='/tmp/s1.png');print(g.evaluate("[...document.querySelectorAll('button')].map(b=>b.id+':'+b.textContent.trim().slice(0,18)).join(' ; ')"));print(g.evaluate("(()=>{const r=document.getElementById('gfx').getBoundingClientRect(),w=document.getElementById('when').getBoundingClientRect();return JSON.stringify([r,w])})()"))
    b.close()
