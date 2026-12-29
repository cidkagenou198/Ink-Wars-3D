/* ---- The ink cannon, from the Blender model. Parts: 0 foot, 1 turntable, 2 barrel, 3 needle, 4 pump handle. ---- */
let CANN=null;
async function unpackCannon(){
  const raw=Uint8Array.from(atob($('cann').textContent.trim()),c=>c.charCodeAt(0));$('cann').remove();
  const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(),n=new DataView(buf).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,n))),K={Int8Array,Uint8Array,Int16Array,Uint16Array};
  for(const k in h.a){const [t,at,c]=h.a[k];h[k]=new K[t](buf,4+n+at,c)}CANN=h}
function foundry(gl,side){
  const vs=`#version 300 es
precision highp float;layout(location=0)in vec3 p;layout(location=1)in vec4 n;layout(location=2)in vec2 t;layout(location=3)in uvec4 k;layout(location=4)in vec4 c;
uniform mat4 VP,Q[5];uniform vec4 mid;out vec3 N,wp,lp;out vec2 uv;out vec4 C;out float ao,ro;flat out ivec2 kl;
void main(){mat4 m=Q[int(k.y)];vec3 q=p*16.3835;if(mid.w>0.)q=mid.xyz+(q-mid.xyz)*mid.w;vec4 w=m*vec4(q,1.);wp=w.xyz;lp=q;N=mat3(m)*n.xyz;uv=t/4096.;C=vec4(pow(c.rgb,vec3(2.2)),c.a);ao=float(k.w)/248.;ro=n.w;kl=ivec2(k.xz);gl_Position=VP*w;}`;
  const fs=`#version 300 es
precision highp float;precision highp sampler2DArray;in vec3 N,wp,lp;in vec2 uv;in vec4 C;in float ao,ro;flat in ivec2 kl;uniform sampler2DArray T;uniform sampler2D Z;uniform vec4 far,mid,liq;uniform vec3 eye,L,ink;uniform float nt,glass,charge;out vec4 O;
float deep(float z){return 900./(900.5-(z*2.-1.)*899.5);}
vec3 sky(vec3 r){float u=r.y;vec3 d=mix(vec3(.20,.17,.18),mix(vec3(.95,.80,.66),vec3(.42,.66,1.),smoothstep(.0,.7,u)),smoothstep(-.12,.10,u)),k=mix(vec3(.05,.05,.09),mix(vec3(.30,.26,.44),vec3(.09,.11,.26),smoothstep(.0,.7,u)),smoothstep(-.12,.10,u));vec3 s=mix(d,k,nt);float b=smoothstep(.30,.36,u)*smoothstep(.52,.46,u)*step(.0,sin(atan(r.z,r.x)*9.));return s+b*mix(vec3(.5),vec3(1.1,1.15,1.35),nt);}
void main(){
  if(far.x>0.){float s=deep(texture(Z,gl_FragCoord.xy/far.xy).r),m=deep(gl_FragCoord.z);if(m>s+.35+s*.006)discard;}
  vec3 V=normalize(eye-wp),n=normalize(N);bool front=gl_FrontFacing;
  if(mid.w>0.){float h=dot(lp-mid.xyz,liq.xyz)+.04*sin(lp.x*3.+liq.w*3.);if(h>liq.w)discard;vec3 q=ink;if(!front){n=vec3(0.,1.,0.);q=mix(ink,vec3(1.),.22);}float d=.55+.45*max(dot(n,L),0.),sp=pow(max(dot(n,normalize(L+V)),0.),50.);vec3 c=q*(d+.25+charge*.35)+vec3(1.)*sp*.5;O=vec4(pow(c/(1.+max(c-.8,0.)),vec3(1./2.2)),1.);return;}
  if(!front)n=-n;float nv=clamp(dot(n,V),0.,1.),fr=pow(1.-nv,4.);vec3 r=reflect(-V,n);
  if(glass>0.){if(!front)discard;float sp=pow(max(dot(n,normalize(L+V)),0.),160.),a=.07+.55*fr;vec3 c=sky(r)*(.10+.75*fr)+vec3(1.)*sp;O=vec4(pow(min(c,vec3(1.)),vec3(1./2.2))*.8,a+sp*.6);O.rgb=min(O.rgb,vec3(1.));return;}
  vec3 c=C.rgb;float me=C.a,ru=ro*2.;if(kl.y<200){vec4 x=texture(T,vec3(uv,float(kl.y)));if(x.a<.35)discard;c*=pow(x.rgb,vec3(2.2));}
  if(kl.x==1){c=ink;me=0.;ru=.14;}
  float d=dot(n,L),lit=smoothstep(-.12,.85,d),up=n.y*.5+.5,sh=mix(.38,1.,ao);
  vec3 amb=mix(mix(vec3(.30,.24,.24),vec3(.62,.70,.82),up),mix(vec3(.17,.16,.22),vec3(.34,.38,.56),up),nt),key=mix(vec3(1.75,1.50,1.18),vec3(1.35,1.45,1.75),nt);
  vec3 col=c*(1.-me*.55)*(amb*sh+key*lit*mix(.6,1.,ao));
  float g=1.-ru,sp=pow(max(dot(n,normalize(L+V)),0.),mix(8.,140.,g*g));
  col+=mix(vec3(.05),c*1.5,me)*(sky(r)*(.35+.75*g)*sh+key*sp*(.3+2.2*g*g))*(kl.x==1?2.2:1.)+sky(r)*fr*.30*g*sh;
  if(kl.x==1)col+=c*(.10+charge*.25);
  col=col/(1.+max(col-.75,0.)*.55);O=vec4(pow(clamp(col,0.,1.),vec3(1./2.2)),1.);}`;
  const sh=(t,s)=>{const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);return h},P=gl.createProgram(),a=sh(gl.VERTEX_SHADER,vs),b=sh(gl.FRAGMENT_SHADER,fs);gl.attachShader(P,a);gl.attachShader(P,b);gl.linkProgram(P);
  if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error((gl.getShaderInfoLog(a)||'')+(gl.getShaderInfoLog(b)||'')+gl.getProgramInfoLog(P));
  const u=Object.fromEntries('VP Q mid T Z far liq eye L ink nt glass charge'.split(' ').map(x=>[x,gl.getUniformLocation(P,x)]));let v=null,tex=null,F=null,at={};
  async function load(){F=CANN;if(!F||v)return;const W=side,pics=[];for(let i=0;i<F.layers;i++)pics.push(await createImageBitmap(new Blob([F['t'+i]],{type:'image/webp'}),{premultiplyAlpha:'none',...(W<768?{resizeWidth:W,resizeHeight:W,resizeQuality:'high'}:{})}));
    const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D_ARRAY,t);gl.texStorage3D(gl.TEXTURE_2D_ARRAY,Math.floor(Math.log2(W))+1,gl.RGBA8,W,W,F.layers);pics.forEach((p,i)=>{gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,W,W,1,gl.RGBA,gl.UNSIGNED_BYTE,p);p.close?.()});gl.generateMipmap(gl.TEXTURE_2D_ARRAY);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);const af=gl.getExtension('EXT_texture_filter_anisotropic');if(af)gl.texParameterf(gl.TEXTURE_2D_ARRAY,af.TEXTURE_MAX_ANISOTROPY_EXT,4);gl.bindTexture(gl.TEXTURE_2D_ARRAY,null);
    const q=gl.createVertexArray();gl.bindVertexArray(q);[['pos',3,gl.SHORT,true,8],['nrm',4,gl.BYTE,true,4],['uv',2,gl.SHORT,false,4],['k',4,gl.UNSIGNED_BYTE,null,4],['c',4,gl.UNSIGNED_BYTE,true,4]].forEach(([k,n,ty,norm,st],i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,F[k],gl.STATIC_DRAW);gl.enableVertexAttribArray(i);norm===null?gl.vertexAttribIPointer(i,n,ty,st,0):gl.vertexAttribPointer(i,n,ty,norm,st,0)});
    const L=['i0','l1','l2','i1'],all=new Uint16Array(L.reduce((n,k)=>n+F[k].length,0));let o=0;for(const k of L){all.set(F[k],o);at[k]=[o*2,F[k].length];o+=F[k].length}gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,all,gl.STATIC_DRAW);gl.bindVertexArray(null);tex=t;v=q}
  // o: VP, M, parts [turntable, barrel], fill, team (null when nobody is on it), eye, L, tilt, far, Z, lod, nt, now
  function draw(o){if(!v)return false;const I=mt(0,0,0),[R,T]=o.parts,nd=F.needle,Q=new Float32Array(80),busy=1-o.fill,go=(k,x)=>gl.drawElements(gl.TRIANGLES,at[k][1],gl.UNSIGNED_SHORT,at[k][0]);
    const turn=mm(mt(...nd),mm(mr(2,(o.team===null?.9:2.0-o.fill*2.9)+(o.team===null?0:Math.sin(o.now*.03)*.03)),mt(-nd[0],-nd[1],-nd[2]))),pump=mt(0,o.team===null?0:-1.25*Math.abs(Math.sin(busy*9))*Math.min(1,busy*4),0);
    [I,R,T,mm(T,turn),mm(T,pump)].forEach((x,k)=>Q.set(mm(o.M,x),k*16));gl.useProgram(P);gl.bindVertexArray(v);gl.uniformMatrix4fv(u.VP,false,o.VP);gl.uniformMatrix4fv(u.Q,false,Q);gl.uniform3fv(u.eye,o.eye);gl.uniform3fv(u.L,o.L);gl.uniform1f(u.nt,o.nt||0);gl.uniform3fv(u.ink,o.team===null?[.27,.012,.52]:o.team?[.018,.075,.98]:[1.,.105,.008]);gl.uniform1f(u.charge,o.team===null?0:o.fill);gl.uniform1f(u.glass,0);
    gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,o.Z||null);gl.uniform1i(u.Z,2);gl.uniform4f(u.far,...(o.far||[0,0]),0,0);gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D_ARRAY,tex);gl.uniform1i(u.T,5);
    const [a,b]=F.tank,c=a.map((x,i)=>(x+b[i])/2),r=(b[1]-a[1])/2;
    gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.depthMask(true);gl.disable(gl.BLEND);gl.disable(gl.CULL_FACE);gl.uniform4f(u.mid,0,0,0,0);go(o.lod?o.lod>1?'l2':'l1':'i0');
    gl.uniform4f(u.mid,...c,.90);gl.uniform4f(u.liq,...o.tilt,r*.9*(o.fill*1.7-.95));go('i1');
    gl.uniform4f(u.mid,0,0,0,0);gl.uniform1f(u.glass,1);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);go('i1');gl.depthMask(true);gl.disable(gl.BLEND);gl.disable(gl.DEPTH_TEST);gl.bindTexture(gl.TEXTURE_2D_ARRAY,null);gl.activeTexture(gl.TEXTURE0);gl.bindVertexArray(null);return true}
  return{load,draw,get ready(){return!!v}}}
