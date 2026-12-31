s=open('gen/page_before.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
def cut(a,b,new,keep=True):
    global s
    i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j if keep else j+len(b):]
def line(start,new):
    global s
    L=s.split('\n'); k=[i for i,x in enumerate(L) if x.startswith(start)]; assert len(k)==1,(len(k),start[:80]); L[k[0]]=new; s='\n'.join(L)
# --- buffers
r("const len={g:1248,","const len={g:1320,")
# --- ray tracer: people are drawn as models now; round stand-ins stay for mirrors
r("uniform int nB, nD, nP, nM, nR;","uniform int nB, nD, nP, nM, nR; uniform float raw;")
r("vec3 c=C[i].xyz; if(Cb[i].y>.5&&(sph(","vec3 c=C[i].xyz; if((raw>.5||!full)&&Cb[i].y>.5&&(sph(")
r("if(part==2.) h.c=vec3(.85,.82,.78);","if(raw<.5&&part<2.5) h.c=part==1.?vec3(.52,.50,.60):mix(h.c,vec3(.05),.55); if(part==2.) h.c=raw<.5?vec3(.05):vec3(.85,.82,.78);")
r("vec3 q=C[i].xyz+vec3(0.,3.7,0.)-p; float b=dot(q,L);\n    if(Cb[i].y>.5&&b>1.) s*=smoothstep(-.5,.5,(sqrt(max(dot(q,q)-b*b,0.))-3.6)/(.3+b*.06)); q.y+=4.9; b=dot(q,L); if(Cb[i].y>.5&&b>.9) s*=smoothstep(-.5,.5,(sqrt(max(dot(q,q)-b*b,0.))-2.9)/(.3+b*.06)); }",
"if(Cb[i].y<.5) continue; vec3 q=C[i].xyz+vec3(0.,1.9,0.)-p; float b=dot(q,L);\n    if(b>.6) s*=smoothstep(-.5,.5,(sqrt(max(dot(q,q)-b*b,0.))-1.3)/(.3+b*.06)); q.y+=4.3; b=dot(q,L); if(b>.6) s*=smoothstep(-.5,.5,(sqrt(max(dot(q,q)-b*b,0.))-1.9)/(.3+b*.06)); q.y+=2.9; b=dot(q,L); if(b>.6) s*=smoothstep(-.5,.5,(sqrt(max(dot(q,q)-b*b,0.))-1.2)/(.3+b*.06)); }")
r("nB nD nP nM nR');lo2","nB nD nP nM nR raw');lo2")
# --- depth we can read back
r("{alpha:false,antialias:false,powerPreference","{alpha:false,antialias:true,powerPreference")
r("dbuf||=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,dbuf);gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,w,h);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,dbuf)",
"if(dbuf)gl.deleteTexture(dbuf);dbuf=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,dbuf);gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,w,h);for(const k of ['MIN_FILTER','MAG_FILTER'])gl.texParameteri(gl.TEXTURE_2D,gl['TEXTURE_'+k],gl.NEAREST);for(const k of 'ST')gl.texParameteri(gl.TEXTURE_2D,gl['TEXTURE_WRAP_'+k],gl.CLAMP_TO_EDGE);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,dbuf,0)")
r("try{YARD=armory(gl)}catch(e){console.warn(e)}","try{YARD=armory(gl);CREW=troupe(gl,coarse?2048:4096)}catch(e){console.warn(e)}")
r("gn=g[o+28]&7","gn=Math.min(5,g[o+28]|0)")
r("gl.uniform1i(loc.nB,8);","gl.uniform1i(loc.nB,8);gl.uniform1f(loc.raw,CREW&&CREW.has(0)&&CREW.has(1)?0:1);")
r("gl.disable(gl.DEPTH_TEST);rivals(C,Ca,Cb,g,{x,y,z,cx,cy,cz,tan});gl.bindVertexArray(blank);","gl.disable(gl.DEPTH_TEST);gl.bindVertexArray(blank);")
r("gl.drawArrays(gl.TRIANGLES,0,3);\n  chart(now);","gl.drawArrays(gl.TRIANGLES,0,3);\n  crew(now,ex,g,{x,y,z,cx,cy,cz,tan});gl.bindVertexArray(blank);chart(now);")
r("gl.uniform4f(loc.skin,...SKINS[skin][2],gun===4?1:0)","gl.uniform4f(loc.skin,.3,.3,.32,gun===4?1:0)")
# --- guns and folk
cut("/* ---- 3D guns: eight models","const STY=[","/* ---- 3D guns: six models built here from simple turned, cut and bent shapes, traced from the design sheets ----\n   Gun space: x to the muzzle, y up, z to the right. */\n@@GUNS@@\n@@FOLKJS@@\n")
line("const STY=[","const STY=[[0,.40,.60,.70],[-2,.62,1.02,.72],[-1.4,.86,1.18,1.02],[-.6,.30,.42,.74],[-.4,.52,.86,.86],[4.2,.27,.42,.58]];")
line("const HELD=[","const HELD=[[6.2,.5,0],[6,.7,0],[5.2,1.2,0],[6.2,.55,0],[3.8,.4,1],[7.4,.5,0]],LOADS=[138,150,174,120,126,180];")
r("const p=[g[o]+g[o+2]*ex-x,g[o+19]+13.6-y,","const p=[g[o]+g[o+2]*ex-x,g[o+19]+12.1-y,")
r("s.p.push([j,R2(g[o])","s.ch=hero;s.p.push([j,R2(g[o])")
r("g[o+28]=num(e[13],0,7)|0;","g[o+28]=num(e[13],0,5)|0;g[o+20]=e[7]>.05?num(e[8],-4,2):0;"); r("g[o+31]=num(e[15],0,120);","g[o+31]=num(e[15],0,180);")
r("if(owner(j)===p||p.seat===j)E.ink_shot(","if(owner(j)===p||p.seat===j){firedBy[j^Net.seat]=1;E.ink_shot("); r("num(S[c+6]/1000,.1,5),j^Net.seat)}t.sn=sn}","num(S[c+6]/1000,.1,5),j^Net.seat)}}t.sn=sn}")
r("hiss(1500,90,.5,.35,4);if(j===Net.seat)say(who(by)+' popped you',2600);else if(by===Net.seat){say('You popped '+who(j)+', +50 points');tone(520,1040,.22,.2)}}","{const o=PL+(j^Net.seat)*PS,g=view('g');play(30,5,3,{v:.95,at:j===Net.seat?null:[g[o],g[o+1]]})}if(j===Net.seat)say(who(by)+' popped you',2600);else if(by===Net.seat){say('You popped '+who(j)+', +50 points');play(55,0,1,{v:.32,r:1.2,in:.12})}}")
# --- sound
cut("/* ---- Sound: short bursts","let sayT=0","@@NOISE@@\n")
r("let sayT=0,hitT=0,loadF=0;","let sayT=0,hitT=0,loadF=0,takeN=0,landN=0,stepD=0,lastUp=0;")
cut("function events(now){","/* ---- Input ---- */",'''function events(now){
  const s=[...view('s')],w=heard,g=view('g'),me=PL;heard=s;if(mode!=='play'){landN=g[1248];return}
  if(s[1]>w[1]){kick=Math.min(1,kick+[.45,1,1,.35,.5,1][gun]);if(gun===2||gun===1)shake=Math.max(shake,gun===2?.55:.25);play(0,gun,4,{v:[.42,.62,.8,.42,.46,.6][gun],take:gun===3||gun===4?takeN++%(gun===3?3:4):undefined,vary:gun!==3})}
  // Where ink landed, nearest and newest first; on somebody, it also stays on them.
  const n=g[1248]-landN;landN=g[1248];if(n>0){let q=0;for(let i=1;i<=Math.min(n,16);i++){const o=1249+(g[1248]-i)%16*4,v=g[o+3],blue=v>=100,body=v%100>=10,k=v%10|0,p=[g[o],g[o+2]];
    if(body)splash(g,g[o],g[o+1],g[o+2],k,blue);if(q++<3)play(30,body?4:[0,1,3,0,1,2][k],3,{v:body?.6:[.20,.26,.9,.22,.3,.42][k],at:p})}}
  if(s[3]>w[3]){hurt=1;shake=1;play(30,4,3,{v:.75});visor()}
  if(s[7]>w[7]){hitT=now+120;play(54,0,3,{v:.34,dry:1})}
  if(s[10]>w[10])play(52,0,1,{v:.3});
  const f=loading(g)[4];if(f>loadF||f>0&&loadF===0){const b=E.ink_beat(gun,loadF,f);if(b<99)play(b,gun,1,{v:[.5,.4,.55,.4,.8,.7,.5,.7,.5,.6,.5][b-10]})}loadF=f;
  if(s[6]>w[6])play(42,0,2,{v:.4});const up=g[me+19];if(lastUp>1.5&&up<lastUp-.2&&!g[me+20])play(43,0,2,{v:.5});lastUp=up;
  if(g[me+8]<=0&&!g[me+20]){stepD+=Math.hypot(g[me+2],g[me+3]);if(stepD>5.4){stepD=0;play(g[me+16]?40:41,0,4,{v:g[me+16]?.26:.2})}}
  if(s[5]>w[5]&&g[me+21]>470){play(44,0,1,{v:.7});$('say').hidden=true}
}
''')
line("const on=()=>mode==='play'&&!idle,swap=","const on=()=>mode==='play'&&!idle,swap=(k,d=1)=>{k=(k+6)%6;while(d&&!has('g'+k))k=(k+d+6)%6;if(k===gun)return;gun=k;$('w'+gun).checked=true;save('ink3dGun2',gun);if(mode==='play'){const g=view('g');g[PL+31]=0;g[PL+10]=Math.max(g[PL+10],14);play(53,0,1,{v:.5});say(GUNS[gun][0],900)}};")
r("/^Digit[1-8]$/","/^Digit[1-6]$/"); r("<dt>1 to 8</dt>","<dt>1 to 6</dt>")
r("tone(660,660,.09,.2);","play(56,0,1,{v:.4});"); r("tone(660,990,.2,.15)}}","play(55,0,1,{v:.4})}}")
r("if(e.textContent!==String(c)||cd===179){e.textContent=c;tone(c===1?700:480,c===1?700:480,.12,.15)}return}","if(e.textContent!==String(c)||cd===179){e.textContent=c;play(48,0,1,{v:.6})}if(cd<=0){play(49,0,1,{v:.6});band(true)}return}")
r("tone(a>=b?440:300,a>=b?880:150,.5,.2)}","band(false);play(a>=b?50:51,0,1,{v:.7})}")
r("keep();bank();tone(660,1320,.25,.2);tone(990,1980,.3,.12)}else tone(420,620,.06,.1,'triangle');","keep();bank();play(47,0,1,{v:.6})}else play(53,0,1,{v:.5});")
r('share();if(Net.c%20===0)Net.T.tend();','share();if(performance.now()-(Net.tended||0)>1000){Net.tended=performance.now();Net.T.tend()}')
r("I[15]=mode==='play'&&level<2?3:2;","I[15]=mode==='play'&&level<3?3:2;{const g=view('g');for(let k=0;k<4;k++)g[8+k]=mode==='play'&&k>1&&!(Net.on&&Net.r?.seats[k^Net.seat])?level:0}")
# --- the shop list
line("const GUNS=[","const GUNS=[['Amp-Fire','Fast ink bolts out of a cooking amp',0],['Street Riot','Two barrels, huge up close',150],['Bass Cannon','One giant blob that bursts, one hit pops',400],['Cyber-Pulse','Three quick pulses, far and sharp',0],['Dual Sync','One in each hand, shots bounce',200],['Synth-Wave','A long beam that paints its whole path',300]];")
r("[['Ink orange',0,[1,.105,.012]],","[['Factory',0,null],")
r("if(w)wallet={c:Math.max(0,+w.c|0),p:Math.max(0,+w.p|0),own:Array.isArray(w.own)?w.own.filter(x=>typeof x==='string').slice(0,40):[]}}catch{}","if(w){wallet={v:2,c:Math.max(0,+w.c|0),p:Math.max(0,+w.p|0),own:Array.isArray(w.own)?w.own.filter(x=>typeof x==='string').slice(0,40):[]};\n  // The first guns are gone: whoever bought one gets the coins back.\n  if(w.v!==2){const old={g4:150,g5:250,g6:400,g7:600};for(const k of wallet.own)wallet.c+=old[k]||0;wallet.own=wallet.own.filter(k=>!old[k])}}}catch{}")
r("wallet={c:50,p:0,own:[]};","wallet={v:2,c:50,p:0,own:[]};")
line("const COST=[","const COST=[.0215,.125,.24,.027,.033,.105],STAT=[[2,4,3],[5,2,2],[5,1,3],[3,4,4],[3,4,3],[4,2,5]];")
r("[4,5,6,7].map(i=>row(","GUNS.map((_,i)=>i).filter(i=>GUNS[i][2]).map(i=>row(")
s=s.replace("save('ink3dGun',","save('ink3dGun2',"); r("if(s.ink3dGun&&GUNS[s.ink3dGun]){gun=+s.ink3dGun;","if(s.ink3dGun2&&GUNS[s.ink3dGun2]){gun=+s.ink3dGun2;")
r("for(let i=0;i<8;i++)$('w'+i).onchange=()=>{if(has('g'+i)){peek=null;gun=i;","for(let i=0;i<6;i++)$('w'+i).onchange=()=>{if(has('g'+i)){peek=null;gun=i;showOff=1e-4;")
r("k?[0,1,3,0,2,4,5][(k+rot)%7]:gun","k?k>1&&level<3?[0,3,4][(k+rot)%3]:[0,1,3,4,0,5,2,3][(k*3+rot)%8]:gun")
r("$('panel').hidden=m!=='menu';if(m!=='menu'){peek=null}","$('panel').hidden=m!=='menu';fresh();band(false);if(m!=='menu'){peek=null}")
r("let hg=null,ARM=null,YARD=null;","let hg=null,ARM=null,YARD=null,CREW=null,SHOW=null;")
# --- hands, lobby, rivals
cut("// Where everything is at a moment of the reload","let slosh=","")
cut("const VIEW=[","// Turntable for the lobby",'''// The reload rig Blood worked out for the gun in view, as matrices.
let rigP=null;const rig=(i,f,low)=>{rigP||=room(120);E.ink_reload(...rigP,i,f,low);return unrig(new Float32Array(E.memory.buffer,rigP[0],120))};
const unrig=o=>({off:o.slice(0,3),rot:o.slice(3,6),fill:o[6],fill0:o[7],parts:[10,22,34,46,58,70].map(k=>at4(o,k)),mag2:o[8]>0?at4(o,82):null});
// Where each gun sits in your view: place, size
const HOLD3=[[2.0,-2.0,-4.7,.60],[2.1,-2.0,-4.3,.60],[2.9,-2.9,-6.4,.52],[2.0,-2.0,-4.2,.60],[2.3,-2.0,-6.2,.62],[2.1,-2.1,-4.3,.56]];
function holdGun(g,basis,sway,now){
  if(drawn!==gun){drawn=gun;swapT=1}swapT*=calm?0:.86;const L=g[PL+31],f=L>0?1-L/LOADS[gun]:0,ink=g[PL+6],o=rig(gun,f,ink),as=innerWidth/innerHeight,V=HOLD3[gun],S=V[3],tall=as<1,q=tall?.35:.95,[cx,cy,cz]=basis,to=v=>[v[0]*cx[0]+v[1]*cx[1]+v[2]*cx[2],v[0]*cy[0]+v[1]*cy[1]+v[2]*cy[2],-(v[0]*cz[0]+v[1]*cz[1]+v[2]*cz[2])];
  sv[0]+=(-slosh[0]*.10+sway[0]*.35);sv[1]+=(-slosh[1]*.10+kick*.05);sv=sv.map(x=>x*.93);slosh=slosh.map((x,i)=>Math.max(-.5,Math.min(.5,x+sv[i])));
  const k=calm?.35:1,big=gun===2?1.5:gun===1||gun===5?1.2:.8,M=mm(mt(V[0]*q+o.off[0]*(tall?.6:1)+sway[0],V[1]+.22+o.off[1]+(tall?.45:0)-swapT*3.6+sway[1],V[2]-(tall?2.6:0)+o.off[2]+kick*.75*big),mm(mr(1,Math.PI/2+.10+o.rot[1]*k+sway[0]*.5),mm(mr(2,.045+o.rot[2]*k+kick*.09*big-swapT*.6),mm(mr(0,o.rot[0]*k),mt(0,0,0,S)))));
  const up=unit(sum3(unit(spin(M,to([0,1,0]))),[slosh[1],0,slosh[0]]));
  hg.viewport(0,0,g3.width,g3.height);ARM.draw(gun,{who:hero?1:2,VP:mp(Math.max(.5,Math.min(.72,.5/as)),as,.4,90),M,eye:[0,0,0],L:to([-.62,.70,.36]),U:to([0,1,0]),skin:SKINS[skin][2],fill:f?o.fill:ink,fill0:f?o.fill0:ink,tilt:up,parts:o.parts,mag2:o.mag2,hands:true,line:.04,hot:burstFx})}
/* ---- The other players, and your own in the lobby ---- */
const NAMES=['Volt','Ash'],bodies=new Map,firedBy=[0,0,0,0],cdWas=[0,0,0,0],wasGone=[1,1,1,1];let hero=0,crewT=0,showT=0,showOff=0,peekGun=-1;
const heroOf=k=>{if(!k)return hero;const d=Net.on&&Net.r?.seats[k^Net.seat]?.d;return d?num(d.ch,0,1)|0:Net.on?(k^Net.seat)%2:k===1?1-hero:k-2};
const bodyOf=(k,id)=>{const q=k*2+id;let b=bodies.get(q);if(!b&&FOLK[id]){b=mkBody(id);bodies.set(q,b)}return b};
function fresh(){for(const [q,b] of bodies)if(q<8){b.v('ink').fill(0);b.on=false}wasGone.fill(1)}
// Ink that hits somebody stays on them, where it hit.
function splash(g,x,y,z,k,blue){let best=1e9,w=0;for(let i=1;i<4;i++){if((i>1)===blue||g[PL+i*PS+8]>0)continue;const o=PL+i*PS,d=(g[o]-x)**2+(g[o+1]-z)**2;if(d<best){best=d;w=i}}
  if(!w||best>150)return;const b=bodyOf(w,heroOf(w)),o=PL+w*PS;if(b)E.ink_stain(...b.g('ink'),(x-g[o])/5.6,(y-g[o+19])/5.6,(z-g[o+1])/5.6,Math.PI-g[o+4],[.9,1.1,4,.6,1.5,2][k],blue?1:0,Math.random())}
// Whether the sun reaches somebody, so that they are dark in a crate's shadow.
function sunny(g,x,y,z){const L=[-.62,.70,.36];for(let i=0;i<8;i++){const c=672+i*5;let lo=0,hi=1e3;for(const [s,v,a,b] of [[x,L[0],g[c],g[c+2]],[y,L[1],-1,g[c+4]],[z,L[2],g[c+1],g[c+3]]]){const p=(a-s)/v,q=(b-s)/v;lo=Math.max(lo,Math.min(p,q));hi=Math.min(hi,Math.max(p,q))}if(lo<hi)return .12}
  const t=Math.min(x/.62,(ny-1-z)/.36);return y+.70*t>24?1:.12}
const TEAM=[[1.1,.30,.05],[.10,.22,1.5]];
function crew(now,ex,g,c){const dt=mode==='paused'?0:Math.min(.05,Math.max(0,(now-crewT)/1000));crewT=now;if(!CREW)return;
  const {x,y,z,cx,cy,cz,tan}=c,V=new Float32Array([cx[0],cy[0],-cz[0],0,cx[1],cy[1],-cz[1],0,cx[2],cy[2],-cz[2],0,0,0,0,1]),W=cv.width,H=cv.height,VP=mm(mp(tan,W/H,.5,900),mm(V,mt(-x,-y,-z))),list=[],as=W/H*tan;
  for(let k=mode==='menu'||mode==='over'?0:1;k<4;k++){const o=PL+k*PS,id=heroOf(k),b=bodyOf(k,id),fired=firedBy[k]||g[o+10]>cdWas[k]+.5;cdWas[k]=g[o+10];firedBy[k]=0;if(!b)continue;const gone=g[o+8]>0;if(!gone&&wasGone[k]){b.v('ink').fill(0);b.on=false}wasGone[k]=gone;
    if(fired&&k&&mode==='play'){const u=Math.min(5,g[o+28]|0);play(0,u,4,{v:[.36,.6,.85,.36,.4,.6][u],at:[g[o],g[o+1]]})}
    const px=g[o]+g[o+2]*ex*(gone?0:1),pz=g[o+1]+g[o+3]*ex*(gone?0:1),py=g[o+19],d=[px-x,py+5-y,pz-z],q=[cx,cy,cz].map(a=>a[0]*d[0]+a[1]*d[1]+a[2]*d[2]),pop=gone?Math.max(0,Math.min(1,(180-g[o+8]-34)/42)):0;
    if(q[2]<-7||Math.abs(q[0])>as*Math.max(q[2],0)+9||pop>=1){b.on=false;continue}const i=Math.min(5,g[o+28]|0),far=Math.hypot(...d);b.sun+=(sunny(g,px,py+6,pz)-b.sun)*.12;
    list.push({k,b,o,i,gone,pop,far,px,py,pz,w:[gone?0:g[o+2],gone?0:g[o+3],g[o+4],g[o+5],g[o+20]?1:0,g[o+20],i,g[o+31]>0?1-g[o+31]/LOADS[i]:0,g[o+17],g[o+8],fired?1:0,dt,g[o+7]>6.9&&g[o+16]>.5?1:.12]})}
  if(!list.length)return;list.sort((a,b)=>a.far-b.far);gl.depthMask(true);gl.clear(gl.DEPTH_BUFFER_BIT);
  list.forEach((p,i)=>{moveBody(p.b,p.w,i<(coarse?1:3)&&p.far<120);p.opt={VP,at:[p.px,p.py,p.pz,5.6],eye:[x,y,z],L:[-.62,.70,.36],rim:TEAM[p.k>1?1:0],sun:p.b.sun,pop:p.pop,die:p.gone?p.b.v('s')[11]:0,blue:p.k<2,far:[W,H],Z:dbuf};CREW.draw(p.b,p.opt,0)});
  if(YARD)for(const p of list){if(p.pop>.35)continue;const o=p.b.v('o'),R=unrig(o),M=mm(mt(p.px,p.py,p.pz,5.6),at4(o,94)),lv=p.w[7]?null:g[p.o+6];YARD.draw(p.i,{VP,M,eye:[x,y,z],L:[-.62,.70,.36],U:[0,1,0],blue:p.k>1,fill:lv??R.fill,fill0:lv??R.fill0,tilt:unit(spin(M,[0,1,0])),parts:R.parts,mag2:R.mag2,hot:g[p.o+21]>0?1:0,far:[W,H],Z:dbuf})}
  for(const p of list.reverse())CREW.draw(p.b,p.opt,1)}
// The lobby: your character, holding the gun you picked, working its reload once when you change it.
function lobby(now,px){const r=$('spot').getBoundingClientRect();if(r.width<20||r.height<20)return;if(held3===null){spinV+=(0-spinV)*.05;turnY3+=spinV}const dt=Math.min(.05,Math.max(0,(now-showT)/1000));showT=now;
  onShow();const b=bodyOf(4,hero);if(!b||!SHOW?.has(hero))return;const T=LOADS[gun]/60;if(showOff>0){showOff+=dt/T;if(showOff>=1)showOff=0}
  const idle=held3===null&&!calm?Math.sin(now*.0006)*.16:0;moveBody(b,[0,0,Math.PI-turnY3-idle+.25,-.10,0,0,gun,showOff,0,0,0,dt,1],true);
  const as=r.width/r.height,D=6,t=Math.max(1.06,.80/as)/D,VP=mm(mp(t,as,1,20),mm(mt(0,-.95,-D),mr(0,.05))),x=r.left*px,y=g3.height-r.bottom*px,box=wide.matches?null:$('panel').getBoundingClientRect(),lo=box?Math.max(r.bottom>box.bottom?g3.height-box.bottom*px:y,0):y,hi=box?Math.min(y+r.height*px,g3.height-box.top*px-6*px):y+r.height*px;if(hi<=lo)return;
  hg.enable(hg.SCISSOR_TEST);hg.scissor(x,lo,r.width*px,hi-lo);hg.viewport(x,y,r.width*px,r.height*px);const L=unit([-.45,.6,.65]),q={VP,at:[0,0,0,1],eye:[0,.95,D],L,rim:[.5,.42,.5],sun:1};SHOW.draw(b,q,0);const o=b.v('o'),R=unrig(o),M=at4(o,94);
  ARM.draw(gun,{VP,M,eye:[0,.95,D],L,U:[0,1,0],skin:SKINS[skin][2],fill:showOff?R.fill:.8,fill0:showOff?R.fill0:.8,tilt:unit(spin(M,[0,1,0])),parts:R.parts,mag2:R.mag2});SHOW.draw(b,q,1);hg.disable(hg.SCISSOR_TEST)}
// Small portraits for the picker
function face(id){const b=bodyOf(4,id),W=220,H=220;if(g3.width<W||g3.height<H){g3.width=Math.max(W,g3.width);g3.height=Math.max(H,g3.height)}moveBody(b,[0,0,Math.PI+.35,0,0,0,id?0:3,0,0,0,0,.02,1],true);for(let i=0;i<20;i++)moveBody(b,[0,0,Math.PI+.35,0,0,0,id?0:3,0,0,0,0,.016,1],true);
  hg.viewport(0,0,W,H);hg.clear(hg.COLOR_BUFFER_BIT|hg.DEPTH_BUFFER_BIT);const q={VP:mm(mp(.27/6,1,1,20),mt(0,id?-1.63:-1.55,-6)),at:[0,0,0,1],eye:[0,1.6,6],L:unit([-.45,.6,.65]),rim:[.5,.42,.5],sun:1};SHOW.draw(b,q,0);SHOW.draw(b,q,1);const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(g3,0,g3.height-H,W,H,0,0,W,H);hg.clear(hg.COLOR_BUFFER_BIT|hg.DEPTH_BUFFER_BIT);return c.toDataURL()}
// Memory is set aside here, between frames: growing it would cut off anything that is looking at it.
async function cast(){for(const i of [hero,1-hero]){await unpackFolk(i,'folk'+i);for(let k=0;k<5;k++)bodyOf(k,i);await CREW?.load(i);if(SHOW)await SHOW.load(i);if(SHOW)$('hp'+i).src=face(i),$('hp'+i).hidden=false;await wait(0)}}
''')
r("ARM=armory(hg);hg.clearColor(0,0,0,0)","ARM=armory(hg);SHOW=troupe(hg,2048);hg.clearColor(0,0,0,0)")
r("function overlay(now,g,show,basis,sway){if(!ARM||hg.isContextLost())return;","function overlay(now,g,show,basis,sway){if(!ARM||hg.isContextLost())return;stage.classList.toggle('who',at!=='shop');")
r("if(st)turntable(now,px)}","if(st)(at==='shop'?turntable:lobby)(now,px)}")
cut("// The other players hold the same models","const shots3={};","")
r("Math.sin(now*.004)*.05+spinV*4;\n  ARM.draw(i,{VP","Math.sin(now*.004)*.05+spinV*4;\n  ARM.draw(i,{hands:false,VP")
# --- picker
r('<div class="row"><button id="go"','<div class="row main"><button id="go"')
r('.row [hidden]{display:none}','.row [hidden]{display:none}.main{position:sticky;bottom:-22px;background:var(--paper);padding:8px 0 22px;margin-bottom:-14px;z-index:2}')
r('<fieldset id="guns" data-in="home room paused over">','<fieldset id="heroes" class="half" data-in="home room"><legend>Your character</legend><label><input type="radio" name="hero" id="h0" value="0" checked><span><img id="hp0" alt="" hidden>Volt</span></label><label><input type="radio" name="hero" id="h1" value="1"><span><img id="hp1" alt="" hidden>Ash</span></label></fieldset>\n  <fieldset id="guns" data-in="home room paused over">')
r("#guns{grid-template-columns:repeat(4,minmax(0,1fr))}","#guns{grid-template-columns:repeat(3,minmax(0,1fr))}#heroes span{display:flex;align-items:center;justify-content:flex-start;gap:10px;padding:0 14px 0 6px;min-height:64px;overflow:hidden;font:400 20px/1 var(--show)}#heroes img{width:64px;height:64px;object-fit:cover;object-position:50% 20%}")
r("height:150px;padding:0 14px 0 0}","height:150px;padding:0 14px 0 0}#stage.who{height:250px}@media(max-height:560px){#stage.who{height:170px}}")
r("#stage{position:fixed;left:3vw;","#stage,#stage.who{position:fixed;left:3vw;"); r("height:min(78vh,640px);background:none","height:min(88vh,860px);background:none")
r('<button id="snd" aria-pressed="true">Sound on</button></details>','<div class="row"><button id="snd" aria-pressed="true">Sound on</button><button id="mus" aria-pressed="true">Music on</button></div></details>')
r("#quit,#snd{","#quit,#snd,#mus{")
r("$('sens').oninput=","$('mus').onclick=()=>{tunes=!tunes;wake();$('mus').textContent=tunes?'Music on':'Music off';$('mus').setAttribute('aria-pressed',tunes);save('ink3dMusic',tunes?1:0);band(tunes&&mode==='play'&&cd<=0)};\nfor(const i of [0,1])$('h'+i).onchange=()=>{hero=i;save('ink3dHero',i);const b=bodies.get(8+i);if(b){b.on=false;b.fall=true}wake();play(53,0,1,{v:.4});if(Net.on)pulse()};\ndocument.addEventListener('click',e=>{if(e.target.closest('button,label')&&!e.target.closest('.pad'))play(45,0,1,{v:.22,dry:1})});\n$('sens').oninput=")
r("loud=!loud;wake();","loud=!loud;wake();if(!loud)band(false);else band(mode==='play'&&cd<=0);")
r("if(s.ink3dSound==='0')$('snd').click();","if(s.ink3dSound==='0')$('snd').click();if(s.ink3dMusic==='0')$('mus').click();if(s.ink3dHero==='1'){hero=1;$('h1').checked=true}")
r("await setupGL();begin('menu');","rigP=room(120);scratch=room(24000*13.4|0);await setupGL();begin('menu');setTimeout(()=>cast().catch(e=>console.error(e)),30);")
r("window.ink={Net,","window.ink={draw,gunNow:()=>[gun,swapT,kick,slosh,sv,turnX,stride],bodies,move:moveBody,pick:k=>{gun=k},stain:(b,p,r,bl)=>E.ink_stain(...b.g('ink'),...p,0,r,bl,Math.random()),heroOf,play,clip,Net,")
r('<script id="fs" type="x-shader">','<script id="folk0" type="application/octet-stream">@@VOLT@@</script>\n<script id="folk1" type="application/octet-stream">@@ASH@@</script>\n<script id="fs" type="x-shader">')
r("wins. Played with mouse","wins. Pick Volt or Ash, six guns with their own reloads. Played with mouse") if "wins. Played with mouse" in s else None
exec(open('gen/weave_arena.py').read())
exec(open('gen/weave_stadium.py').read())
exec(open('gen/weave_light.py').read())
exec(open('gen/weave_ink.py').read())
exec(open('gen/weave_mirror.py').read())
exec(open('gen/weave_push.py').read())
exec(open('gen/weave_menu.py').read())
exec(open('gen/weave_scope.py').read())
exec(open('gen/weave_smooth.py').read())
exec(open('gen/weave_cannon.py').read())
exec(open('gen/weave_arsenal.py').read())
exec(open('gen/weave_soft.py').read())
exec(open('gen/weave_name.py').read())
exec(open('gen/weave_team.py').read())
exec(open('gen/weave_pads.py').read())
for bad in ("tone(","hiss("):
    assert bad not in s,(bad,s[s.index(bad)-80:s.index(bad)+80])
open('web/index.src.html','w').write(s)
