"""Works out every frame of the trailer in Blender and writes shot packs for the Blood film.
python3 bake.py SHOT [frame,frame]"""
import bpy,sys,json,gzip,struct,math,io,re,os,time,numpy as np
from mathutils import Matrix as M,Vector as V
from PIL import Image,ImageDraw,ImageFilter
G='../gen/';SHOTS={1:(1,96),2:(97,192),3:(193,240),4:(241,288),5:(289,336),6:(337,384),7:(385,432),8:(433,480),9:(481,528),10:(529,624)}
shot=0 if sys.argv[1]=='board' else int(sys.argv[1]);FR=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else list(range(SHOTS[shot][0],SHOTS[shot][1]+1));WHICH=lambda f:next(k for k,(a,b) in SHOTS.items() if a<=f<=b)
def pack(n):
    q=gzip.decompress(open(G+n+'.pack','rb').read());h=struct.unpack('<I',q[:4])[0];j=json.loads(q[4:4+h]);D=q[4+h:];T=dict(Int8Array='i1',Uint8Array='u1',Int16Array='<i2',Uint16Array='<u2',Uint32Array='<u4',Float32Array='<f4')
    return j,lambda k:np.frombuffer(D,T[j['a'][k][0]],j['a'][k][2],j['a'][k][1])
MESH=[];MAPS=[];MATS=[];MATI={};out_frames=[]
def add_mesh(p,n,uv,idx):
    p=np.asarray(p,np.float32);n=np.asarray(n,np.float32);l=np.linalg.norm(n,axis=1,keepdims=True);n=np.where(l>1e-6,n/np.maximum(l,1e-9),np.array([0,1,0],np.float32));uv=np.zeros((len(p),2),np.float32) if uv is None else uv
    MESH.append((np.c_[p,n,uv].astype('<f4').tobytes(),len(p),np.asarray(idx,'<u4').ravel()));return len(MESH)-1
YUP=lambda v:np.stack([v[:,0],v[:,2],-v[:,1]],1)
def add_map(im,q=93):
    f=io.BytesIO();im.convert('RGB').save(f,'PNG' if q is None else 'JPEG',**({} if q is None else dict(quality=q,subsampling=0)));MAPS.append(f.getvalue());return len(MAPS)
def add_mat(key,alb=(.5,.5,.5),ro=.5,me=0,coat=0,em=(0,0,0),amap=0,emap=0,nmap=0,ns=0,glass=0,sp=1):
    if key not in MATI:MATI[key]=len(MATS);MATS.append([*alb,ro,me,coat,*em,amap,emap,nmap,ns,glass,sp,0])
    return MATI[key]
# ---- pictures the film needs: the crowd, the hazard stripes, water-like ripples
def crowd():
    r=np.random.default_rng(4);im=Image.new('RGB',(1024,1024),(1,1,3));d=ImageDraw.Draw(im)
    for _ in range(1500):
        x,y=r.uniform(0,1024,2);k=r.random();c=(255,133,55) if k<.36 else (70,122,255) if k<.74 else (228,238,255);c=tuple(int(q*r.uniform(.25,1)) for q in c);s=r.uniform(2.2,5);d.ellipse((x-s,y-s*1.15,x+s,y+s*1.15),fill=c)
    return im.filter(ImageFilter.GaussianBlur(.8))
