"""A revised character for the game: his shapes and paint, slimmed down, on the bones and cloth the game already moves.
python3 folk.py volt|ash [new model.blend]
A model may bring two bones for soft motion (src/soft.blood). A new model with the same bone names goes in as a .blend."""
import bpy,sys,json,math,base64,struct,gzip,io,bmesh,numpy as np,cv2
from mathutils import Vector as V; from mathutils.bvhtree import BVHTree; from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
from PIL import Image
who=sys.argv[1];BL=sys.argv[2] if len(sys.argv)>2 else None;H={'volt':'/home/claude/violet/','ash':'/home/claude/ash/'}[who];SRC={'volt':'zip/Volt-Revision.glb','ash':'zip/Ash-Revision.glb'}[who];T0=('tex/' if BL or who=='ash' else 'tex_old/')+who.capitalize()+'_'
WANT=dict(volt={'Arms':10500,'Braid':4300,'Denim':7000 if BL else 10000,'Footwear':6800,'Head':8200,'Headphones':4940,'Jacket':7000,'Neck':1000,'Necklace links':1300,'Silver bob':10000,'Temple layers':4600,'Torso':5200,'Waist links':2400,'Cargo.L':1900,'Cargo.R':1900},
 ash={'Arms':9500,'Belt':2200,'Chains':4600,'Footwear':6200,'Head':8200,'Headphones':4600,'Jacket':13500,'Neck':900,'Necklace':2400,'Silver mane':13500,'Temple layers':4800,'Torso':4600,'Trousers':9000})[who]
def geo(o):
    m=o.data;n=len(m.vertices);v=np.empty(n*3);m.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_world);return v@M[:3,:3].T+M[:3,3]
# ---------- the body the game has now: bones and cloth
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=H+who+'_final.glb')
S=json.load(open(H+'soft2.json'));F=lambda k,t:np.frombuffer(base64.b64decode(S[k]),t);NB=len(S['parent']);key=lambda p:tuple(np.round(np.asarray(p,np.float64)*2e4).astype(int))
sp,sn,sw=F('bpos','<f4').reshape(-1,3),F('bni','<u4').reshape(-1,4),F('bnw','<f4').reshape(-1,4);look={key(p):i for i,p in enumerate(sp)}
con=np.array(S['cons'],float);npos=np.array(S['pos']);rope=np.array(S['rope']);G=connected_components(coo_matrix((np.ones(len(con)),(con[:,0].astype(int),con[:,1].astype(int))),(len(npos),len(npos))),directed=False)[1]
OLD={}
for o in [o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Icosphere')]:
    v=geo(o);W=np.zeros((len(v),NB));g={i.index:S['alias'][i.name.replace('_','')] for i in o.vertex_groups}
    for x in o.data.vertices:
        for q in x.groups:W[x.index,g[q.group]]+=q.weight
    W/=np.maximum(W.sum(1,keepdims=True),1e-9);so=-np.ones(len(v),int);can=any(k in o.name for k in('Jacket','Braid','bob','Denim','mane','Belt','Trousers','Chains','Necklace'))
    if can:
        for i,p in enumerate(v):
            t=look.get(key((p[0],p[2],-p[1])))
            if t is not None and sw[t].sum()>0:so[i]=G[sn[t][np.argmax(sw[t])]]
    o.data.calc_loop_triangles();tr=np.array([t.vertices for t in o.data.loop_triangles]);OLD[o.name]=(v,tr,W,so);print('old',o.name,len(v),'soft',(so>=0).sum(),flush=True)
def nearest(P,N,names):
    v=[];tr=[];W=[];so=[];at=0
    for n in names:a=OLD[n];v.append(a[0]);tr.append(a[1]+at);W.append(a[2]);so.append(a[3]);at+=len(a[0])
    v,tr,W,so=map(np.concatenate,(v,tr,W,so));B=BVHTree.FromPolygons([V(x) for x in v],[tuple(map(int,t)) for t in tr]);w=np.zeros((len(P),NB));s=-np.ones(len(P),int);dd=np.zeros(len(P))
    for i,(p,n) in enumerate(zip(P,N)):
        p=V(p);n=V(n);q=B.find_nearest(p);best=q;c=q[3]+.006*(1-max(-1,min(1,n.dot(q[1]))))
        for r in B.find_nearest_range(p,q[3]+.005):
            k=r[3]+.006*(1-max(-1,min(1,n.dot(r[1]))))
            if k<c:c=k;best=r
        t=tr[best[2]];a,b,d=v[t];e0,e1,e2=b-a,d-a,np.array(best[0])-a;d00,d01,d11,d20,d21=e0@e0,e0@e1,e1@e1,e2@e0,e2@e1;D=d00*d11-d01*d01
        y,z=((d11*d20-d01*d21)/D,(d00*d21-d01*d20)/D) if abs(D)>1e-18 else (0.,0.);k=np.clip(np.array([1-y-z,y,z],float),0,1);k/=k.sum();w[i]=k@W[t];ss=so[t];s[i]=ss[np.argmax(k)] if (ss>=0).sum()>1 else -1;dd[i]=best[3]
    return w,s,dd
# ---------- his new one
if BL:
    bpy.ops.wm.open_mainfile(filepath=BL,use_scripts=False)
    # her shapes as modelled: shape keys and bevels on, bones and cloth off
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        for m in list(o.modifiers):
            if m.type in('ARMATURE','CLOTH','COLLISION'):o.modifiers.remove(m)
        o.hide_viewport=False;o.hide_set(False)
    dg=bpy.context.evaluated_depsgraph_get()
    for o in [o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith(('Collider','Icosphere'))]:
        if o.modifiers or o.data.shape_keys:
            me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
            if o.data.shape_keys:o.shape_key_clear()
            o.modifiers.clear();o.data=me
else:bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=SRC)
BONE={'Hips':0,'Spine':1,'Neck':4,'Head':5,'UpperArm.L':7,'Forearm.L':8,'Hand.L':9,'UpperArm.R':11,'Forearm.R':12,'Hand.R':13,'Thigh.L':14,'Shin.L':15,'Foot.L':16,'Toe.L':17,'Thigh.R':18,'Shin.R':19,'Foot.R':20,'Toe.R':21}
for a_ in bpy.data.objects:
    if a_.type=='ARMATURE' and 'Neck' in a_.data.bones:BONE[a_.data.bones['Neck'].parent.name]=3 # what the neck stands on
