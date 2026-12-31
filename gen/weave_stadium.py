# The stadium: stands and a crowd, a big screen, court markings. And a lighter picture:
# floor shadows are worked out once per floor cell instead of once per pixel, and Smooth skips second bounces.
r("uniform vec2 G4[4]; uniform int nC;","uniform vec2 G4[4]; uniform int nC; uniform float home; // which end is the orange one\nuniform sampler2D S, A; // floor light, and the pictures on the screens\nuniform")
s=s.replace("on the screens\nuniform // the ink cannons' places","on the screens")
r("struct H{ float t; vec3 n, c; float mir, wet;","struct H{ float t; vec3 n, c; float mir, wet, glow;")
r("h.c=vec3(0.); h.mir=.04;","h.c=vec3(0.); h.glow=0.; h.mir=.04;")
i=s.index("// Late sun over the rooftops"); j=s.index("vec4 cub(sampler2D T")
s=s[:i]+'''// Late sun, haze and clouds.
vec3 air(vec3 d){
  float y=max(d.y,0.), s=max(dot(d,L),0.); vec3 c=mix(vec3(1.02,.70,.47),vec3(.17,.40,.70),pow(y,.48));
  c+=vec3(1.,.6,.3)*.35*pow(s,8.)+vec3(9.,7.4,5.2)*smoothstep(.9975,.999,s);
#ifndef LITE
  if(d.y>.03){ vec2 p=d.xz/(d.y+.12)*1.5+time*.004; float k=noise(p)*.55+noise(p*2.1+7.)*.3+noise(p*4.3)*.15;
    c=mix(c,mix(vec3(1.,.80,.68),vec3(1.08,1.02,.96),smoothstep(.5,.8,k)),smoothstep(.47,.74,k)*smoothstep(.03,.2,d.y)*.85); }
#endif
  return c;
}
vec3 crew(float z){ return mix(vec3(.10,.22,.95),vec3(1.,.24,.04),smoothstep(.42,.58,home>0.?z/N.y:1.-z/N.y)); }
// The stadium round the yard: tiers of people, a ribbon of light, a roof with lamps, and the big screen over the middle.
vec3 sky(vec3 o,vec3 d){
  vec3 bc=vec3(N.x*.5,72.,N.y*.5), hb=vec3(25.,10.,25.), inv=1./(d+vec3(1e-6)), k0=(bc-hb-o)*inv, k1=(bc+hb-o)*inv, lo=min(k0,k1), hi=max(k0,k1);
  float t0=max(max(lo.x,lo.y),lo.z), t1=min(min(hi.x,hi.y),hi.z);
  if(t0<t1&&t0>0.){ vec3 p=o+d*t0-bc; if(t0==lo.y) return vec3(.05,.03,.05)+vec3(1.,.8,.5)*.8*smoothstep(1.2,.6,abs(length(p.xz)-15.));
    float u=t0==lo.x?p.z*sign(d.x):-p.x*sign(d.z); vec2 q=vec2(u,p.y)/hb.xy; if(max(abs(q.x)*1.02,abs(q.y)*1.06)>1.) return vec3(.05,.03,.05);
    return pow(textureLod(A,vec2(q.x*.5+.5,.25+q.y*.25),0.).rgb,vec3(2.2))*1.5; }
  vec2 D=mix(o.xz-1.,N-1.-o.xz,step(0.,d.xz)), ad=abs(d.xz)+1e-5, den=.62*ad-d.y, num=o.y-WALL+.62*D, tt=num/den;
  if(den.x<=0.||num.x<=0.) tt.x=1e5; if(den.y<=0.||num.y<=0.) tt.y=1e5;
  float t=min(tt.x,tt.y); bool X=tt.x<tt.y; float out1=t<9e4?(X?ad.x*t-D.x:ad.y*t-D.y):99.;
  if(out1<58.){ vec3 p=o+d*t; float u=X?p.z:p.x, row=floor(out1/3.2), f=fract(out1/3.2); vec3 c=vec3(.30,.27,.30)*(f<.2?.5:1.);
    if(abs(out1-29.)<2.2) return pow(textureLod(A,vec2(fract(u/110.-time*.03),.5+.12+.10*(out1-29.)/2.2),0.).rgb,vec3(2.2))*1.3;
    float blur=smoothstep(170.,420.,t);
    if(mod(u,30.)>2.6){ float cx=floor(u/2.3+row*.5), r=hash(vec2(cx,row)), r2=fract(r*17.31); vec2 q=vec2(fract(u/2.3+row*.5)-.5,f-.06*sin(time*(5.+3.*r)+r*40.)-.04);
      vec3 b=r2<.62?crew(p.z)*(.6+.6*r):r2<.75?vec3(.85):r2<.9?vec3(.07,.05,.08):vec3(.95,.62,.08);
      if(r>.12){ float on=smoothstep(.40,.32,abs(q.x))*step(q.y,.62)*step(.1,q.y); c=mix(c,b,max(on,blur*.75)); c=mix(c,mix(vec3(.75,.48,.33),vec3(.30,.17,.11),step(.5,fract(r*7.7))),smoothstep(.05,.03,dot(q-vec2(0.,.72),q-vec2(0.,.72)))*(1.-blur)); } }
    else c=vec3(.55,.52,.50)*(.7+.3*step(.5,f));
    vec3 n=X?vec3(-sign(d.x)*.53,.85,0.):vec3(0.,.85,-sign(d.z)*.53); return mix(c*(SKY*.9+vec3(.2,.15,.12)+SUN*.75*max(dot(n,L),0.)),vec3(.86,.66,.52),1.-exp(-t*.0008)); }
  // The rim: a back wall with flags, and a roof with rows of lamps.
  vec2 tb=(D+60.)/ad; t=min(tb.x,tb.y); float y=o.y+d.y*t;
  if(d.y>0.){ float r=(78.-o.y)/d.y; vec2 e=ad*r-D; float w=max(e.x,e.y); if(w>30.&&w<62.&&r<t+1.){ vec3 p=o+d*r; float a=e.x>e.y?p.z:p.x;
    if(w<34.) return mix(vec3(.10,.08,.10),vec3(2.6,2.4,2.1),smoothstep(1.5,1.1,abs(w-32.2))*smoothstep(2.6,2.2,abs(mod(a,9.)-4.5))); return vec3(.14,.11,.14)*(.7+.3*step(.12,fract(a/18.))); } }
  if(y<78.&&t>0.){ vec3 p=o+d*t; float a=tb.x<tb.y?p.z:p.x, m=mod(a,24.)-12.; vec3 c=vec3(.20,.15,.20); if(abs(m)<4.6&&y>62.+abs(m)*.6&&y<76.) c=crew(p.z)*.8; return c; }
  return air(d);
}
'''+s[j:]
r("sky(d),vec3(9.)","sky(o,d),vec3(9.)")
# the floor
r("h.c=TILE*mix(1.,.72,(1.-smoothstep(wd*.5,wd+.05,min(g.x,g.y)))*min(1.,.16/wd)); h.c*=.95+.1*hash(floor(p.xz/16.)); }","""h.c=TILE*mix(1.,.80,(1.-smoothstep(wd*.5,wd+.05,min(g.x,g.y)))*min(1.,.16/wd)); vec2 e=floor(p.xz/16.); h.c*=mod(e.x+e.y,2.)<.5?1.:.93;
      // Court markings.
      vec2 q=p.xz-N*.5, z=abs(q); float w=.55+h.t*.004, l=abs(z.y); l=min(l,abs(length(q)-27.)); l=min(l,max(abs(z.x-99.),z.y-139.)); l=min(l,max(abs(z.y-139.),z.x-99.)); l=min(l,z.y<139.?abs(length(vec2(q.x,z.y-139.))-56.):9.);
      if(length(vec2(q.x,z.y-139.))<56.&&z.y<139.&&z.x<99.) h.c=mix(h.c,crew(p.z)*.9+.1,.50);
      if(length(q)<27.) h.c*=vec3(.80,.78,.84);
      h.c=mix(h.c,vec3(.97),smoothstep(w+.12+h.t*.002,w-.12,l)*min(1.,1.1/w)); for(int i=0;i<nC;i++){ float r=length(p.xz-G4[i]); if(abs(r-10.5)<1.) h.c=mix(vec3(.95,.58,.03),vec3(.03),step(.5,fract((p.x-p.z)/4.2))); } 
      if(min(max(abs(z.y-72.)-.5,z.x-44.),max(abs(z.x-26.)-.5,z.y-34.))<0.) h.c*=.45; }""")