def ripple(n=512,k=4,st=1.0,seed=1):
    r=np.random.default_rng(seed);h=np.zeros((n,n));y,x=np.mgrid[0:n,0:n]/n*2*np.pi
    for _ in range(46):
        i,j=r.integers(-k*3,k*3+1,2);f=math.hypot(i,j)
        if f:h+=np.sin(i*x+j*y+r.uniform(0,6.3))/f**1.5
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*n/60*st;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*n/60*st;v=np.stack([-gx,gy,np.ones_like(h)],2);v/=np.linalg.norm(v,axis=2,keepdims=True);return Image.fromarray(((v*.5+.5)*255).round().astype('u1'))
def hazard():
    y,x=np.mgrid[0:256,0:256];k=((x+y)//64)%2;c=np.where(k[...,None]>0,np.array([255,203,48]),np.array([28,25,28]));return Image.fromarray(c.astype('u1'))
MC=MR=MRW=MH=0
def maps():
    global MC,MR,MRW,MH
    MC=add_map(crowd());MR=add_map(ripple(st=.05),None);MRW=add_map(ripple(st=.16,seed=2),None);MH=add_map(hazard())
maps()
OR,BL=(1.,.150,.004),(.012,.075,1.)      # the same two inks as in the game
def translate(m):
    n=m.name if m else 'none';lit=lambda c,e:tuple(x*e for x in c)
    if n.startswith('Ink orange'):return add_mat(n,OR,.075,0,1)
    if n.startswith('Ink blue'):return add_mat(n,BL,.075,0,1)
    if n=='Floor':return add_mat(n,(.010,.010,.016),.15,0,.5,nmap=MR,ns=.5)
    if n=='Crowd':return add_mat(n,(.008,.008,.014),.8,em=(2.0,2.0,2.0),emap=MC)
    if n=='Hazard':return add_mat(n,(1,1,1),.45,amap=MH)
    if n=='Title pool':return add_mat(n,(.004,.004,.007),.10,nmap=MRW,ns=.55)
    if n=='Title ink':return add_mat(n,(.011,.011,.016),.13,0,1)
    if n=='Title white':add_mat(n,(0,0,0),1);MATS[MATI[n]][15]=1;return MATI[n]
    if n.startswith('Black'):return add_mat(n,(0,0,0),1,sp=0)
    q=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes else None
    if not q:return add_mat(n)
    g=lambda k:q.inputs[k].default_value;c=tuple(g('Base Color'))[:3];e=g('Emission Strength');ec=tuple(g('Emission Color'))[:3] if e>0 and not n.startswith(('Volt','Paint')) else (0,0,0)
    if n=='Dark':return add_mat(n,c,.20,0,.6,nmap=MR,ns=.35)
    return add_mat(n,c,g('Roughness'),g('Metallic'),g('Coat Weight'),em=lit(ec,e),glass=1 if n=='Glass' or n.endswith(' Glass') else 0)
def split_mesh(me,mats,world_uv=1.):
    """One Blender mesh as pieces, one for every material."""
    me.calc_loop_triangles();nt=len(me.loop_triangles)
    if not nt:return []
    co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);tv=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('vertices',tv);mi=np.empty(nt,np.int32);me.loop_triangles.foreach_get('material_index',mi)
    sm=np.empty(len(me.polygons),bool);me.polygons.foreach_get('use_smooth',sm);res=[]
    if sm.all() and len(me.vertices)>400 and len(set(mi.tolist()))==1:
        no=np.empty(len(co)*3,np.float32);me.vertex_normals.foreach_get('vector',no);no=no.reshape(-1,3);return [(add_mesh(YUP(co),YUP(no),YUP(co)[:,[0,2]]*world_uv,tv),int(mi[0]))]
    tl=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('loops',tl);cn=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)
    for k in sorted(set(mi.tolist())):
        w=np.repeat(mi==k,3);p,n=co[tv[w]],cn[tl[w]]
        an=np.abs(n);ax=an.argmax(1);uv=np.where((ax==2)[:,None],p[:,:2],np.where((ax==0)[:,None],p[:,1:],p[:,[0,2]]))*world_uv
        row=np.round(np.c_[p*20000,n*2000,uv*2000]).astype(np.int64);_,i,inv=np.unique(row,axis=0,return_index=True,return_inverse=True);res.append((add_mesh(YUP(p[i]),YUP(n[i]),uv[i],inv.ravel()),k))
    return res
