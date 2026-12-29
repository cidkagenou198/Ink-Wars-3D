# Loose boxes, cloth flags, and both of them over the net.
r("i<8?0:i<10?1:2","i<4?0:i<6?1:i<10?2:3")
r("B1[who].z>1.5?vec3(.86,.44,.04):vec3(.06,.40,.40); } }","B1[who].z>2.5?vec3(.40,.16,.62):B1[who].z>1.5?vec3(.86,.44,.04):vec3(.06,.40,.40); } }")
r("vec3 z=B1[who].z>1.5?vec3(.86,.44,.04):vec3(.06,.40,.40);","vec3 z=B1[who].z>2.5?vec3(.40,.16,.62):B1[who].z>1.5?vec3(.86,.44,.04):vec3(.06,.40,.40);")
r("wo:AW*AH*2,d:5480}","wo:AW*AH*2,d:5480,f:4040,fo:5040}")
r("const start=t=>E.ink_new(","const start=t=>{E.ink_hang(...P.f);return E.ink_new(")
r("(Math.random()*4e9)>>>0,Net.on?Net.seat:0);","(Math.random()*4e9)>>>0,Net.on?Net.seat:0)};")
r("E.ink_splash(...args('d g u v a b q wa wb'),nx,ny)};","E.ink_wave(...args('f g d'));E.ink_splash(...args('d g u v a b q wa wb'),nx,ny)};")
r('<script id="blobv" type="x-shader">','''<script id="flagv" type="x-shader">#version 300 es
precision highp float; layout(location=0) in vec3 P; layout(location=1) in vec3 N; layout(location=2) in vec4 W; uniform vec3 eye, cx, cy, cz; uniform vec2 lens; out vec3 p, n; out vec4 w;
void main(){ p=P; n=N; w=W; vec3 q=P-eye; float z=dot(q,cz); gl_Position=vec4(dot(q,cx)*lens.x,dot(q,cy)*lens.y,z*(900.5/899.5)-900./899.5,z); }
</script>
<script id="flagf" type="x-shader">#version 300 es
precision highp float; in vec3 p, n; in vec4 w; uniform vec3 eye, L, SUN, SKY, HAZE; uniform float home, mid; out vec4 O;
void main(){
  vec3 to=normalize(eye-p), m=normalize(n), c; if(dot(m,to)<0.) m=-m; float wet=0., thru=0.;
  if(w.z<-.5) c=vec3(.10,.09,.11);
  else {
    bool mine=(p.z>mid)==(home>0.); vec3 own=mine?vec3(1.,.105,.004):vec3(.010,.040,.70); vec2 u=w.zw;
    // A drop on a slanted white band.
    float band=smoothstep(.012,-.012,abs(u.x-.50+(u.y-.5)*.22)-.21), y=u.y-.52, d=length(vec2((u.x-.5)*1.62,max(y,-.02)))-.19*smoothstep(-.42,.0,y);
    c=mix(own,vec3(.86,.83,.78),band); c=mix(c,own*.85,smoothstep(.012,-.012,d)*step(-.40,y));
    c*=.94+.06*sin(u.x*620.)*sin(u.y*420.); float q=w.x+w.y; wet=smoothstep(.12,.45,q); vec3 ink=mix(vec3(.010,.040,.70),vec3(1.,.105,.004),smoothstep(.3,.7,w.x/(q+1e-4)));
    c=mix(c,ink*mix(1.05,.6,smoothstep(.4,1.5,q)),wet); thru=.55*(1.-.7*wet);
  }
  float nl=dot(m,L), f=max(nl,0.)+thru*max(-nl,0.); vec3 k=c*(SKY*(.62+.38*m.y)+vec3(.24,.17,.12)*(.75-.5*m.y)+SUN*f), r=reflect(-to,m);
  k+=wet*(SUN*.7*pow(max(dot(r,L),0.),60.)+SKY*.25*smoothstep(.0,.8,r.y)); k=mix(k,HAZE,1.-exp(-length(eye-p)*.0011));
  k=k*(1.+k*.10)/(1.+k*.34); O=vec4(pow(max(k,0.),vec3(1./2.2)),1.);
}
</script>
<script id="blobv" type="x-shader">''')
r("jobs.push([p,b]);pb=p}","jobs.push([p,b]);pb=p}{const p=gl.createProgram(),b=sh(gl.FRAGMENT_SHADER,$('flagf').textContent.trim());gl.attachShader(p,sh(gl.VERTEX_SHADER,$('flagv').textContent.trim()));gl.attachShader(p,b);gl.linkProgram(p);jobs.push([p,b]);pg=p}")
r("bva=gl.createVertexArray();","flagsGL();bva=gl.createVertexArray();")
r("let pm,lm,mt_,mf,mw=0,mh=0,pb,lb,bva,bbo;","let pg,lg,gva,gbo;const FLAG=[];for(let n=0;n<4;n++)for(let y=0;y<8;y++)for(let x=0;x<13;x++){const a=n*126+y*14+x;FLAG.push(a,a+1,a+14,a+1,a+15,a+14)}\nconst POLES=[];for(const [x,z] of [[83,237],[125,237],[83,51],[125,51]]){const b=504+POLES.length/10;for(let i=0;i<4;i++)for(const y of [7.9,32.2]){const s=i===0||i===3?-1:1,t=i<2?-1:1;POLES.push(x-.28+s*.24,y,z+t*.24,s*.7,0,t*.7,0,0,-1,0)}for(let i=0;i<4;i++){const a=b+i*2,c=b+(i+1)%4*2;FLAG.push(a,c,a+1,c,c+1,a+1)}}\nlet pm,lm,mt_,mf,mw=0,mh=0,pb,lb,bva,bbo;")
r("// Every shot is a head with smaller lumps","""function flagsGL(){lg=Object.fromEntries('eye cx cy cz lens home mid L SUN SKY HAZE'.split(' ').map(x=>[x,gl.getUniformLocation(pg,x)]));gva=gl.createVertexArray();gl.bindVertexArray(gva);gbo=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,gbo);gl.bufferData(gl.ARRAY_BUFFER,20160+POLES.length*4,gl.DYNAMIC_DRAW);gl.bufferSubData(gl.ARRAY_BUFFER,20160,new Float32Array(POLES));for(const [i,n,o] of [[0,3,0],[1,3,12],[2,4,24]]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,40,o)}const e=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,e);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(FLAG),gl.STATIC_DRAW);gl.bindVertexArray(null)}
function flags(x,y,z,cx,cy,cz,tan,home){E.ink_flags(...args('f fo'));gl.useProgram(pg);lit(lg);gl.uniform3fv(lg.L,SUNL);gl.uniform3f(lg.eye,x,y,z);gl.uniform3fv(lg.cx,cx);gl.uniform3fv(lg.cy,cy);gl.uniform3fv(lg.cz,cz);gl.uniform2f(lg.lens,fh/(fw*tan),1/tan);gl.uniform1f(lg.home,home);gl.uniform1f(lg.mid,ny/2);
  gl.bindVertexArray(gva);gl.bindBuffer(gl.ARRAY_BUFFER,gbo);gl.bufferSubData(gl.ARRAY_BUFFER,0,view('fo'));gl.depthFunc(gl.LESS);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);gl.drawElements(gl.TRIANGLES,FLAG.length,gl.UNSIGNED_SHORT,0);gl.depthFunc(gl.ALWAYS)}
// Every shot is a head with smaller lumps""")
r("blobs(g,ex,now,x,y,z,cx,cy,cz,tan);gl.disable","flags(x,y,z,cx,cy,cz,tan,home);blobs(g,ex,now,x,y,z,cx,cy,cz,tan);gl.disable")
# the host says where the loose boxes are; the others steer theirs there
r("s.f=Net.floor;s.fn=Math.floor(Net.c/20)}","s.f=Net.floor;s.fn=Math.floor(Net.c/20);s.b=[0,1,2,3].flatMap(i=>[R2(g[CR+(10+i)*5]),R2(g[CR+(10+i)*5+1]),R3(g[1864+i*2]),R3(g[1865+i*2])])}")
r("  const h=Net.r.host;if(!h.me&&h.d?.mi===Net.cur&&h.d.f&&","""  {const h=Net.r.host;if(!h.me&&h.d?.mi===Net.cur&&Array.isArray(h.d.b)&&h.d.b.length===16){const b=h.d.b,late=Math.min(10,(performance.now()-(Net.seen.get(h.id)?.at||0))/16.7),fresh=Net.boxC!==h.d.c;Net.boxC=h.d.c;
    for(let i=0;i<4;i++){const c=CR+(10+i)*5,w=g[c+2]-g[c],l=g[c+3]-g[c+1],vx=num(b[i*4+2],-1.6,1.6),vz=num(b[i*4+3],-1.6,1.6),x=num(b[i*4]+vx*late,1.2,nx-1.2-w),z=num(b[i*4+1]+vz*late,1.2,ny-1.2-l),far=Math.hypot(x-g[c],z-g[c+1]),k=far>14?1:.12;
      g[c]+=(x-g[c])*k;g[c+1]+=(z-g[c+1])*k;g[c+2]=g[c]+w;g[c+3]=g[c+1]+l;if(fresh){g[1864+i*2]+=(vx-g[1864+i*2])*.5;g[1865+i*2]+=(vz-g[1865+i*2])*.5}}}}
  const h=Net.r.host;if(!h.me&&h.d?.mi===Net.cur&&h.d.f&&""")
# pop counts: when the host's list has stood still a moment and mine differs, his is right
r("if(m.ph===2)finish();else{const g=view('g');","if(m.ph===2)finish();else{const g=view('g');{const k=m.st.join(),n=performance.now();if(k!==Net.stK){Net.stK=k;Net.stT=n}else if(n-Net.stT>1500&&k!==tally.join())m.st.forEach((x,i)=>{tally[i]=x;if(i%2===0)g[PL+(i/2^Net.seat)*PS+12]=x})}")
