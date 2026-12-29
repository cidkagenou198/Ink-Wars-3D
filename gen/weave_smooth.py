# A steady picture: hiccups while loading are not a slow graphics card, and being hit by a stream of ink is one thing, not fifty.
r("let auto=0,most3=3,making=null,topT=0;","let auto=0,most3=3,making=null,topT=0,casting=true,settle=0,rough=0,holdUp=1,upAt=-1e9,keptT=0,keptS=0;\n// The size that worked last time on this level, or a fair first guess.\nconst first=()=>{let v=0;try{v=+localStorage['ink3dScale'+lev]}catch{}return v>=.3&&v<=1?v:[0,.62,.58,.62][lev]},least=()=>Math.min([0,9e4,2.3e5,4.4e5][lev],cv.width*cv.height*.4);")
r("ceil=1;scale=Math.max(scale,.3);calmT=0;ema=16;$('gfxL')","ceil=1;holdUp=1;scale=first();calmT=0;ema=16;settle=performance.now()+900;$('gfxL')")
r("ready=true;making=null;ceil=1;calmT=0;ema=16;","ready=true;making=null;ceil=1;scale=first();calmT=0;ema=16;settle=performance.now()+900;")
r("""  if(dt>0){slow=wait?slow+dt:0;ema+=(dt-ema)*.1;calmT+=dt;
    if((slow>40||ema>22)&&calmT>250&&scale>.1&&fw*fh>6.5e4){ceil=Math.max(.1,scale*.95);scale*=.8;calmT=0;ema=16}
    else if(!wait&&ema<18.5&&calmT>(scale<.7?250:1500)&&scale*1.15<=ceil){scale*=1.15;calmT=0}
    adapt(dt);
    if(calmT>9000&&ceil<1){ceil=Math.min(1,ceil*1.2);calmT=0}}""","""  // One long frame is the browser busy with something else; only a run of them is the picture being too big.
  rough=dt>70?rough+1:0;
  if(casting||making||!ready||now<settle||dt>70&&rough<4){ema=16;slow=calmT=0}
  else if(dt>0){slow=wait?slow+dt:0;ema+=(dt-ema)*.08;calmT+=dt;
    if((slow>60||ema>23)&&calmT>450&&fw*fh>least()*1.02){if(now-upAt<4000)holdUp=Math.min(16,holdUp*2);ceil=scale*.97;scale=Math.max(scale*.85,scale*Math.sqrt(least()/(fw*fh)));calmT=0;ema=16}
    else if(!wait&&ema<18.5&&calmT>(scale<.7&&ceil===1?300:1500)&&scale*1.15<=ceil){scale*=1.15;calmT=0;upAt=now}
    else if(!wait&&ema<18.5&&calmT>6000*holdUp&&ceil<1){ceil=Math.min(1,ceil*1.2)}
    adapt(dt);
    if(now-keptT>5000&&calmT>2500){keptT=now;if(Math.abs(scale-keptS)>.03){keptS=scale;save('ink3dScale'+lev,Math.max(.3,Math.min(1,scale)).toFixed(3))}}}""")
r("setTimeout(()=>cast().catch(e=>console.error(e)),30)","setTimeout(()=>cast().catch(e=>console.error(e)).finally(()=>{casting=false;settle=performance.now()+900}),30)")
# being hit
r("if(s[3]>w[3]){buzz([60,40,120]);hurt=1;shake=1;play(30,4,3,{v:.75});visor()}","if(s[3]>w[3]){const q=now-hurtT;hurt=Math.min(1,Math.max(hurt,.55)+.15);shake=Math.max(shake,q>500?.8:.30);if(q>140||g[me+8]>0){hurtT=now;play(30,4,3,{v:q>500?.75:.5})}if(now-blotT>420){blotT=now;buzz([60,40,120]);visor()}}")
r("function visor(){const v=$('visor');if(v.childElementCount>14)return;","let hurtT=-1e9,blotT=-1e9,landT=-1e9;function visor(){const v=$('visor');if(v.childElementCount>5)return;")
r("if(q++<3)play(30,body?4:","if(q++<3&&(k===2||now-landT>45||now<landT))landT=now,play(30,body?4:")
