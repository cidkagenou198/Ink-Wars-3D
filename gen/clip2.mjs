// How deep each gun goes into its holder through a whole reload, in millimetres. node gen/clip2.mjs [gun] [frames]
import fs from 'fs';import zlib from 'zlib';const root=new URL('..',import.meta.url).pathname,only=process.argv[2],F_=+(process.argv[3]||24);
(0,eval)(fs.readFileSync(root+'web/guns.js','utf8').replace('const GUN3','globalThis.GUN3'));
const {instance}=await WebAssembly.instantiate(fs.readFileSync(root+'ink.wasm'),{}),E=instance.exports;E.__wasm_call_ctors?.();const room=n=>[E.blood_alloc(n*4,16)>>>0,n];
const mul=(M,k,p,w)=>[0,1,2].map(r=>M[k+r*4]*p[0]+M[k+r*4+1]*p[1]+M[k+r*4+2]*p[2]+M[k+r*4+3]*w);
const seenG=new Set;
for(const [id,name] of ['volt','ash'].entries()){const b=zlib.gunzipSync(fs.readFileSync(root+'gen/'+name+'.pack')),h=b.readUInt32LE(0),j=JSON.parse(b.subarray(4,4+h)),D=b.subarray(4+h),get=k=>{const [t,o,c]=j.a[k],T=globalThis[t];return new T(D.buffer.slice(D.byteOffset+o,D.byteOffset+o+c*T.BYTES_PER_ELEMENT))};
 const J=get('joint'),PA=Uint32Array.from(get('parent')),pos=get('pos'),nrm=get('nrm'),si=get('si'),sw=get('sw'),P={joint:room(J.length),parent:room(PA.length),s:room(21),w:room(17),a:room(126),m:room(504),o:room(144)};const F=k=>new Float32Array(E.memory.buffer,...P[k]);F('joint').set(J);new Uint32Array(E.memory.buffer,...P.parent).set(PA);
 const V=[];for(let v=j.soft||0;v<si.length/4;v++){const t=si[v*4];if(t<=5||t===14||t===18)V.push(v)}const vs=V.filter((_,i)=>i%Math.ceil(V.length/7000)===0);
 for(let gun=0;gun<6;gun++){if(only!==undefined&&only!=='all'&&+only!==gun)continue;
  const d=GUN3.build(gun,1),own=d.runs[0][1],ids=[...new Set(d.I.subarray(0,own))],pts=ids.filter((_,i)=>i%Math.ceil(ids.length/700)===0);
  F('s').fill(0);const step=(f,n)=>{for(let i=0;i<n;i++){F('w').set([0,0,Math.PI,-.02,0,0,gun,f,0,0,0,.0167,1,0,0,0]);E.ink_body(...P.s,...P.w,...P.joint,...P.parent,...P.a,...P.m,...P.o,id?1:.9)}};step(0,120);const line=[];let W=0,reach=0;
  for(let q=0;q<=F_;q++){const f=q/F_*.98;step(f,3);const m=F('m'),o=F('o'),S=new Float32Array(vs.length*7);
   vs.forEach((v,i)=>{const p=[0,1,2].map(k=>pos[v*4+k]*2.048/32767),n=[0,1,2].map(k=>nrm[v*4+k]/127);for(let k=0;k<4;k++){const x=sw[v*4+k]/255;if(!x)continue;const a=mul(m,si[v*4+k]*12,p,1),c=mul(m,si[v*4+k]*12,n,0);for(let r=0;r<3;r++){S[i*7+r]+=a[r]*x;S[i*7+3+r]+=c[r]*x}}S[i*7+6]=si[v*4]});
   let worst=0,at='';for(const v of pts){const e=v*11,g=d.D[e+10];seenG.add(g);let p=[d.D[e],d.D[e+1],d.D[e+2]];
     const T=GUN3.G[gun].dual?(g===5?58:g===4?46:g===3?34:g===1?10:g===2?22:-1):(g===1?(o[8]===1?82:10):g===2?22:g===3?46:-1);if(g===1&&f>.2&&f<.62&&o[8]!==1&&o[6]!==1&&gun!==2)continue;if(T>=0)p=mul(o,T,p,1);const w=mul(o,94,p,1);
     let bd=9,bi=0;for(let i=0;i<S.length;i+=7){const x=w[0]-S[i],y=w[1]-S[i+1],z=w[2]-S[i+2],t=x*x+y*y+z*z;if(t<bd){bd=t;bi=i}}const dd=(w[0]-S[bi])*S[bi+3]+(w[1]-S[bi+1])*S[bi+4]+(w[2]-S[bi+2])*S[bi+5];if(dd<0&&bd<.04&&-dd>worst){worst=-dd;at='b'+S[bi+6]+'g'+g}}
   // how far the left hand is from what it holds
   const lw=mul(m,9*12,[J[27],J[28],J[29]],1),t=mul(o,94,[o[37],o[41],o[45]],1),r=Math.hypot(lw[0]-t[0],lw[1]-t[1],lw[2]-t[2]);reach=Math.max(reach,r);W=Math.max(W,worst);line.push((worst*1000).toFixed(0)+(worst>.02?at:''))}
  console.log(name,gun,GUN3.G[gun].name.padEnd(12),'worst',(W*1000).toFixed(0),'mm | hand off by at most',(reach*100).toFixed(0),'cm |',line.join(' '))}}