main=cv2.imread(T0+{'volt':'Painted_surfaces','ash':'Painted_surfaces.001'}[who]+'.png');face=cv2.imread(T0+who.capitalize()+'_-_Face_colour.png')
face=face.astype(np.float32);yy,xx=np.mgrid[0:1024,0:2048];hw=370-np.clip((yy-700)/300,0,1)*150;kw=np.clip((np.abs(xx-1024)-hw)/70,0,1);kw=np.maximum(kw,np.clip((430-yy)/70,0,1));kw=(kw*kw*(3-2*kw))[...,None]
tone=np.median(face[470:500,990:1060].reshape(-1,3),0) if who=='ash' else np.median(face[640:700,820:900].reshape(-1,3),0);shade=(1-.10*np.clip((np.abs(xx-1024)-300)/500,0,1))[...,None];face=np.clip(face*(1-kw)+(tone*shade)*kw,0,255).astype(np.uint8);print('skin',tone)
skin=cv2.imread(T0+{'volt':'Violet_-_complexion_atlas','ash':'Ash_-_complexion_atlas'}[who]+'.png');lay=cv2.imread(T0+{'volt':'Layers_-_wisteria','ash':'Layers_-_soft_silver'}[who]+'.png')
HH,WW=main.shape[:2];AT=np.zeros((HH+1024,WW,3),np.uint8);AT[:HH]=main;AT[HH:,:2048]=face;TH=HH+1024;CG=(3080,HH+306)
def tidy(o):
    n=o.name.replace(' mesh','');return n
OBJ=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith(('Icosphere','Collider','Original'))]
if BL and any(o.name.startswith('Cargo') for o in OBJ):
    # the piece of the picture her cargo trousers use
    im=bpy.data.images['Gemini_Generated_Image_add1c00885c70c44.png'];cw_,ch_=im.size;px=np.empty(cw_*ch_*4,np.float32);im.pixels.foreach_get(px);px=px.reshape(ch_,cw_,4)[::-1,:,:3];px=(np.clip(px,0,1)*255).astype(np.uint8)[...,::-1]
    uu=[]
    for o in OBJ:
        if o.name.startswith('Cargo'):q=np.empty(len(o.data.loops)*2);o.data.uv_layers.active.data.foreach_get('uv',q);uu.append(q.reshape(-1,2))
    uu=np.concatenate(uu);print('cargo uv',uu.min(0),uu.max(0));cx0,cx1=max(0,int(uu[:,0].min()*cw_)-4),min(cw_,int(uu[:,0].max()*cw_)+5);cy0,cy1=max(0,int((1-uu[:,1].max())*ch_)-4),min(ch_,int((1-uu[:,1].min())*ch_)+5);cc=px[cy0:cy1,cx0:cx1];ck=min(1,1008/cc.shape[1],708/cc.shape[0]);cc=cv2.resize(cc,None,fx=ck,fy=ck,interpolation=cv2.INTER_AREA);AT[CG[1]:CG[1]+cc.shape[0],CG[0]:CG[0]+cc.shape[1]]=cc;print('cargo picture',cc.shape)
