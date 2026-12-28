# Light: sunset or night, bounced ink colour, damp floor, the real stadium in every reflection, and glow.
def rn(a,b,n):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const vec3 L=normalize(vec3(-.62,.70,.36));","uniform vec3 L, SUN, SKY, HAZE;\n#ifdef NIGHT\nconst float night=1.;\n#else\nconst float night=0.;\n#endif")
r("const vec3 SUN=vec3(1.75,1.42,1.05), SKY=vec3(.36,.45,.58);\n","")
rn("vec3(.86,.66,.52)","HAZE",2)
r("  float y=max(d.y,0.), s=max(dot(d,L),0.); vec3 c=","""  float y=max(d.y,0.), s=max(dot(d,L),0.);
  if(night>.5){ vec2 p=d.xz/(d.y+.35)*46.; vec3 c=mix(vec3(.085,.055,.15),vec3(.008,.014,.045),pow(y,.45)); float k=hash(floor(p)); vec2 f=fract(p)-.5;
    return c+vec3(.8,.9,1.)*step(.965,k)*smoothstep(.16,.02,dot(f,f)*3.)*(.4+.6*sin(time*2.+k*900.))*smoothstep(.1,.4,d.y); }
  vec3 c=""")
# stands: lit crowd by day; at night dim people, phone lights and camera flashes
r("vec3 n=X?vec3(-sign(d.x)*.53,.85,0.):vec3(0.,.85,-sign(d.z)*.53); return mix(","if(night>.5){ vec2 c1=vec2(floor(u/2.3+row*.5),row), q=vec2(fract(u/2.3+row*.5)-.5,f-.45); float r=hash(c1+3.7), on=smoothstep(.30,.05,length(q)); c*=.55; float fl=step(.985,hash(c1+floor(time*3.+r*7.))); c+=(vec3(1.,.93,.8)*step(.93,r)*2.2+vec3(6.,6.5,8.)*fl*step(.6,r))*on; }\n    vec3 n=X?vec3(-sign(d.x)*.53,.85,0.):vec3(0.,.85,-sign(d.z)*.53); return mix(")
r("vec3(.2,.15,.12)+SUN*.75*max(dot(n,L),0.)","vec3(.2,.15,.12)*(1.-night*.6)+SUN*(.75-.6*night)*max(dot(n,L),0.)")
r("vec3(2.6,2.4,2.1),smoothstep(1.5,1.1","mix(vec3(2.6,2.4,2.1),vec3(7.,7.6,9.),night),smoothstep(1.5,1.1")
# strips of light in the barrier
r("    if(p.y>=22.) h.c=vec3(.95,.58,.03);","    if(p.y>=22.) h.c=vec3(.95,.58,.03);\n    if(night>.5&&(p.y>13.2&&p.y<14.4||p.y>22.4)){ h.c=crew(p.z)*1.1+.06; h.glow=3.2; }")
# damp patches on bare floor
r("    h.wet=smoothstep(.2,.42,q);\n","    h.wet=smoothstep(.2,.42,q);\n    if(h.k==1){ float dw=smoothstep(.50,.68,noise(p.xz*.045+3.)*.65+noise(p.xz*.16)*.35)*(1.-h.wet); h.c*=1.-.34*dw; h.mir=.04+.16*dw+.05*night; }\n")
# floor pass also keeps a wide, soft copy of the ink: the colour it throws on things
r("O=vec4(sun(q,true),crease(q,vec3(0.,1.,0.),1),0.,1.);","vec2 ik=vec2(0.); for(int i=0;i<nC*2;i++){ float a=float(i)*2.39996, l=4.2*sqrt(float(i)+.5); vec2 k=textureLod(F,(q.xz+vec2(cos(a),sin(a))*l)/N,0.).xy; ik+=smoothstep(.2,.42,k.x+k.y)*k/(k.x+k.y+.01); }\n  O=vec4(sun(q,true),crease(q,vec3(0.,1.,0.),1),ik/float(nC*2));")
rn("tl=tx(gl.RG8,LW,LH)","tl=tx(gl.RGBA8,LW,LH)",1)
r("  vec3 c=h.c*(a*k+SUN*nl*s+h.glow*(1.-h.wet));","""  a*=mix(1.,.62,night);
  if(h.k!=4&&h.k!=5&&p.y<22.){ // ink throws its own colour on whatever stands next to it
    float up=h.k==1?.10:.62-.62*h.n.y; vec4 q=textureLod(S,(p.xz+h.n.xz*7.)/N,0.); a+=(KA*vec3(1.,1.6,1.)*q.z+KB*vec3(1.,2.,1.)*q.w)*(.35+1.5*q.x*dot(SUN,vec3(.33)))*up*exp(-max(p.y,0.)*.085); }
  if(night>.5&&h.k!=2){ vec2 w=min(p.xz-1.,N-1.-p.xz); a+=crew(p.z)*(.16+.9*exp(-min(w.x,w.y)*.13))*(h.k==3?.6:1.)*.55; }
  vec3 c=h.c*(a*k+SUN*nl*s+h.glow*(1.-h.wet));""")
