# The Synth-Wave's scope: hold the right button (or Z, or the Scope button) to look through it.
r('<div id="game" hidden>','''<style>
#scope{position:fixed;inset:0;pointer-events:none;opacity:0;--R:min(44vh,47vw);background:radial-gradient(circle at 50% 50%,#0b050900 calc(var(--R)*.80),#0b050955 calc(var(--R)*.95),#0b0509 var(--R));display:grid;place-items:center}
#scope[hidden]{display:none}#scope svg{width:calc(var(--R)*2.12);height:calc(var(--R)*2.12);overflow:visible;fill:none}
#scope .rim{stroke:#24262d;stroke-width:9}#scope .lit{stroke-width:1.6;stroke:#a4e81c}#scope .lit.v{stroke:#a040ff}
#scope .hair{stroke:#14070c;stroke-width:.7}#scope .hair.k{stroke-width:2.6;stroke-linecap:round}#scope .wave{stroke:#a4e81c;stroke-width:1.1;stroke-linejoin:round;opacity:.9}
#scope .drop{fill:var(--a);stroke:#fff;stroke-width:.45}#scope text{font:800 5px "M PLUS Rounded 1c",sans-serif;fill:#fff;paint-order:stroke;stroke:#14070c;stroke-width:1.4}
body.scoped #cross g:not(.x){opacity:0}body.scoped #ring{opacity:0}
#tz{right:calc(202px + env(safe-area-inset-right,0px));bottom:calc(164px + env(safe-area-inset-bottom,0px));background:#c9b2f0}#tz[aria-pressed=true]{background:#a4e81c}#tz[hidden]{display:none}
</style>
<div id="scope" hidden aria-hidden="true"><svg viewBox="-106 -106 212 212"><circle class="rim" r="101.5"/><path class="lit" d="M-68.6 68.6A97 97 0 0 1-68.6-68.6"/><path class="lit v" d="M68.6-68.6A97 97 0 0 1 68.6 68.6"/>
<path class="hair k" d="M-94 0H-40M40 0H94M0 94V40"/><path class="hair" d="M-40 0H-5M5 0H40M0 40V6M0-6V-40M-20-2.5V2.5M20-2.5V2.5M-2.5 14H2.5M-2 22H2M-1.5 30H1.5"/><path class="wave" id="sw" d="M-40 60H40"/><path class="drop" d="M0-3.1C1.1-1.4 2.1-.4 2.1 1A2.1 2.1 0 0 1-2.1 1C-2.1-.4-1.1-1.4 0-3.1Z"/><text id="sd" x="46" y="-4"></text></svg></div>
<div id="game" hidden>''')
r('<button class="pad" id="tr">','<button class="pad" id="tz" aria-pressed="false" hidden>Scope</button><button class="pad" id="tr">')
r('<div><dt>Q</dt><dd>Burst, when full</dd></div>','<div><dt>Q</dt><dd>Burst, when full</dd></div><div><dt>Right click</dt><dd>Scope, on the Synth-Wave</dd></div><div><dt>Z</dt><dd>Scope on or off</dd></div>')
# the state: 0 from the hip, 1 at the eye
r("const turn=(dx,dy,k)=>{yaw+=","let ads=0,aimHold=false,aimTog=false,scopeOn=false,adsV=0;const ZOOM=3.4;\nconst turn=(dx,dy,k)=>{k/=1+(ZOOM-1)*ads;yaw+=")
r("if(e.button===2)burstQ=8});","if(e.button===2){if(gun===5)aimHold=true;else burstQ=8}});")
r("document.addEventListener('mouseup',e=>{if(e.button===0)fire=false});","document.addEventListener('mouseup',e=>{if(e.button===0)fire=false;if(e.button===2)aimHold=false});")
r("if(e.code==='KeyR')loadQ=8;","if(e.code==='KeyR')loadQ=8;if(e.code==='KeyZ'&&gun===5)aimTog=!aimTog;")
r("const letGo=()=>{keys.clear();fire=false;","const letGo=()=>{keys.clear();fire=aimHold=aimTog=false;")
r("$('tj').addEventListener('pointerdown',","$('tz').addEventListener('pointerdown',e=>{e.preventDefault();aimTog=!aimTog});$('tj').addEventListener('pointerdown',")
r("if(k===gun)return;gun=k;","if(k===gun)return;gun=k;aimHold=aimTog=false;")
r("say(GUNS[gun][0],900)}};","say(gun===5?touch?'Synth-Wave. Tap Scope to look far':'Synth-Wave. Hold right click or press Z for the scope':GUNS[gun][0],gun===5?2200:900)}};")
r("I[5]=jumpQ>0?1:0;","{const g=view('g');scopeOn=(aimHold||aimTog)&&gun===5&&mode==='play'&&!idle&&g[PL+8]<=0&&g[PL+31]<=0&&g[PL+32]<=0;if(g[PL+8]>0)aimTog=false;const was=ads;ads+=((scopeOn?1:0)-ads)*.24;if(ads<.004)ads=0;g[PL+34]=scopeOn&&ads>.5?1:0;I[0]*=1-.55*ads;I[1]*=1-.55*ads;if(scopeOn&&was<.03&&adsV<=0){play(53,0,1,{v:.35});adsV=20}if(adsV>0)adsV--}\n  I[5]=jumpQ>0?1:0;")
# the picture: a longer lens, the gun out of the way, the view knocked up by the shot
r("  if(shake>.01&&!calm){w+=","  if(ads>0&&show===1){p+=kick*.012*ads;if(ads>.45)show=.5}\n  if(shake>.01&&!calm){w+=")
r("*(1+.07*(burstFx+=((hot?1:0)-burstFx)*.1));","*(1+.07*(burstFx+=((hot?1:0)-burstFx)*.1))/(1+(ZOOM-1)*(mode==='play'||mode==='paused'?ads*ads*(3-2*ads):0));glass(g,x,y,z,cz,now);")
r("function draw(ex,now){","""let glassK='';
function glass(g,x,y,z,d,now){ // the scope over the picture: how far it is to what you look at, and a wave that jumps with the shot
  const s=mode==='play'||mode==='paused'?Math.max(0,Math.min(1,(ads-.40)*2.6)):0,e=$('scope'),up=s>0;if(e.hidden===up)e.hidden=!up;document.body.classList.toggle('scoped',s>.5);
  if($('tz').hidden===(gun===5&&!(g[PL+32]>0)))$('tz').hidden=!(gun===5&&!(g[PL+32]>0));const on=String(aimTog);if($('tz').getAttribute('aria-pressed')!==on)$('tz').setAttribute('aria-pressed',on);
  if(!up)return;e.style.opacity=s;let t=1e9;for(const [o,v,n] of [[x,d[0],nx],[z,d[2],ny]])if(Math.abs(v)>1e-5)t=Math.min(t,Math.max(-o/v,(n-o)/v));if(d[1]<-1e-4)t=Math.min(t,-y/d[1]);
  for(let i=0;i<BOX;i++){const c=CR+i*5;let lo=0,hi=t;for(const [o,v,a,b] of [[x,d[0],g[c],g[c+2]],[y,d[1],-1,g[c+4]],[z,d[2],g[c+1],g[c+3]]]){const p=(a-o)/(v||1e-6),q=(b-o)/(v||1e-6);lo=Math.max(lo,Math.min(p,q));hi=Math.min(hi,Math.max(p,q))}if(lo<hi&&lo>0)t=lo}
  const m=Math.round(t/5.6)+' m';if(m!==glassK){glassK=m;$('sd').textContent=m}
  let w='M-40 62';for(let i=1;i<=32;i++){const q=i/32,a=(.7+kick*13)*Math.sin(q*3.14);w+='L'+(-40+q*80).toFixed(1)+' '+(62+Math.sin(i*1.9+now*.012)*a*(i%2?1:-.6)).toFixed(1)}$('sw').setAttribute('d',w)}
function draw(ex,now){""")
# others see it: the pose, and the word of it over the line
r("fired?1:0,dt,g[o+7]>6.9&&g[o+16]>.5?1:.12,g[o+21]>0?2:g[o+33],g[o+32]>0?1:0]})}","fired?1:0,dt,g[o+7]>6.9&&g[o+16]>.5?1:.12,g[o+21]>0?2:g[o+33],g[o+32]>0?1:0,0,g[o+34]>.5&&i===5?1:0]})}")
r("g[o+31]|0,g[o+32]|0])}","g[o+31]|0,g[o+32]|0,g[o+34]>.5?1:0])}")
r("g[o+32]=num(e[16],0,4)|0;","g[o+32]=num(e[16],0,4)|0;g[o+34]=num(e[17],0,1)|0;")
# in the lobby they try it out now and then
r("moveBody(b,[0,0,Math.PI-turnY3-idle+.25,-.10,0,0,gun,showOff,0,0,0,dt,1,0,0,showOff>0?0:1],true);","const peer=gun===5&&!(showOff>0)&&now%9000>5200?1:0;moveBody(b,[0,0,Math.PI-turnY3-idle+.25,-.10,0,0,gun,showOff,0,0,0,dt,1,0,0,showOff>0||peer?0:1,peer],true);")
r("far=Math.hypot(...d);b.sun+=","far=Math.hypot(...d)/(1+(ZOOM-1)*ads);b.sun+=")
# through the scope, ink right in front of the lens is left out: it would hide what you shot at
r("const put=(a,b,c,r,u,v,w,k)=>{blob.set(","const put=(a,b,c,r,u,v,w,k)=>{if(ads>.4&&(a-x)**2+(b-y)**2+(c-z)**2<1100)return;blob.set(")
r("q.d=(q[0]-x)**2+(q[2]-z)**2;S.push(q)","q.d=(q[0]-x)**2+(q[2]-z)**2;if(ads<=.4||q.d>1100)S.push(q)")