# ---- the two characters as the game has them today
WHO={}
def folk(n):
    j,g=pack(n);p=g('pos').reshape(-1,4)[:,:3]/32767*2.048;nr=g('nrm').reshape(-1,4)[:,:3]/127.;uv=g('uv').reshape(-1,2)/65535.;uv=np.c_[uv[:,0],1-uv[:,1]];si=g('si').reshape(-1,4).astype(int);sw=g('sw').reshape(-1,4)/255.;sw=sw/np.maximum(sw.sum(1,keepdims=True),1e-9)
    im=Image.open(io.BytesIO(g('img').tobytes())).convert('RGB');im=im.resize((2048,round(2048*im.size[1]/im.size[0])),Image.LANCZOS);t=add_map(im)
    skin=add_mat(n,(1,1,1),.52,0,0,em=(.05,.05,.05),amap=t,emap=t,sp=.6);hood=add_mat(n+' clear',(1,1,1),.18,0,.6,amap=t,glass=2)
    par=g('parent').astype(int);B=json.load(open(f'assets/data/bones_{n}.json'))['alias']
    return dict(p=np.c_[p,np.ones(len(p))].astype(np.float32),n=nr.astype(np.float32),uv=uv.astype(np.float32),si=si,sw=sw.astype(np.float32),run=[(np.r_[g('i0'),g('i2')].astype(int),skin)]+([(g('i1').astype(int),hood)] if len(g('i1')) else []),par=par,B=B)
C=M(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)));CI=C.inverted()
def skin(name,arm):
    F=WHO.get(name) or WHO.setdefault(name,folk(name));nb=len(F['par']);K=[None]*nb;W=CI@arm.matrix_world
    for pb in arm.pose.bones:
        i=F['B'][re.sub('[^A-Za-z0-9]','',pb.name)];K[i]=np.array(W@pb.matrix@pb.bone.matrix_local.inverted()@C)
    for i in range(nb):
        q=i
        while K[q] is None and F['par'][q]!=q and F['par'][q]<nb:q=int(F['par'][q])
        K[i]=K[q] if K[q] is not None else K[0]
    K=np.array(K,np.float32);x=np.einsum('vk,vkij,vj->vi',F['sw'],K[F['si']],F['p'])[:,:3];n=np.einsum('vk,vkij,vj->vi',F['sw'],K[F['si']][...,:3,:3],F['n'])
    return [(add_mesh(x[u:=np.unique(ix)],n[u],F['uv'][u],np.searchsorted(u,ix)),m) for ix,m in F['run']]
# ---- the new guns, in gun space
src=open('../web/arsenal.js').read();WEAR=eval(re.search(r'const WEAR3=(\[.*?\])\.map',src,re.S).group(1));METAL=eval(re.search(r'METAL=(\[.*?\])',src).group(1));ROUGH=eval(re.search(r'ROUGH=(\[.*?\])',src).group(1))
GUNS={}
def gun(i,fin,ink):
    if (i,fin) in GUNS:return GUNS[i,fin]
    j,g=pack('guns');wrap=lambda x,t:np.cumsum(x.astype(np.int64)).astype(t);p=g(f'{i}p');q=g(f'{i}n');N=len(p)//4;P=np.stack([wrap(p[k*N:(k+1)*N],'<i2') for k in range(4)],1)[:,:3]/3400.;Q=np.stack([wrap(q[k*N:(k+1)*N],'i1') for k in range(5)],1);mt=Q[:,3].astype(int);top=0;tri=[]
    for r in('i0','i1','i2','i3'):
        for x in g(f'{i}{r}'):
            if x:tri.append(top-int(x))
            else:tri.append(top);top+=1
    # drawing order of the pack: numbers are written as distances from the highest seen so far
    tri=np.array(tri).reshape(-1,3);res=[]
    for m in sorted(set(mt[tri[:,0]].tolist())):
        c=WEAR[fin][m*3:m*3+3];t=tri[mt[tri[:,0]]==m];u=np.unique(t);c=ink if m in(5,12,13) else c
        k=add_mat(f'gun{i} {fin} {m}',c,max(.09,ROUGH[m]*.8),METAL[m] if m!=5 else 0,1 if m in(5,12,13,16,17) else .25,em=tuple(x*(3 if m==10 else 0) for x in c))
        res.append((add_mesh(P[u],Q[u,:3]/127.,None,np.searchsorted(u,t.ravel())),k))
    GUNS[i,fin]=res;return res
