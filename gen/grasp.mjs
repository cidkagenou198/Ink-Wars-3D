// Fits both hands of each character round each gun: places the palm, closes every finger until it touches,
// and keeps the best grip. Writes src/holds.blood. node gen/grasp.mjs
import fs from 'fs';import zlib from 'zlib';
const root=new URL('..',import.meta.url).pathname,SIZE=[.084,.078,.078,.077,.060,.078];
(0,eval)(fs.readFileSync(root+'web/guns.js','utf8').replace('const GUN3','globalThis.GUN3'));
const V={add:(a,b)=>a.map((x,i)=>x+b[i]),sub:(a,b)=>a.map((x,i)=>x-b[i]),mul:(a,k)=>a.map(x=>x*k),dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit:a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l)}};
const turn=(v,ax,g)=>{const c=Math.cos(g),s=Math.sin(g),d=V.dot(ax,v)*(1-c),x=V.cross(ax,v);return[0,1,2].map(i=>v[i]*c+x[i]*s+ax[i]*d)};
function hand(name,left){const b=zlib.gunzipSync(fs.readFileSync(root+'gen/'+name+'.pack')),h=b.readUInt32LE(0),j=JSON.parse(b.subarray(4,4+h)),D=b.subarray(4+h),get=k=>{const [t,o,c]=j.a[k],T=globalThis[t];return new T(D.buffer.slice(D.byteOffset+o,D.byteOffset+o+c*T.BYTES_PER_ELEMENT))};
 const J=get('joint'),pos=get('pos'),nrm=get('nrm'),si=get('si'),sw=get('sw'),w=left?9:13,f0=left?22:32,at=b=>[J[b*3],J[b*3+1],J[b*3+2]],ax=b=>at(42+b-22),wrist=at(w),F=V.unit(V.sub(at(f0+4),wrist)),P=V.unit(V.cross(ax(f0+4),F)),Q=V.cross(F,P),local=v=>[V.dot(v,F),V.dot(v,P),V.dot(v,Q)];
 const verts=[];for(let v=0;v<si.length/4;v++){let mine=0,W=Array(11).fill(0);for(let k=0;k<4;k++){const b=si[v*4+k],x=sw[v*4+k]/255;if(b===w){mine+=x;W[10]+=x}else if(b>=f0&&b<f0+10){mine+=x;W[b-f0]+=x}else if(b===w-1)W[10]+=x}if(mine<.6)continue;let top=0;W.forEach((x,i)=>{if(x>W[top])top=i});verts.push({p:local(V.sub([0,1,2].map(k=>pos[v*4+k]*2.048/32767),wrist)),n:V.unit(local([0,1,2].map(k=>nrm[v*4+k]))),W,top})}
 return{verts,joint:Array.from({length:10},(_,i)=>local(V.sub(at(f0+i),wrist))),axis:Array.from({length:10},(_,i)=>local(ax(f0+i)))}}
function gun(i){const d=GUN3.build(i,1),g0=GUN3.G[i],own=d.runs[0][1],I=[...d.I.subarray(0,own),...[2,3].flatMap(r=>[...d.I.subarray(d.runs[r][0]/4,d.runs[r][0]/4+d.runs[r][1])])],H=new Map,C=.2;
 for(let t=0;t<I.length;t+=3){const P=[0,1,2].map(k=>{const o=I[t+k]*11,off=g0.dual&&[3,4,5].includes(d.D[o+10])?g0.hold:[0,0,0];return[d.D[o]+off[0],d.D[o+1]+off[1],d.D[o+2]+off[2]]}),nn=[0,1,2].map(k=>{const o=I[t+k]*11;return[d.D[o+3],d.D[o+4],d.D[o+5]]}),N=V.unit(V.add(V.add(nn[0],nn[1]),nn[2])),u=V.sub(P[1],P[0]),v=V.sub(P[2],P[0]),n=Math.max(1,Math.min(90,Math.ceil(Math.max(Math.hypot(...u),Math.hypot(...v),Math.hypot(...V.sub(u,v)))/.07)));
  for(let a=0;a<=n;a++)for(let b=0;a+b<=n;b++){const q=[0,1,2].map(k=>P[0][k]+u[k]*a/n+v[k]*b/n),key=q.map(x=>Math.round(x/C)).join();let c=H.get(key);if(!c)H.set(key,c=[]);if(c.length<60)c.push([...q,...N])}}
 // Signed gap to the gun: below 0 is inside it. Beyond half a unit it says .5.
 return p=>{const k=p.map(x=>Math.round(x/C));let best=.25,out=.5;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++){const L=H.get((k[0]+a)+','+(k[1]+b)+','+(k[2]+c));if(L)for(const s of L){const x=p[0]-s[0],y=p[1]-s[1],z=p[2]-s[2],d=x*x+y*y+z*z;if(d<best){best=d;out=Math.sqrt(d)*(x*s[3]+y*s[4]+z*s[5]<0?-1:1)}}}return out}}
