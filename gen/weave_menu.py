# The lobby: tabs, a character to choose, a gun inventory, paint to earn, starter coins.
WQ='(min-width:720px) and (min-aspect-ratio:5/4)'
n0=s.count('(min-width:1000px) and (min-height:561px)'); assert n0==2,n0; s=s.replace('(min-width:1000px) and (min-height:561px)',WQ)
i=s.index('<section id="panel"'); j=s.index('</section>',i)
P=s[i:j]
def part(a,b):
    x=P.index(a); return P[x:P.index(b,x)+len(b)]
opp=part('<fieldset id="opp">','</fieldset>'); tim=part('<fieldset id="tim">','</fieldset>'); gfx=part('<fieldset id="gfx">','</fieldset>'); when=part('<fieldset id="when">','</fieldset>'); keys=part('<dl id="keys">','</dl>'); sens=part('<label class="lab" for="sens">','</label>')
T=[('play','Play'),('hero','Character'),('guns','Guns'),('paint','Paint'),('set','Settings')]
s=s[:i]+'''<svg id="logo" viewBox="0 0 620 300" role="img" aria-label="Ink battle"><g class="drip"><path d="M18 92h316c10 0 16 6 16 14v26c0 12-15 12-15 0v-8c0-8-11-8-11 0v52c0 13-19 13-19 0v-46c0-8-12-8-12 0v18c0 11-16 11-16 0v-20c0-8-150-10-150 0v70c0 15-22 15-22 0v-62c0-8-13-8-13 0v20c0 10-14 10-14 0v-24c0-9-44-6-60-6-13 0-16-34 0-34Z"/><path class="two" d="M40 226h540c18 0 22 32 4 34h-30c-9 0-9 12-9 20v2c0 11-15 11-15 0v-10c0-8-11-8-11 0v14c0 12-17 12-17 0v-16c0-7-240-9-240 0v18c0 12-18 12-18 0v-20c0-8-196-6-206-8-14-3-14-32 2-34Z"/></g><text x="14" y="124" font-size="150" textLength="330" lengthAdjust="spacingAndGlyphs">INK</text><text x="14" y="246" font-size="132" textLength="590" lengthAdjust="spacingAndGlyphs">BATTLE</text></svg>
<svg id="edge" viewBox="0 0 90 1000" preserveAspectRatio="none" aria-hidden="true"><path class="o" d="M90 0H34C12 60 52 96 40 160S4 250 22 320s34 60 24 140-42 90-26 170 30 80 16 160-24 90-8 210h62Z"/><path class="w" d="M90 0H56C34 70 66 110 58 170S24 262 42 330s30 70 22 140-38 96-24 170 30 86 20 160-22 100-6 200h36Z"/></svg>
<section id="panel" aria-labelledby="ttl">
 <div id="bank" data-in="home room over paused shop"><b id="lvl"></b><span id="lbar"><i></i></span><b id="gift" title="Starter coins, for guns only"></b><b id="coins" title="Coins you earned"></b><button id="shop" data-in="over paused">Shop</button></div>
 <nav id="tabs" data-in="home room shop">'''+''.join(f'<button data-t="{k}">{n}</button>' for k,n in T)+'''</nav>
 <h1 id="ttl"></h1>
 <p id="sub"></p>
 <div id="earn" hidden></div>
 <div id="rc" data-in="room" data-tab="play" hidden><b id="rcode"></b><button id="copy">Copy code</button></div>
 <div id="slots" data-in="room over" data-tab="play" hidden></div>
 <div id="lo" data-in="home room" data-tab="play"><button data-go="hero"><img id="lof" alt=""><span><b id="lon"></b><small>Change</small></span></button><button data-go="guns"><span id="log"></span><span><b id="lom"></b><small>Change</small></span></button></div>
 <label class="fld" for="nm" data-in="home" data-tab="play">Your name<input id="nm" maxlength="14" autocomplete="nickname" spellcheck="false" placeholder="Type a name"></label>
 <fieldset id="heroes" data-in="home room" data-tab="hero"><legend class="vh">Character</legend><label><input type="radio" name="hero" id="h0" value="0" checked><span><img id="hp0" alt="" hidden><b>Volt</b><small>Neon braid, big headphones, one metal arm</small></span></label><label><input type="radio" name="hero" id="h1" value="1"><span><img id="hp1" alt="" hidden><b>Ash</b><small>Silver hair, leather vest, no patience</small></span></label></fieldset>
 <fieldset id="guns" data-in="paused over"><legend>Your gun</legend></fieldset>
 <div id="store" data-in="home room shop" data-tab="guns paint" hidden></div>
 <div id="rules" data-in="home room" data-tab="play">'''+opp+tim+'''</div>
 <p id="nsay" role="status" hidden></p>
 <div id="code" data-in="code" hidden><input id="jc" maxlength="4" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="Friend’s code" aria-label="Room code"><button id="join">Join</button></div>
 <div id="more" data-in="home room paused over" data-tab="set">'''+keys+gfx+when+sens+'''<div class="row"><button id="snd" aria-pressed="true">Sound on</button><button id="mus" aria-pressed="true">Music on</button></div></div>
 <div class="row main"><button id="go" disabled>Loading</button><button id="quit" hidden>Quit</button></div>
 <div id="net" data-in="home" data-tab="play"><button id="rnd" disabled>Random match</button><button id="cod" disabled>Play with friends</button></div>
 <div id="two" data-in="room" data-tab="play" hidden><button id="side">Switch team</button></div>
'''+s[j:]
k=s.index('<svg id="logo"')
s=s[:k]+'''<style>
/* The lobby is a slab of dark wet ink that has run in from the right; whatever is chosen is orange and still wet. */
:root{--deep:#2a0913;--well:#43182a;--rim:#6b3346;--dim:#e2c3c4;--sun:#ffd43a}
#panel{color:var(--paper);background:var(--deep);left:0;top:0;transform:none;width:100%;height:100%;max-height:none;border-radius:0;padding:calc(12px + env(safe-area-inset-top,0px)) max(18px,env(safe-area-inset-right,0px)) 0 max(18px,env(safe-area-inset-left,0px));scrollbar-width:thin;scrollbar-color:var(--rim) transparent;display:flex;flex-direction:column}
#panel[hidden]{display:none}#panel>*{flex:none}#panel>.main{margin-top:auto}
#panel :focus-visible{outline-color:var(--sun)}
#logo,#edge{display:none;position:fixed;pointer-events:none}
#logo text{font-family:var(--show);fill:var(--paper);stroke:var(--deep);stroke-width:16;paint-order:stroke fill;stroke-linejoin:round}#logo .drip{fill:var(--a);stroke:var(--deep);stroke-width:8;paint-order:stroke fill}#logo .two{fill:var(--b)}
#edge .o{fill:var(--a)}#edge .w{fill:var(--deep)}
h1{font-size:clamp(28px,6.4vw,38px);margin:4px 0 4px}#panel p{color:var(--dim);margin:0 0 14px;max-width:46ch}
.vh{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}
#bank{margin:0 0 10px;font-size:15px;min-height:30px}#lbar{background:var(--well);max-width:150px}#lbar i{background:var(--sun)}
#gift,#coins{display:inline-flex;align-items:center;white-space:nowrap}#coins{margin-left:auto}#gift{order:3;background:var(--sun);color:var(--deep);border-radius:9px 14px 10px 15px;padding:3px 10px 4px;font-size:14px}#gift[hidden]{display:none}
#shop{order:4;color:var(--deep);min-height:40px;flex:none}#shop:not([hidden])~#gift,#bank:has(#shop:not([hidden])) #gift{display:none}#lvl{white-space:nowrap;flex:none}
#tabs{display:flex;gap:4px;margin:0 -6px 14px;position:relative}#tabs[hidden]{display:none}
#tabs button{flex:1 1 auto;background:none;color:var(--dim);font-size:15px;padding:0 8px;min-height:44px;position:relative;border-radius:15px 19px 14px 20px/18px 14px 20px 15px;white-space:nowrap}
#tabs button:hover{color:var(--paper)}#tabs button[aria-current=true]{background:var(--a);color:var(--deep)}
#tabs button[aria-current=true]::after{pointer-events:none;content:"";position:absolute;left:24%;top:calc(100% - 7px);width:9px;height:19px;background:var(--a);border-radius:0 0 6px 6px;box-shadow:16px -5px 0 -1px var(--a);animation:run .7s cubic-bezier(.3,.9,.4,1)}
@keyframes run{from{transform:scaleY(.2);transform-origin:top}}
#tabs button.new:not([aria-current=true])::before{content:"";position:absolute;right:3px;top:6px;width:10px;height:10px;border-radius:50%;background:var(--sun)}
fieldset span,#quit,#snd,#mus,#two button,#rc button{background:var(--well);color:var(--paper)}
fieldset input:checked+span{background:var(--a);color:var(--deep)}fieldset input:focus-visible+span{outline-color:var(--sun)}
legend,.lab,.fld{color:var(--paper)}.lab input{accent-color:var(--a)}#nm,#jc{background:var(--well);border-color:var(--rim);color:var(--paper)}#nm::placeholder,#jc::placeholder{color:var(--dim);opacity:1}#nm:focus,#jc:focus{border-color:var(--sun);outline:none}
#go{color:var(--deep);min-height:60px;font:400 21px/1 var(--show);border-radius:26px 32px 24px 34px/30px 24px 34px 26px;position:relative;overflow:hidden}#go::before{content:"";position:absolute;left:20px;width:22%;top:7px;height:6px;border-radius:9px;background:#fff;opacity:.38}#go:active{transform:translateY(2px)}
#go:disabled::before{opacity:.15}
.main{background:linear-gradient(transparent,var(--deep) 14px);bottom:0;padding:16px 0 10px;margin-bottom:0}#panel:has(#store:not([hidden])) .row.main{background:linear-gradient(transparent,var(--deep) 14px);bottom:0;padding:16px 0 10px;margin-bottom:0}
#net,#two{margin:0 0 calc(14px + env(safe-area-inset-bottom,0px))}#net button{background:var(--b);border-radius:20px 25px 19px 26px/24px 19px 26px 20px}
#stage{background:none;border-radius:0;margin:0 0 6px}#stage dl,#tell{color:var(--paper)}#stage dd{background:var(--well)}
#lo{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 14px}#lo[hidden]{display:none}#lo button{display:flex;align-items:center;gap:10px;text-align:left;background:var(--well);color:var(--paper);border-radius:18px 22px 17px 23px/21px 17px 23px 18px;padding:0 12px 0 6px;min-height:70px;overflow:hidden}#lo button:hover{background:#54213a}
#lo img{width:62px;height:62px;object-fit:cover;object-position:50% 20%;flex:none}#lo .gs{width:78px;height:52px;object-fit:contain}#lo b{display:block;font-size:16px;line-height:1.15}#lo small{color:var(--sun);font-size:14px;font-weight:800}
#heroes{grid-template-columns:1fr 1fr;gap:10px;position:relative}#heroes span{display:grid;grid-template-columns:minmax(0,1fr);justify-items:start;align-content:start;gap:2px;padding:0 16px 16px;min-height:0;text-align:left;font:inherit;border-radius:26px 32px 24px 34px/30px 24px 34px 26px;overflow:hidden;height:100%;transition:transform .18s}#heroes img{width:calc(100% + 32px);max-width:none;justify-self:start;height:min(230px,30vh);margin:0 -16px;object-fit:cover;object-position:50% 12%;background:#5a2338}
#heroes b{font:400 26px/1.1 var(--show);margin-top:10px}#heroes small{font-size:15px;font-weight:500;line-height:1.3}#heroes input:checked+span img{background:var(--sun)}
#store{gap:10px;color:var(--paper);margin:0 0 6px}#store>div{background:var(--well);border:3px solid var(--well);border-radius:20px 25px 19px 26px/24px 19px 26px 20px;padding:8px 12px 12px;grid-template-columns:minmax(0,1fr);gap:0;align-content:start;cursor:pointer}#store>div .gs{grid-row:auto;height:84px}
#store>div.on{border-color:var(--a)}#store>div.see{border-color:var(--sun)}#store>div.no .gs{filter:saturate(.35) brightness(.8)}
#store b{font:400 18px/1.15 var(--show)}#store p{color:var(--dim);min-height:2.5em;margin:3px 0 8px!important}
#store dl{margin:0 0 10px;grid-template-columns:auto minmax(0,1fr);gap:5px 8px;font-size:13px;align-items:center}#store dt{all:unset;font-weight:800;color:var(--dim)}#store dd{height:7px;border-radius:4px;background:#2a091388;overflow:hidden;margin:0}#store dd i{display:block;height:100%;background:var(--sun)}
#store>div button{margin:auto 0 0;background:var(--sun);color:var(--deep);grid-column:auto}#store>div button.use{background:var(--paper);color:var(--deep)}#store>div button:disabled{background:none;box-shadow:inset 0 0 0 2px var(--rim);color:var(--dim)}#store>div.on button:disabled{box-shadow:none;background:var(--a);color:var(--deep)}
#guns .no span{box-shadow:inset 0 0 0 2px var(--rim);color:var(--dim)}#guns span{min-height:0}
#earn{background:var(--well);color:var(--paper)}#earn b{color:var(--sun)}#rc b{color:var(--sun)}dt{background:var(--well)}#keys{margin-bottom:16px}#slots div{color:var(--deep)}#slots .b{color:#fff}
@media (max-width:420px){#store{grid-template-columns:1fr 1fr}#tabs button{font-size:14px;padding:0 5px}#lo .gs{width:62px}}
@media (max-width:480px){#store{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media '''+WQ+'''{
 body #panel{left:auto;right:0;transform:none;width:clamp(400px,40vw,580px);padding:calc(22px + env(safe-area-inset-top,0px)) max(30px,env(safe-area-inset-right,0px)) 0 14px}
 body:has(#panel:not([hidden])) #edge{display:block;right:calc(clamp(400px,40vw,580px) - 1px);top:0;height:100%;width:clamp(40px,5vw,78px)}
 body:has(#panel:not([hidden])):has(#stage:not([hidden])) #logo{display:block;left:max(22px,2.2vw,env(safe-area-inset-left,0px));top:18px;width:clamp(150px,23vw,330px)}
 #stage,#stage.who{left:0;width:calc(100% - clamp(400px,40vw,580px) - 3vw);top:0;transform:none;height:100%;max-height:none}#spot{height:calc(100% - 96px)}
 #tell{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);height:auto;background:var(--deep);border-radius:22px 27px 20px 28px/25px 20px 28px 22px;padding:12px 20px 14px;width:min(400px,calc(100% - 40px))}
}
@media (max-height:560px){h1{font-size:24px}#tell{padding:8px 16px 10px!important;bottom:10px!important}#tell b{font-size:18px!important}#sby{display:none!important}#heroes img{height:120px}#store>div .gs{height:60px}#panel p{margin-bottom:9px}#bank{margin-bottom:4px}#tabs{margin-bottom:12px}#go{min-height:52px}}
#stage.solo dl{display:none!important}
@media not all and '''+WQ+'''{#net:not([hidden]),#two:not([hidden]){position:sticky;bottom:0;z-index:2;background:var(--deep);margin:0;padding:0 0 calc(12px + env(safe-area-inset-bottom,0px))}#panel:has(#net:not([hidden])) .main,#panel:has(#two:not([hidden])) .main{bottom:calc(64px + env(safe-area-inset-bottom,0px));padding-bottom:8px}#stage.who{height:min(200px,25vh)}#stage{height:130px}#tell>span{margin-bottom:4px}#heroes img{height:min(170px,22vh)}body:has(#tabs [data-t=set][aria-current=true]):has(#tabs:not([hidden])) #stage{display:none!important}}
@media (max-height:560px){#logo{width:128px!important;top:10px!important}#panel{padding-top:calc(8px + env(safe-area-inset-top,0px))!important}#panel #sub{display:none}h1{margin-bottom:8px}#heroes img{height:118px;object-position:50% 30%}#heroes small{display:none}#store dl{display:none}#store b{margin-bottom:8px}#panel .fld,#rules,#panel .main{order:1}#heroes b{font-size:20px;margin-top:6px}#heroes span{padding-bottom:10px}#lo button{min-height:58px}#lo img{width:52px;height:52px}#lo .gs{width:56px}#store p{display:none}body:has(#stage:not([hidden])) #tell dt{font-size:12px}}
</style>
'''+s[k:]
# ---- coins: a starter purse that only buys guns; paint takes coins earned by playing
r("let skin=0,wallet={v:2,c:50,p:0,own:[]};","const GIFT=GUNS.reduce((a,g)=>a+g[2],0);let skin=0,wallet={v:3,c:0,g:GIFT,p:0,own:[]};")
r("wallet={v:2,c:Math.max(0,+w.c|0),p:","wallet={v:3,c:Math.max(0,+w.c|0),g:w.v===3?Math.max(0,Math.min(GIFT,+w.g|0)):0,p:")
r("  if(w.v!==2){const old=","  if(!(w.v>=2)){const old=")
r("wallet.own=wallet.own.filter(k=>!old[k])}}}catch{}","wallet.own=wallet.own.filter(k=>!old[k])}\n  if(!(w.v>=3))wallet.g=GUNS.reduce((a,x,i)=>a+(wallet.own.includes('g'+i)?0:x[2]),0)}}catch{}")
r("$('coins').textContent='∞'}","$('coins').textContent=wallet.c;$('gift').textContent=wallet.g+' for guns';$('gift').hidden=!wallet.g;document.querySelector('#tabs [data-t=guns]').classList.toggle('new',GUNS.some((x,i)=>!has('g'+i)&&x[2]<=wallet.g+wallet.c))}\nconst purse=id=>id[0]==='g'?wallet.g+wallet.c:wallet.c;\nfunction pay(id,c){if(purse(id)<c)return false;const a=id[0]==='g'?Math.min(wallet.g,c):0;wallet.g-=a;wallet.c-=c-a;return true}")
i=s.index("function store(){"); j=s.index("let from=null;",i)
s=s[:i]+"""let tab='play',quiet=false;
const FACT=['Neon braid, big headphones, one metal arm','Silver hair, leather vest, no patience'];
function store(){
  const guns=tab!=='paint',seen=peek?.g!==undefined?'g'+peek.g:peek?.s!==undefined?'s'+peek.s:'',row=(id,art,a,b,c,on,more='')=>{const mine=has(id),short=c-purse(id);return`<div data-see="${id}" class="${on?'on':''}${mine?'':' no'}${seen===id&&!on?' see':''}">${art}<b>${a}</b><p>${b}</p>${more}<button data-id="${id}" class="${mine?'use':''}"${on||!mine&&short>0?' disabled':''}>${on?'Equipped':mine?'Equip':short>0?`${short} more coins`:`<span class="cn">Buy for ${c}</span>`}</button></div>`};
  $('store').innerHTML=guns?GUNS.map((x,i)=>row('g'+i,pic(i),x[0],x[1],x[2],i===gun,`<dl>${['Power','Speed','Reach'].map((t,n)=>`<dt>${t}</dt><dd><i style="width:${STAT[i][n]*20}%"></i></dd>`).join('')}</dl>`)).join(''):SKINS.map(([a,c],i)=>row('s'+i,pic(gun,i),a,c?'Recolours every gun you own':'The one you start with',c,i===skin)).join('');
  const see=id=>{const i=+id.slice(1);peek=id[0]==='g'?{g:i}:{s:i};$('store').querySelectorAll('[data-see]').forEach(e=>e.classList.toggle('see',e.dataset.see===id&&!e.classList.contains('on')))};
  $('store').querySelectorAll('[data-see]').forEach(e=>{const f=()=>see(e.dataset.see);e.onpointerenter=f;e.addEventListener('pointerdown',f)});
  $('store').querySelectorAll('button').forEach(e=>e.onclick=()=>{const id=e.dataset.id,i=+id.slice(1),c=id[0]==='g'?GUNS[i][2]:SKINS[i][1];wake();
    if(!has(id)){if(!pay(id,c))return;wallet.own.push(id);keep();bank();play(47,0,1,{v:.6})}else play(53,0,1,{v:.5});peek=null;
    if(id[0]==='g'){gun=i;showOff=1e-4;save('ink3dGun2',i)}else{skin=i;save('ink3dSkin',i)}const y=$('panel').scrollTop;rack();store();words();$('panel').scrollTop=y;$('store').querySelector(`[data-id="${id}"]`)?.focus({preventScroll:true})})}
const lobbyAt=()=>at==='home'||at==='room',arms=()=>at==='shop'||lobbyAt()&&(tab==='guns'||tab==='paint');
function setTab(t){tab=t;peek=null;if(t==='guns'||t==='paint')store();quiet=true;show(...shown2);quiet=false}
function words(){ // titles for the tab that is open
  document.querySelectorAll('#tabs button').forEach(b=>{b.setAttribute('aria-current',b.dataset.t===tab);b.hidden=at==='shop'&&b.dataset.t!=='guns'&&b.dataset.t!=='paint'});
  $('lon').textContent=NAMES[hero];$('lom').textContent=GUNS[gun][0];$('log').innerHTML=pic(gun);if($('hp'+hero).src)$('lof').src=$('hp'+hero).src;
  if(!lobbyAt()&&at!=='shop'||tab==='play'&&at!=='shop')return;const own=GUNS.filter((_,i)=>has('g'+i)).length;
  const [t,x]={hero:['Choose your character','Both run, jump and take hits the same. Pick the one you like.'],guns:['Gun inventory',`You own ${own} of ${GUNS.length}. `+(own===GUNS.length?'Pick the one that fits your style.':wallet.g?`Your ${wallet.g} starter coins are for guns only, and they cover every one of them.`:'Win coins in matches to get the rest.')],paint:['Gun paint',`Paint is earned. A two minute match pays about 70 coins, more if you win. You have ${wallet.c}.`],set:['Settings','Controls, picture and sound.']}[tab]||['',''];
  $('ttl').textContent=t;$('sub').textContent=x}
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>{wake();setTab(b.dataset.t)});document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>{wake();setTab(b.dataset.go)});
"""+s[j:]
r("function openShop(){from=at==='shop'?from:[...shown2];const e=!$('earn').hidden;store();show('shop');from.e=e}","function openShop(){if(lobbyAt())return setTab('guns');from=at==='shop'?from:[...shown2];const e=!$('earn').hidden;tab='guns';store();show('shop');from.e=e}")
r("function leaveShop(){peek=null;const f=","function leaveShop(){peek=null;tab='play';const f=")
r("// Points raise your level. Coins never run out for now.\n","// Points raise your level, and a tenth of them come as coins.\n")
r("e.append(Object.assign(document.createElement('b'),{textContent:rank()>old?","for(const t of ['Coins','+'+c])e.append(Object.assign(document.createElement('span'),{textContent:t,className:t==='Coins'?'':'cn'}));e.append(Object.assign(document.createElement('b'),{textContent:rank()>old?")
r("const intro=$('sub').textContent,save=","const intro='Cover more ground than the blue team before the clock runs out. Your own ink makes you faster and heals you.',save=")
r("e.hidden=!e.dataset.in.split(' ').includes(v)||v==='over'","e.hidden=!e.dataset.in.split(' ').includes(v)||e.dataset.tab&&['home','room','shop'].includes(v)&&!e.dataset.tab.split(' ').includes(tab)||v==='over'")
r("{home:'Ink battle 3D',code:","{home:wide.matches?'Four against four':'Ink battle 3D',code:")
r(",shop:'Your coins never run out, so take anything you like. It is saved in this browser.'}[v];",",shop:''}[v];")
r("if(v!=='home'&&v!=='code')$('go').focus({preventScroll:true});","if(v!=='home'&&v!=='code'&&!quiet)$('go').focus({preventScroll:true});words();")
r("if(at!=='room'&&at!=='over')return;drawSlots();","if(at!=='room'&&at!=='over')return;if(at==='over'||tab==='play')drawSlots();")
r("function begin(m){if(m==='play')bigScreen();","function begin(m){tab='play';if(m==='play')bigScreen();")
r("save('ink3dHero',i);","save('ink3dHero',i);words();")
r("if(s.ink3dHero==='1'){hero=1;$('h1').checked=true}","if(s.ink3dHero==='1'){hero=1;$('h1').checked=true}words();")
r("$('hp'+i).hidden=false;","$('hp'+i).hidden=false,words();") if s.count("$('hp'+i).hidden=false;")==1 else None
r("$('shop').hidden=v==='shop';","$('shop').hidden=v!=='over'&&v!=='paused';")
# the stage: a gun on the turntable while you look at guns or paint, else the character
r("stage.classList.toggle('who',at!=='shop');","stage.classList.toggle('who',!arms());stage.classList.toggle('solo',!arms()&&tab==='hero');")
r("(at==='shop'?turntable:lobby)(now,px)","(arms()?turntable:lobby)(now,px)")
r("has('g'+i)].join();if(key!==told){told=key;$('snm').textContent=GUNS[i][0];$('sby').textContent=GUNS[i][1]+(has('g'+i)?'':'. In the shop');","has('g'+i),tab==='hero'&&!arms(),hero].join();if(key!==told){told=key;const who=tab==='hero'&&!arms();$('snm').textContent=who?NAMES[hero]:GUNS[i][0];$('sby').textContent=who?FACT[hero]:GUNS[i][1]+(has('g'+i)?'':'. Not yours yet');")
r("$('panel').insertBefore(stage,$('bank').nextSibling)","$('panel').insertBefore(stage,$('tabs').nextSibling)")