bpy.ops.wm.open_mainfile(filepath='assets/trailer.blend');s=bpy.context.scene;KEEP={}
s.render.engine='BLENDER_EEVEE'
def tf(m):m=np.array(CI@m@C);return m[:3,:3].T.ravel().tolist()+m[:3,3].tolist()
soft=lambda t:(lambda t:t*t*t*(t*(6*t-15)+10))(max(0.,min(1.,t)))
def aim(p,t,lens,focus=None,stop=2.0):
    c=s.camera;q=(V(t)-V(p)).to_track_quat('-Z','Y');m=q.to_matrix().to_4x4();m.translation=V(p);c.matrix_world=m;c.data.lens=lens;c.data.dof.use_dof=True;c.data.dof.focus_distance=((V(focus) if focus else V(t))-V(p)).length;c.data.dof.aperture_fstop=stop
def bodies_only(f):
    """No faces in this film: whole bodies from behind and from above, clothes, guns and ink."""
    k=int(f)
    if 241<=k<=336:
        n,a,side,h=('Volt',241,1,1.70) if k<=288 else ('Ash',289,-1,1.85);o=bpy.data.objects[n];p=o.matrix_world.translation.copy();z=o.matrix_world.to_euler().z;u=(f-a)/47;e=soft(u)
        A=z+math.pi+side*math.radians(-26+36*e);d=3.9-.65*e;c=V((math.sin(A),-math.cos(A),0))*d;aim(p+c+V((0,0,.30+.75*e)),p+V((0,0,h*.52)),35,p+V((0,0,1)),2.8)
    elif 385<=k<=396:c=s.camera;p=c.matrix_world.translation.copy();f_=-c.matrix_world.col[2].xyz.normalized();t=p+f_*.6;aim(p-f_*.42+V((0,0,-.10)),t+V((0,0,-.03)),70,t,2.8)
    elif 397<=k<=408:c=s.camera;p=c.matrix_world.translation.copy();f_=-c.matrix_world.col[2].xyz.normalized();t=p+f_*.72;aim(p+V((0,0,.10)),t+V((0,0,-.055)),62,t+V((0,0,.02)),2.8)
    elif 409<=k<=432:u=(f-409)/23;aim(S7+V((-.55+1.1*u,-4.5+.35*u,1.20+.2*u)),S7+V((0,0,1.22)),42,S7+V((0,0,1.2)),4)
    elif 433<=k<=480:u=(f-433)/47;D8=V((0,-8.6,0));q=math.radians(-14+28*u);aim(D8+V((math.sin(q)*2.5,-math.cos(q)*2.5,5.6-.5*u)),D8+V((0,.15,.55)),30,D8+V((0,0,1.2)),4)
S7=V((7,-20,0))
def lineup(f):
    """The six guns, two rows, turning slowly in the air."""
    r=[];u=(f-409)/23
    for q in range(6):
        i=(3,0,5,1,2,4)[q];t=math.radians(-24+34*u+(q%3-1)*7);k=(.105,.105,.088,.105,.105,.12)[q];x=(q%3-1)*1.12;z=1.55 if q<3 else .92;c_,s_=math.cos(t)*k,math.sin(t)*k
        r.append((i,q%3,[c_,0,-s_, 0,k,0, s_,0,c_, S7.x+x-1.4*c_,z+.03*math.sin(f*.2+q),-S7.y+1.4*s_]))
    return r
yv=lambda v:(v[0],v[2],-v[1])
def cam():
    c=s.camera;o=c.matrix_world;e=o.translation;f=-o.col[2].xyz.normalized();up=o.col[1].xyz.normalized();d=c.data;foc=d.dof.focus_distance if d.dof.use_dof else 5;t=e+f*max(foc,.2);h=2*math.degrees(math.atan(18/d.lens*9/16))
    r0=f.cross(V((0,0,1))).normalized();u0=r0.cross(f);roll=math.degrees(math.atan2(up.dot(r0),up.dot(u0)));return [*yv(e),*yv(t),h,max(foc,.05),(d.lens/1000/(2*d.dof.aperture_fstop)) if d.dof.use_dof else 0,roll]
