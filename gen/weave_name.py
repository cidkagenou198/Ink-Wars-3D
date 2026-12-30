# Your name can be changed where players gather too, not only on the first screen. Everybody in the room sees it at once.
r('<label class="fld" for="nm" data-in="home" data-tab="play">','<label class="fld" for="nm" data-in="home code room over" data-tab="play">')
r("$('nm').onchange=()=>{","$('nm').oninput=()=>{slots='';if(Net.on&&Net.r)drawRoom();else if(at==='over')drawSlots()};$('nm').onchange=()=>{")
r("function begin(m){tab='play';","function begin(m){tab='play';if(m==='play'&&document.activeElement===$('nm')){$('nm').onchange();$('nm').blur()}")
# Every gun is everybody's from the start. Coins are for finishes; coins that went into guns come back.
i=s.index("const GUNS=[[");j=s.index("\n",i);line=s[i:j];cost=[0,150,400,0,200,300]
for c in(150,400,200,300):assert line.count(f"',{c}]")==1;line=line.replace(f"',{c}]","',0]")
s=s[:i]+line+s[j:]
r("let skin=0,wallet={v:4,","let skin=0,wallet={v:5,");r("wallet={v:4,c:Math.max(0,+w.c|0),g:w.v>=3?Math.max(0,Math.min(GIFT,+w.g|0)):0,","wallet={v:5,c:Math.max(0,+w.c|0),g:0,")
r("  if(!(w.v>=3))wallet.g=GUNS.reduce((a,x,i)=>a+(wallet.own.includes('g'+i)?0:x[2]),0)}}catch{}","  // Guns used to cost 1050 altogether, the same as the coins people were given for them. Whatever they paid on top is theirs again.\n  if(!(w.v>=5)){const paid=[0,150,400,0,200,300].reduce((a,c,i)=>a+(wallet.own.includes('g'+i)?c:0),0),gift=w.v>=3?1050-Math.max(0,Math.min(1050,+w.g|0)):0;wallet.c+=Math.max(0,paid-gift);wallet.own=wallet.own.filter(k=>k[0]!=='g');localStorage.ink3dWallet=JSON.stringify(wallet)}}}catch{}")