# the walls
i=s.index("h.c=vec3(.74,.66,.58)*mix(.70,1.,smoothstep(.08,.2+h.t*.003,gx));"); j=s.index("    coat(h,s,p.y,0.,lo,hi,al);")
s=s[:i]+'''h.c=vec3(.66,.64,.66)*mix(.62,1.,smoothstep(.08,.2+h.t*.003,gx));
    // Barrier: a rubber foot, padded panels with arrows in the colour of that end, and a ribbon of moving pictures.
    if(p.y<3.) h.c=vec3(.035,.02,.03); else if(p.y<13.){ float v=fract(u/8.+abs(p.y-8.)*.09); h.c=mix(h.c,crew(p.z)*.85,step(v,.42)*(1.-smoothstep(.0,.35,abs(p.z/N.y-.5)*-2.+.62))); }
    if(p.y>15.&&p.y<21.5){ h.c=pow(textureLod(A,vec2(fract((d.x>0.&&al.z>.5||d.z<0.&&al.x>.5?u:-u)/72.+time*.04),.5+.25*(p.y-15.)/6.5),0.).rgb,vec3(2.2)); h.glow=.9; } else if(p.y>13.&&p.y<22.) h.c=vec3(.05,.03,.05);
    if(p.y>=22.) h.c=vec3(.95,.58,.03);
'''+s[j:]
# light: the floor looks its shadow up
r("float nl=max(dot(h.n,L),0.), s=nl>0.?sun(p+h.n*.06,full):0.;","float nl=max(dot(h.n,L),0.), s, k;\n  if(h.k==1){ vec2 q=textureLod(S,p.xz/N,0.).xy; s=q.x; k=q.y; } else { s=nl>0.?sun(p+h.n*.06,full):0.; k=crease(p,h.n,h.k); }")
r("vec3 c=h.c*(a*crease(p,h.n,h.k)+SUN*nl*s);","vec3 c=h.c*(a*k+SUN*nl*s+h.glow*(1.-h.wet));")
r("  vec2 s=(gl_FragCoord.xy*2.-res)/res.y; vec3 v=","""#ifdef FLOOR
  vec3 q=vec3(gl_FragCoord.x/res.x*N.x,.12,gl_FragCoord.y/res.y*N.y); O=vec4(sun(q,true),crease(q,vec3(0.,1.,0.),1),0.,1.); gl_FragDepth=0.; return;
#else
  vec2 s=(gl_FragCoord.xy*2.-res)/res.y; vec3 v=""")
