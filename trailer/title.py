"""Title looks, as real 3D letters. Writes packs/title.pack, one frame for each look."""
import bpy,math,random,struct,io,sys,numpy as np
from mathutils import noise,Vector as V
from PIL import Image
T='assets/data/';FN={k:bpy.data.fonts.load(p) for k,p in dict(dela=T+'DelaGothicOne.ttf',bowl='fonts/BowlbyOne-Regular.ttf',chan='fonts/Chango-Regular.ttf',bung='fonts/Bungee-Regular.ttf',mono='fonts/Monoton-Regular.ttf',titan='fonts/TitanOne-Regular.ttf').items()}
MESH=[];MAPS=[];MATS=[];FR=[]
def mat(alb=(.5,.5,.5),ro=.5,me=0,coat=0,em=(0,0,0),amap=0,emap=0,nmap=0,ns=0,glass=0,sp=1):MATS.append([*alb,ro,me,coat,*em,amap,emap,nmap,ns,glass,sp,0]);return len(MATS)-1
def ripple(st,seed,n=512,k=4):
    r=np.random.default_rng(seed);h=np.zeros((n,n));y,x=np.mgrid[0:n,0:n]/n*2*np.pi
    for _ in range(46):
        i,j=r.integers(-k*3,k*3+1,2);f=math.hypot(i,j)
        if f:h+=np.sin(i*x+j*y+r.uniform(0,6.3))/f**1.5
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*n/60*st;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*n/60*st;v=np.stack([-gx,gy,np.ones_like(h)],2);v/=np.linalg.norm(v,axis=2,keepdims=True);f=io.BytesIO();Image.fromarray(((v*.5+.5)*255).round().astype('u1')).save(f,'PNG');MAPS.append(f.getvalue());return len(MAPS)
R1,R2=ripple(.05,1),ripple(.16,2)
YUP=lambda v:np.stack([v[:,0],v[:,2],-v[:,1]],1)
def add(p,n,idx,uv=None):
    n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);uv=p[:,:2]*.2 if uv is None else uv;MESH.append((np.c_[YUP(p),YUP(n),uv].astype('<f4').tobytes(),len(p),np.asarray(idx,'<u4').ravel()));return len(MESH)-1
def grab(me,pick=None):
    me.calc_loop_triangles();co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);no=np.empty(len(me.vertices)*3,'f4');me.vertex_normals.foreach_get('vector',no);t=np.empty(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('vertices',t);return co.reshape(-1,3).copy(),no.reshape(-1,3).copy(),t.reshape(-1,3).copy()
def row(items,x0,x1,z,y=0,gap=.32,**kw):
    '''Words side by side, made to fit from x0 to x1. Gives (corners, normals, triangles) of each.'''
    probe=[word(w,f,1.,0,0,.2,0,1,.04,0) for w,f,_,_ in items];wd=[np.ptp(p[0][:,0]) for p in probe];lo=[p[0][:,0].min() for p in probe];k=(x1-x0)/(sum(wd)+gap*(len(items)-1));x=x0;res=[]
    for (w,f,dr,sd),a,l in zip(items,wd,lo):res.append(word(w,f,k,x-l*k,z,drips=dr,seed=sd,y=y,**{'depth':.16*k,**kw}));x+=(a+gap)*k
    return res
def plane(pts,uvk=.1):
    p=np.array(pts,float);n=np.cross(p[1]-p[0],p[3]-p[0]);a=np.abs(n).argmax();uv=np.delete(p,a,1)*uvk;return add(p,np.tile(n,(4,1)),[0,1,2,0,2,3],uv)
def word(s,font,size,x,z,depth=.22,drips=0,seed=1,vox=.022,sm=6,raw=0,swell=0.,space=1.,y=0,taper=True):
    """Letters as one body of liquid: the drips are part of it."""
    d=bpy.data.curves.new('t','FONT');d.body=s;d.font=FN[font];d.size=size;d.align_x='CENTER';d.extrude=depth;d.resolution_u=16;d.space_character=space;d.offset=swell;o=bpy.data.objects.new('t',d);bpy.context.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    if raw:c,n,t=grab(me);T_=lambda a:np.c_[a[:,0],-a[:,2],a[:,1]];return T_(c)+np.array([x,y,z]),T_(n),t
    q=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(q);co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);co=np.c_[co[:,0],-co[:,2],co[:,1]];me.vertices.foreach_set('co',co.astype('f4').ravel());me.update()
    parts=[q]
    if drips:
        # drips hang from places where the letters have a lower edge
        rn=random.Random(seed);me.calc_loop_triangles();down=[p.center.copy() for p in me.polygons if p.normal.z<-.7 and p.area>1e-5];low=[c for c in down if c.z<size*.10] or down
        xs=[c.x for c in low];x0_,x1_=min(xs),max(xs)
        for k_ in range(drips):
            wx=x0_+(x1_-x0_)*(k_+rn.uniform(.1,.9))/drips;c=min(low,key=lambda c:abs(c.x-wx))
            if abs(c.x-wx)>.15*size:continue
            r=rn.uniform(.030,.060)*size;L=rn.uniform(.10,.48)*size*(1 if c.z<size*.1 else .4);yy=rn.uniform(-depth*.55,depth*.2)
            for k in range(14):
                u=k/13;rr=r*(1.25-.75*u if u<.62 else .62+1.0*math.sin((u-.62)/.38*math.pi)**1*.75);bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=max(rr,.012*size),location=(c.x,yy,c.z+.03*size-L*u));parts.append(bpy.context.object)
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts:p.select_set(True)
    bpy.context.view_layer.objects.active=q
    if len(parts)>1:bpy.ops.object.join()
    m=q.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox*size;m.use_smooth_shade=True
    if sm:g=q.modifiers.new('s','SMOOTH');g.factor=.5;g.iterations=sm
    dg=bpy.context.evaluated_depsgraph_get();e=bpy.data.meshes.new_from_object(q.evaluated_get(dg));bpy.data.objects.remove(q);c,n,t=grab(e);c=c+np.array([x,y,z]);return c,n,t