# ink and damp floor mirror the stadium itself, unless the barrier is in the way
r("      if(h.k!=5){ if(w.x>.01) col+=w*mix(vec3(.22,.16,.19),air(r),smoothstep(.22,.42,r.y)); out1=false; break; }","""      if(h.k!=5){ if(w.x<.02){ out1=false; break; } if(w.x<.10){ col+=w*mix(mix(vec3(.22,.16,.19),air(r),smoothstep(.22,.42,r.y)),vec3(.12,.10,.20),night); out1=false; break; } r=normalize(vec3(r.x,max(r.y,.01),r.z)); vec2 fw=(mix(vec2(1.),N-1.,step(0.,r.xz))-p.xz)/(r.xz+vec2(1e-6)); float ft=min(fw.x,fw.y), fy=p.y+r.y*ft;
        if(fy<WALL){ vec3 e=p+r*ft; col+=w*mix(vec3(.24,.19,.22)*(1.-.6*night),crew(e.z),fy<13.?.45*(1.-.5*night):.15)+w*crew(e.z)*night*3.2*(smoothstep(.9,.3,abs(fy-13.8))+smoothstep(1.,.5,abs(fy-23.2))); out1=false; break; }
        o=p+h.n*.08; d=r; break; }""")
# held stand-in gun: nothing else to change. Post: glow.
r("precision highp float; uniform sampler2D T; uniform vec2 px, full; uniform vec3 fx; out vec4 O;","precision highp float; uniform sampler2D T; uniform vec2 px, full; uniform vec3 fx; uniform float glow; out vec4 O;\nvec3 soft(vec2 u,float l){ vec2 e=px*exp2(l)*.75; vec3 c=(textureLod(T,u+e,l).rgb+textureLod(T,u-e,l).rgb+textureLod(T,u+vec2(e.x,-e.y),l).rgb+textureLod(T,u+vec2(-e.x,e.y),l).rgb)*.25; float m=max(c.r,max(c.g,c.b)), n=min(c.r,min(c.g,c.b)); return c*max(smoothstep(.93,1.,m)*.8,smoothstep(.62,1.,m)*(m-n)*.9); }")
r("  float v=dot(u-.5,u-.5); m*=1.-v*.42;","  m+=(soft(u,3.)*.38+soft(u,5.)*.42)*glow*(1.-m*.75);\n  float v=dot(u-.5,u-.5); m*=1.-v*.42;")
i=s.index('<script id="post"'); j=s.index('</script>',i); s=s[:i]+s[i:j].replace("texture(T,","textureLod(T,").replace(").rgb",",0.).rgb") .replace(",l,0.).rgb",",l).rgb")+s[j:]
r("ft=setupGL.tx(gl.RGBA8,w,h);","ft=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,ft);gl.texStorage2D(gl.TEXTURE_2D,7,gl.RGBA8,w,h);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);for(const k of 'ST')gl.texParameteri(gl.TEXTURE_2D,gl['TEXTURE_WRAP_'+k],gl.CLAMP_TO_EDGE);")
r("w=Math.max(1,Math.round(W*k/16)*16),h=Math.max(1,Math.round(H*k/16)*16);","w=Math.max(64,Math.round(W*k/16)*16),h=Math.max(64,Math.round(H*k/16)*16);")
r("gl.viewport(0,0,cv.width,cv.height);gl.bindTexture(gl.TEXTURE_2D,ft);","gl.viewport(0,0,cv.width,cv.height);gl.bindTexture(gl.TEXTURE_2D,ft);gl.generateMipmap(gl.TEXTURE_2D);gl.uniform1f(lo2.glow,night?1:.45);")
r("'T px full fx'","'T px full fx glow'"); r("raw S A home'","raw S A home L SUN SKY HAZE'")
r("function draw(ex,now){","""// Two kinds of light. Night has cold floodlights, lit strips and a dark sky.
let night=false;const SUNL=[-.62,.70,.36],LIGHT=[{L:[-.62,.70,.36],SUN:[1.75,1.42,1.05],SKY:[.36,.45,.58],HAZE:[.86,.66,.52]},{L:[-.36,.86,.36],SUN:[.92,1.02,1.26],SKY:[.13,.155,.29],HAZE:[.10,.08,.19]}];
function lit(l){const q=LIGHT[night?1:0];for(const k in q)gl.uniform3fv(l[k],q[k])}
const kind=()=>lev+(night?4:0);function setNight(v){night=!!v;const a=LIGHT[night?1:0],m=Math.hypot(...a.L);a.L=a.L.map(x=>x/m);a.L.forEach((x,i)=>SUNL[i]=x)}
function draw(ex,now){""")
r("board(now,g);gl.useProgram(pr);","board(now,g);gl.useProgram(pr);lit(loc);")
r("gl.useProgram(pf);gl.activeTexture(gl.TEXTURE3);","gl.useProgram(pf);lit(l);gl.activeTexture(gl.TEXTURE3);")
# people and guns stand in the same light
s=s.replace("L:to([-.62,.70,.36])","nt:night?1:0,L:to(SUNL)").replace("L:[-.62,.70,.36],lod","nt:night?1:0,L:SUNL,lod").replace("eye:[x,y,z],L:[-.62,.70,.36]","nt:night?1:0,eye:[x,y,z],L:SUNL")
r("const L=[-.62,.70,.36];for(let i=0","const L=SUNL;for(let i=0")
r("const t=Math.min(x/.62,(ny-1-z)/.36);return y+.70*t>24","const t=Math.min(x/-L[0],(ny-1-z)/L[2]);return y+L[1]*t>24")
r("  if(YARD)for(const p of list)","  if(YARD)for(const p of list)")