r("      if(w.x<.018){ out1=false; break; }\n      vec3 r=reflect(d,h.n);","""      vec3 r=reflect(d,h.n);
#ifdef LITE
      // Only chrome gets a second look round; wet ink mirrors a plain sky and a dark stand.
      if(h.k!=5){ if(w.x>.01) col+=w*mix(vec3(.22,.16,.19),air(r),smoothstep(.22,.42,r.y)); out1=false; break; }
#endif
      if(w.x<.03){ out1=false; break; }""")
r("O=vec4(col,1.); gl_FragDepth=dp;\n}","O=vec4(col,1.); gl_FragDepth=dp;\n#endif\n}")
# ---- page: programs
r("const mk=id=>{const p=gl.createProgram(),b=sh(gl.FRAGMENT_SHADER,$(id).textContent.trim());","const mk=(id,def='')=>{const p=gl.createProgram(),b=sh(gl.FRAGMENT_SHADER,$(id).textContent.trim().replace('\\n','\\n'+def));")
r("pr=mk('fs');po=mk('post');","pr=mk('fs',rich?'':'#define LITE\\n');pf=mk('fs','#define FLOOR\\n#define LITE\\n');po=mk('post');")
r("loc=look(pr,'","const names='")
r("Cg G4 nC nB nD nP nM nR raw');","Cg G4 nC nB nD nP nM nR raw S A home';loc=look(pr,names);lf0=look(pf,names);made=rich;")
r("let camUp=0,","let camUp=0,pf,lf0,made,tl,fl,ta,floorT=0,packT=0,LW=0,LH=0,")
r("tw=tx(gl.RG16F,AW,AH);fb=gl.createFramebuffer();","tw=tx(gl.RG16F,AW,AH);LW=rich?416:coarse?156:208;LH=rich?576:coarse?216:288;tl=tx(gl.RG8,LW,LH);fl=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fl);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,tl,0);ta=tx(gl.RGBA8,1024,1024);boardK='';fb=gl.createFramebuffer();")
r("function draw(ex,now){\n","""/* The big screen shows the score; the ribbon round the yard runs a line of text. Both live in one picture. */
const bcv=document.createElement('canvas');bcv.width=bcv.height=1024;const bx=bcv.getContext('2d');let boardK='',boardT=0;
function board(now,g){const live=mode==='play'||mode==='paused',o=Math.round(g[1]*100),b=Math.round(g[2]*100),t=Math.max(0,Math.ceil(g[0])),clock=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'),k=[live,o,b,clock,mode==='over'].join();if(k===boardK||now-boardT<250&&boardK)return;const first=!boardK;boardK=k;boardT=now;
  const T=(t,x,y,s,c,a='center')=>{bx.font=`${s}px "Dela Gothic One","Arial Black",Impact,sans-serif`;bx.textAlign=a;bx.textBaseline='middle';bx.fillStyle=c;bx.fillText(t,x,y)};
  if(first){bx.fillStyle='#14060b';bx.fillRect(0,0,1024,512);for(let i=0;i<2;i++){const y=128+256*i;bx.fillStyle=i?'#14060b':'#14060b';bx.fillRect(0,y-128,1024,256);const g=bx.createLinearGradient(0,0,1024,0);g.addColorStop(0,'#ff5a1c');g.addColorStop(.42,'#ff5a1c');g.addColorStop(.58,'#2747e8');g.addColorStop(1,'#2747e8');bx.fillStyle=g;bx.fillRect(0,y-118,1024,18);bx.fillRect(0,y+100,1024,18);bx.save();bx.translate(300,y+6);{bx.font='112px "Dela Gothic One","Arial Black",Impact,sans-serif';const k=Math.min(1,520/bx.measureText('INK BATTLE').width);bx.scale(k,1);T('INK BATTLE',0,0,112,'#fffaf3')}bx.restore();T('4 VS 4',800,y+6,84,'#ffd43a')}
    bx.fillStyle='#ffd43a';for(const x of [592,1004])for(const y of [128,384]){bx.beginPath();bx.arc(x,y,13,0,7);bx.fill()}}
  // The picture is stored upside down: its lower half is the big screen.
  bx.fillStyle='#14060b';bx.fillRect(0,512,1024,512);if(live||mode==='over'){const w=Math.max(.12,Math.min(.88,(g[1]+.04)/(g[1]+g[2]+.08)))*1024;bx.fillStyle='#ff5a1c';bx.fillRect(0,512,w,512);bx.fillStyle='#2747e8';bx.fillRect(w,512,1024-w,512);bx.fillStyle='#14060b';bx.fillRect(342,512,340,190);T(clock,512,610,120,'#ffd43a');T(o+'%',235,850,190,'#fffaf3');T(b+'%',790,850,190,'#fffaf3')}else{T('INK',512,650,210,'#ff5a1c');T('BATTLE',512,870,190,'#fffaf3')}
  gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,ta);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,bcv);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.activeTexture(gl.TEXTURE0)}
function draw(ex,now){
""")
r("E.ink_pack(...args('a b u v out wa wb wo'));const g=view('g'),me=PL;","const g=view('g'),me=PL,fresh2=rich||!(packT++%2);if(fresh2)E.ink_pack(...args('a b u v out wa wb wo'));")
r("gl.bindTexture(gl.TEXTURE_2D,tw);gl.texSubImage2D(","gl.bindTexture(gl.TEXTURE_2D,tw);if(fresh2)gl.texSubImage2D("); r("gl.bindTexture(gl.TEXTURE_2D,tf);gl.texSubImage2D(","gl.bindTexture(gl.TEXTURE_2D,tf);if(fresh2)gl.texSubImage2D(")
r("  gl.useProgram(pr);\n","  board(now,g);gl.useProgram(pr);gl.uniform1i(loc.S,3);gl.uniform1i(loc.A,4);gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,ta);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,tl);const home=turned()&&mode!=='menu'?-1:1;gl.uniform1f(loc.home,home);\n")
r("gl.uniform1i(loc.nM,rich?30:14)","gl.uniform1i(loc.nM,rich?24:0)")
r("  gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,fw,fh);","""  if(rich||!(floorT++%2)){const l=lf0,u=(k,v)=>gl.uniform1i(l[k],v);gl.useProgram(pf);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,null);gl.activeTexture(gl.TEXTURE0);u('F',0);u('W',1);u('S',3);u('A',4);u('nB',BOX);u('nD',3);u('nP',4);u('nC',4);u('nR',2);u('nM',0);u('cnt',S.length);gl.uniform2f(l.N,nx,ny);gl.uniform2f(l.res,LW,LH);gl.uniform4fv(l.B0,B0);gl.uniform4fv(l.B1,B1);gl.uniform4fv(l.D,D);gl.uniform4fv(l.C,C);gl.uniform4fv(l.Cb,Cb);gl.uniform4fv(l.K,K);gl.uniform2fv(l.G4,[0,1,2,3].flatMap(i=>[g[CN+i*8],g[CN+i*8+1]]));
    gl.disable(gl.DEPTH_TEST);gl.bindVertexArray(blank);gl.bindFramebuffer(gl.FRAMEBUFFER,fl);gl.viewport(0,0,LW,LH);gl.drawArrays(gl.TRIANGLES,0,3);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,tl);gl.activeTexture(gl.TEXTURE0);gl.useProgram(pr)}
  gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,fw,fh);""")
