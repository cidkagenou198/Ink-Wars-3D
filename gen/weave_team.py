# The team editor: how many a side, which seats have a bot, how good each bot is, its gun and its look, and names for both teams.
# In a room the host decides and everybody sees it; in a random match the teams are always four and four.
r(' <label class="fld" for="nm" data-in="home code room over" data-tab="play">Your name<input id="nm" maxlength="14" autocomplete="nickname" spellcheck="false" placeholder="Type a name"></label>\n','')
r(' <div id="slots" data-in="room over" data-tab="play" hidden></div>\n',''' <label class="fld" for="nm" data-in="home code room over" data-tab="play">Your name<input id="nm" maxlength="14" autocomplete="nickname" spellcheck="false" placeholder="Type a name"></label>
 <button id="tmB" aria-expanded="false" hidden></button>
 <div id="tmE" hidden><fieldset id="size"><legend>Players on each team</legend><label><input type="radio" name="size" value="1"><span>1</span></label><label><input type="radio" name="size" value="2"><span>2</span></label><label><input type="radio" name="size" value="3"><span>3</span></label><label><input type="radio" name="size" value="4"><span>4</span></label></fieldset>
 <div id="tn"><input id="tn0" maxlength="14" autocomplete="off" spellcheck="false" placeholder="Orange team" aria-label="Name of your team"><input id="tn1" maxlength="14" autocomplete="off" spellcheck="false" placeholder="Blue team" aria-label="Name of the other team"></div></div>
 <div id="slots" data-in="home room over" data-tab="play" hidden></div>
 <div id="seat" hidden><b id="seN"></b><fieldset id="seL"><legend>How good</legend></fieldset><fieldset id="seC"><legend>Character</legend></fieldset><label class="fld" for="seG">Gun<select id="seG"></select></label><div class="row"><button id="seR">Remove bot</button><button id="seS">Sit here</button><button id="seD">Done</button></div></div>
''')
r('<button id="side">Switch team</button></div>','<button id="side">Switch team</button><button id="edT" hidden>Edit teams</button></div>');r('<div id="two" data-in="room" data-tab="play" hidden>','<div id="two" data-in="room over" data-tab="play" hidden>')
r("#earn{background:var(--well);color:var(--paper)}","""#tmB{width:100%;display:flex;justify-content:space-between;align-items:center;gap:10px;background:var(--well);color:var(--paper);border-radius:18px 22px 17px 23px/21px 17px 23px 18px;padding:0 16px;min-height:52px;margin:0 0 12px;text-align:left}#tmB[hidden],#tmE[hidden],#seat[hidden]{display:none}#tmB small{color:var(--sun);font-size:14px;font-weight:800;white-space:nowrap}
#size{grid-template-columns:repeat(4,minmax(0,1fr))}#tn{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 6px}#tn input{width:100%;min-width:0;box-sizing:border-box;height:42px;border:0;border-bottom:4px solid var(--a);border-radius:12px 14px 0 0;background:var(--well);color:var(--paper);font:800 15px/1 inherit;font-family:inherit;padding:0 12px;user-select:text;-webkit-user-select:text}#tn #tn1{border-color:var(--b)}#tn input::placeholder{color:var(--dim);opacity:1}#tn input:read-only{opacity:.85}
#slots button{display:block;text-align:left;border-radius:14px;padding:7px 12px;min-height:50px;background:var(--a);color:var(--deep);line-height:1.25;overflow:hidden}#slots button.b{color:#fff}#slots button b,#slots button span{display:block;overflow:hidden;text-overflow:ellipsis}#slots button.sel{outline:3px solid var(--sun);outline-offset:-3px}#slots .none{background:none!important;box-shadow:inset 0 0 0 2px var(--a);color:var(--dim)!important}#slots .none.b{box-shadow:inset 0 0 0 2px var(--b)}
#seat{background:var(--well);border-radius:20px 25px 19px 26px/24px 19px 26px 20px;padding:12px 14px 4px;margin:0 0 14px}#seat>b{display:block;font:400 19px/1.2 var(--show);margin:0 0 10px}#seat fieldset span{background:#5b2539}#seat fieldset input:checked+span{background:var(--a)}#seL{grid-template-columns:repeat(4,minmax(0,1fr))}#seat span{font-size:14px;min-height:42px}#seG{width:100%;height:46px;border:3px solid var(--rim);border-radius:14px;background:var(--deep);color:var(--paper);font:800 16px/1 inherit;font-family:inherit;padding:0 10px}#seat .row{display:flex;gap:8px;margin:0 0 10px;position:static}#seat .row button{flex:1;min-height:44px;border-radius:14px;background:#5b2539;color:var(--paper);padding:0 8px;font-size:15px}#seat #seD{background:var(--sun);color:var(--deep)}#seat .row [hidden]{display:none}
#earn{background:var(--well);color:var(--paper)}""")
# --- the rules of a match: eight seats and two names
r("const owner=j=>","""// A seat: is a bot there, how good (0 is what the match says), gun and look (-1 is any).
const LV=['Easy','Medium','Hard'],freshTeams=()=>({s:Array.from({length:MEN},()=>({on:1,lv:0,g:-1,c:-1})),n:['','']}),FULL=freshTeams();
const packTeams=t=>t.s.map(x=>x.on|x.lv<<1|x.g+1<<3|x.c+1<<6),readTeams=(a,n)=>({s:Array.from({length:MEN},(_,i)=>{const v=num(a?.[i],0,255,1)|0;return{on:v&1,lv:v>>1&3,g:Math.min(5,(v>>3&7)-1),c:Math.min(1,(v>>6&3)-1)}}),n:[0,1].map(i=>clean(n?.[i]))});
let teams=freshTeams();try{const t=JSON.parse(localStorage.ink3dTeams||'null');if(t)teams=readTeams(t.s,t.n)}catch{}
const rules=()=>!Net.on?teams:Net.pub?FULL:Net.cfg||FULL,person=j=>j===Net.seat||Net.on&&!!Net.r?.seats[j],vacant=j=>!person(j)&&!rules().s[j].on;
const botLv=(k,j)=>rules().s[j].lv||(Net.on||k>3?level:MATE[level-1]),teamName=i=>rules().n[i]||['Orange team','Blue team'][i===(Net.seat>3?1:0)?0:1];
const canEdit=()=>!Net.on||!Net.pub&&!!Net.r?.host?.me,crowded=()=>[0,4].every(s=>[0,1,2,3].some(i=>!vacant(s+i)));
const owner=j=>""")
r("if(owner(j)?.me){const o=PL+(j^Net.seat)*PS;s.ch=hero;","if(owner(j)?.me&&!vacant(j)){const o=PL+(j^Net.seat)*PS;s.ch=hero;")
r("for(let j=0;j<MEN;j++){const k=j^Net.seat,o=PL+k*PS,w=owner(j);\n","for(let j=0;j<MEN;j++){const k=j^Net.seat,o=PL+k*PS,w=owner(j);if(vacant(j)){I[k*8+7]=8;continue}\n")
r("else{I[k*8+7]=w.me?level:9;if(w.me)continue}","else{I[k*8+7]=w.me?Net.r.seats[j]?level:botLv(k,j):9;if(w.me)continue}")
r("g[8+k]=fight&&k>3&&!(Net.on&&Net.r?.seats[k^Net.seat])?level:0;I[k*8+7]=!fight?2:k>3?level:MATE[level-1]}","const j=k^Net.seat,no=fight&&vacant(j);g[8+k]=fight&&!no&&k>3&&!(Net.on&&Net.r?.seats[j])?botLv(k,j):0;I[k*8+7]=!fight?2:no?8:botLv(k,j)}")
r("0,1,3,4,0,5,2,3][(k*3+rot)%8]:gun}}","0,1,3,4,0,5,2,3][(k*3+rot)%8]:gun;const j=k^Net.seat;if(k&&m==='play'){const c=rules().s[j];if(vacant(j))g[PL+k*PS+8]=181;else if(!person(j)&&c.g>=0)g[PL+k*PS+28]=c.g}}}") if "0,1,3,4,0,5,2,3][(k*3+rot)%8]:gun}}" in s else None
r("const heroOf=k=>{if(!k)return hero;","const heroOf=k=>{if(!k)return hero;{const j=k^Net.seat,c=rules().s[j].c;if(c>=0&&!person(j)&&mode!=='menu')return c}")
r("const o=PL+k*PS,id=heroOf(k),b=bodyOf(k,id),fired=","if(mode!=='menu'&&vacant(k^Net.seat)){for(const i of [0,1]){const q=bodies.get(k*2+i);if(q)q.on=false}continue}const o=PL+k*PS,id=heroOf(k),b=bodyOf(k,id),fired=")
# --- in a room
r("const g=view('g'),m=Net.m||={id:0,ph:0};level=m.lv||pick('opp');","const g=view('g'),m=Net.m||={id:0,ph:0};level=m.lv||pick('opp');if(!Net.pub){Net.cfg||=readTeams(packTeams(teams),teams.n);m.tm=packTeams(Net.cfg);m.nt=Net.cfg.n;m.dl=pick('opp')}")
r("const m={...h.d.m};Net.m=m;","const m={...h.d.m};Net.m=m;if(!Net.pub&&Array.isArray(m.tm))Net.cfg=readTeams(m.tm,m.nt);")
r("Object.assign(Net,{on:true,cur:0,","Object.assign(Net,{cfg:null,on:true,cur:0,");r("Net.seat=Net.want=ORDER.find(i=>!taken.includes(i))??0;","{const h=o.find(d=>Array.isArray(d.m?.tm)),t=h&&readTeams(h.m.tm,[]);Net.seat=Net.want=ORDER.find(i=>!taken.includes(i)&&(!t||t.s[i].on))??ORDER.find(i=>!taken.includes(i))??0}")
r("k=[o,o+1,o+2,o+3].find(i=>!Net.r.seats[i]);if(k!==undefined)","free=[o,o+1,o+2,o+3].filter(i=>!Net.r.seats[i]),k=free.find(i=>!vacant(i))??free[0];if(k!==undefined)")
r("function hostStart(){","function hostStart(){if(!crowded())return;")
# --- the screen
i=s.index("function drawSlots(){");j=s.index("function drawRoom(){")
s=s[:i]+"""let sel=-1,tmOpen=false;
const saveTeams=()=>{if(!Net.on)save('ink3dTeams',JSON.stringify({s:packTeams(teams),n:teams.n}));slots='';if(Net.on&&Net.r)drawRoom();else drawSlots();goSay()};
const goSay=()=>{if(at==='home'){$('go').disabled=!crowded();$('go').textContent=crowded()?'Play with bots':'Add a rival first'}};
function drawSlots(){ // both teams, yours on the left
  const done=at==='over',edit=canEdit(),t=rules(),lv=Net.on&&!edit?num(Net.m?.dl,1,3,1)|0:pick('opp'),open=done||at==='room'||at==='home'&&tmOpen,play=done||tab==='play';
  const n=[0,1].map(h=>[0,1,2,3].filter(i=>!vacant((h*4+i)^Net.seat)).length);
  $('slots').hidden=!open||!play;$('tmB').hidden=at!=='home'||tab!=='play';$('tmE').hidden=done||!open||!play||Net.pub&&Net.on;$('tmB').setAttribute('aria-expanded',tmOpen);$('tmB').innerHTML=`<span>Teams: ${n[0]} against ${n[1]}</span><small>${tmOpen?'Close':'Edit teams'}</small>`;
  $('size').hidden=!edit;$('size').querySelectorAll('input').forEach(e=>e.checked=n[0]===n[1]&&+e.value===n[0]);const mine=Net.seat>3?1:0;for(const h of[0,1]){const e=$('tn'+h),v=t.n[h?1-mine:mine];e.readOnly=!edit;if(document.activeElement!==e&&e.value!==v)e.value=v}
  if(sel>=0&&(done||!open||!play||!edit||person(sel)||vacant(sel)))sel=-1;
  const st=Net.on&&Net.m?.st&&mode==='over'&&!Net.r.host.me?Net.m.st:tally,L=ORDER.map(k=>{const j=k^Net.seat,p=Net.on&&Net.r?.seats[j],no=vacant(j),c=t.s[j],bot=!person(j);
    if(no)return[done?'':'Empty',done?'':edit?'Tap to add a bot':'Tap to sit here',k>3,j,1];
    return[who(j)+(j===Net.seat?' (you)':''),done?`${st[j*2]} popped, out ${st[j*2+1]}`:bot?Net.on&&Net.pub?'':LV[(c.lv||lv)-1]+(c.g>=0?', '+GUNS[c.g][0]:''):p&&!p.live?'Away':p&&p===Net.r.host&&!Net.pub?'Host':p?'Lv '+p.lv:'',k>3,j,bot?2:0]}),key=JSON.stringify([L,sel,edit,at]);
  drawSeat();if(key===slots)return;slots=key;
  $('slots').replaceChildren(...L.map(([a,b,c,j,kind])=>{const tap=!done&&kind&&(edit||Net.on&&!Net.pub),e=document.createElement(tap?'button':'div'),x=document.createElement('b'),y=document.createElement('span');x.textContent=a;y.textContent=b;if(c)e.className='b';if(kind===1)e.classList.add('none');if(done&&kind===1)e.style.visibility='hidden';if(sel===j)e.classList.add('sel');if(b.length>5)e.classList.add('tall');if(tap)e.onclick=()=>tapSeat(j);e.append(x,y);return e}))}
function tapSeat(j){wake();if(!canEdit()){Net.want=j;pulse();return}const c=rules().s[j];if(!c.on){c.on=1;sel=j}else sel=sel===j?-1:j;saveTeams()}
function drawSeat(){const on=sel>=0;$('seat').hidden=!on;if(!on)return;const c=rules().s[sel];$('seN').textContent=who(sel);$('seS').hidden=!Net.on;const set=(n,v)=>{const e=document.querySelector(`[name=${n}][value="${v}"]`);if(e)e.checked=true};set('seL',c.lv);set('seC',c.c);$('seG').value=c.g}
$('seL').insertAdjacentHTML('beforeend',['Same as match',...LV].map((x,i)=>`<label><input type="radio" name="seL" value="${i}"><span>${i?x:'Match'}</span></label>`).join(''));$('seC').insertAdjacentHTML('beforeend',['Any',...NAMES].map((x,i)=>`<label><input type="radio" name="seC" value="${i-1}"><span>${x}</span></label>`).join(''));$('seG').innerHTML='<option value="-1">Any gun</option>'+GUNS.map((x,i)=>`<option value="${i}">${x[0]}</option>`).join('');
$('seat').addEventListener('change',e=>{if(sel<0||!canEdit())return;const c=rules().s[sel];if(e.target.name==='seL')c.lv=+e.target.value;if(e.target.name==='seC')c.c=+e.target.value;if(e.target.id==='seG')c.g=+e.target.value;saveTeams()});
$('seR').onclick=()=>{if(sel>=0&&canEdit())rules().s[sel].on=0;sel=-1;saveTeams()};$('seD').onclick=()=>{sel=-1;saveTeams()};$('seS').onclick=()=>{Net.want=sel;sel=-1;pulse()};
$('tmB').onclick=()=>{wake();tmOpen=!tmOpen;sel=-1;saveTeams()};
// So many on each side: people count first, bots fill up the rest.
$('size').addEventListener('change',e=>{if(!canEdit())return;const n=+e.target.value;for(const s of[0,4]){let have=[0,1,2,3].filter(i=>person(s+i)).length;for(let i=0;i<4;i++){const c=rules().s[s+i];if(!person(s+i)){c.on=have<n?1:0;have+=c.on}else c.on=1}}sel=-1;saveTeams()});
for(const h of[0,1]){$('tn'+h).oninput=()=>{if(!canEdit())return;const mine=Net.seat>3?1:0;rules().n[h?1-mine:mine]=clean($('tn'+h).value);if(!Net.on)save('ink3dTeams',JSON.stringify({s:packTeams(teams),n:teams.n}))};$('tn'+h).onchange=()=>{$('tn'+h).value=clean($('tn'+h).value)};$('tn'+h).onkeydown=e=>{if(e.key==='Enter')e.target.blur()}}
$('opp').addEventListener('change',()=>{slots='';if(at==='home'||at==='room')drawSlots()});
$('edT').onclick=()=>{wake();if(Net.on)show('room');else{begin('menu');tmOpen=true;show('home')}};
"""+s[j:]
r("set(go,'disabled',!h&&!Net.pub||Net.pub);","set(go,'disabled',!h&&!Net.pub||Net.pub||h&&!crowded());")
r(":h?at==='over'?'Play again':'Start':",":h?!crowded()?'Add a rival first':at==='over'?'Play again':'Start':")
r("drawRoom();else if(v==='over')drawSlots()}","drawRoom();else drawSlots();$('side').hidden=v==='over';$('edT').hidden=v!=='over'||!canEdit();if(v==='over'&&$('edT').hidden)$('two').hidden=true;goSay()}") if s.count("drawRoom();else if(v==='over')drawSlots()}")==1 else None
r("a>b?'Your team wins':'Blue team wins'","a>b?(rules().n[Net.seat>3?1:0]||'Your team')+' wins':teamName(Net.seat>3?0:1)+' wins'")
r("level=pick('opp');secs=pick('tim');begin('play');","if(!crowded())return;level=pick('opp');secs=pick('tim');begin('play');")
r("window.ink={","window.ink={rules,vacant,packTeams,")
r("lock(false);$('go').textContent='Play with bots';","lock(false);drawSlots();goSay();")
r("It will start with Light graphics.","It will start with Low graphics.")
# an empty seat leaves no ink where it would have started, and no hole in the results
r("if(vacant(j))g[PL+k*PS+8]=181;","if(vacant(j)){g[PL+k*PS+8]=181;const A=view('a'),B=view('b'),X=g[PL+k*PS]|0,Z=g[PL+k*PS+1]|0;for(let y=Math.max(0,Z-15);y<Math.min(ny,Z+16);y++)for(let x=Math.max(0,X-15);x<Math.min(nx,X+16);x++)A[y*nx+x]=B[y*nx+x]=0}")
r("k>3,j,bot?2:0]}),key=","k>3,j,bot?2:0]}).filter((x,i,l)=>!done||!(l[i][4]===1&&l[i^1][4]===1)),key=")
r("% and blue covered ${(b*100).toFixed(1)}%.`","% and ${teamName(Net.seat>3?0:1)} covered ${(b*100).toFixed(1)}%.`")
