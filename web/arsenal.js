/* ---- The six guns from the Blender pack, in three finishes. Blood says where every part, link and drop is; this only draws it.
   Parts: 0 body, 1 magazine, 2 slide, barrels, crank or bolt, 4 hammers, 10 to 16 the loose parts (see src/motion.blood). ---- */
let GUNP=null;
const METAL=[.52,0,.76,0,.76,.05,.58,.7,.62,.04,.12,.55,0,.08,.01,.66,.33,.12],ROUGH=[.41,.58,.39,.95,.32,.2,.46,.35,.32,.45,.28,.45,.15,.21,.66,.52,.41,.5];
// Obsidian, rubber, worn steel, bore, nickel, team ink, gunmetal, brass, pinstripe, porcelain, valve glow, bronze, glass, reservoir, oak, iron, enamel, red paint
const WEAR3=[
  [.034,.034,.037, .013,.013,.014, .179,.171,.163, .005,.004,.007, .418,.392,.332, .434,.013,.768, .053,.047,.044, .397,.254,.06, .578,.296,.082, .776,.68,.509, 1,.223,.031, .231,.109,.054, .694,.823,1, .491,.038,.922, .254,.117,.04, .102,.061,.045, .159,.235,.178, .44,.06,.028],
  [.004,.063,.087, .006,.016,.027, .117,.309,.314, .005,.004,.007, .888,.413,.191, .001,.973,.68, .007,.032,.048, .723,.216,.089, 1,.242,.084, .776,.68,.509, 1,.223,.031, .896,.279,.117, .694,.823,1, .001,.73,.565, .242,.056,.033, .102,.061,.045, .008,.13,.141, .44,.06,.028],
  [.791,.687,.474, .03,.011,.03, .423,.02,.031, .005,.004,.007, .93,.591,.13, 1,.067,.015, .175,.014,.031, .831,.423,.098, .578,.296,.082, .776,.68,.509, 1,.223,.031, .332,.037,.051, .694,.823,1, 1,.138,.009, .246,.033,.068, .102,.061,.045, .515,.034,.054, .44,.06,.028]].map(a=>new Float32Array(a));
async function unpackGuns(){if(GUNP)return;
  const raw=Uint8Array.from(atob($('gunp').textContent.trim()),c=>c.charCodeAt(0));$('gunp').remove();
  const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(),n=new DataView(buf).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,n))),K={Int8Array,Int16Array,Uint16Array},out=[];
  const get=k=>{const [t,at,c]=h.a[k];return new K[t](buf,4+n+at,c)};
  for(let g=0;g<6;g++){const p=get(g+'p'),q=get(g+'n'),N=p.length/4,V=new ArrayBuffer(N*16),S=new Int16Array(V),B=new Int8Array(V);
    for(let k=0;k<4;k++)for(let i=0,was=0;i<N;i++)S[i*8+k]=was=(was+p[k*N+i])<<16>>16;for(let k=0;k<5;k++)for(let i=0,was=0;i<N;i++)B[i*16+(k<4?8+k:15)]=was=(was+q[k*N+i])<<24>>24;
    // Which way the drawn outline grows: the middle of all the faces that meet at a place.
    const at=new Map,sum=[];const id=new Int32Array(N);for(let i=0;i<N;i++){const key=((S[i*8]>>3)+4096)*8192*8192+((S[i*8+1]>>3)+4096)*8192+((S[i*8+2]>>3)+4096)+(B[i*16+15]/32);let j=at.get(key);if(j===undefined){at.set(key,j=sum.length);sum.push([0,0,0])}id[i]=j;for(let k=0;k<3;k++)sum[j][k]+=B[i*16+8+k]}
    for(let i=0;i<N;i++){const s=sum[id[i]],l=Math.hypot(...s)||1;for(let k=0;k<3;k++)B[i*16+12+k]=Math.round(s[k]/l*127)}
    let top=0;const runs=[],all=[];let off=0;for(const r of ['i0','i1','i2','i3','b0','b1','c0','c1']){const q=get(g+r),I=new Uint16Array(q.length);for(let i=0;i<q.length;i++)I[i]=q[i]?top-q[i]:top++;runs.push([off*2,I.length]);off+=I.length;all.push(I)}
    const I=new Uint16Array(off);off=0;for(const a of all){I.set(a,off);off+=a.length}out.push({...h.g[g],V,I,runs});await wait(0)}
  GUNP=out}
