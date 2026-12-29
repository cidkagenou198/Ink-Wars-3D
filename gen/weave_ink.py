# Liquid in the air: shots and splash drops as stretched, wobbling blobs drawn with the graphics card's own triangles.
r("wa:AW*AH,wb:AW*AH,out:n*4,wo:AW*AH*2}","wa:AW*AH,wb:AW*AH,out:n*4,wo:AW*AH*2,d:5480}")
r("const step=()=>E.ink_step(...args('g s inp u v p a b t w m q wa wb'),nx,ny);","const step=()=>{E.ink_step(...args('g s inp u v p a b t w m q wa wb'),nx,ny);E.ink_splash(...args('d g u v a b q wa wb'),nx,ny)};")
# the big program no longer looks for flying ink at every pixel, only in its mirrors
r("  for(int i=0;i<cnt;i++){ float r=abs(K[i].w); t=sph(","  int air_=full?0:cnt; for(int i=0;i<air_;i++){ float r=abs(K[i].w); t=sph(")
r("g[o+7]>1.5?-1:1","g[o+7]>3.5?-1:1")
r('<script id="post" type="x-shader">','''<script id="blobv" type="x-shader">#version 300 es
precision highp float; layout(location=0) in vec4 P; layout(location=1) in vec4 V; uniform vec3 eye, cx, cy, cz; uniform vec2 lens; uniform float ex; out vec2 q; out vec3 ax, ay, to; flat out vec2 kind;
void main(){
  float r=abs(P.w), s=length(V.xyz); vec3 p=P.xyz+V.xyz*ex; to=normalize(eye-p); q=vec2(gl_VertexID&1,gl_VertexID>>1)*2.4-1.2;
  // Long along its flight as the eye sees it, thin across, the same volume.
  vec3 f=V.xyz-to*dot(V.xyz,to); float l=length(f); ax=l>.02?f/l:cy; ay=normalize(cross(to,ax)); float w=1.+min(1.5,l*.62); kind=vec2(P.w<0.?1.:0.,V.w);
  p+=ax*q.x*r*w+ay*q.y*r/sqrt(w)*1.05; p-=eye; float z=dot(p,cz); gl_Position=r<.001?vec4(2.,2.,2.,1.):vec4(dot(p,cx)*lens.x,dot(p,cy)*lens.y,z*(900.5/899.5)-900./899.5,z);
}
</script>
<script id="blobf" type="x-shader">#version 300 es
precision highp float; in vec2 q; in vec3 ax, ay, to; flat in vec2 kind; uniform vec3 L, SUN, SKY, HAZE; uniform float time; out vec4 O;
void main(){
  // A round head, a thinner tail, and a skin that never stops wobbling.
  float h=kind.y*6.283, a=atan(q.y,q.x); vec2 p=vec2(q.x,q.y*(1.+.38*smoothstep(.3,-1.,q.x))); float edge=1.+.075*sin(a*3.+time*17.+h)+.05*sin(a*5.-time*23.+h*2.), r=length(p)/edge; if(r>1.) discard;
  vec3 n=normalize(ax*p.x+ay*p.y+to*sqrt(max(1.-r*r,.0))+ (ax*sin(p.y*5.+time*19.+h)+ay*sin(p.x*6.-time*15.+h))*.10);
  vec3 c=kind.x>.5?vec3(.010,.040,.70):vec3(1.,.105,.004), d=-to, m=reflect(d,n); float nl=max(dot(n,L),0.), fr=.05+.6*pow(1.-max(dot(to,n),0.),4.);
  vec3 k=c*(SKY*(.62+.38*n.y)+vec3(.24,.17,.12)*(.75-.5*n.y)+SUN*(nl*.85+.22*pow(max(dot(d,L),0.),2.)));
  k=mix(k,m.y>.1?mix(HAZE,SKY*1.5,min(1.,m.y*1.6)):HAZE*.35,fr)+SUN*1.6*pow(max(dot(m,L),0.),90.);
  k=k*(1.+k*.10)/(1.+k*.34); O=vec4(pow(max(k,0.),vec3(1./2.2)),1.);
}
</script>
<script id="post" type="x-shader">''')
r("po=mk('post');","po=mk('post');{const p=gl.createProgram(),b=sh(gl.FRAGMENT_SHADER,$('blobf').textContent.trim());gl.attachShader(p,sh(gl.VERTEX_SHADER,$('blobv').textContent.trim()));gl.attachShader(p,b);gl.linkProgram(p);jobs.push([p,b]);pb=p}")
r("lo2=look(po,'T px full fx glow');","lo2=look(po,'T px full fx glow');lb=look(pb,'eye cx cy cz lens ex L SUN SKY HAZE time');bva=gl.createVertexArray();gl.bindVertexArray(bva);bbo=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bbo);gl.bufferData(gl.ARRAY_BUFFER,blob.byteLength,gl.DYNAMIC_DRAW);for(const i of [0,1]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,4,gl.FLOAT,false,32,i*16);gl.vertexAttribDivisor(i,1)}")
r("let camUp=0,","let pb,lb,bva,bbo;const blob=new Float32Array(8*(96*3+420));\nlet camUp=0,")
r("function draw(ex,now){\n","""// Every shot is a head with smaller lumps trailing after it; splash drops are single.
function blobs(g,ex,now,x,y,z,cx,cy,cz,tan){let n=0;const put=(a,b,c,r,u,v,w,k)=>{blob.set([a,b,c,r,u,v,w,k],n*8);n++},t=now*.02;
  for(let i=0;i<96;i++){const o=SH+i*8,r=g[o+6];if(!(r>0))continue;const s=g[o+7]>3.5?-1:1,k=i*.37%1,[a,b,c,u,v,w]=g.subarray(o,o+6);put(a,b,c,r*s,u,v,w,k);if(lev<2)continue;const e=Math.min(1.6,1.5*r/(Math.hypot(u,v,w)+.01)+.25);
    for(let j=1;j<3;j++){const h=t+i*2.1+j*2.6;put(a-u*e*j*.8+Math.sin(h)*r*.35,b-v*e*j*.8+Math.cos(h*1.3)*r*.35-j*j*.04*r,c-w*e*j*.8+Math.sin(h*.7+1)*r*.35,r*s*(j===1?.52:.30),u,v,w,(k+j*.3)%1)}}
  const d=view('d');for(let i=0;i<420;i++){const o=8+i*8;if(d[o+6]>0)put(d[o],d[o+1],d[o+2],d[o+6]*d[o+7],d[o+3],d[o+4],d[o+5],i*.61%1)}
  if(!n)return;gl.useProgram(pb);lit(lb);gl.uniform3fv(lb.L,SUNL);gl.uniform3f(lb.eye,x,y,z);gl.uniform3fv(lb.cx,cx);gl.uniform3fv(lb.cy,cy);gl.uniform3fv(lb.cz,cz);gl.uniform2f(lb.lens,fh/(fw*tan),1/tan);gl.uniform1f(lb.ex,ex);gl.uniform1f(lb.time,now/1000%4000);
  gl.bindVertexArray(bva);gl.bindBuffer(gl.ARRAY_BUFFER,bbo);gl.bufferSubData(gl.ARRAY_BUFFER,0,blob,0,n*8);gl.depthFunc(gl.LESS);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,n);gl.depthFunc(gl.ALWAYS)}
function draw(ex,now){
""")
r("gl.depthMask(true);gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.DEPTH_TEST);","gl.depthMask(true);gl.drawArrays(gl.TRIANGLES,0,3);blobs(g,ex,now,x,y,z,cx,cy,cz,tan);gl.disable(gl.DEPTH_TEST);")

