"""Cuts the six guns out of the gun workshop file for the game."""
s=open('gen/guns_all.js').read(); L=s.split('\n'); a=s.index('const MAT={'); b=s.index('/* ---- Tactical reloads'); s=s[a:b]
def r(x,y,n=1):
    global s
    assert s.count(x)>=1,x[:80]; s=s.replace(x,y)
i=s.index("  const G=["); j=s.index("  /* ---- Six guns traced"); s=s[:i]+"  const G=[];\n"+s[j:]
r("const hands=(i,x,y)=>{const n=G[i],cy=i>=11,pk=i>=8&&!cy;","const hands=(i,who,x,y)=>{const n=G[i],cy=who===2,pk=!cy;")
i=s.index("function build(i){"); j=s.index("// Normals averaged",i); s=s[:i]+"function build(i,who=1){V=[];TR=[];tf=null;const g=G[i];g.f();const own=TR.length;hands(i,who,...[[-.1,-.1],[.5,.2],[.0,-.2],[-.05,-.1],[-.1,-.2],[.0,.0]][i]);\n    "+s[j:]
r("const mesh=i=>made[i]||=(()=>{const d=(armory.data||=[])[i]||=GUN3.build(i)","const mesh=(i,who=1)=>made[i*3+who]||=(()=>{const d=(armory.data||=[])[i*3+who]||=GUN3.build(i,who)")
r("m=mesh(i),I=mt","who=o.who||1,m=mesh(i,who),I=mt"); r("who=i<8?0:i<11?1:2,","")
r("g0.pal&&g0.pal[k]?","k===0&&o.skin?o.skin:g0.pal&&g0.pal[k]?"); r("gl.uniform1f(u.glow,","gl.uniform4f(u.far,...(o.far||[0,0]),0,0);if(o.far){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,o.Z);gl.activeTexture(gl.TEXTURE0)}gl.uniform1i(u.Z,2);gl.uniform1f(u.glow,")
r("hot glow LV skinny mech'","hot glow LV skinny mech far Z'"); r("uniform float hull,hot,glow,skinny,mech;out vec4 O;","uniform float hull,hot,glow,skinny,mech;uniform sampler2D Z;uniform vec4 far;out vec4 O;\nfloat deep(float z){return 900./(900.5-(z*2.-1.)*899.5);}")
r("void main(){\n  if(hull>0.)","void main(){\n  if(far.x>0.){float s=deep(texture(Z,gl_FragCoord.xy/far.xy).r),m=deep(gl_FragCoord.z);if(m>s+.35+s*.006)discard;}\n  if(hull>0.)")
r("uniform mat4 VP,Q[9];uniform float hull,LV[9];","uniform mat4 VP,Q[10];uniform float hull,LV[10];"); r("new Float32Array(9).fill(","new Float32Array(10).fill("); r("new Float32Array(144),put","new Float32Array(160),put")
r("t[5]||I,I,I],R=","t[5]||I,I,I,t[6]||(g0.dual?mt(...g0.hold):I)],R="); r("q[7]=arm(q[3],","q[7]=arm(g0.dual?q[9]:q[3],")
r("if(n.dual)fist(x,y,3,-1,","if(n.dual)fist(x,y,9,-1,")
r("hands(i,who,...[[","if(i<6)hands(i,who,...[[")
j=s.index("  function build(i,who=1)")
s=s[:j]+'''  // The ink cannon, in yard units. Parts: 0 foot, 1 turns, 2 turns and tilts about y 6.6.
  G.push({name:'Ink cannon',hold:[0,0,0],muz:[11,6.6,0],R:1.9,spl:[99,99,.1,99,99,.1],glow:.25,f(){const u=(o,f)=>at(o,[0,0,Math.PI/2],f),y=6.6;
    u([0,0,0],()=>{lathe([[0,5.3],[.5,5.5],[1.0,5.2],[1.15,3.6],[2.6,2.5],[3.0,2.5],[3.0,0]],{m:[1,1,1,0,11,11,11],s:30});for(let i=0;i<8;i++)at([0,0,0],[i*Math.PI/4,0,0],()=>rod(.8,1.35,.42,{m:3,y:4.5,s:8}))});
    u([0,0,0],()=>lathe([[2.95,2.9],[3.05,3.3],[3.6,3.3],[3.8,2.9],[3.8,0]],{m:[3,3,3,3],g:1,s:30}));for(const z of [-3.15,3.15]){cut([[-2.1,3.5],[2.1,3.5],[1.5,7.7],[-1.5,7.7]],.45,{g:1,z,b:.2});at([0,y,z*1.02],[0,Math.PI/2,0],()=>rod(-.75,.75,1.0,{m:3,g:1,s:20}))}
    lathe([[-5.2,0],[-5.2,1.5],[-4.7,2.3],[-1.2,2.55],[3.0,2.2],[7.6,1.95],[8.8,2.75],[10.5,3.1],[10.9,2.9],[10.9,2.15],[7.0,2.0],[7.0,0]],{m:[1,1,0,0,0,3,3,3,3,9,9],g:2,y,s:36});for(const x of [-1.0,2.6,6.2])lathe([[x-.35,2.1],[x-.35,2.72],[x+.35,2.72],[x+.35,2.1]],{m:1,g:2,y,s:36});
    pill(-3.4,2.6,1.75,{m:6,g:2,y:y+3.5,c:[-.4,y+3.5,0]},.90);pill(-3.4,2.6,1.75,{m:5,g:2,y:y+3.5});for(const x of [-2.6,1.8])lathe([[x-.3,1.72],[x-.3,1.95],[x+.3,1.95],[x+.3,1.72]],{m:1,g:2,y:y+3.5,s:28});
    bend([[-3.2,y+3.4,1.2],[-5.4,y+3.0,1.5],[-5.9,y+1.2,1.0],[-4.8,y+.4,.6]],.42,{m:4,g:2});for(const z of [-1.1,1.1])bend([[-1.8,3.5,z*1.5],[-5.6,4.0,z*1.2],[-7.0,5.2,z],[-7.0,7.1,z]],.30,{m:2,g:1})}});
'''+s[j:]
# Far away guns: corners that fall in the same small box become one, and triangles that vanish are left out.
r("const mesh=(i,who=1)=>made[i*3+who]||=(()=>{const d=","const thin=(d,c)=>{const at=new Map,D=d.D,go=k=>{const o=k*11,q=[D[o+9],D[o+10],Math.round(D[o]/c),Math.round(D[o+1]/c),Math.round(D[o+2]/c),D[o+3]>.5?1:D[o+3]<-.5?2:0,D[o+4]>.5?1:D[o+4]<-.5?2:0].join();let v=at.get(q);if(v===undefined)at.set(q,v=k);return v},cell=k=>[0,1,2].map(a=>Math.round(D[k*11+a]/c)).join(),O=[];for(let i=0;i<d.runs[0][1];i+=3){const t=[d.I[i],d.I[i+1],d.I[i+2]],q=t.map(cell);if(q[0]!==q[1]&&q[1]!==q[2]&&q[0]!==q[2])O.push(...t.map(go))}return O};\n  const mesh=(i,who=1)=>made[i*3+who]||=(()=>{const d=")
r("GUN3.build(i,who),v=gl.createVertexArray()","GUN3.build(i,who),v=gl.createVertexArray();if(!d.far){const a=thin(d,i>5?.5:.20),b=thin(d,i>5?1.1:.45),n=d.I.length,I=new Uint32Array(n+a.length+b.length);I.set(d.I);I.set(a,n);I.set(b,n+a.length);d.I=I;d.far=[[0,0],[n*4,a.length],[(n+a.length)*4,b.length]]}")
r("const go=k=>{if(m.runs[k][1])","const go=k=>{if(k===0&&o.lod){gl.drawElements(gl.TRIANGLES,m.far[o.lod][1],gl.UNSIGNED_INT,m.far[o.lod][0]);return}if(m.runs[k][1])")
open('web/guns.js','w').write(s); print(len(s))