r("const quality=()=>{rich=pick('gfx')===2;","const quality=()=>{rich=pick('gfx')===2;if(made!==undefined&&made!==rich&&!gl.isContextLost()){ready=false;for(const t of [tf,tw,tl,ta])gl.deleteTexture(t);setupGL(true).then(()=>{ready=true})}")
r("async function setupGL(){","async function setupGL(again){")
r("blank=gl.createVertexArray();gl.bindVertexArray(blank);try{YARD=","blank=gl.createVertexArray();gl.bindVertexArray(blank);if(!again)try{YARD=")
r("await setupGL();begin('menu')","rich=pick('gfx')===2;await setupGL();begin('menu')")
# ---- lighter characters
r("list.forEach((p,i)=>{moveBody(p.b,p.w,i<(coarse?1:3)&&p.far<120);","list.forEach((p,i)=>{\n    // Far away people move every other picture; only the nearest have cloth that swings.\n    p.b.wait=(p.b.wait||0)+dt;if(!(p.far>75&&!p.w[10]&&(bodyT+p.k)%2)){p.w[11]=Math.min(.05,p.b.wait);p.b.wait=0;moveBody(p.b,p.w,i<(rich?3:coarse?1:2)&&p.far<100)}")
r("  list.sort((a,b)=>a.far-b.far);","  bodyT++;list.sort((a,b)=>a.far-b.far);")
r("let hero=0,crewT=0,","let bodyT=0,hero=0,crewT=0,")
r("const MATE=[2,3,3];","const MATE=[2.25,2.5,2.75];")

