import fs from 'fs';const c=fs.readFileSync('/tmp/guns_all.js','utf8');const {GUN3,tactical,mt}=new Function(c+';return{GUN3,tactical,mt}')();for(let i=8;i<14;i++)GUN3.build(i);
const {instance}=await WebAssembly.instantiate(fs.readFileSync(new URL('../ink.wasm',import.meta.url)),{});const E=instance.exports;E.__wasm_call_ctors?.();const P=E.blood_alloc(120*4,16)>>>0;
const V=()=>new Float32Array(E.memory.buffer,P,120);
for(let g=0;g<6;g++){let worst=0,wh='';for(let n=0;n<=400;n++){const f=n/400*.9999;E.ink_reload(P,120,g,f,.1);const o=V(),t=tactical(g+8,f,.1);const chk=(a,b,l)=>{const d=Math.abs(a-b);if(d>worst){worst=d;wh=l+' f='+f.toFixed(3)+' '+a.toFixed(3)+' vs '+b.toFixed(3)}};
 for(let k=0;k<3;k++){chk(o[k],t.off[k],'off'+k);chk(o[3+k],t.rot[k],'rot'+k)}chk(o[6],t.fill,'fill');chk(o[7],t.fill0,'fill0');chk(o[8],t.mag2?1:0,'mag2');
 const M=(at,m,l)=>{for(let r=0;r<3;r++)for(let q=0;q<4;q++)chk(o[at+r*4+q],m[q*4+r],l+r+q)};t.parts.forEach((m,k)=>{if((k===3&&(g!==1&&g!==4))||(k===4&&g!==4))return;M(10+k*12,m,'part'+k)});if(t.mag2)M(82,t.mag2,'mag2')}
 console.log(g,GUN3.G[g+8].name,'worst',worst.toFixed(4),wh)}