# where the neck looks in its own picture
nk=next(o for o in OBJ if tidy(o)=='Neck');u=np.empty(len(nk.data.loops)*2);nk.data.uv_layers.active.data.foreach_get('uv',u);u=u.reshape(-1,2);sh,sw_=skin.shape[:2];x0,x1=max(0,int(u[:,0].min()*sw_)-6),min(sw_,int(u[:,0].max()*sw_)+7);y0,y1=max(0,int((1-u[:,1].max())*sh)-6),min(sh,int((1-u[:,1].min())*sh)+7)
crop=skin[y0:y1,x0:x1];kk=min(1,1000/crop.shape[1],700/crop.shape[0]);cr=cv2.resize(crop,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA);NX,NY=2060,HH+300;AT[NY:NY+cr.shape[0],NX:NX+cr.shape[1]]=cr;print('neck picture',crop.shape,'->',cr.shape)
LX,LY=2060,HH+12;AT[LY-8:LY+264,LX-8:LX+264]=cv2.copyMakeBorder(lay,8,8,8,8,cv2.BORDER_REPLICATE);SW={};SX,SY=2400,HH+8;LGT=np.array([-.42,-.62,.66])
def strip(c):
    k=tuple(round(float(x),3) for x in c)
    if k not in SW:
        i=len(SW);SW[k]=i;t=np.linspace(0,1,256)[:,None];t=t*t*(3-2*t);s=np.clip(np.array(c)[None]*(.45+.95*t),0,1)**(1/2.2)*255;q,r=divmod(i,34);AT[SY+r*8:SY+r*8+8,SX+q*270:SX+q*270+256]=s[None,:,::-1]
    return SW[k]
def colour(m):
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    def near(s,d=0):
        if d>5:return None
        for l in s.links:
            n=l.from_node
            if n.type=='TEX_IMAGE' and n.image and n.image.size[0]<=8:return np.array(n.image.pixels[:3])**2.2 if n.image.colorspace_settings.name=='sRGB' else np.array(n.image.pixels[:3])
            for i in n.inputs:
                r=near(i,d+1)
                if r is not None:return r
        return None
    if b is None:return (.1,.1,.1)
    for k in('Base Color','Emission Color'):
        r=near(b.inputs[k])
        if r is not None:return r
    e=b.inputs['Emission Color'].default_value[:3] if b.inputs['Emission Strength'].default_value>.3 and max(b.inputs['Emission Color'].default_value[:3])>.05 else None
    return tuple(b.inputs['Base Color'].default_value[:3]) if e is None else tuple(e)
