/* ---- Volt and Ash. Blood moves their bones, hands, cloth, hair and ink; this only draws what it says. ---- */
const FOLK=[null,null],KEYS={Int8Array,Uint8Array,Int16Array,Uint16Array,Uint32Array,Float32Array};
async function unpackFolk(i,id){
  const raw=Uint8Array.from(atob($(id).textContent.trim()),c=>c.charCodeAt(0));$(id).remove();
  const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(),n=new DataView(buf).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,n))),o={...h,id:i};
  for(const k in h.a){const [t,at,c]=h.a[k];o[k]=new KEYS[t](buf,4+n+at,c)}
  // What never changes goes to Blood once.
  o.P={};for(const k of ['joint','parent','rest','nor','bi','bw','maxd','stiff','att','ci','cl','cs','rope'])o.P[k]=room(o[k]);
  o.P.ni=room(Uint32Array.from(o.ni));o.P.nw=room(Float32Array.from(o.nw,x=>x/65535));o.P.off=room(Float32Array.from(o.off,x=>x*2.048/32767));FOLK[i]=o}
const room=a=>{const n=typeof a==='number'?a:a.length,p=E.blood_alloc(n*4,16)>>>0;const v=new (a instanceof Uint32Array?Uint32Array:Float32Array)(E.memory.buffer,p,n);typeof a==='number'?v.fill(0):v.set(a);return[p,n]};
const RIGN=144,at4=(o,k)=>new Float32Array([o[k],o[k+4],o[k+8],0,o[k+1],o[k+5],o[k+9],0,o[k+2],o[k+6],o[k+10],0,o[k+3],o[k+7],o[k+11],1]);
// One body: its own bones, cloth and ink, for one of the two characters.
function mkBody(id){const F=FOLK[id],n=F.nodes,B={id,F,on:false,cd:0,seed:Math.random()*9,sun:1,P:{}};
  for(const [k,c] of [['s',21],['w',20],['c',14],['a',126],['m',Math.max(504,F.parent.length*12)],['o',RIGN],['p',n*3],['q',n*3],['t0',n*3],['t1',n*3],['tn',n*3],['d0',n*3],['d1',n*3],['out',F.soft*3],['ink',64]])B.P[k]=room(c);
  B.v=k=>new Float32Array(E.memory.buffer,B.P[k][0],B.P[k][1]);B.g=k=>k.split(' ').flatMap(x=>B.P[x]||F.P[x]);B.gl=new Map;return B}
// w: what the match says this moment (see W_ in body.blood)
function moveBody(B,w,soft){const W=B.v('w');W.fill(0);W.set(w);E.ink_body(...B.g('s w joint parent a m o c'),B.id?1:.90);E.ink_soak(...B.g('ink'),w[11],w[12]);
  if(!soft){B.on=false;return}if(!B.on){E.ink_settle(...B.g('rest nor bi bw m p q t0 t1 tn'));B.on=true;if(B.fall&&!calm)E.ink_drop(...B.g('s p q t1 att'),B.F.garment,.2);B.fall=false}
  if(w[11]>0)E.ink_cloth(...B.g('s w joint m rest nor bi bw p q t0 t1 tn maxd stiff att ci cl cs'),B.F.garment,w[11]>.021?3:2);E.ink_drape(...B.g('p t1 ni nw d0 d1 m bi rope off out'))}