DIM={'1 ':2.2,'4 Volt rim':.30,'4 Volt key':.8,'5 Ash rim':.45,'9 ':2.6}
def blocked(o,e,p):
    '''A box between the lens and the one we look at steps aside.'''
    c=[o.matrix_world@V(x) for x in o.bound_box];lo=[min(x[i] for x in c)-.7 for i in range(3)];hi=[max(x[i] for x in c)+.7 for i in range(3)]
    return any(all(lo[i]<=(e+(p-e)*k/12)[i]<=hi[i] for i in range(2)) for k in range(13))
def lights():
    L=[]
    for o in s.objects:
        if o.type!='LIGHT' or o.hide_render or o.name in('8 key',) or (409<=s.frame_current<=432 and o.name[:2] in('7c','7d')):continue
        d=o.data;e=d.energy*next((k for n,k in DIM.items() if o.name.startswith(n)),1)
        if e<=1e-4:continue
        p=o.matrix_world.translation;f=-o.matrix_world.col[2].xyz.normalized();up=o.matrix_world.col[1].xyz.normalized();c=[x*e for x in d.color]
        if d.type=='AREA':
            sx=d.size;sy=d.size_y if d.shape in('RECTANGLE','ELLIPSE') else d.size
            if o.matrix_world.to_scale().x!=1:sx*=o.matrix_world.to_scale().x
            L.append([1,*yv(p),*yv(p+f),*yv(up),sx,sy,*c,1 if d.use_shadow else 0])
        else:L.append([0,*yv(p),*yv(p+f),*yv(up),d.shadow_soft_size,0,*[x/(4*math.pi**2) for x in c],1])
    if 409<=s.frame_current<=432:
        for p,t,c,w,h in(((-3.2,1.8,2.6),(0,0,1.2),(1,.30,.07),1,3),((3.2,1.8,2.6),(0,0,1.2),(.12,.32,1),1,3),((-1.5,-3.4,3.2),(0,0,1.1),(.62,.58,.54),2.2,1.2),((2.5,-3.0,.4),(0,0,1.1),(.2,.3,.6),1.2,1.2)):
            L.append([1,*yv(S7+V(p)),*yv(S7+V(t)),0,1,0,w,h,*[x*430 for x in c],1])
    return L
