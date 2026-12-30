# The guns of the Blender pack, their three finishes, and the moving parts that Blood works out (src/motion.blood).
r("@@CANNJS@@\n","@@CANNJS@@\n@@ARSJS@@\n")
r('<script id="cann" type="application/octet-stream">@@CANN@@</script>','<script id="cann" type="application/octet-stream">@@CANN@@</script>\n<script id="gunp" type="application/octet-stream">@@GUNP@@</script>')
r("FORGE=foundry(gl,coarse?512:768)","FORGE=foundry(gl,coarse?512:768);YARS=arsenal(gl)")
r("SHOW=null,FORGE=null;","SHOW=null,FORGE=null,ARS=null,YARS=null;")
r("if(hg){ARM=armory(hg);","if(hg){ARM=armory(hg);ARS=arsenal(hg);")
r("await setupGL();begin('menu');","await Promise.all([setupGL(),unpackGuns()]);for(let i=0;i<GUNS.length;i++)ARM?.hands(i,hero?1:2);rack();begin('menu');")
r("const pic=(i,k=skin)=>ARM?","const pic=(i,k=skin)=>ARM&&GUNP?")
r("if(YARD)for(let i=0;i<7;i++){YARD.mesh(i);await wait(0)}if(FORGE)try","if(YARS)for(let i=0;i<6;i++){YARS.mesh(i);await wait(0)}if(FORGE)try")
# --- finishes in the shop
i=s.index("const SKINS=[");j=s.index("\n",i)
s=s[:i]+"const SKINS=[['Original',0,'Dark steel, brass and violet ink'],['Undertow',120,'Deep sea teal with copper trim'],['Hot Wax',180,'Red and cream, like an old record']];"+s[j:]
r("let skin=0,wallet={v:3,","let skin=0,wallet={v:4,");r("wallet={v:3,c:Math.max(0,+w.c|0),g:w.v===3?","wallet={v:4,c:Math.max(0,+w.c|0),g:w.v>=3?")
r("  if(!(w.v>=3))wallet.g=","  // The four old paints made way for the finishes: their coins come back too.\n  if(!(w.v>=4)){const old={s1:60,s2:90,s3:90,s4:200};let back=0;for(const k of new Set(wallet.own))back+=old[k]||0;wallet.c+=back;wallet.own=wallet.own.filter(k=>!old[k]);localStorage.removeItem('ink3dSkin');if(w.v)localStorage.ink3dWallet=JSON.stringify({...wallet,v:4})}\n  if(!(w.v>=3))wallet.g=")
r("SKINS.map(([a,c],i)=>row('s'+i,pic(gun,i),a,c?'Recolours every gun you own':'The one you start with',c,i===skin))","SKINS.map(([a,c,b],i)=>row('s'+i,pic(gun,i),a,b+(c?'. For every gun you own':''),c,i===skin))")
# --- one weapon's memory in Blood, and what comes back
r("function holdGun(g,basis,sway,now){","""const gearOf=()=>({s:room(300),w:room(20),o:room(540)}),bits=(p,a,n)=>new Float32Array(E.memory.buffer,p[0]+a*4,n);
let gearMs=0,physics=2,shotR=0,shotL=0,holdT=0,yaw0=0,nod0=0,mineG=null,showG=null,tableG=null,skyG=[0,1,0],sumMs=0;
// What one gun does this moment. w: see M_ in motion.blood. rigO: the reload rig that goes with it.
function gear(G,rigO,w){bits(G.w,0,20).set(w);const t=performance.now();E.ink_weapon(...G.s,...G.w,...rigO,...G.o);sumMs+=performance.now()-t;return bits(G.o,0,540)}
// Never more than half a millisecond of this in one picture: chains and hoses go first, then other people's springs.
function thrift(){gearMs+=(sumMs-gearMs)*.03;sumMs=0;if(gearMs>.5&&physics>0){physics--;gearMs=.2}}
const parts3=v=>({q:v.subarray(16,220),q2:v.subarray(220,424),str:v.subarray(424,520),glow:v.subarray(520,537)}),fold=a=>Math.atan2(Math.sin(a),Math.cos(a));
function holdGun(g,basis,sway,now){""")
i=s.index("  if(drawn!==gun){drawn=gun;swapT=1}");j=s.index("/* ---- The other players, and your own in the lobby ---- */")
s=s[:i]+"""  const dt=Math.min(.25,Math.max(0,(now-holdT)/1000));holdT=now;const me=PL,L=g[me+31],f=L>0?1-L/LOADS[gun]:0,ink=g[me+6],[cx,cy,cz]=basis,rate=dt>0?1/Math.max(dt,.004):0,c=Math.cos(yaw),n=Math.sin(yaw),vx=g[me+2]/.62,vz=g[me+3]/.62;
  rigP||=room(RIGN);mineG||=gearOf();const v=gear(mineG,rigP,[dt,gun,shotR,shotL,Math.max(-12,Math.min(12,fold(yaw-yaw0)*rate)),Math.max(-12,Math.min(12,(pitch-nod0)*rate)),vx*n-vz*c,vx*c+vz*n,g[me+20],g[me+20]?1:0,ads,f,lev===1&&physics<2?1:physics||1,...skyG,calm?.2:1,7,ink,1]);yaw0=yaw;nod0=pitch;shotR=shotL=0;
  const i=v[10],o=unrig(new Float32Array(E.memory.buffer,rigP[0],RIGN)),V=HOLD3[i],as=innerWidth/innerHeight,tall=as<1,q=tall?.35:.95,k=calm?.35:1,to=v=>[v[0]*cx[0]+v[1]*cx[1]+v[2]*cx[2],v[0]*cy[0]+v[1]*cy[1]+v[2]*cy[2],-(v[0]*cz[0]+v[1]*cz[1]+v[2]*cz[2])];
  const M=mm(mt(V[0]*q+o.off[0]*(tall?.6:1)+v[0],V[1]+.22+o.off[1]+(tall?.45:0)+v[1],V[2]-(tall?2.6:0)+o.off[2]+v[2]),mm(mr(1,Math.PI/2+.10+o.rot[1]*k+v[4]),mm(mr(2,.045+o.rot[2]*k+v[5]),mm(mr(0,o.rot[0]*k+v[3]),mm(mt(0,0,0,V[3]),o.frame)))));
  skyG=unit(spin(M,to([0,1,0])));const up=unit(sum3(skyG,[v[8],0,v[9]]));
  const O={who:hero?1:2,VP:mp(Math.max(.5,Math.min(.72,.5/as)),as,.4,90),M,eye:[0,0,0],nt:night?1:0,L:to(SUNL),U:to([0,1,0]),fill:f?o.fill:ink,fill0:f?o.fill0:ink,tilt:up,parts:o.parts,elbowL:joint(o.frame,[-6.8,-6.2,-4.2]),elbowR:joint(o.frame,[-7.2,-5.2,2.2]),hands:true,only:true,line:.04,hot:burstFx,finish:skin,blue:false,fresh:o.mag2&&bits(rigP,82,12),fine:lev===1?0:1,...parts3(v)};
  hg.viewport(0,0,g3.width,g3.height);ARM.draw(i,O);ARS.draw(i,O)}
"""+s[j:]
r("let slosh=[0,0],sv=[0,0],drawn=-1,swapT=0;\n","")
r("gunNow:()=>[gun,swapT,kick,slosh,sv,turnX,stride]","gunNow:()=>[gun,kick,turnX,stride],kicks:()=>mineG?[...bits(mineG.o,6,2)]:[0,0],trigger:v=>{fire=v},gears:()=>({ms:gearMs,physics,view:mineG&&[...bits(mineG.o,0,12)],state:mineG&&[...bits(mineG.s,0,96)]}),level:v=>{physics=v},fired:(a,b)=>{shotR=a;shotL=b},gearOf,gear")
# --- a shot
r("kick=Math.min(1,kick+[.45,1,1,.35,.12,1][gun]);if(gun===4){if(g[me+21]>0)kL=kR=1;else if(g[me+33]>.5)kL=1;else kR=1}","kick=Math.min(1,kick+[.45,1,1,.35,.12,1][gun]);if(gun===4){if(g[me+21]>0)shotL=shotR=1;else if(g[me+33]>.5)shotL=1;else shotR=1}else shotR=1;") if "kick+[.45,1,1,.35,.12,1][gun]);if(gun===4){if(g[me+21]>0)kL=kR=1;else if(g[me+33]>.5)kL=1;else kR=1}if" not in s else r("if(gun===4){if(g[me+21]>0)kL=kR=1;else if(g[me+33]>.5)kL=1;else kR=1}if","if(gun===4&&g[me+21]>0)shotL=shotR=1;else if(gun===4&&g[me+33]>.5)shotL=1;else shotR=1;if")
r("kick:(l,q)=>{if(l)kL=1;else kR=1}","kick:(l,q)=>{if(l)shotL=1;else shotR=1}") if "kick:(l,q)=>{if(l)kL=1;else kR=1}" in s else None
r("kicks:()=>[kL,kR],","") if "kicks:()=>[kL,kR]," in s else None
# --- the camera's own kick and step no longer depend on how many pictures a second there are
r("function draw(ex,now){\n","function draw(ex,now){\n  const T60=Math.min(6,Math.max(0,(now-drawT)*.06));drawT=now;\n") ; r("let kick=0,","let drawT=0,kick=0,")
r("stride+=v*.02;","stride+=v*.02*T60;");r("shake*=.88;\n","shake*=Math.pow(.88,T60);\n");r("kick*=.78;kL*=.80;kR*=.80;","kick*=Math.pow(.78,T60);thrift();");r("turnX*=.8;turnY*=.8;","turnX*=Math.pow(.8,T60);turnY*=Math.pow(.8,T60);")
r("ceil=1,kL=0,kR=0,","ceil=1,") if "ceil=1,kL=0,kR=0," in s else r("LH=0,kL=0,kR=0,","LH=0,")
# --- the others
i=s.index("  if(YARD)for(const p of list){if(p.pop>.35");j=s.index("  // The ink cannons: foot, turntable, barrel.")
s=s[:i]+"""  // Their guns: the nearest have moving parts too, and with High graphics the two closest have swinging chains and hoses.
  if(YARS&&GUNP)list.forEach((p,n)=>{if(p.pop>.35||g[p.o+32]>0)return;const G=p.b.G||=gearOf(),o=p.b.v('o'),R=unrig(o),M=mm(mt(p.px,p.py,p.pz,5.6),at4(o,94)),lv=p.w[7]?null:g[p.o+6],a=p.w[4],sky=unit(spin(M,[0,1,0])),dy=p.w[11]>0?fold(a-(p.b.yaw0??a))/Math.max(p.w[11],.008):0,near=p.gone?0:physics<1||lev===1?0:p.far<(rich?45:26)&&n<(rich?5:2)?rich&&n<2&&physics>1?2:1:0,sn=Math.sin(p.w[2]),cs=Math.cos(p.w[2]),hand=p.w[13];
    const y1=p.w[2],wy=p.w[11]>0?Math.max(-8,Math.min(8,fold(y1-(p.b.yaw1??y1))/Math.max(p.w[11],.008))):0;if(p.w[11]>0)p.b.yaw1=y1;
    const v=gear(G,p.b.P.o,[p.w[11],p.i,p.w[10]&&(p.i!==4||hand!==1)?1:0,p.w[10]&&p.i===4&&hand>.5?1:0,wy,0,(p.w[0]*sn-p.w[1]*cs)/.62,(p.w[0]*cs+p.w[1]*sn)/.62,p.w[5],p.w[4],p.w[16],p.w[7],near,...sky,calm?.2:1,3,0,0]);
    YARS.draw(p.i,{lod:p.far>(rich?90:lev===1?34:52)?2:p.far>(rich?34:lev===1?0:17)?1:0,VP,M,nt:night?1:0,eye:[x,y,z],L:SUNL,U:[0,1,0],blue:p.k>3,finish:finishOf(p.k),fill:lv??R.fill,fill0:lv??R.fill0,tilt:near>1?unit(sum3(sky,[v[8],0,v[9]])):sky,fresh:R.mag2&&bits(p.b.P.o,82,12),hot:g[p.o+21]>0?1:0,far:[W,H],Z:dbuf,fine:rich?1:0,...parts3(v)})});
"""+s[j:]
s=s.replace(",dy=p.w[11]>0?fold(a-(p.b.yaw0??a))/Math.max(p.w[11],.008):0","").replace("lv=p.w[7]?null:g[p.o+6],a=p.w[4],sky","lv=p.w[7]?null:g[p.o+6],sky")
r("const bodyOf=(k,id)=>","const finishOf=k=>{if(!k)return skin;const d=Net.on&&Net.r?.seats[k^Net.seat]?.d;return d?num(d.sk,0,2)|0:Net.on?0:[0,1,2,0,2,0,1,2][k]};\nconst bodyOf=(k,id)=>")
r("s.ch=hero;","s.ch=hero;s.sk=skin;")
# --- lobby and shop
i=s.index("  ARM.draw(gun,{VP,M,eye:[0,.95,D]");j=s.index("SHOW.draw(b,q,1);hg.disable(hg.SCISSOR_TEST)}",i)
s=s[:i]+"""  const sky=unit(spin(M,[0,1,0])),v=gear(showG||=gearOf(),b.P.o,[dt,gun,0,0,(held3===null?spinV:spinV*1.5)*-60,0,0,0,0,0,0,showOff,2,...sky,calm?.2:1,2,.8,0]);
  ARS.draw(gun,{VP,M,eye:[0,.95,D],L,U:[0,1,0],finish:skin,blue:null,fill:showOff?R.fill:.8,fill0:showOff?R.fill0:.8,tilt:unit(sum3(sky,[v[8],0,v[9]])),fresh:R.mag2&&bits(b.P.o,82,12),...parts3(v)});"""+s[j:]