P_,N_,U_,W_,SF_,I_,PH_=[],[],[],[],[],{0:[],1:[],2:[]},[];at=0;tot=0;mats={};CH_V=[];CH_W=[]
for o in OBJ:
    name=tidy(o);me=o.data;print('new',name,len(me.vertices),flush=True)
    M=np.array(o.matrix_world);assert np.allclose(M,np.eye(4),atol=1e-4),name
    small=bool(BL) and name.split('.')[0] in('Flap','Forearm cell','Gauge needle','Grille','Headset','Laces','Latch','Pocket stud','Pouch','Pressure gauge','Cargo')
    gi={g.index:g.name for g in o.vertex_groups};own=np.zeros((len(me.vertices),44))
    for x in me.vertices:
        for q in x.groups:
            n_=gi[q.group]
            if n_ in BONE:own[x.index,BONE[n_]]+=q.weight
            elif n_.startswith('phys_') and n_.endswith('_L'):own[x.index,42]+=q.weight
            elif n_.startswith('phys_') and n_.endswith('_R'):own[x.index,43]+=q.weight
    hv=geo(o);hn=np.empty(len(me.vertices)*3);me.vertices.foreach_get('normal',hn);hn=hn.reshape(-1,3)
    # corners pushed apart at paint seams share a place: give them one soft normal
    ku,inv=np.unique(np.round(hv/2e-5).astype(np.int64),axis=0,return_inverse=True);inv=inv.ravel();sn_=np.stack([np.bincount(inv,hn[:,k]) for k in range(3)],1);sn_/=np.maximum(np.linalg.norm(sn_,axis=1,keepdims=True),1e-9);hn=sn_[inv];HT=cKDTree(hv)
    if not me.uv_layers:me.uv_layers.new(name='UVMap')
    uvl=me.uv_layers.active;uv=np.empty(len(me.loops)*2);uvl.data.foreach_get('uv',uv);uv=uv.reshape(-1,2);mi=np.empty(len(me.polygons),int);me.polygons.foreach_get('material_index',mi);ls=np.empty(len(me.polygons),int);me.polygons.foreach_get('loop_start',ls);lt=np.empty(len(me.polygons),int);me.polygons.foreach_get('loop_total',lt);lp=np.repeat(np.arange(len(ls)),lt);lv=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',lv);kind=np.zeros(len(mi),int)
    for i,m in enumerate(me.materials):
        q=mi[lp]==i
        if not q.any():continue
        big=[n.image for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and n.image.size[0]>8]
        if big:
            nm=big[0].name;x,y=uv[q,0],1-uv[q,1]
            if 'Face colour' in nm:x,y=np.clip(x%1.00001,.001,.999)*2048,HH+np.clip(y%1.00001,.002,.998)*1024
            elif 'complexion' in nm:x,y=NX+(x*sw_-x0)*kk,NY+(y*sh-y0)*kk
            elif 'Gemini' in nm:x,y=CG[0]+(x*cw_-cx0)*ck,CG[1]+(y*ch_-cy0)*ck
            elif 'Layers' in nm:x,y=LX+np.clip(x,0,1)*256,LY+np.clip(y,0,1)*256
            else:x,y=x*WW,y*HH
            uv[q,0]=x/WW;uv[q,1]=y/TH;mats[m.name]=nm
            if 'Coat panels' in m.name:kind[mi==i]=1
            elif 'Hood' in m.name:kind[mi==i]=2
        else:
            c=np.tile(np.array(colour(m),float),(q.sum(),1));ca=me.color_attributes.active_color
            if ca and ('Satin' in m.name or 'alloy' in m.name and 'links' not in m.name or 'LED' in m.name):
                z=np.empty(len(ca.data)*4);ca.data.foreach_get('color',z);z=z.reshape(-1,4)[:,:3];z=z[lv] if ca.domain=='POINT' else z;z=np.stack([np.bincount(lp,z[:,h])/lt for h in range(3)],1)[lp];c=z[q]
                if 'LED' in m.name:c=np.clip(c*1.0+np.array([.30,.07,.55]),0,1)
            c=np.round(np.clip(c,0,1)**.45*20)/20
            for z in np.unique(c,axis=0):
                w0=np.where(q)[0][(c==z).all(1)];j=strip(z**(1/.45));a,b=divmod(j,34);assert a<6,'too many colours';uv[w0,0]=(SX+a*270+4+248*(.5+.5*(hn[lv[w0]]@LGT)))/WW;uv[w0,1]=(SY+b*8+4)/TH
            mats[m.name]=[tuple(np.round(z,2).tolist()) for z in np.unique(c,axis=0)][:4]
    uv[:,1]=1-uv[:,1];uvl.data.foreach_set('uv',uv.ravel());at_=me.attributes.new('kind','INT','FACE');at_.data.foreach_set('value',kind)
    while len(me.uv_layers)>1:me.uv_layers.remove(next(x for x in me.uv_layers if not x.active))
    for m in list(o.modifiers):o.modifiers.remove(m)
    for a in list(me.color_attributes):me.color_attributes.remove(a)
    if me.has_custom_normals:
        bpy.context.view_layer.objects.active=o;bpy.ops.mesh.customdata_custom_splitnormals_clear()
    b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1.5e-5);bmesh.ops.triangulate(b,faces=b.faces);b.to_mesh(me);b.free();n0=len(me.polygons);want=WANT.get(name,1e9)
    if n0>want:
        # the face keeps more of its corners than the back of the head
        d=o.modifiers.new('d','DECIMATE');d.ratio=want/n0
        if name=='Head':
            vg=o.vertex_groups.new(name='slim_');v=geo(o)
            for i,p in enumerate(v):vg.add([i],float(np.clip(.25+(p[1]+.075)*9,.22,1)),'REPLACE')
            d.vertex_group='slim_';d.vertex_group_factor=1.
        d.use_collapse_triangulate=True;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='d')
    me=o.data;v=geo(o);nn=np.empty(len(v)*3);me.vertices.foreach_get('normal',nn);nn=nn.reshape(-1,3);dist,ii=HT.query(v,3);cand=hn[ii];dot=(cand*nn[:,None]).sum(2);cw=(dot>.35)/(dist+1e-4);nm=(cand*cw[:,:,None]).sum(1)+nn*1e-3;nm/=np.linalg.norm(nm,axis=1,keepdims=True)
    j_=HT.query(v)[1];mine=own[j_]
    pick={'Hem':['Jacket'],'Hem.001':['Jacket'],'Hem.002':['Jacket'],'Hem.003':['Jacket'],'Necklace links':['Torso','Neck'],'Waist links':['Denim','Torso'],'Temple layers':['Head']}.get(name,[name]);w,s,dd=nearest(v,nn,pick) if not small else (mine[:,:42]/np.maximum(mine[:,:42].sum(1,keepdims=True),1e-9),-np.ones(len(v),int),np.zeros(len(v)))
    if name=='Waist links':s[:]=-1
    if name=='Temple layers':w[:]=0;w[:,S['alias']['head']]=1
    # links are stiff: a whole ring follows one place
    if 'links' in name:
        e=np.array([x.vertices[:] for x in me.edges]);l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(v),len(v))),directed=False)[1]
        for c in range(l.max()+1):w[l==c]=w[l==c].mean(0)
    # the share of each corner that rides on the two soft bones, taken off the bones it had
    ph=mine[:,42:44]/np.maximum(mine.sum(1,keepdims=True),1e-9) if who=='volt' else np.zeros((len(v),2))
    if 'links' in name:
        for c in range(l.max()+1):ph[l==c]=ph[l==c].mean(0)
    w=np.concatenate([w*(1-ph.sum(1,keepdims=True)),ph],1)
    od=np.argsort(-w,1)[:,4:];np.put_along_axis(w,od,0,1);w/=w.sum(1,keepdims=True);gl=np.stack([v[:,0],v[:,2],-v[:,1]],1)
    soft=np.zeros((len(v),11));isf=s>=0
    for g in np.unique(s[isf]):
        q=np.where(s==g)[0];ids=np.where(G==g)[0];C=npos[ids]
        if rope[ids].any(): # hangs like a rope: ride on the nearest piece of it
            A,B=C[:-1],C[1:];ab=B-A;t=np.clip(((gl[q][:,None]-A)*ab).sum(2)/(ab*ab).sum(1),0,1);c=A+t[:,:,None]*ab;dq=np.linalg.norm(gl[q][:,None]-c,axis=2);k=dq.argmin(1);r=np.arange(len(q));soft[q,0]=ids[k];soft[q,1]=ids[k+1];soft[q,4]=1-t[r,k];soft[q,5]=t[r,k];soft[q,8:]=gl[q]-c[r,k]
        else:
            m=min(4,len(ids));d,k=cKDTree(C).query(gl[q],m);d=d.reshape(-1,m);k=k.reshape(-1,m);r=d[:,-1:]*1.02+1e-6;x=(1-(d/r)**2)**2/(d*d+4e-5)+1e-9;soft[q,:m]=ids[k];soft[q,4:4+m]=x/x.sum(1,keepdims=True)
    print('   ->',len(me.polygons),'tris, soft',isf.sum(),'far mm',round(1000*np.quantile(dd,.98),1),flush=True);tot+=len(me.polygons)
    uv=np.empty(len(me.loops)*2);me.uv_layers.active.data.foreach_get('uv',uv);uv=np.round(uv.reshape(-1,2)*65535).astype(int);lv=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',lv);kd=np.empty(len(me.polygons),int);me.attributes['kind'].data.foreach_get('value',kd)
    q,first,inv=np.unique(np.c_[lv,uv],axis=0,return_index=True,return_inverse=True);inv=inv.ravel();vi=q[:,0];CH_V.append(gl);CH_W.append(w[:,42:44].copy());P_.append(gl[vi]);N_.append(np.stack([nm[:,0],nm[:,2],-nm[:,1]],1)[vi]);U_.append(q[:,1:]);W_.append(w[vi]);SF_.append(np.c_[soft[vi],isf[vi]]);t=inv.reshape(-1,3)+at
    for k in(0,1,2):I_[k].append(t[kd==k].ravel())
    at+=len(q)