# in the guns' and people's own shaders
def patch(f,rules):
    T=open(f).read()
    if 'uniform float nt;' in T: return
    for x,y in rules:
        assert T.count(x)==1,(f,T.count(x),x[:90]); T=T.replace(x,y)
    open(f,'w').write(T)
patch('web/guns.js',[("uniform sampler2D Z;uniform vec4 far;out vec4 O;","uniform sampler2D Z;uniform vec4 far;uniform float nt;out vec4 O;"),
 ("col=c*(mix(vec3(.42,.30,.32),vec3(.62,.70,.82),up)*.72+vec3(1.45,1.22,.95)*lit*.78);","col=c*(mix(vec3(.42,.30,.32),vec3(.62,.70,.82),up)*mix(vec3(.72),vec3(.40,.42,.62),nt)+mix(vec3(1.45,1.22,.95),vec3(1.20,1.34,1.66),nt)*lit*.78);sky*=mix(vec3(1.),vec3(.45,.45,.75),nt);"),
 ("skinny mech far Z'","skinny mech far Z nt'"),("gl.uniform3fv(u.L,o.L);","gl.uniform3fv(u.L,o.L);gl.uniform1f(u.nt,o.nt||0);")])
patch('web/folk.js',[("uniform float alpha,soft;out vec4 O;","uniform float alpha,soft;uniform float nt;out vec4 O;"),
 ("vec3 col=c*(mix(vec3(.46,.38,.38),vec3(.60,.69,.82),up)*.88+vec3(1.42,1.16,.86)*wr*fx.w*soft);","vec3 col=c*(mix(vec3(.46,.38,.38),vec3(.60,.69,.82),up)*mix(vec3(.88),vec3(.50,.52,.78),nt)+mix(vec3(1.42,1.16,.86),vec3(1.18,1.30,1.60),nt)*wr*fx.w*soft);"),
 ("rim fx alpha soft'","rim fx alpha soft nt'"),("gl.uniform3fv(u.L,o.L);","gl.uniform3fv(u.L,o.L);gl.uniform1f(u.nt,o.nt||0);")])

