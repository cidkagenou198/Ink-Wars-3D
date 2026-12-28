// Plays matches with a scripted, average player against the bots. node gen/fair.mjs file.wasm new|old
import fs from 'fs';const [,,w,how]=process.argv,nx=208,ny=288,n=nx*ny,A=992*48;
const WEAK=process.argv[5]==='weak',MATE=(how||'3,3,2').split(',').map(Number);let ms=0,st=0;
const {instance}=await WebAssembly.instantiate(fs.readFileSync(w),{});const E=instance.exports;E.__wasm_call_ctors?.();const len={g:1900,s:16,inp:64,u:n,v:n,p:n,a:n,b:n,t:n,w:n,m:n,q:n,wa:A,wb:A},P={};for(const k in len)P[k]=[E.blood_alloc(len[k]*4,16)>>>0,len[k]];
const V=k=>new Float32Array(E.memory.buffer,...P[k]),args=s=>s.split(' ').flatMap(k=>P[k]);
const only=process.argv[6];for(const lv of only?[+only]:[1,2,3]){let win=0,pop=0,out=0,sh=0,ALL=0,N=+(process.argv[4]||12);for(let m=0;m<N;m++){E.ink_new(...args('g s u v p a b m q wa wb'),nx,ny,120,1234+m*777,0);const g=V('g'),I=V('inp');let S=m*99+7;const R=()=>(S=(S*16807)%2147483647)/2147483647;
 for(let k=0;k<8;k++)g[16+k*40+28]=k===0?[0,3][m%2]:k>3&&lv<3?[0,3,4][(k+m)%3]:[0,1,3,4,0,5,2,3][(k*3+m)%8];let tx=104,tz=144,yaw=0,pitch=-.2,ey=0,see=0;
 for(let i=0;i<7200;i++){const x=g[16],z=g[17];if(i%240===0||Math.hypot(tx-x,tz-z)<8){tx=12+R()*184;tz=12+R()*264}let foe=-1,d=1e9;for(const k of[4,5,6,7]){const o=16+k*40;if(g[o+8]>0)continue;const e=Math.hypot(g[o]-x,g[o+1]-z);if(e<d){d=e;foe=o}}if(i%30===0)ey=(R()-.5)*(WEAK?.62:.34);see=d<60?see+1:0;
  let gy=Math.atan2(tx-x,-(tz-z)),gp=-.22;const fight=see>(WEAK?50:25);if(fight){gy=Math.atan2(g[foe]-x,-(g[foe+1]-z))+ey;gp=Math.atan2(g[foe+19]-2.5,d)+ey*.3}let dy=Math.atan2(Math.sin(gy-yaw),Math.cos(gy-yaw));yaw+=Math.max(WEAK?-.035:-.06,Math.min(WEAK?.035:.06,dy));pitch+=Math.max(-.04,Math.min(.04,gp-pitch));
  const l=Math.hypot(tx-x,tz-z)||1;I[0]=(tx-x)/l*.8;I[1]=(tz-z)/l*.8;I[2]=yaw;I[3]=pitch;I[4]=i%60<(WEAK?30:42)?1:0;I[5]=0;I[6]=0;I[7]=0;for(let k=1;k<8;k++){I[k*8+7]=k>3?lv:MATE[lv-1];g[8+k]=k>3?lv:0}
  const t0=performance.now();E.ink_step(...args('g s inp u v p a b t w m q wa wb'),nx,ny);ms+=performance.now()-t0;st++}
 win+=g[1]>g[2];sh+=g[1]/(g[1]+g[2]);pop+=g[16+12];out+=g[16+29];for(let k=1;k<8;k++)ALL+=g[16+k*40+29]}
 console.log(WEAK?'weak':'average',how,['','Easy','Medium','Hard'][lv],`won ${win}/${N}, your share of the ink ${(sh/N*100).toFixed(0)}%, you popped ${(pop/N).toFixed(1)}, were popped ${(out/N).toFixed(1)} times a match; everyone:`,(ALL/N/7).toFixed(1),'step',(ms/st).toFixed(2),'ms')}
