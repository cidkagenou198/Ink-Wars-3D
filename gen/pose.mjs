// How deep each gun goes into its holder through a whole reload, in millimetres. node gen/clip2.mjs [gun] [frames]
import fs from 'fs';import zlib from 'zlib';const root=new URL('..',import.meta.url).pathname,only=process.argv[2],F_=+(process.argv[3]||24);
(0,eval)(fs.readFileSync(root+'web/guns.js','utf8').replace('const GUN3','globalThis.GUN3'));
const {instance}=await WebAssembly.instantiate(fs.readFileSync(root+'ink.wasm'),{}),E=instance.exports;E.__wasm_call_ctors?.();const room=n=>[E.blood_alloc(n*4,16)>>>0,n];
const mul=(M,k,p,w)=>[0,1,2].map(r=>M[k+r*4]*p[0]+M[k+r*4+1]*p[1]+M[k+r*4+2]*p[2]+M[k+r*4+3]*w);
const DATA=[];
for(const [id,name] of ['volt','ash'].entries()){const b=zlib.gunzipSync(fs.readFileSync(root+'gen/'+name+'.pack')),h=b.readUInt32LE(0),j=JSON.parse(b.subarray(4,4+h)),D=b.subarray(4+h),get=k=>{const [t,o,c]=j.a[k],T=globalThis[t];return new T(D.buffer.slice(D.byteOffset+o,D.byteOffset+o+c*T.BYTES_PER_ELEMENT))};
 const J=get('joint'),PA=Uint32Array.from(get('parent')),pos=get('pos'),nrm=get('nrm'),si=get('si'),sw=get('sw'),P={joint:room(J.length),parent:room(PA.length),s:room(21),w:room(17),a:room(126),m:room(504),o:room(144)};const F=k=>new Float32Array(E.memory.buffer,...P[k]);F('joint').set(J);new Uint32Array(E.memory.buffer,...P.parent).set(PA);
 const V=[];for(let v=j.soft||0;v<si.length/4;v++){const t=si[v*4];if(t<=5||t===14||t===18)V.push(v)}const vs=V.filter((_,i)=>i%Math.ceil(V.length/2500)===0);
 for(let gun=0;gun<6;gun++){if(gun!==2)continue;
  const d=GUN3.build(gun,1),own=d.runs[0][1],ids=[...new Set(d.I.subarray(0,own))],pts=ids.filter((_,i)=>i%Math.ceil(ids.length/160)===0);

  F('s').fill(0);const step=(f,n)=>{for(let i=0;i<n;i++){F('w').set([0,0,Math.PI,-.02,0,0,gun,f,0,0,0,.0167,1,0,0,0]);E.ink_body(...P.s,...P.w,...P.joint,...P.parent,...P.a,...P.m,...P.o,id?1:.9)}};step(0,120);
  const m=F('m').slice(),o0=F('o').slice(),size=.078*(id?.93:.9),S=[];
  for(const v of vs){const p=[0,1,2].map(k=>pos[v*4+k]*2.048/32767),n=[0,1,2].map(k=>nrm[v*4+k]/127),a=[0,0,0,0,0,0,si[v*4]];for(let k=0;k<4;k++){const x=sw[v*4+k]/255;if(!x)continue;const q=mul(m,si[v*4+k]*12,p,1),c=mul(m,si[v*4+k]*12,n,0);for(let r=0;r<3;r++){a[r]+=q[r]*x;a[3+r]+=c[r]*x}}S.push(a)}
  // body seen from the resting gun: ahead, up, right in metres
  const R0=[0,1,2].map(c=>[0,1,2].map(r=>o0[94+r*4+c]/size)),O=[o0[97],o0[101],o0[105]],inv=(p,w)=>R0.map(a=>a[0]*(p[0]-O[0]*w)+a[1]*(p[1]-O[1]*w)+a[2]*(p[2]-O[2]*w));
  const B=S.map(a=>[...inv(a.slice(0,3),1),...inv(a.slice(3,6),0),a[6]]),jp=k=>[J[k*3],J[k*3+1],J[k*3+2]],D3=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
  const fr=[];for(const f of [0,.05,.12,.2,.25,.29,.42,.48,.52,.56,.62,.68,.72,.76,.8,.85,.95]){step(f,2);const o=F('o').slice();fr.push({f,lh:[o[37],o[41],o[45]],P:pts.flatMap(v=>{const e=v*11,g=d.D[e+10];const T=g===1?(o[8]===1?82:10):g===2?22:g===3?46:-1;if(g===1&&f>.27&&f<.4)return[];const p=[d.D[e],d.D[e+1],d.D[e+2]];return[T<0?p:mul(o,T,p,1)]})})}
  DATA.push({name,size,B,fr,sl:inv(mul(m,84,jp(7),1),1),sr:inv(mul(m,132,jp(11),1),1),al:D3(jp(7),jp(8))+D3(jp(8),jp(9)),ar:D3(jp(11),jp(12))+D3(jp(12),jp(13)),rg:inv(mul(m,13*12,jp(13),1),1)})}}