r("lod:p.far>150?2:p.far>62?1:0,","lod:p.far>(rich?140:80)?2:p.far>(rich?60:coarse?0:32)?1:0,")
r("YARD.draw(p.i,{VP,","YARD.draw(p.i,{lod:p.far>(rich?110:60)?2:p.far>(rich?45:24)?1:0,VP,")
r("YARD.draw(6,{VP,","YARD.draw(6,{lod:q[1]>130?2:q[1]>(rich?90:50)?1:0,VP,")
r("async function cast(){","async function cast(){if(YARD)for(let i=0;i<7;i++){YARD.mesh(i);await wait(0)}")

# ---- phones: whole screen on its side, a steadier aim, a buzz when something happens
r("const d=Math.min(devicePixelRatio||1,2),W=Math.max(1","const d=Math.min(devicePixelRatio||1,coarse&&!rich?1.5:2),W=Math.max(1")
r("const d=Math.min(devicePixelRatio||1,2),k=Math.min(d,Math.sqrt(2.4e6","const d=Math.min(devicePixelRatio||1,coarse&&!rich?1.5:2),k=Math.min(d,Math.sqrt((coarse?1.1e6:2.4e6)*1")
r("function input(){\n","""let awakeL=null;const buzz=n=>{if(touch)try{navigator.vibrate?.(n)}catch{}};
// Playing on a phone fills the screen, turns it on its side and keeps it lit, wherever the browser allows that.
async function bigScreen(){if(!coarse)return;try{const e=document.documentElement;if(!document.fullscreenElement)await(e.requestFullscreen?.({navigationUI:'hide'})??e.webkitRequestFullscreen?.())}catch{}try{await screen.orientation?.lock?.('landscape')}catch{}try{awakeL??=await navigator.wakeLock?.request('screen');awakeL?.addEventListener('release',()=>awakeL=null)}catch{}}
// Thumbs are less exact than a mouse: while you aim or fire near a rival you can see, the view leans towards them a little.
let help=null,helpT=0;
function steady(){if(!touch||!on())return;const g=view('g'),o=PL;if(g[o+8]>0||!(fire||aim||stick))return;const x=g[o],z=g[o+1],y=g[o+19]+8.4;
  if(++helpT%8===0){help=null;let best=.20;for(let k=4;k<MEN;k++){const e=PL+k*PS;if(g[e+8]>0)continue;const dx=g[e]-x,dz=g[e+1]-z,d=Math.hypot(dx,dz);if(d>95||d<4)continue;const a=Math.abs(Math.atan2(Math.sin(Math.atan2(dx,-dz)-yaw),Math.cos(Math.atan2(dx,-dz)-yaw)));if(a>best)continue;
      let ok=true;for(let i=0;i<BOX&&ok;i++){const c=CR+i*5;let lo=0,hi=1;for(const [s,v,p,q] of [[x,dx,g[c],g[c+2]],[y,g[e+19]+6-y,-1,g[c+4]],[z,dz,g[c+1],g[c+3]]]){const m=(p-s)/(v||1e-6),n=(q-s)/(v||1e-6);lo=Math.max(lo,Math.min(m,n));hi=Math.min(hi,Math.max(m,n))}if(lo<hi)ok=false}
      if(ok){best=a;help=e}}}
  if(help){const dx=g[help]-x,dz=g[help+1]-z,d=Math.hypot(dx,dz),a=Math.atan2(dx,-dz)-yaw,p=Math.atan2(g[help+19]+6+d*d*.0009-y,d)-pitch,k=fire?.075:.03;yaw+=Math.atan2(Math.sin(a),Math.cos(a))*k;pitch+=p*k*.8}}
function input(){
  steady();
""")
r("hitT=now+120;","hitT=now+120;buzz(12);"); r("if(s[3]>w[3]){hurt=1;","if(s[3]>w[3]){buzz([60,40,120]);hurt=1;"); r("if(s[13]>w[13]){kick=1;","if(s[13]>w[13]){buzz(45);kick=1;")
r("function begin(m){","function begin(m){if(m==='play')bigScreen();")