# thickness shows: thin ink is lighter, piled-up ink deeper, and every wave and bead catches the light
r("vec3 dye(float a,float b){","vec3 deep(vec3 c,float q){ return c*mix(1.22,.62,smoothstep(.42,1.25,q))+vec3(.030,.022,.026)*smoothstep(.75,.40,q); }\nvec3 dye(float a,float b){")
r("mix(ink,ink*ink*.9+ink*.3,clamp(q-.6,0.,1.)*.5)","deep(ink,q)")
r("h.c=mix(h.c,dye(k.x,k.y),w); h.wet=w;","h.c=mix(h.c,deep(dye(k.x,k.y),q),w); h.wet=w;")
r("vec3(0.,1.,0.)*(film(ky.x+ky.y)-z))*.55*w);","vec3(0.,1.,0.)*(film(ky.x+ky.y)-z))*1.15*w);")
r("h.n=normalize(vec3((z-film(a.x+a.y))/e+f.x,1.,(z-film(b.x+b.y))/e+f.y));","h.n=normalize(vec3((z-film(a.x+a.y))/e*1.9+f.x,1.,(z-film(b.x+b.y))/e*1.9+f.y));")
r("pow(max(dot(reflect(d,h.n),L),0.),260.);","pow(max(dot(reflect(d,h.n),L),0.),260.);\n  if(h.wet>0.){ vec3 m=reflect(d,h.n); c+=(SUN*s*.20*pow(max(dot(m,L),0.),18.)+SKY*.16*smoothstep(.35,1.,m.y)*step(1.5,float(h.k))+HAZE*.05*smoothstep(.0,.5,m.y))*h.wet; }")
