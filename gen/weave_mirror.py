# The arena upside down, traced once in a small picture: what wet floor and ink reflect on Light and Medium.
r("uniform vec3 L, SUN, SKY, HAZE;\n#ifdef NIGHT","uniform vec3 L, SUN, SKY, HAZE; uniform sampler2D M;\n#ifdef NIGHT")
r("#else\n  vec2 s=(gl_FragCoord.xy*2.-res)/res.y;","""#elif defined(MIRROR)
  vec2 s=(gl_FragCoord.xy*2.-res)/res.y; vec3 d=normalize(cz+cx*s.x*tanf+cy*s.y*tanf); gl_FragDepth=0.; O=vec4(0.,0.,0.,1.); if(d.y>-.012) return;
  vec3 o=eye-d*(eye.y-.05)/d.y, w=vec3(1.), col=vec3(0.); d.y=-d.y; if(min(min(o.x,N.x-o.x),min(o.z,N.y-o.z))<0.) return;
  H h=trace(o,d,false,-1);
  if(h.k==5){ vec3 p=o+d*h.t, r=reflect(d,h.n); col=r.y>.0?air(r)*.9:vec3(.30,.24,.24)*(1.-.6*night); }
  else if(h.k==0) col=min(sky(o,d),vec3(2.5)); else { vec3 p=o+d*h.t; col=mix(light(h,p,d,false),HAZE,1.-exp(-h.t*.0011)); }
  O=vec4(sqrt(min(col,4.)*.25),1.);
#else
  vec2 s=(gl_FragCoord.xy*2.-res)/res.y;""")
i=s.index("      // Only chrome gets a second look round;"); j=s.index("#endif\n      if(w.x<.03)",i)
s=s[:i]+"""      // Only chrome gets a second look round. The floor and its ink read the small upside-down picture, bent by their waves.
      if(h.k!=5){ out1=false; if(h.k==1){ vec2 b=vec2(dot(h.n,cx),-h.n.y*0.+dot(vec3(h.n.x,0.,h.n.z),cz)*.8); vec3 m=textureLod(M,clamp(gl_FragCoord.xy/res+b*.55,.004,.996),0.).rgb; col+=w*m*m*4.; }
        else col+=w*mix(mix(vec3(.22,.16,.19),air(r),smoothstep(.22,.42,r.y)),vec3(.12,.10,.20),night); break; }
"""+s[j:]
r("po=mk('post');{","pm=rich?null:mk('fs','#define MIRROR\\n#define LITE\\n'+(lev===1?'#define TINY\\n':'')+(night?'#define NIGHT\\n':''));po=mk('post');{")
r("SUN SKY HAZE';loc=look(pr,names);","SUN SKY HAZE M';loc=look(pr,names);lm=pm&&look(pm,names);")
r("let pb,lb,","let pm,lm,mt_,mf,mw=0,mh=0,pb,lb,")
r("function draw(ex,now){\n","""function mirror(share){const f=lev===1?.40:.50,w=Math.max(32,Math.round(fw*f)),h=Math.max(32,Math.round(fh*f));
  if(!mf||!gl.isFramebuffer(mf)||w!==mw||h!==mh||!gl.isTexture(mt_)){mw=w;mh=h;if(mt_)gl.deleteTexture(mt_);gl.activeTexture(gl.TEXTURE5);mt_=setupGL.tx(gl.RGBA8,w,h);if(!mf||!gl.isFramebuffer(mf))mf=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,mf);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,mt_,0)}
  gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D,null);gl.useProgram(pm);lit(lm);share(lm);gl.uniform2f(lm.res,w,h);gl.uniform1i(lm.M,5);gl.bindFramebuffer(gl.FRAMEBUFFER,mf);gl.viewport(0,0,w,h);gl.disable(gl.DEPTH_TEST);gl.bindVertexArray(blank);gl.drawArrays(gl.TRIANGLES,0,3);
  gl.bindTexture(gl.TEXTURE_2D,mt_);gl.activeTexture(gl.TEXTURE0);gl.useProgram(pr);gl.uniform1i(loc.M,5)}
function draw(ex,now){
""")
r("  gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,fw,fh);gl.enable(gl.DEPTH_TEST);","""  if(pm)mirror(l=>{const u=(k,v)=>gl.uniform1i(l[k],v);u('F',0);u('W',1);u('S',3);u('A',4);u('nB',BOX);u('nD',3);u('nP',4);u('nC',4);u('nR',1);u('nM',0);u('cnt',Math.min(S.length,8));gl.uniform1f(l.home,home);gl.uniform1f(l.raw,CREW&&CREW.has(0)&&CREW.has(1)?0:1);gl.uniform2f(l.N,nx,ny);gl.uniform3f(l.eye,x,y,z);gl.uniform3fv(l.cx,cx);gl.uniform3fv(l.cy,cy);gl.uniform3fv(l.cz,cz);gl.uniform1f(l.tanf,tan);gl.uniform1f(l.time,now/1000%4000);
    gl.uniform4fv(l.B0,B0);gl.uniform4fv(l.B1,B1);gl.uniform4fv(l.D,D);gl.uniform4fv(l.C,C);gl.uniform4fv(l.Ca,Ca);gl.uniform4fv(l.Cb,Cb);gl.uniform4fv(l.Cg,Cg);gl.uniform4fv(l.K,K);gl.uniform2fv(l.G4,[0,1,2,3].flatMap(i=>[g[CN+i*8],g[CN+i*8+1]]))});
  gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,fw,fh);gl.enable(gl.DEPTH_TEST);""")