r('<link rel="stylesheet" href="https://fonts','<meta name="theme-color" content="#2a0913"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Ink battle">\n<link rel="stylesheet" href="https://fonts')
r("let boardK='',boardT=0;","let boardK='',boardT=0;document.fonts?.load('40px \"Dela Gothic One\"','INK 4%').then(()=>boardK='').catch(()=>{});")
# ---- matchmaking for eight
r("want:num(d.seat,0,3)|0","want:num(d.seat,0,MEN-1)|0")
r("busy:0,back:false,awake:0};","busy:0,back:false,awake:0,skip:[]};")
r("q.n>0&&q.n<MEN)o[q.r]=q.n}","q.n>0&&q.n<MEN&&!Net.skip.includes(q.r))o[q.r]=q.n}")
r("if(r.mine.seat===undefined){","if(r.mine.seat===undefined){\n    // Several people took the last places at the same moment: look for another match instead of giving up.\n    if(Net.pub&&Net.skip.length<6){Net.skip.push(Net.code);leaveRoom();enterRoom('random');return}\n    ")
r("$('rnd').onclick=()=>{wake();","$('rnd').onclick=()=>{wake();Net.skip=[];")
r("window.ink={kick:","window.ink={bench:()=>({SHOW,ARM,mm,mt,mr,mp,at4,unrig,spin,unit,hg,g3,bodyOf,moveBody}),kick:")

r("moveBody(b,[0,0,Math.PI-turnY3-idle+.25,-.10,0,0,gun,showOff,0,0,0,dt,1],true);","moveBody(b,[0,0,Math.PI-turnY3-idle+.25,-.10,0,0,gun,showOff,0,0,0,dt,1,0,0,showOff>0?0:1],true);")

# In a burst both pistols fire at once, so both kick: both barrels move.
r("if(g[me+33]>.5)kL=1;else kR=1}","if(g[me+21]>0)kL=kR=1;else if(g[me+33]>.5)kL=1;else kR=1}")
r("g[o+33],g[o+32]>0?1:0]})}","g[o+21]>0?2:g[o+33],g[o+32]>0?1:0]})}")
r("window.ink={bench:","window.ink={kicks:()=>[kL,kR],bench:")