# --- Graphics: Auto, Light, Medium, High
cut('<fieldset id="gfx" class="half">','</fieldset>','<fieldset id="gfx"><legend id="gfxL">Graphics</legend>'+''.join(f'<label><input type="radio" name="gfx" id="q{i}" value="{i}"{" checked" if i==0 else ""}><span>{n}</span></label>' for i,n in enumerate(['Auto','Light','Medium','High']))+'</fieldset>\n <fieldset id="when"><legend>Time of day</legend><label><input type="radio" name="when" id="sky0" value="0" checked><span>Sunset</span></label><label><input type="radio" name="when" id="sky1" value="1"><span>Night</span></label></fieldset>',False)
r("rich=false,fence=null,slow=0;","rich=false,lev=2,fence=null,slow=0;")
r("pr=mk('fs',rich?'':'#define LITE\\n');","pr=mk('fs',['','#define LITE\\n#define TINY\\n','#define LITE\\n',''][lev]+(night?'#define NIGHT\\n':''));"); r("LW=rich?416:coarse?156:208;LH=rich?576:coarse?216:288;","LW=rich?416:coarse||lev===1?156:208;LH=rich?576:coarse||lev===1?216:288;");r("made=rich;","made=kind();")
rn("coarse&&!rich?1.5:2)","lev===1?1:coarse&&!rich?1.5:2)",2)
r("const most=rich?40:20;","const most=[0,10,20,40][lev];")
r("rich?60:coarse?0:32)","rich?60:coarse||lev===1?0:32)"); r("i<(rich?3:coarse?1:2)","i<(rich?3:lev===1?0:coarse?1:2)")
r("gl.generateMipmap(gl.TEXTURE_2D);gl.uniform1f(lo2.glow,night?1:.45);","if(lev>1)gl.generateMipmap(gl.TEXTURE_2D);gl.uniform1f(lo2.glow,lev<2?0:night?1:.45);")
r("  m+=(soft(u,3.)","  if(glow>0.) m+=(soft(u,3.)")
# the lightest program: one look-up in place of four, a plain crowd, no damp floor
r("  vec2 i=floor(p), f=p-i, f2=f*f, f3=f2*f;","#ifdef TINY\n  return textureLod(T,(p+.5)/S,0.);\n#else\n  vec2 i=floor(p), f=p-i, f2=f*f, f3=f2*f;")
r("(textureLod(T,vec2(a.x,b.y),0.)*g0.x+textureLod(T,b,0.)*g1.x)*g1.y;\n}","(textureLod(T,vec2(a.x,b.y),0.)*g0.x+textureLod(T,b,0.)*g1.x)*g1.y;\n#endif\n}")
r("    if(h.k==1){ float dw=","#ifndef TINY\n    if(h.k==1){ float dw="); r("h.mir=.04+.16*dw+.05*night; }\n","h.mir=.04+.16*dw+.05*night; }\n#endif\n")
r("        o=p+h.n*.08; d=r; break; }","#ifdef TINY\n        col+=w*(night>.5?vec3(.16,.13,.26):air(r)); out1=false; break; }\n#else\n        o=p+h.n*.08; d=r; break; }\n#endif")
line("const quality=","""// Auto starts from what the device says about itself and then follows how fast it really draws.
const chip=(()=>{try{const x=gl?.getExtension('WEBGL_debug_renderer_info');return x?String(gl.getParameter(x.UNMASKED_RENDERER_WEBGL)):''}catch{return''}})();
const guess=()=>{const m=navigator.deviceMemory||8,c=navigator.hardwareConcurrency||4;
  if(/swiftshader|llvmpipe|basic render|software|mali-(4|t|g3|g5[0-2])|adreno[^0-9]*[2-5]\\d\\d\\b|powervr|videocore/i.test(chip)||m<=3||c<=2)return 1;
  if(/rtx|gtx 1[0-9]{3}|radeon rx|radeon pro|arc\\(?(tm)?\\)? a|apple m[1-9]/i.test(chip)&&!coarse)return 3;return coarse&&(m<=4||c<=4)||/hd graphics/i.test(chip)?1:2};
let auto=0,most3=3,making=null,topT=0;try{const v=+localStorage.ink3dAuto;if(v>=1&&v<=3)auto=v;most3=+localStorage.ink3dMost||3}catch{}
const QN=['Auto','Light','Medium','High'];
function quality(){const q=pick('gfx');lev=q||(auto||=Math.min(most3,guess()));rich=lev===3;cap=[0,3.4e5,coarse?6.5e5:9e5,2.2e6][lev];ceil=1;scale=Math.max(scale,.3);calmT=0;ema=16;$('gfxL').textContent='Graphics'+(q?'':': '+QN[lev]+' picked for this device');
  if(made!==undefined&&made!==kind()&&!making&&!gl.isContextLost()){ready=false;for(const t of [tf,tw,tl,ta])gl.deleteTexture(t);making=setupGL(true).then(()=>{ready=true;making=null;ceil=1;calmT=0;ema=16;if(made!==kind())quality()}).catch(e=>{making=null;console.error(e);if(lev>1&&!gl.isContextLost()){most3=auto=1;$('q1').checked=true;quality()}})}}
// Too slow even with a small picture: one level down. Easily fast in the menu: one level up.
function adapt(dt){if(pick('gfx')||making||!ready)return;const px=fw*fh;
  if(ema>25&&lev>1&&px<[0,0,2.6e5,5.2e5][lev]&&calmT>200){auto=lev-1;most3=auto;save('ink3dAuto',auto);save('ink3dMost',most3);quality();topT=0;return}
  topT=mode==='menu'&&ema<17.6&&scale*1.15>=Math.min(1,Math.sqrt(cap/(cv.width*cv.height)))?topT+dt:0;if(topT>5000&&lev<most3&&!(coarse&&lev===2)){auto=lev+1;save('ink3dAuto',auto);topT=0;quality()}}
for(const k of [0,1,2,3])$('q'+k).onchange=()=>{save('ink3dQ',pick('gfx'));if(!pick('gfx')){most3=3;auto=0;save('ink3dMost',3);save('ink3dAuto',0)}quality()};
for(const k of [0,1])$('sky'+k).onchange=()=>{setNight(k);quality();save('ink3dNight',k)};""")
r("['ink3dGfx','g']]","['ink3dQ','q'],['ink3dNight','sky']]"); r("if(s.ink3dSens)$('sens')","if(s.ink3dGfx==='2'&&!s.ink3dQ)$('q3').checked=true;setNight(pick('when'));if(s.ink3dSens)$('sens')")
r("rich=pick('gfx')===2;await setupGL();","quality();await setupGL();")
r("    if(calmT>9000&&ceil<1){","    adapt(dt);\n    if(calmT>9000&&ceil<1){")
r("save('ink3dGfx',1);if(Net.on)","save('ink3dQ',1);if(Net.on)"); r("with Smooth graphics.","with Light graphics.")
r("stats:()=>({scale,","setNight,stats:()=>({ready,lev,auto,chip,scale,")

