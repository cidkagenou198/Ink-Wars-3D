# Second half of logo.py: the film's shot pack, or the .glb
if MODE=='glb':
    def img(n,im):
        p=f'logo/{n}.png';im.save(p);i=bpy.data.images.load(p);i.pack();return i
    def link(m,im,emit=0):
        t=m.node_tree;p=t.nodes['Principled BSDF'];x=t.nodes.new('ShaderNodeTexImage');x.image=im;t.links.new(x.outputs[0],p.inputs['Base Color'])
        if emit:t.links.new(x.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=emit
    link(HAZ,img('stripes',haz()))
    dg=bpy.context.evaluated_depsgraph_get();new=[]
    for o in OBJ:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);uv=me.uv_layers.new(name='UV') if not me.uv_layers else me.uv_layers[0]
        for l in me.loops:c=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(c.x*1.6,c.z*1.6)
        new.append((o.name.split('.')[0],o.material_slots[0].name if o.material_slots else 'Steel',me))
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    by={}
    for n,mt,me in new:o=bpy.data.objects.new(mt,me);S.collection.objects.link(o);by.setdefault(mt,[]).append(o)
    for mt,os_ in by.items():
        bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in os_];bpy.context.view_layer.objects.active=os_[0];len(os_)>1 and bpy.ops.object.join();bpy.context.object.name=mt
    g=M('Ink in glass',(1,1,1),.06,0,1);link(g,img('ink',ink(1.0)),1.3)
    def add(n,p,t,m,uv=None):
        me=bpy.data.meshes.new(n);me.from_pydata(p.tolist(),[],t.tolist());me.update();[setattr(q,'use_smooth',True) for q in me.polygons]
        if uv is not None:
            u=me.uv_layers.new(name='UV')
            for l in me.loops:u.data[l.index].uv=uv[l.vertex_index]
        o=bpy.data.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m);return o
    o=add('Ink in glass',PV,PT,g,PUV);d=o.modifiers.new('d','DECIMATE');d.ratio=.45
    for (p,n,f),m,nm in zip(drips(1.0),(INKO,INKB),('Drips orange','Drips blue')):add(nm,p,f,m)
    bpy.ops.object.select_all(action='SELECT');out='out/INK-WARS-logo.glb';bpy.ops.export_scene.gltf(filepath=out,export_apply=True,export_yup=True,export_image_format='JPEG',export_jpeg_quality=88)
    import os;print('glb',round(os.path.getsize(out)/1e6,1),'MB triangles',sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'));sys.exit()
MESH=[];MAPS=[];MATS=[];FR=[];YUP=lambda v:np.stack([v[:,0],v[:,2],-v[:,1]],1)
def add_map(im,q=94):
    f=io.BytesIO();im.convert('RGB').save(f,'PNG' if q is None else 'JPEG',**({} if q is None else dict(quality=q,subsampling=0)));MAPS.append(f.getvalue());return len(MAPS)
def add_mesh(p,n,uv,t):MESH.append((np.c_[YUP(p),YUP(n),uv].astype('<f4').tobytes(),len(p),np.asarray(t,'<u4').ravel()));return len(MESH)-1
def add_mat(alb,ro,me,coat=0,em=(0,0,0),amap=0,emap=0,nmap=0,ns=0,sp=1):MATS.append([*alb,ro,me,coat,*em,amap,emap,nmap,ns,0,sp,0]);return len(MATS)-1
WM,BM,HM=add_map(worn()),add_map(bump(),None),add_map(haz());WH=add_map(Image.new('RGB',(4,4),(255,255,255)),None)
FM={n:add_mat(d['alb'],d['ro'],d['me'],d['coat'],tuple(x*d['em'] for x in d['alb']) if d['tex']=='glow' else (0,0,0),WM if d['tex']=='worn' else HM if d['tex']=='haz' else 0,WH if d['tex']=='glow' else 0,BM if d['tex']=='worn' else 0,.20 if d['tex']=='worn' else 0) for n,d in MAT.items()}
dg=bpy.context.evaluated_depsgraph_get();grp={}
for o in OBJ:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);me.calc_loop_triangles();nt=len(me.loop_triangles)
    if not nt:continue
    co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);tv=np.empty(nt*3,'i4');me.loop_triangles.foreach_get('vertices',tv);tl=np.empty(nt*3,'i4');me.loop_triangles.foreach_get('loops',tl);cn=np.empty(len(me.loops)*3,'f4');me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)
    p,n=co[tv],cn[tl];row=np.round(np.c_[p*20000,n*500]).astype(np.int64);_,i,inv=np.unique(row,axis=0,return_index=True,return_inverse=True);grp.setdefault(o.material_slots[0].name,[]).append((p[i],n[i],inv.ravel()))
DRAW=[]
for m,L in grp.items():
    P,N,T_,o=[],[],[],0
    for p,n,t in L:P.append(p);N.append(n);T_.append(t+o);o+=len(p)
    P,N=np.concatenate(P),np.concatenate(N);ax=np.abs(N).argmax(1);uv=np.where((ax==1)[:,None],P[:,[0,2]],np.where((ax==0)[:,None],P[:,[1,2]],P[:,[0,1]]))*(1.6 if m=='Hazard' else .42)
    if m=='Hazard':uv=uv*1.3
    DRAW.append((add_mesh(P,N,uv,np.concatenate(T_)),FM[m]))