// The same, looked up from a box of ready answers around the part that is held.
function near3(gap,c){const N=56,h=.075,o=c.map(x=>x-N*h/2),T=new Float32Array(N**3);for(let z=0;z<N;z++)for(let y=0;y<N;y++)for(let x=0;x<N;x++)T[(z*N+y)*N+x]=gap([o[0]+x*h,o[1]+y*h,o[2]+z*h]);
 return p=>{const f=[0,1,2].map(k=>(p[k]-o[k])/h),i=f.map(Math.floor);if(i.some(v=>v<0||v>N-2))return .5;const t=f.map((v,k)=>v-i[k]);let s=0;for(let a=0;a<8;a++){const x=a&1,y=a>>1&1,z=a>>2;s+=T[((i[2]+z)*N+i[1]+y)*N+i[0]+x]*(x?t[0]:1-t[0])*(y?t[1]:1-t[1])*(z?t[2]:1-t[2])}return s}}
// c: middle of what is held, from: how far the wrist starts from it, d: wrist to knuckles, n: where the palm looks
const pistol=(x,y,lean,z=0,s=1)=>({c:[x,y,z],d:[Math.cos(lean),Math.sin(lean),-.25*s],n:[.35,0,-1*s],trig:true,far:[0,0,-s]}),front=(x,y)=>({c:[x,y,0],d:[.95,.18,.12],n:[.35,0,1],far:[0,0,1]}),under=(x,y)=>({c:[x,y,0],r:.04,k:.8,d:[.62,.05,.78],n:[-.05,1,.05],far:[0,.35,.93],off:.35}),bottle={c:[2.9,-.92,-.60],r:.58,k:.8,d:[.60,-.42,.68],n:[.05,.82,.57],far:[0,-.6,.8],off:.45};
const R=[pistol(-.35,-1.12,.42),{c:[-.62,-.62,0],r:.36,d:[.88,.22,-.30],n:[.10,.55,-.85],trig:true,far:[0,.2,-.98],off:.25},pistol(-.22,-1.05,.42),pistol(-.36,-1.25,.42),pistol(-.45,-1.2,.42),pistol(-.62,-.78,.42)],L=[front(3.8,-.60),bottle,front(2.55,-1.18),front(3.8,-.72),pistol(-.35,-1.2,.42,-2.7,-1),under(3.7,-.12)];
function fit(h,gap,g,size){const d0=V.unit(g.d),n0=V.unit(V.sub(g.n,V.mul(d0,V.dot(g.n,d0)))),palm=h.verts.filter(v=>v.top===10&&v.p[0]>.0),kn=h.joint[4][0],inner=palm.filter(v=>v.n[1]>.45&&v.p[0]>kn*.25),thick=inner.reduce((a,v)=>a+v.p[1],0)/inner.length;
 const start=V.sub(g.c,V.add(V.mul(d0,kn*(g.k??.62)/size),V.mul(n0,thick/size+(g.r??.33))));
 const pose=(x,final)=>{const a=Math.hypot(x[3],x[4],x[5])||1e-9,k=[x[3]/a,x[4]/a,x[5]/a],d=turn(d0,k,a),n=turn(n0,k,a),q=V.cross(d,n),W=[start[0]+x[0],start[1]+x[1],start[2]+x[2]],put=p=>[0,1,2].map(i=>W[i]+(d[i]*p[0]+n[i]*p[1]+q[i]*p[2])/size);
  const curl=Array(10).fill(0),seg=(v,f)=>{let p=v.p;const wt=v.W[f*2+1],wp=v.W[f*2],r=v.W[10];const p2=wt>0?V.add(turn(V.sub(p,h.joint[f*2+1]),h.axis[f*2+1],curl[f*2+1]),h.joint[f*2+1]):p,one=q=>V.add(turn(V.sub(q,h.joint[f*2]),h.axis[f*2],curl[f*2]),h.joint[f*2]);const A=one(p),B=one(p2),o=wt+wp+r||1;return[0,1,2].map(i=>(A[i]*wp+B[i]*wt+p[i]*r)/o)};
  let bad=0,reach=0,used=0,fing=0;for(const v of palm){const s=gap(put(v.p));if(s<0)bad+=s*s}
  bad=bad/palm.length*40;let near=0;for(const v of inner)near+=Math.min(.5,Math.abs(gap(put(v.p))-.02));near/=inner.length;
  for(let f=0;f<5;f++){const vs=h.verts.filter(v=>v.top===f*2||v.top===f*2+1),prox=vs.filter(v=>v.top===f*2),tip=vs.filter(v=>v.top===f*2+1),deep=S=>{let m=9;for(const v of S)m=Math.min(m,gap(put(seg(v,f))));return m},lim=f===0?[.95,1.0]:[1.45,1.65],st=f===0?.08:.10,ok=f===0?-.10:-.07;
   // Try every way of bending this finger and keep the one that lies on the gun without going in, closed rather than open.
   const A=f===0?[-.2,.05,.3,.55,.8]:f===1&&g.trig?[.15,.35,.55]:[.1,.35,.6,.85,1.1,1.35],B=f===0?[0,.3,.6,.9]:f===1&&g.trig?[.4,.7,.95]:[.2,.5,.8,1.1,1.4,1.65];let low=1e9,bestc=[0,0];
   const some=S=>S.length>26?S.filter((_,i)=>i%2===0):S,vp=final?prox:some(prox),vt=final?tip:some(tip);
   // Fingertips belong on the other side of what is held.
   const far=(S,f)=>{if(!f||f===1&&g.trig)return 0;let q=0;for(const v of S)q+=V.dot(V.sub(put(seg(v,f)),g.c),g.far);return Math.max(0,(g.off??.22)-q/S.length)*.9};
   const cost=(a,b)=>{curl[f*2]=a;curl[f*2+1]=b;let p=0,mp=9,mt=9;for(const v of vp){const q=gap(put(seg(v,f)));mp=Math.min(mp,q);if(q<-.03)p+=(q+.03)**2}for(const v of vt){const q=gap(put(seg(v,f)));mt=Math.min(mt,q);if(q<-.03)p+=(q+.03)**2}return p/(vp.length+vt.length)*160+Math.max(0,mt-.01)*1.1+Math.max(0,mp-.01)*.5+(f?.02*(2.7-a-b):0)+far(vt,f)};
   for(const a of A)for(const b of B){const c=cost(a,b);if(c<low){low=c;bestc=[a,b]}}
   for(const st of final?[.12,.06,.03]:[.12])for(const [x,y] of [[st,0],[-st,0],[0,st],[0,-st]]){const c=cost(bestc[0]+x,bestc[1]+y);if(c<low){low=c;bestc=[bestc[0]+x,bestc[1]+y]}}
   curl[f*2]=bestc[0];curl[f*2+1]=bestc[1];if(f)fing+=low;
   const m=deep(tip),m2=deep(prox);if(m<-.05)bad+=(m+.05)**2*4;if(m2<-.08)bad+=(m2+.08)**2*4;reach+=Math.min(.5,Math.max(0,m))*(f===1&&g.trig?.3:1)+Math.min(.5,Math.max(0,m2))*.5;used+=f?Math.max(0,1.2-curl[f*2]-curl[f*2+1]):0}
  const e=bad*3+near*1.8+reach*.25+fing*.55+used*.03+(x[3]**2+x[4]**2+x[5]**2)*.55+(x[0]**2+x[1]**2)*.25;return final?{e,W,d,n,curl,bad,near,reach}:e};
 // Nelder-Mead from a few starts
 let best=null;for(const s of [[0,0,0,0,0,0],[.12,.1,0,.1,0,.15],[-.12,-.1,0,-.1,.1,-.15]]){let S=[s];for(let i=0;i<6;i++){const p=[...s];p[i]+=i<3?.22:.22;S.push(p)}S=S.map(p=>[pose(p),p]);
  for(let it=0;it<130;it++){S.sort((a,b)=>a[0]-b[0]);const w=S[6],c=[0,1,2,3,4,5].map(k=>S.slice(0,6).reduce((a,p)=>a+p[1][k],0)/6),tr=t=>{const p=c.map((x,k)=>x+(x-w[1][k])*t);return[pose(p),p]},r=tr(1);if(r[0]<S[0][0]){const e=tr(2);S[6]=e[0]<r[0]?e:r}else if(r[0]<S[5][0])S[6]=r;else{const k=tr(-.5);if(k[0]<w[0])S[6]=k;else S=S.map((p,i)=>i?(q=>[pose(q),q])(p[1].map((x,k)=>(x+S[0][1][k])/2)):p)}}
  S.sort((a,b)=>a[0]-b[0]);if(!best||S[0][0]<best[0])best=S[0]}return pose(best[1],true)}