r("if(rich||!(floorT++%2))","if(rich||!(floorT++%(lev===1?4:2)))")
r("    float blur=smoothstep(170.,420.,t);","#ifdef TINY\n    vec2 cc=floor(vec2(u/2.3+row*.5,row)); float cr=hash(cc); c=mod(u,30.)>2.6?mix(c,mix(crew(p.z),vec3(.8,.7,.65),step(.6,cr)),.62)*(.55+.6*cr):vec3(.5); return mix(c*mix(vec3(1.),vec3(.22,.22,.34),night),HAZE,1.-exp(-t*.0008));\n#else\n    float blur=smoothstep(170.,420.,t);")
i=s.index("HAZE,1.-exp(-t*.0008)); }"); s=s[:i]+s[i:].replace("HAZE,1.-exp(-t*.0008)); }","HAZE,1.-exp(-t*.0008));\n#endif\n  }",1)
r("setNight,stats:","setNight:v=>{setNight(v);quality()},stats:")

# mirrors on the floor use a calmer surface, so the rims of the ink do not sparkle; the night floor is darker
r("      vec3 p=o+d*h.t, c=light(h,p,d,b==0);","      vec3 p=o+d*h.t, c=light(h,p,d,b==0); if(h.k==1) h.n=normalize(vec3(h.n.x*.38,1.,h.n.z*.38));")
r("h.c*=mod(e.x+e.y,2.)<.5?1.:.93;","h.c*=(mod(e.x+e.y,2.)<.5?1.:.93)*(1.-.34*night);")

r("if(out1) col+=w*min(sky(o,d),vec3(9.));","if(out1) col+=w*min(sky(o,d),vec3(w.x<.5?1.5:9.));")

# never so small that nothing can be made out: by then the picture is not what is slow
r("&&calmT>250&&scale>.1){","&&calmT>250&&scale>.1&&fw*fh>6.5e4){")

i=s.index("</style>"); s=s[:i]+"#gfx{grid-template-columns:repeat(4,1fr)}#gfx legend{grid-column:1/-1}#gfx span{padding-inline:4px}#when{grid-template-columns:1fr 1fr}\n"+s[i:]
