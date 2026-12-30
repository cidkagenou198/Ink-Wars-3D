# Soft motion (src/soft.blood): on or off, how much, and only close by.
r('<div class="row"><button id="snd" aria-pressed="true">Sound on</button>','<label class="lab" id="softL" for="soft">Soft motion, 65%<input type="range" id="soft" min="0" max="100" step="5" value="65"></label><div class="row"><button id="softB" aria-pressed="true">Soft motion on</button></div><div class="row"><button id="snd" aria-pressed="true">Sound on</button>')
r("#quit,#snd,#mus{","#quit,#snd,#mus,#softB{")
r("$('mus').onclick=","""let softOn=!calm,softBy=.65;const softSay=()=>{const off=!softOn||lev===1;$('softB').textContent=softOn?'Soft motion on':'Soft motion off';$('softB').setAttribute('aria-pressed',softOn);$('softL').firstChild.data='Soft motion, '+Math.round(softBy*100)+'%'+(softOn&&lev===1?' (off with Low graphics)':'');$('soft').disabled=!softOn};
$('softB').onclick=()=>{softOn=!softOn;save('ink3dSoftOn',softOn?1:0);softSay()};$('soft').oninput=()=>{softBy=+$('soft').value/100;save('ink3dSoft',$('soft').value);softSay()};
$('mus').onclick=""")
r("if(s.ink3dName)$('nm')","if(s.ink3dSoftOn)softOn=s.ink3dSoftOn==='1';if(s.ink3dSoft>=0&&s.ink3dSoft<=100){softBy=s.ink3dSoft/100;$('soft').value=s.ink3dSoft}softSay();if(s.ink3dName)$('nm')")
# near players only, never with Low graphics; coming back into view starts from rest
r("gl.depthMask(true);gl.clear(gl.DEPTH_BUFFER_BIT);\n  list.forEach((p,i)=>{","gl.depthMask(true);gl.clear(gl.DEPTH_BUFFER_BIT);\n  list.forEach((p,i)=>{\n    {const on=softOn&&lev>1&&!p.gone&&!p.b.id&&p.far<(rich?48:28)&&i<(rich?6:3);p.w[17]=p.py/5.6;p.w[18]=on?softBy:0;p.w[19]=on&&p.b.softWas&&p.b.softAt===crewN-1?0:1;p.b.softWas=on;p.b.softAt=crewN}")
r("bodyT++;list.sort(","bodyT++;crewN++;list.sort(");r("let bodyT=0,","let crewN=0,bodyT=0,")
r("showOff>0||peer?0:1,peer],true);","showOff>0||peer?0:1,peer,0,softOn&&lev>1?softBy:0,0],true);")
r("stats:()=>({","soft:(on,by)=>{if(on!==undefined){softOn=on;softBy=by;softSay()}return[softOn,softBy]},stats:()=>({")