def pool(cx,cy,r,seed,h=.035,m=None):
    """A flat puddle with a round edge."""
    rn=random.Random(seed);ph=[(j,rn.uniform(0,6.3),rn.uniform(.1,.3)/j**.7) for j in(2,3,5,7,11)];v=[(cx,cy,h)];f=[];rings=((.5,1),(.8,1),(.93,.9),(.985,.5),(1,-.2));n=160
    for i in range(n):
        a=6.2832*i/n;q=r*(.8+sum(k*math.sin(j*a+p) for j,p,k in ph)*.55)
        for u,g in rings:v.append((cx+math.cos(a)*q*u,cy+math.sin(a)*q*u*.55,h*g))
    k=len(rings)
    for i in range(n):
        j=(i+1)%n;f.append((0,1+i*k,1+j*k))
        for q in range(k-1):f+= [(1+i*k+q,1+i*k+q+1,1+j*k+q+1),(1+i*k+q,1+j*k+q+1,1+j*k+q)]
    p=np.array(v);nn=np.zeros_like(p);t=np.array(f);fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);[np.add.at(nn,t[:,c],fn) for c in range(3)];return add(p,nn,t)
def blobs(n,seed,box,r0=.02,r1=.07):
    rn=random.Random(seed);res=[]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1);o=bpy.context.object;c,nn,t=grab(o.data);bpy.data.objects.remove(o);nn=c/np.linalg.norm(c,axis=1,keepdims=True);P=[];N=[];I=[]
    for k in range(n):
        p=np.array([rn.uniform(*b) for b in box]);r=rn.uniform(r0,r1)*(1 if rn.random()<.8 else 1.9);s=np.array([1,1,rn.uniform(1,1.7)])*r;P.append(c*s+p);N.append(nn/s);I.append(t+k*len(c))
    return add(np.concatenate(P),np.concatenate(N),np.concatenate(I))
OR,BL,YE,CR=(1.,.150,.004),(.012,.075,1.),(1.,.66,.02),(.90,.84,.76)
mo,mb,my=mat(OR,.075,0,1),mat(BL,.075,0,1),mat(YE,.09,0,1);mc=mat(CR,.32,0,.6);floor=mat((.010,.010,.016),.10,0,.5,nmap=R2,ns=.30);chrome=mat((.72,.74,.80),.10,1,.3);black=mat((.012,.012,.018),.10,0,1);wall=mat((.80,.74,.70),.45,0,.25);dark=mat((.05,.012,.022),.5);no=mat((0,0,0),1,em=(9,1.55,.10));nb=mat((0,0,0),1,em=(.25,1.1,11));ny=mat((0,0,0),1,em=(7,3.6,.25));tube=mat((.03,.03,.04),.3,.6);brick=mat((.020,.016,.034),.34,0,.3,nmap=R1,ns=1.)
I=[1,0,0,0,1,0,0,0,1,0,0,0]
def frame(eye,tgt,fov,draws,lights,env,foc=None,ap=.02):
    e,t=np.array(eye,float),np.array(tgt,float);y=lambda v:[v[0],v[2],-v[1]];d=np.linalg.norm(t-e) if foc is None else foc;c=[*y(eye),*y(tgt),fov,d,ap,0];L=[]
    for p,q,w,h,k in lights:
        f=np.array(q,float)-np.array(p,float);u=[0,0,1] if abs(f[2])<.98*np.linalg.norm(f) else [0,1,0];L.append([1,*y(p),*y(q),*y(u),w,h,*k,1])
    FR.append((c,env,L,draws))