const turn=(p,r)=>{const [x,y,z]=r,cx=Math.cos(x),sx=Math.sin(x),cy=Math.cos(y),sy=Math.sin(y),cz=Math.cos(z),sz=Math.sin(z);return[cy*cz,-cy*sz*cx+sy*sx,cy*sz*sx+sy*cx,p[0],sz,cz*cx,-cz*sx,p[1],-sy*cz,sy*sz*cx+cy*sx,-sy*sz*sx+cy*cx,p[2]]};
const score=(A,p,r,lo,hi,say)=>{const M=turn(p,r);let W=0,rl=0,rr=0;for(const F of A.fr){if(F.f<lo||F.f>hi)continue;const l=mul(M,0,F.lh.map(x=>x*A.size),1);rl=Math.max(rl,Math.hypot(...l.map((x,i)=>x-A.sl[i]))/A.al);
  for(const q of F.P){const w=mul(M,0,q.map(x=>x*A.size),1);let bd=9,b=null;for(const s of A.B){const t=(w[0]-s[0])**2+(w[1]-s[1])**2+(w[2]-s[2])**2;if(t<bd){bd=t;b=s}}const dd=(w[0]-b[0])*b[3]+(w[1]-b[1])*b[4]+(w[2]-b[2])*b[5],clear=(b[6]>=4&&b[6]<=5?.03:.004)-Math.sign(dd)*Math.sqrt(dd<0?Math.min(dd*dd,bd):bd);if(bd<.09&&clear>W)W=clear}}
  const g=mul(M,0,A.rg,1);rr=Math.hypot(...g.map((x,i)=>x-A.sr[i]))/A.ar;return[W,rl,rr]};
const all=(p,r,lo,hi)=>DATA.map(A=>score(A,p,r,lo,hi)),cost=(p,r,lo,hi)=>all(p,r,lo,hi).reduce((s,[W,l,a])=>s+W*20+Math.max(0,l-.97)*12+Math.max(0,a-.97)*12,0)+.25*Math.hypot(...p)+.06*Math.hypot(...r);
let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647*2-1;
for(const [n,lo,hi,free] of [['rest',0,.05,0],['tank',.12,.62,1],['crank',.68,.85,1]]){let best=null;
  for(let t=0;t<6;t++){let p=free?[.1+.15*rnd(),-.1+.2*rnd(),.05+.1*rnd()]:[0,0,.03],r=free?[.4*rnd(),.7*rnd(),.4+.5*rnd()]:[0,0,0],c=cost(p,r,lo,hi),k=.12;
   for(let i=0;i<(free?170:60);i++){const q=p.map((x,j)=>free?x+rnd()*k:j===2?Math.max(0,x+rnd()*k*.5):j===1?x+rnd()*k*.3:0),u=free?r.map(x=>x+rnd()*k*3):r,e=cost(q,u,lo,hi);if(e<c){c=e;p=q;r=u}else k=Math.max(.012,k*.985)}
   if(!best||c<best.c)best={c,p,r}}
  console.log(n,'cost',best.c.toFixed(2),'move',best.p.map(x=>x.toFixed(3)).join(),'turn',best.r.map(x=>x.toFixed(2)).join(),all(best.p,best.r,lo,hi).map((a,i)=>DATA[i].name+' '+a.map(x=>x.toFixed(3)).join()).join(' | '))}
console.log('arms',DATA.map(A=>[A.al,A.ar,A.sl,A.sr].join(' ; ')));