FZ=(CY-FLOOR)*K;rip=add_map((lambda b:b)(bump().filter(ImageFilter.GaussianBlur(3))),None);fl=add_mat((.010,.010,.014),.10,0,.5,nmap=rip,ns=.35)
q=np.array([(-60,-30,FZ),(60,-30,FZ),(60,60,FZ),(-60,60,FZ)],float);DRAW.append((add_mesh(q,np.tile([0,0,1.],(4,1)),q[:,:2]*.16,[0,1,2,0,2,3]),fl))
def puddle(cx,r_,seed,m):
    z=random.Random(seed);ph=[(j,z.uniform(0,6.3),z.uniform(.1,.28)/j**.7) for j in(2,3,5,7)];v=[(cx,-.35,FZ+.02)];f=[];n=90
    for i in range(n):
        a=6.2832*i/n;R=r_*(.8+sum(k*math.sin(j*a+p) for j,p,k in ph)*.6)
        for u,h in((.7,.02),(.92,.016),(1,-.004)):v.append((cx+math.cos(a)*R*u,-.35+math.sin(a)*R*u*.30,FZ+h))
    for i in range(n):
        j=(i+1)%n;f+=[(0,1+i*3,1+j*3)]+[t for q in(0,1) for t in((1+i*3+q,2+i*3+q,2+j*3+q),(1+i*3+q,2+j*3+q,1+j*3+q))]
    p=np.array(v);t=np.array(f);N=np.zeros_like(p);fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);[np.add.at(N,t[:,c],fn) for c in range(3)];DRAW.append((add_mesh(p,N/np.linalg.norm(N,axis=1,keepdims=True),p[:,:2],t),m))
for cx,r_,sd,m in((560,1.75,3,'Ink orange'),(1420,2.55,8,'Ink blue')):puddle((cx-CX)*K,r_,sd,FM[m])
def frame(t,eye,tgt,fov,sweep=0.,focus=None,ap=.0,gain=1.):
    im=add_map(ink(t),95);mt=add_mat((.55,.55,.55),.045,0,1,em=(1.35*gain,)*3,amap=im,emap=im);D=list(DRAW)+[(PANEL,mt)]
    for (p,n,f),m in zip(drips(t),('Ink orange','Ink blue')):D.append((add_mesh(p,n,p[:,:2],f),FM[m]))
    y=lambda v:[v[0],v[2],-v[1]];e,g=np.array(eye,float),np.array(tgt,float);L=[]
    def lamp(p,q,w,h,k):L.append([1,*y(p),*y(q),0,1,0,w,h,*[x*gain for x in k],1])
    lamp((-9,-6,5),(-2,0,.2),2.2,6,(900,520,260));lamp((9,-6,5),(2,0,.2),2.2,6,(300,480,980));lamp((-7,5,5),(-2,0,.3),2,6,(1500,560,130));lamp((7,5,5),(2,0,.3),2,6,(200,520,1700));lamp((-9+18*sweep,-9,3.4),(-4+8*sweep,0,0),1.0,5,(620,600,580));lamp((0,-3,8),(0,0,0),11,1.2,(420,420,440))
    c=[*y(eye),*y(tgt),fov,float(np.linalg.norm((np.array(focus,float) if focus is not None else g)-e)),ap,0];FR.append((c,(.004,.0045,.007),L,D))
PANEL=add_mesh(PV,PN,PUV,PT)
sm=lambda u:u*u*(3-2*u)
if MODE=='stills':
    frame(1.0,(-1.2,-17,-.1),(.0,0,-.20),19.6,.42);frame(1.45,(-7.6,-7.6,.9),(-2.5,0,-.15),26,.25,(-2.6,-.2,0),.045);frame(1.15,(4.1,-4.3,-1.35),(3.15,0,-.62),27,.75,(3.3,-.28,-.7),.035)
else:
    n=int(sys.argv[2]) if len(sys.argv)>2 else 72
    for i in range(n):u=i/(n-1);frame(.4+i/24,(-3.4+3.4*sm(u),-12.2-4.8*sm(u),-.55+.45*u),(-1.3*(1-sm(u)),0,-.20),19.6,sm(u),None,0,min(1,.10+u*4.2))
F=lambda x:np.asarray(x,'<f4').tobytes();U=lambda *x:np.asarray(x,'<u4').tobytes();I=[1,0,0,0,1,0,0,0,1,0,0,0]
with open('packs/logo.pack','wb') as w:
    w.write(U(0x494E4B31,len(MESH),len(MAPS),len(MATS),len(FR)))
    for v,n,ix in MESH:w.write(U(n,len(ix)));w.write(v);w.write(ix.tobytes())
    for m in MAPS:w.write(U(len(m)));w.write(m+b'\0'*(-len(m)%4))
    for m in MATS:w.write(F(m))
    for i,(c,env,L,D) in enumerate(FR):
        w.write(U(i+1,len(L),len(D)));w.write(F([*c,*(FR[min(i+1,len(FR)-1)][0] if MODE=='move' and 0 else c),*env,0]))
        for l in L:w.write(F(l))
        for a,m in D:w.write(U(a,m));w.write(F(I+I))
print('frames',len(FR),'triangles',sum(len(MESH[a][2]) for a,_ in FR[0][3])//3)