def two(c,n,t,mx,ma,mb_):
    """Left part one ink, right part the other."""
    k=c[t][:,:,0].mean(1)<mx;return [(add(c,n,t[k]),ma),(add(c,n,t[~k]),mb_)]
FL=plane([(-60,-30,0),(60,-30,0),(60,60,0),(-60,60,0)],.10)
want=sys.argv[1] if len(sys.argv)>1 else '12345'
if '1' in want:   # A: dripping ink letters over a wet black floor
    D=[(FL,floor)];a,b=row([('INK','dela',9,3),('WARS','dela',12,5)],-3.15,3.15,.92);e,=row([('3D','dela',5,8)],1.85,3.15,2.42)
    for (c,n,t),m in((a,mo),(b,mb),(e,my)):D.append((add(c,n,t),m))
    D+=[(pool(-1.9,-.1,1.25,2,.02),mo),(pool(1.3,-.1,1.7,4,.02),mb),(blobs(34,3,((-3.4,3.4),(-1.0,.6),(.1,3.3)),.012,.045),mo),(blobs(28,9,((-3.4,3.4),(-1.0,.6),(.1,3.3)),.012,.04),mb)]
    frame((0,-9.6,1.35),(0,0,1.62),23.5,D,[((-3.5,-7,6),(0,0,1.4),5,2.4,(560,530,500)),((-6,3,4),(-1,0,1.4),1.2,5,(900,330,90)),((6,3,4),(1,0,1.4),1.2,5,(150,380,1150)),((0,-6,.3),(0,0,1.2),7,.8,(60,60,75))],(.006,.007,.018))
if '2' in want:   # B: thick letters thrown on the arena wall, day light
    W=plane([(-20,0,-4),(20,0,-4),(20,0,9),(-20,0,9)],.2);D=[(W,wall)]
    a,=row([('INK','dela',9,11)],-3.1,.75,1.72,depth=.13);b,=row([('WARS','dela',12,12)],-3.1,3.1,.02,depth=.13);e,=row([('3D','dela',5,14)],1.15,3.1,1.86,depth=.13)
    for (c,n,t),m in((a,mo),(b,mb),(e,my)):D.append((add(c,n,t),m))
    def splat(cx,cz,r,seed,m):
        rn=random.Random(seed);ph=[(j,rn.uniform(0,6.3),rn.uniform(.12,.3)/j**.7) for j in(2,3,5,7,11,17)];v=[(cx,-.06*r,cz)];f=[];k=5;nn=180
        for i in range(nn):
            a=6.2832*i/nn;q=r*(.78+sum(kk*math.sin(j*a+p) for j,p,kk in ph)*.7+sum(.35*max(0,math.cos(a-p*1.7))**60 for j,p,kk in ph))
            for u,g in((.45,.06),(.78,.055),(.92,.045),(.985,.02),(1,-.02)):v.append((cx+math.cos(a)*q*u,-g*r,cz+math.sin(a)*q*u))
        for i in range(nn):
            j=(i+1)%nn;f.append((0,1+i*k,1+j*k))
            for q in range(k-1):f+=[(1+i*k+q,1+i*k+q+1,1+j*k+q+1),(1+i*k+q,1+j*k+q+1,1+j*k+q)]
        p=np.array(v);t=np.array(f);N=np.zeros_like(p);fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);[np.add.at(N,t[:,c_],fn) for c_ in range(3)];D.append((add(p,N,t),m))
    splat(-3.7,3.1,.6,3,mb);splat(3.8,.1,.65,6,mo);splat(-3.8,.0,.3,8,my);splat(3.7,3.3,.35,9,mo)
    D+=[(blobs(30,31,((-3.9,3.9),(-.05,-.02),(-.6,3.6)),.015,.05),mo),(blobs(30,32,((-3.9,3.9),(-.05,-.02),(-.6,3.6)),.015,.05),mb)]
    frame((.4,-9.6,1.1),(0,0,1.32),27,D,[((-6,-8,9),(0,0,1.3),2.2,2.2,(2100,1880,1560)),((7,-9,3),(0,0,1.3),5,5,(300,340,440))],(.30,.33,.42))