SIDE={}
def clear_way():
    '''Which boxes stand in the way at any time of this shot (the same ones for all its frames).'''
    f0=s.frame_current;a,b=SHOTS[WHICH(f0)];bad=set()
    for f in(a,(a+b)//2,b):
        s.frame_set(f);bodies_only(f);e=s.camera.matrix_world.translation.copy();p=bpy.data.objects['Volt' if f<289 else 'Ash'].matrix_world.translation.copy()
        for o in s.objects:
            if o.name.startswith('Box ') and blocked(o,e,p):bad.add(o.name.split(' ')[1])
    s.frame_set(f0);bodies_only(f0);print('out of the way',bad);return bad
def draws(far):
    D=[];dg=bpy.context.evaluated_depsgraph_get();e=s.camera.matrix_world.translation
    for o in s.objects:
        if o.hide_render or o.type not in('MESH','FONT') or (len(o.users_collection) and any(k.hide_render for k in o.users_collection)):continue
        if o.name=='Haze' or (409<=s.frame_current<=432 and o.name.startswith('7d')) or o.matrix_world.determinant()==0:continue
        par=o.parent
        if par and par.type=='ARMATURE':continue          # handled below
        if 241<=s.frame_current<=336 and o.name.split(' ')[0] in('Box','Edge','Glow'):
            if o.name.split(' ')[1] in SIDE.setdefault(WHICH(s.frame_current),clear_way()):continue
        r=o.matrix_world.translation;ro=max(o.dimensions)
        if (r-e).length-ro>far:continue
        if min(abs(x) for x in o.matrix_world.to_scale())<1e-5:continue
        key=o.name if o.modifiers or o.type=='FONT' or o.data.shape_keys else o.data.name
        if key not in KEEP:
            q=o.evaluated_get(dg);me=q.to_mesh();KEEP[key]=split_mesh(me,None,{'Title pool':.10,'Stand low':.12,'Stand high':.12}.get(o.name,.35));q.to_mesh_clear()
        for i,k in KEEP[key]:
            sl=o.material_slots;D.append([o,i,translate(sl[k].material if k<len(sl) else None)])
    return D
t0=time.time()
for f in FR:
    s.frame_set(f);bodies_only(f);far=60 if WHICH(f) in(1,2,10) else 130;D=draws(far);A=[(o,tf(o.matrix_world)) for o,_,_ in D];c0=cam();L=lights();rows=[];chars=[]
    if 'Title white' in MATI:     # the lettering switches on with a flash
        e=bpy.data.materials['Title white'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value;tw=e
    else:tw=0
    e=s.camera.matrix_world.translation
    for nm,gi,fin,ink in(('Volt',3,1,BL),('Ash',1,2,OR)):
        arm=bpy.data.objects[nm]
        if (arm.matrix_world.translation-e).length>45 or 409<=f<=432:continue
        for i,m in skin(nm.lower(),arm):chars.append((i,m))
        g=next(o for o in arm.children if o.name.startswith(('Cyber','Street')) or (o.type=='MESH' and o.rotation_mode=='QUATERNION' and not any(x.type=='ARMATURE' for x in o.modifiers)))
        for i,m in gun(gi,fin,ink):D.append([g,i,m]);A.append((g,tf(g.matrix_world)))
    cut=s.camera.name;s.frame_set(f,subframe=.45);bodies_only(f+.45);c1=cam() if s.camera.name==cut else c0
    I=[1,0,0,0,1,0,0,0,1,0,0,0]
    for (o,i,m),(_,x) in zip(D,A):rows.append((i,m,x,tf(o.matrix_world)))
    for i,m in chars:rows.append((i,m,I,I))
    if 409<=f<=432:
        for (i,fin,x),(_,_,y) in zip(lineup(f),lineup(f+.45)):
            for j,m in gun(i,fin,(OR,BL,(1,.55,.02))[fin]):rows.append((j,m,x,y))
    # night over the arena, black in the closed rooms
    bg=s.world.node_tree.nodes['Background'];k=bg.inputs[1].default_value;env=[x*k for x in bg.inputs[0].default_value[:3]]
    out_frames.append((f,c0,c1,env,tw,L,rows))
    if f%12==0:print(f,'draws',len(rows),'lights',len(L),'meshes',len(MESH),round(time.time()-t0),flush=True)
def F(x):return np.asarray(x,'<f4').tobytes()
def U(*x):return np.asarray(x,'<u4').tobytes()
name='packs/board.pack' if not shot else f'packs/s{shot:02d}.pack' if len(sys.argv)<3 else f'packs/t{shot:02d}.pack'
used=sorted({r[0] for fr in out_frames for r in fr[6]});re_={m:i for i,m in enumerate(used)}
with open(name,'wb') as w:
    w.write(U(0x494E4B31,len(used),len(MAPS),len(MATS),len(out_frames)))
    for m in used:v,n,ix=MESH[m];w.write(U(n,len(ix)));w.write(v);w.write(ix.tobytes())
    for m in MAPS:w.write(U(len(m)));w.write(m+b'\0'*(-len(m)%4))
    for m in MATS:w.write(F(m))
    for f,c0,c1,env,tw,L,rows in out_frames:
        w.write(U(f,len(L),len(rows)));w.write(F([*c0,*c1,*env,tw]))
        for l in L:w.write(F(l))
        for i,m,x,y in rows:w.write(U(re_[i],m));w.write(F(x+y))
print('pack',name,round(os.path.getsize(name)/1e6,1),'MB','frames',len(out_frames),'meshes',len(used),'mats',len(MATS),[k for k in MATI])