function troupe(gl,wide){
  const vs=`#version 300 es
precision highp float;layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec2 t;layout(location=3)in uvec4 si;layout(location=4)in vec4 sw;layout(location=5)in vec3 d;
uniform mat4 VP;uniform vec4 M[132];uniform vec4 at;out vec2 uv;out vec3 N,W,R;
void main(){vec4 w=sw/dot(sw,vec4(1.)),r0=vec4(0.),r1=r0,r2=r0,q=vec4(p*2.048,1.);for(int k=0;k<4;k++){int b=int(si[k])*3;r0+=M[b]*w[k];r1+=M[b+1]*w[k];r2+=M[b+2]*w[k];}
  vec3 x=vec3(dot(r0,q),dot(r1,q),dot(r2,q))+d;N=vec3(dot(r0.xyz,n),dot(r1.xyz,n),dot(r2.xyz,n));uv=t;R=q.xyz;W=at.xyz+x*at.w;gl_Position=VP*vec4(W,1.);}`;
  const fs=`#version 300 es
precision highp float;in vec2 uv;in vec3 N,W,R;uniform sampler2D T,Z;uniform vec4 far,B[12];uniform vec3 eye,L,rim;uniform vec4 fx;uniform float alpha,soft;uniform float nt;out vec4 O;
float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float deep(float z){return 900./(900.5-(z*2.-1.)*899.5);}
void main(){
  if(far.x>0.){float s=deep(texture(Z,gl_FragCoord.xy/far.xy).r),m=deep(gl_FragCoord.z);if(m>s+.35+s*.006)discard;}
  float w1=ns(R*vec3(34.,13.,34.)),w2=ns(R*90.);if(fx.y>0.&&w1*.65+w2*.35<fx.y*1.15-.08)discard;
  vec3 c=pow(texture(T,uv).rgb,vec3(2.2)),n=normalize(N),V=normalize(eye-W);if(!gl_FrontFacing)n=-n;
  float a=0.,b=0.,run=ns(vec3(R.x*46.,2.,R.z*46.));
  for(int i=0;i<12;i++){float r=abs(B[i].w);if(r<=0.)continue;vec3 q=R-B[i].xyz;if(q.y<0.)q.y*=mix(.95,.34,run*run);float k=smoothstep(r,r*.90,length(q)+(w1-.5)*r*.55+(w2-.5)*.016);if(B[i].w>0.){a=max(a,k);b*=1.-k;}else{b=max(b,k);a*=1.-k;}}
  if(fx.x>0.){float k=smoothstep(-.1,.1,fx.x*1.4-w1-.1);if(fx.z>0.)a=max(a,k);else b=max(b,k);}
  float wet=max(a,b);c=mix(c,mix(vec3(.010,.040,.70),vec3(1.,.105,.004),step(b,a))*(.8+.35*w2),wet);
  float d0=dot(n,L),wr=smoothstep(-.55,.75,d0),up=n.y*.5+.5,fr=pow(1.-clamp(dot(n,V),0.,1.),3.);
  vec3 col=c*(mix(vec3(.46,.38,.38),vec3(.60,.69,.82),up)*mix(vec3(.88),vec3(.50,.52,.78),nt)+mix(vec3(1.42,1.16,.86),vec3(1.18,1.30,1.60),nt)*wr*fx.w*soft);
  float sp=pow(max(dot(n,normalize(L+V)),0.),70.);col+=vec3(1.,.95,.85)*wet*(sp*1.2*fx.w+fr*.30)+rim*fr*(alpha<1.?.25:.85);
  col=col*(1.+col*.10)/(1.+col*.34);col=pow(max(col,0.),vec3(1./2.2));float e=alpha<1.?clamp(alpha*(.55+.9*fr)+wet*.6,0.,1.):1.;O=vec4(col*e,e);}`;
  const sh=(t,s)=>{const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);return h},Q=gl.createProgram(),x=sh(gl.VERTEX_SHADER,vs),y=sh(gl.FRAGMENT_SHADER,fs);gl.attachShader(Q,x);gl.attachShader(Q,y);gl.linkProgram(Q);
  if(!gl.getProgramParameter(Q,gl.LINK_STATUS))throw Error((gl.getShaderInfoLog(x)||'')+(gl.getShaderInfoLog(y)||'')+gl.getProgramInfoLog(Q));
  const u=Object.fromEntries('VP M at T Z far B eye L rim fx alpha soft nt'.split(' ').map(k=>[k,gl.getUniformLocation(Q,k)])),kit=[];
  // Shared corners, triangles and paint of one character
  async function load(i){if(kit[i]||!FOLK[i])return;const F=FOLK[i],K={},vb=a=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);return b};
    const side=Math.min(wide,gl.getParameter(gl.MAX_TEXTURE_SIZE)),src=new Blob([F.img],{type:'image/webp'}),im=await createImageBitmap(src,side<4096?{resizeWidth:side,resizeHeight:Math.round(side*(F.tall||2368)/4096),resizeQuality:'high'}:undefined);
    gl.bindVertexArray(null);for(const k of ['pos','nrm','uv','si','sw'])K[k]=vb(F[k]);K.idx=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,K.idx);const parts=[F.i0,F.i1,F.i2,F.l1,F.l2],all=new Uint16Array(parts.reduce((a,b)=>a+b.length,0));{let o=0;for(const q of parts){all.set(q,o);o+=q.length}}gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,all,gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,null);
    K.t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,K.t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);const af=gl.getExtension('EXT_texture_filter_anisotropic');if(af)gl.texParameterf(gl.TEXTURE_2D,af.TEXTURE_MAX_ANISOTROPY_EXT,4);im.close?.();kit[i]=K}
  function own(B){let o=B.gl.get(gl);if(o)return o;const K=kit[B.id],v=gl.createVertexArray();gl.bindVertexArray(v);[['pos',3,gl.SHORT,true,8],['nrm',3,gl.BYTE,true,4],['uv',2,gl.UNSIGNED_SHORT,true,4],['si',4,gl.UNSIGNED_BYTE,null,4],['sw',4,gl.UNSIGNED_BYTE,true,4]].forEach(([k,n,t,norm,st],i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,K[k]);gl.enableVertexAttribArray(i);norm===null?gl.vertexAttribIPointer(i,n,t,st,0):gl.vertexAttribPointer(i,n,t,norm,st,0)});
    const d=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,d);gl.bufferData(gl.ARRAY_BUFFER,B.F.verts*12,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(5);gl.vertexAttribPointer(5,3,gl.FLOAT,false,12,0);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,K.idx);gl.bindVertexArray(null);o={v,d,flat:true};B.gl.set(gl,o);return o}
  const none=new Float32Array(0);
  // o: VP, at [x,y,z,scale], eye, L, rim, sun, pop, die, blue, far [w,h], Z. part 0 solid, 1 the clear coat and hood
  function draw(B,o,part){if(!kit[B.id])return false;const G=own(B),F=B.F;
    if(part===0){gl.bindBuffer(gl.ARRAY_BUFFER,G.d);if(B.on){gl.bufferSubData(gl.ARRAY_BUFFER,0,B.v('out'));G.flat=false}else if(!G.flat){gl.bufferSubData(gl.ARRAY_BUFFER,0,new Float32Array(F.soft*3));G.flat=true}}
    else if(!F.i1.length)return true;
    gl.useProgram(Q);gl.bindVertexArray(G.v);gl.uniformMatrix4fv(u.VP,false,o.VP);gl.uniform4fv(u.M,B.v('m'));gl.uniform4fv(u.at,o.at);gl.uniform3fv(u.eye,o.eye);gl.uniform3fv(u.L,o.L);gl.uniform1f(u.nt,o.nt||0);gl.uniform3fv(u.rim,o.rim||[0,0,0]);gl.uniform4fv(u.B,B.v('ink').subarray(0,48));gl.uniform4f(u.fx,o.die||0,o.pop||0,o.blue?-1:1,o.sun??1);gl.uniform1f(u.soft,.72);gl.uniform4f(u.far,...(o.far||[0,0]),0,0);
    gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,o.Z||null);gl.uniform1i(u.Z,2);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,kit[B.id].t);gl.uniform1i(u.T,0);
    gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.disable(gl.CULL_FACE);const a=F.i0.length,b=F.i1.length,c=F.i2.length;
    if(part===0){gl.depthMask(true);gl.disable(gl.BLEND);gl.uniform1f(u.alpha,1);const d=o.lod?a+b+c+(o.lod>1?F.l1.length:0):0;gl.drawElements(gl.TRIANGLES,o.lod?(o.lod>1?F.l2:F.l1).length:a,gl.UNSIGNED_SHORT,d*2)}
    else{gl.depthMask(false);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.uniform1f(u.alpha,.42);gl.drawElements(gl.TRIANGLES,b,gl.UNSIGNED_SHORT,a*2);gl.uniform1f(u.alpha,.38);gl.drawElements(gl.TRIANGLES,c,gl.UNSIGNED_SHORT,(a+b)*2);gl.disable(gl.BLEND);gl.depthMask(true)}
    gl.disable(gl.DEPTH_TEST);gl.bindVertexArray(null);return true}
  return{load,draw,has:i=>!!kit[i]}}