if '3' in want:   # C: neon tubes, night, wet street
    B=plane([(-30,.7,-1),(30,.7,-1),(30,.7,12),(-30,.7,12)],.45);D=[(FL,floor),(B,brick)]
    a,b=row([('INK','mono',0,1),('WARS','mono',0,1)],-3.1,3.1,.75,gap=.22,raw=1,depth=.02);e,=row([('3D','mono',0,1)],2.0,3.1,2.35,raw=1,depth=.02)
    for (c,n,t),m in((a,no),(b,nb),(e,ny)):D.append((add(c,n,t),m))
    frame((0,-9.6,1.15),(0,0,1.50),24.5,D,[((0,-8,7),(0,0,1.4),6,3,(26,28,46)),((-1.8,-1.2,1.3),(-1.8,1,1.3),2,1,(60,12,1)),((1.5,-1.2,1.3),(1.5,1,1.3),3,1,(2,10,80))],(.004,.004,.010))
if '4' in want:   # D: solid white letters dipped in both inks
    D=[(FL,floor)];q=row([('INK','dela',0,1),('WARS','dela',0,1),('3D','dela',0,1)],-3.05,3.05,.02,gap=.26,vox=.02,sm=3,depth=.24)
    for (c,n,t),mm in zip(q,(mo,mb,my)):
        H=c[:,2].max();edge=np.array([.46*H+.16*H*noise.noise(V((x*2.2,3.1,0)))-.55*H*max(0,noise.noise(V((x*6.5+y*1.5,9.7,y*2)))-.02) for x,y in zip(c[:,0],c[:,1])]);w=np.clip((c[:,2]-edge)/(.05*H),0,1);w=w*w*(3-2*w);wet=c+n*(.030*w-.012)[:,None]
        nn=np.zeros_like(wet);fn=np.cross(wet[t[:,1]]-wet[t[:,0]],wet[t[:,2]]-wet[t[:,0]]);[np.add.at(nn,t[:,k],fn) for k in range(3)];up=(w[t].max(1)>.02);D.append((add(c,n,t),mc));D.append((add(wet,nn,t[up]),mm))
    D+=[(pool(-2.3,-.75,.7,2,.02),mo),(pool(.5,-.8,.9,5,.02),mb),(pool(2.7,-.7,.5,7,.02),my)]
    frame((-.7,-8.6,1.7),(0,0,.42),25.5,D,[((-4,-6,7),(0,0,.6),4,3,(1050,980,900)),((-6,4,4),(-1,0,.6),1.4,5,(900,330,100)),((6,4,4),(1,0,.6),1.4,5,(150,380,1100))],(.016,.018,.036))
if '5' in want:   # E: chrome letters, inks clash behind them
    D=[(FL,floor)];a,b,e=row([('INK','dela',0,1),('WARS','dela',0,1),('3D','dela',0,1)],-3.3,3.3,.62,gap=.28,vox=.018,sm=3,depth=.22)
    for (c,n,t),m in((a,chrome),(b,chrome),(e,my)):D.append((add(c,n,t),m))
    z=np.load('assets/sim/clash2.npz');k=26
    for sfx,m in(('',mo),('b',mb)):
        v,f=z[f'v{sfx}{k}'].astype(float),z[f'f{sfx}{k}'];s=1.75;v=v*s;v+=np.array([0,1.6,1.75]);N=np.zeros_like(v);fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);[np.add.at(N,f[:,q],fn) for q in range(3)];D.append((add(v,N,f),m))
    frame((0,-9.6,1.2),(0,0,1.35),24,D,[((-7,-7,2),(0,0,1.1),3,6,(1400,360,50)),((7,-7,2),(0,0,1.1),3,6,(90,380,1800)),((0,-6,7),(0,0,1.4),8,2.5,(900,900,980)),((0,-11,1.2),(0,0,1.2),9,.5,(260,260,300)),((0,5,6),(0,0,1.4),6,2,(420,420,520))],(.05,.055,.09))
F=lambda x:np.asarray(x,'<f4').tobytes();U=lambda *x:np.asarray(x,'<u4').tobytes()
with open('packs/title.pack','wb') as w:
    w.write(U(0x494E4B31,len(MESH),len(MAPS),len(MATS),len(FR)))
    for v,n,ix in MESH:w.write(U(n,len(ix)));w.write(v);w.write(ix.tobytes())
    for m in MAPS:w.write(U(len(m)));w.write(m+b'\0'*(-len(m)%4))
    for m in MATS:w.write(F(m))
    for i,(c,env,L,D) in enumerate(FR):
        w.write(U(i+1,len(L),len(D)));w.write(F([*c,*c,*env,0]))
        for l in L:w.write(F(l))
        for a,m in D:w.write(U(a,m));w.write(F(I+I))
print('frames',len(FR),'meshes',len(MESH))