print('strips',len(SW));print('TOTAL',tot,'tris',at,'corners');assert at<65536
for k,v in mats.items():print('  ',k,'->',v)
P,N,Ug,W,SF=map(np.concatenate,(P_,N_,U_,W_,SF_));od=np.argsort(SF[:,11]<.5,kind='stable');inv=np.empty(at,int);inv[od]=np.arange(at);P,N,Ug,W,SF=P[od],N[od],Ug[od],W[od],SF[od];ns=int((SF[:,11]>.5).sum())
si=np.argsort(-W,1)[:,:4];sw4=np.take_along_axis(W,si,1);out={};blob=io.BytesIO()
def put(n,a):
    a=np.ascontiguousarray(a);blob.write(b'\0'*(-blob.tell()%4));out[n]=[{'i1':'Int8Array','u1':'Uint8Array','i2':'Int16Array','u2':'Uint16Array','u4':'Uint32Array','f4':'Float32Array'}[a.dtype.str[1:]],blob.tell(),a.size];blob.write(a.tobytes())
K=32767/2.048
put('pos',np.hstack([np.round(P*K),np.zeros((at,1))]).astype('<i2'));put('nrm',np.hstack([np.round(N*127),np.zeros((at,1))]).astype('i1'));uv=Ug.copy();uv[:,1]=65535-uv[:,1];put('uv',np.clip(uv,0,65535).astype('<u2'));put('si',si.astype('u1'));put('sw',np.round(sw4*255).astype('u1'))
for g in(0,1,2):put(f'i{g}',inv[np.concatenate(I_[g])].astype('<u2'));print('group',g,out[f'i{g}'][2]//3)
s=SF[:ns];put('ni',s[:,:4].astype('<u2'));put('nw',np.round(s[:,4:8]*65535).astype('<u2'));put('off',np.round(s[:,8:11]*K).astype('<i2'))
bi=np.array(S['bi']).reshape(-1,4).copy();bw=np.array(S['bw'],float).reshape(-1,4).copy();joint=np.array(S['joint'],float).reshape(-1,3);par=list(np.maximum(0,S['parent']))
if who=='volt':
    PO=P[SF[:,11]<.5];PW=W[SF[:,11]<.5][:,42:44]
    # what the painted jacket says, else the skin right behind a point of cloth
    JV=np.concatenate(CH_V);JW=np.concatenate(CH_W);d,k=cKDTree(JV).query(npos,4);q=np.exp(-(d/.02)**2)+1e-9;q/=q.sum(1,keepdims=True);ph=(JW[k]*q[...,None]).sum(1)*np.exp(-(np.maximum(0,d[:,0]-.012)/.02)**2)[:,None];ph[ph<.01]=0;n_=0
    for i in np.where(ph.sum(1)>0)[0]:
        W1=np.zeros(44)
        for a,b in zip(bi[i],bw[i]):W1[a]+=b
        W1*=1-ph[i].sum();W1[42:]+=ph[i];o_=np.argsort(-W1)[:4];bi[i]=o_;bw[i]=W1[o_]/W1[o_].sum();n_+=1
    print('cloth points that ride on soft bones',n_,'most',ph.max(0).round(2))
    joint=np.r_[joint,[[.058,1.283,.078],[-.058,1.283,.078]]];par+=[3,3]
f=lambda x:np.array(x,'<f4').ravel();u=lambda x:np.array(x,'<i8').ravel().astype('<u4')
put('joint',np.concatenate([f(joint),f(S['axis'])]));put('parent',u(par))
for k,v in(('rest',S['pos']),('nor',S['nor']),('bw',bw),('maxd',S['maxd']),('stiff',S['stiff'])):put(k,f(v))
put('bi',u(bi));put('att',u([4294967295 if x<0 else x for x in S['att']]));put('rope',u(S['rope']));put('ci',u(con[:,:2]));put('cl',f(con[:,2]));put('cs',f(con[:,3]))
cv2.imwrite(f'out/{who}_paint.png',AT);w=io.BytesIO();Image.fromarray(AT[...,::-1]).save(w,'WEBP',quality=80,method=6);put('img',np.frombuffer(w.getvalue(),'u1'))
h=json.dumps(dict(a=out,verts=at,soft=ns,nodes=len(npos),links=len(con),garment=S['garment'],tall=TH)).encode();h+=b' '*(-len(h)%4);raw=struct.pack('<I',len(h))+h+blob.getvalue();z=gzip.compress(raw,9);open(f'out/{who}.pack','wb').write(z);print(who,'soft',ns,'img',len(w.getvalue())//1024,'KB, pack',len(z)//1024,'KB')