const T=[],G=[0,1,2,3,4,5].map(gun),box=[R,L].map(A=>A.map((g,i)=>near3(G[i],g.c)));
for(const [who,name] of ['volt','ash'].entries()){const HR=hand(name,false),HL=hand(name,true);for(let i=0;i<6;i++)for(const left of [0,1]){const t=Date.now(),r=fit(left?HL:HR,box[left][i],(left?L:R)[i],SIZE[i]*(who?.93:.9)),hold=left?GUN3.G[i].hold:[0,0,0];console.log(name,i,left?'left ':'right','score',r.e.toFixed(3),'inside',r.bad.toFixed(3),'palm gap',r.near.toFixed(2),'fingers off',r.reach.toFixed(2),'curl',r.curl.map(x=>x.toFixed(1)).join(' '),Date.now()-t+'ms');T.push([...V.sub(r.W,hold),...r.d,...r.n,...r.curl.map((x,i)=>i<2?Math.max(.14+.04*i,x):x)])}}
fs.writeFileSync(root+'src/holds.blood',`/// How each character's hands sit on each gun. Worked out by gen/grasp.mjs from the hand and gun models: do not edit.
/// Volt then Ash, six guns, right then left: wrist (3), towards the knuckles (3), where the palm looks (3), finger bends (10).
/// In gun space; the left hand from the place it holds.
namespace ink

pub const HOLD_LEN: u64 = 19
pub const HOLDS: [f32; ${T.length*19}] = [
${T.map(r=>'    '+r.map(x=>x.toFixed(3)).join(', ')+',').join('\n')}
]
`);