r("const [i,k]=onShow(),m=ARM.mesh(i),","if(!GUNP)return;const [i,k]=onShow(),m=ARS.mesh(i),");r("  const m=ARM.mesh(i),as=W/H","  const m=ARS.mesh(i),as=W/H")
i=s.index("  ARM.draw(i,{hands:false,VP:mp(t,as,1,60)");j=s.index("hg.disable(hg.SCISSOR_TEST)}",i)
s=s[:i]+"""  // On the stand it fires a dry shot now and then, so that its parts can be seen at work.
  const dt=Math.min(.05,Math.max(0,(now-tableT)/1000)),beat=!calm&&now%2600<now-tableT?1:0;tableT=now;tableR||=room(RIGN);const sky=unit(spin(M,[0,1,0])),v=gear(tableG||=gearOf(),tableR,[dt,i,beat,beat,Math.max(-9,Math.min(9,-60*spinV)),0,0,0,0,0,0,0,2,...sky,calm?.2:1,0,.66,1]),B=mm(M,mt(-v[2]*.6,0,0));
  ARS.draw(v[10],{VP:mp(t,as,1,60),M:B,eye:[0,0,0],L:unit([-.45,.75,.5]),U:[0,1,0],finish:k,blue:null,fill:.66,tilt:unit(sum3(sky,[v[8],0,v[9]])),line:.055,one:1,...parts3(v)});"""+s[j:]
r("let peek=null,turnY3=.6,","let tableT=0,tableR=null,peek=null,turnY3=.6,")
i=s.index("  ARM.draw(i,{VP:mp(Math.max(3.3,");j=s.index("\n",i)
s=s[:i]+"  ARS.draw(i,{VP:mp(Math.max(3.3,long*1.02/as)/30,as,1,60),M,eye:[0,0,0],L:unit([-.4,.75,.55]),U:[0,1,0],finish:k,blue:null,fill:.66,tilt:unit(spin(M,[0,1,0])),line:.085,one:1});"+s[j:]
r("const QN=['Auto','Light','Medium','High'];","const QN=['Auto','Low','Medium','High'];");s=s.replace("<span>Light</span>","<span>Low</span>")
r("bench:()=>({SHOW,ARM,","bench:()=>({SHOW,ARM,ARS,")