function arsenal(gl){
  const vs=`#version 300 es
precision highp float;layout(location=0)in vec4 p;layout(location=1)in vec4 n;layout(location=2)in vec4 s;
uniform mat4 VP,M;uniform vec4 Q[51],T[3];uniform vec3 S[32];uniform float hull,ink,G[17];out vec3 N,wp,lp;out float glo;flat out float mt;flat out vec2 lv;flat out vec4 tk;
void main(){int k=int(s.w+.5)*3;vec3 q=p.xyz*${(1/3400).toFixed(12)};mt=n.w;tk=vec4(0.);lv=vec2(0.);
  if(int(n.w)==12){int t=int(p.w);tk=T[t];if(ink>0.)q-=n.xyz/127.*.035;}
  else if(p.w!=0.){int a=p.w<0.?16:0;float t=(abs(p.w)-1.)/32000.*15.;int i=int(min(t,14.));q+=mix(S[a+i],S[a+i+1],clamp(t-float(i),0.,1.));}
  lp=q;q+=s.xyz/127.*hull;mat3 R=mat3(M);vec4 v=vec4(q,1.);vec3 w=vec3(dot(Q[k],v),dot(Q[k+1],v),dot(Q[k+2],v)),m=n.xyz/127.;wp=(M*vec4(w,1.)).xyz;N=R*vec3(dot(Q[k].xyz,m),dot(Q[k+1].xyz,m),dot(Q[k+2].xyz,m));glo=G[k/3];gl_Position=VP*vec4(wp,1.);}`;
  const fs=`#version 300 es
precision highp float;in vec3 N,wp,lp;in float glo;flat in float mt;flat in vec4 tk;uniform vec3 PAL[18];uniform vec2 MR[18];uniform vec3 eye,L,U,inkc;uniform vec4 liq,far;uniform sampler2D Z;uniform float hull,ink,nt,fine,hot,flip;out vec4 O;
float deep(float z){return 900./(900.5-(z*2.-1.)*899.5);}
float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
// A made-up room to mirror: warm ground, sky, and two bright windows, so that metal looks like metal.
vec3 room(vec3 r,float ro){float u=dot(r,U),e=.10+ro*.55;vec3 a=mix(vec3(.30,.23,.22),mix(vec3(.98,.86,.74),vec3(.56,.76,1.02),smoothstep(0.,.8,u)),smoothstep(-e,e,u)),b=mix(vec3(.10,.08,.14),mix(vec3(.42,.36,.56),vec3(.16,.19,.42),smoothstep(0.,.8,u)),smoothstep(-e,e,u));
  float w=smoothstep(.30-e*.5,.36+e*.5,u)*smoothstep(.62+e*.5,.54-e*.5,u);return mix(a,b,nt)+w*(1.-ro*.6)*mix(vec3(.85,.82,.75),vec3(.55,.60,.95),nt);}
void main(){
  if(far.x>0.){float s=deep(texture(Z,gl_FragCoord.xy/far.xy).r),m=deep(gl_FragCoord.z);if(m>s+.35+s*.006)discard;}
  if(hull>0.){O=vec4(.055,.018,.035,1.);return;}
  int m=int(mt+.5);vec3 V=normalize(eye-wp),n=normalize(N);bool front=gl_FrontFacing;
  if(ink>0.){vec3 q=lp-tk.xyz;float h=dot(q,liq.xyz)+.03*sin(q.x*3.+q.z*4.+liq.w*3.);if(h>liq.w*tk.w)discard;vec3 c=inkc;if(!front){n=U;c=mix(c,vec3(1.),.25);}float d=.62+.38*max(dot(n,L),0.),sp=pow(max(dot(n,normalize(L+V)),0.),40.);c=c*(d*mix(1.15,.85,nt)+.22+hot*.3)+vec3(1.)*sp*.35;O=vec4(pow(c/(1.+max(c-.85,0.)),vec3(1./2.2)),1.);return;}
  if(!front)n=-n;
  float d=dot(n,L),lit=.45*smoothstep(-.25,.10,d)+.55*smoothstep(.25,.60,d),up=dot(n,U)*.5+.5,nv=clamp(dot(n,V),0.,1.),f5=pow(1.-nv,4.);vec3 H=normalize(L+V);
  if(m==12){float e=pow(1.-nv,2.2),sp=pow(max(dot(n,H),0.),70.),a=.10+.55*e;vec3 c=mix(vec3(.72,.88,1.),vec3(.18,.30,.42),smoothstep(.5,.95,e))*a+vec3(1.)*(smoothstep(.12,.35,sp)*.85+.42*smoothstep(.86,.95,dot(n,normalize(U*.8+V*.55))));O=vec4(min(pow(c,vec3(1./1.35)),vec3(1.)),clamp(a+smoothstep(.12,.35,sp)*.7,0.,1.));O.rgb=min(O.rgb,vec3(max(O.a,.42)));return;}
  vec3 c=PAL[m];float me=MR[m].x,ro=MR[m].y;
  if(m==5||m==13)c=inkc;
  // Worn paint and handled metal: patches a little lighter and darker, brighter on the edges of the patches.
  if(fine>0.&&m!=5&&m!=10){float a=ns(lp*3.1),b=ns(lp*11.);float k=a*.6+b*.4;c*=.74+.52*k;ro=clamp(ro+(k-.5)*.35,.08,1.);c+=c*smoothstep(.60,.72,a*.45+b*.55)*(me>.2?.7:.25);if(m==14)c*=.75+.45*smoothstep(-.5,.7,sin(lp.y*13.+sin(lp.x*1.3+lp.z*3.)*2.3));}
  vec3 r=reflect(-V,n),en=room(r,ro),am=mix(vec3(.42,.32,.34),vec3(.66,.74,.86),up)*mix(vec3(.80),vec3(.46,.48,.72),nt),su=mix(vec3(1.50,1.30,1.04),vec3(1.22,1.36,1.70),nt);
  // Dark finishes are lifted a little, or they would be black shapes in the shade.
  c=mix(c,vec3(.5),.018);vec3 df=c*(am+su*lit*.80),F=mix(vec3(.05),min(c*1.9+.05,vec3(1.)),me);F+=(1.-F)*f5*(1.-ro)*.8;
  float sp=pow(max(dot(n,H),0.),mix(140.,14.,ro));vec3 o=df*(1.-me*.45)+en*F*(1.15-ro*.55)+su*smoothstep(.18,.62,sp)*F*1.35*(1.-ro*.45);
  if(m==5)o=c*(.70+.5*lit)+vec3(1.)*smoothstep(.2,.5,sp)*.5+c*glo*1.4;if(m==10)o=c*(.45+glo*2.2)+vec3(1.,.6,.3)*glo*.35*nv;
  o+=c*hot*.12;o=o/(1.+max(o-.80,0.)*.6);O=vec4(pow(clamp(o,0.,1.),vec3(1./2.2)),1.);
}`;
  const sh=(t,s)=>{const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);return h},P=gl.createProgram(),a=sh(gl.VERTEX_SHADER,vs),b=sh(gl.FRAGMENT_SHADER,fs);gl.attachShader(P,a);gl.attachShader(P,b);gl.linkProgram(P);
  if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error((gl.getShaderInfoLog(a)||'')+(gl.getShaderInfoLog(b)||'')+gl.getProgramInfoLog(P));
  const u=Object.fromEntries('VP M Q T S hull ink G PAL MR eye L U inkc liq far Z nt fine hot'.split(' ').map(x=>[x,gl.getUniformLocation(P,x)])),made=[],NO=new Float32Array(96),REST=new Float32Array(204),DIM=new Float32Array(17).fill(.25),MR=new Float32Array(36),Q=new Float32Array(204),TK=new Float32Array(12),QF=new Float32Array(204),ORG=[1,.105,.0103],BLU=[.028,.091,1];
  for(let i=0;i<17;i++)REST[i*12]=REST[i*12+5]=REST[i*12+10]=1;for(let i=0;i<18;i++){MR[i*2]=METAL[i];MR[i*2+1]=ROUGH[i]}
  const mesh=i=>made[i]||=(()=>{const d=GUNP[i],v=gl.createVertexArray();gl.bindVertexArray(v);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,d.V,gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,d.I,gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,4,gl.SHORT,false,16,0);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,4,gl.BYTE,false,16,8);gl.enableVertexAttribArray(2);gl.vertexAttribPointer(2,4,gl.BYTE,false,16,12);gl.bindVertexArray(null);return{...d,v}})();
  // o: VP, M (gun to world), eye, L, U, finish, blue (true, false, or null for the finish's own ink), fill, fill0, tilt, line, lod, far, Z, nt, hot, fine
  //    q: 17 parts of 12 numbers, q2: the same for the left pistol, fresh: 12 numbers for a magazine on its way in, str: 32 places, glow: 17
  function draw(i,o){const m=mesh(i),W=WEAR3[o.finish||0],lod=o.lod||0,run=lod?[m.runs[2+lod*2],m.runs[3+lod*2]]:m.runs;gl.useProgram(P);gl.bindVertexArray(m.v);
    gl.uniformMatrix4fv(u.VP,false,o.VP);gl.uniform3fv(u.S,o.str||NO);gl.uniform1fv(u.G,o.glow||DIM);gl.uniform3fv(u.PAL,W);gl.uniform2fv(u.MR,MR);gl.uniform3fv(u.eye,o.eye);gl.uniform3fv(u.L,o.L);gl.uniform3fv(u.U,o.U);gl.uniform1f(u.nt,o.nt||0);gl.uniform1f(u.hot,o.hot||0);gl.uniform1f(u.fine,lod||o.fine===0?0:1);
    gl.uniform3fv(u.inkc,o.blue==null?W.subarray(39,42):o.blue?BLU:ORG);gl.uniform4f(u.far,...(o.far||[0,0]),0,0);if(o.far){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,o.Z);gl.activeTexture(gl.TEXTURE0)}gl.uniform1i(u.Z,2);TK.fill(0);m.tanks.forEach((t,k)=>TK.set(t,k*4));gl.uniform4fv(u.T,TK);
    const w=o.tilt||[0,1,0],go=r=>{if(r[1])gl.drawElements(gl.TRIANGLES,r[1],gl.UNSIGNED_SHORT,r[0])},lev=f=>f>=.99?.80:-1.02+f*1.74;gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);
    for(let side=0;side<(i===4&&!o.one?2:1);side++){let q=side?o.q2||REST:o.q||REST;gl.uniform4fv(u.Q,q);
      gl.uniformMatrix4fv(u.M,false,side?mm(o.M,o.flip||FLIP):o.M);const turn=side===1;gl.frontFace(turn?gl.CW:gl.CCW);const ty=turn?[w[0],w[1],-w[2]]:w;
      let fr=null;if(o.fresh&&!side){fr=QF;fr.set(q);fr.set(o.fresh,12);if(i===0)fr.set(o.fresh,120)}
      const both=f=>{f(0);if(fr){gl.uniform4fv(u.Q,fr);f(1);gl.uniform4fv(u.Q,q)}},solid=k=>{if(!k)go(run[0]);go(run[1])};
      gl.depthMask(true);gl.disable(gl.BLEND);gl.enable(gl.CULL_FACE);gl.cullFace(gl.BACK);gl.uniform1f(u.hull,0);gl.uniform1f(u.ink,0);both(solid);
      if(o.line){gl.cullFace(gl.FRONT);gl.uniform1f(u.hull,o.line);both(solid);gl.uniform1f(u.hull,0)}
      // The ink: the inside of the glass, cut off level. Then the glass itself.
      gl.disable(gl.CULL_FACE);gl.uniform1f(u.ink,1);both(k=>{if(!k){gl.uniform4f(u.liq,...ty,lev(o.fill0??o.fill??.7));go(m.runs[2])}gl.uniform4f(u.liq,...ty,k?.80:lev(o.fill??.7));go(m.runs[3])});gl.uniform1f(u.ink,0);
      if(lod<2){gl.enable(gl.CULL_FACE);gl.cullFace(gl.BACK);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);both(k=>{if(!k)go(m.runs[2]);go(m.runs[3])});gl.depthMask(true);gl.disable(gl.BLEND)}}
    gl.frontFace(gl.CCW);gl.disable(gl.CULL_FACE);gl.disable(gl.DEPTH_TEST);gl.bindVertexArray(null)}
  return{draw,mesh}}
// The left pistol is the right one in a mirror.
const FLIP=new Float32Array([1,0,0,0,0,1,0,0,0,0,-1,0,0,0,0,1]);
