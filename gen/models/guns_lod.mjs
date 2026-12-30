// Adds the simpler far-away versions of every gun to guns.pack, one moving part at a time. node gen/models/guns_lod.mjs
import fs from 'fs';import zlib from 'zlib';import {MeshoptSimplifier as S} from '../node/node_modules/meshoptimizer/index.js';await S.ready;
const f=new URL('../guns.pack',import.meta.url).pathname,b=zlib.gunzipSync(fs.readFileSync(f)),h=b.readUInt32LE(0),j=JSON.parse(b.subarray(4,4+h)),D=b.subarray(4+h);if(j.a['0b0']){console.log('done before');process.exit()}
const get=k=>{const [t,o,c]=j.a[k],T=globalThis[t];return new T(D.buffer.slice(D.byteOffset+o,D.byteOffset+o+c*T.BYTES_PER_ELEMENT))},chunks=[D];let at=D.length;
const put=(k,q)=>{const u=Buffer.from(Uint16Array.from(q).buffer),pad=(4-at%4)%4;chunks.push(Buffer.alloc(pad));at+=pad;j.a[k]=['Uint16Array',at,q.length];chunks.push(u);at+=u.length};
for(let g=0;g<6;g++){const p=get(g+'p'),n=get(g+'n'),P=Float32Array.from({length:p.length/4*3},(_,i)=>p[(i/3|0)*4+i%3]/3400),say=[];
 for(const [L,f0,e] of [['b',.36,.010],['c',.11,.045]])for(const r of [0,1]){const by=new Map,I=get(g+'i'+r);for(let i=0;i<I.length;i+=3){const k=n[I[i]*8+7]*32+n[I[i]*8+3];(by.get(k)||by.set(k,[]).get(k)).push(I[i],I[i+1],I[i+2])}
  // One material of one part at a time, so that colours never run into each other.
  const all=[];for(const [k,q0] of by){const u=Uint32Array.from(q0),want=Math.max(4,Math.floor(u.length/3*f0))*3;if(u.length<=want){all.push(...u);continue}let [q]=S.simplify(u,P,3,want,e);if(q.length>want*1.35)[q]=S.simplifySloppy(u,P,3,null,want,e*1.2);all.push(...q)}put(g+L+r,all);say.push(all.length/3)}
 console.log(j.g[g].tris,'->',say.join(' '))}
// Then the file itself: corners in the order they are used, differences instead of values, and no outline directions (the page works those out).
const get2=k=>{const [t,o,c]=j.a[k],T=globalThis[t],B=Buffer.concat(chunks);return new T(B.buffer.slice(B.byteOffset+o,B.byteOffset+o+c*T.BYTES_PER_ELEMENT))};
const out=[],a={};let to=0;const save=(k,T)=>{const u=Buffer.from(T.buffer,T.byteOffset,T.byteLength),pad=(4-to%4)%4;out.push(Buffer.alloc(pad));to+=pad;a[k]=[T.constructor.name,to,T.length];out.push(u);to+=u.length};
for(let g=0;g<6;g++){const p=get2(g+'p'),n=get2(g+'n'),N=p.length/4,at=new Int32Array(N).fill(-1),order=[];let top=0;for(const r of ['i0','i1','i2','i3','b0','b1','c0','c1']){const I=get2(g+r),q=new Uint16Array(I.length);for(let i=0;i<I.length;i++){let v=at[I[i]];if(v<0){at[I[i]]=top++;order.push(I[i]);q[i]=0}else q[i]=top-v}save(g+r,q)}
 const P=new Int16Array(top*4),Q=new Int8Array(top*5);for(let k=0;k<4;k++){let was=0;order.forEach((v,i)=>{const x=p[v*4+k];P[k*top+i]=x-was;was=x})}for(let k=0;k<5;k++){let was=0;order.forEach((v,i)=>{const x=n[v*8+[0,1,2,3,7][k]];Q[k*top+i]=x-was;was=x})}save(g+'p',P);save(g+'n',Q)}
let H=Buffer.from(JSON.stringify({a,g:j.g,plain:0}));H=Buffer.concat([H,Buffer.alloc((4-H.length%4)%4,32)]);const L=Buffer.alloc(4);L.writeUInt32LE(H.length);fs.writeFileSync(f,zlib.gzipSync(Buffer.concat([L,H,...out]),{level:9}));console.log(fs.statSync(f).size>>10,'KB');
