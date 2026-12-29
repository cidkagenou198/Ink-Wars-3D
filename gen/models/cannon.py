"""His cannon for the game: his own textures in layers, soft shadows kept on the corners, five moving parts, small numbers, gzip."""
import bpy,numpy as np,json,struct,gzip,io,math
from PIL import Image
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='/mnt/user-data/uploads/0660ca21-InkCannon-Game.glb');s=bpy.context.scene
O=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Icosphere') and o.name!='InkFill']
def up(o):
    r=[]
    while o:r.append(o.name);o=o.parent
    return r
def part(o):
    n=up(o);return 4 if 'PumpHandle' in n else 3 if 'Needle' in n else 2 if 'PitchPivot' in n else 1 if 'YawPivot' in n else 0
PIV={n:np.array(bpy.data.objects[n].matrix_world.translation) for n in('Needle','PumpHandle','PitchPivot')};PT={o.name:part(o) for o in O}
bpy.data.objects.remove(bpy.data.objects['InkFill']);LAY=[];INFO={}
for m in bpy.data.materials:
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not b:continue
    i=b.inputs['Base Color'];img=None
    if i.links:
        n=i.links[0].from_node
        while n.type!='TEX_IMAGE':n=[l.from_node for x in n.inputs for l in x.links][0]
        img=n.image.name
        if img not in LAY:LAY.append(img)
    INFO[m.name]=(LAY.index(img) if img else 255,[1,1,1] if img else list(i.default_value[:3]),b.inputs['Metallic'].default_value,b.inputs['Roughness'].default_value)
print(LAY)
for o in O:
    if o.data.shape_keys:o.shape_key_clear()
    o.data=o.data.copy()
W={o.name:o.matrix_world.copy() for o in O}
for o in O:o.data.transform(W[o.name]);o.parent=None
bpy.context.view_layer.update()
for o in O:o.matrix_world.identity();o.data.color_attributes.new('ao','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=o.data.color_attributes['ao'];o.hide_render=o.name=='Tank'
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=64;w=bpy.data.worlds.new('w');s.world=w;w.light_settings.distance=.35;s.render.bake.target='VERTEX_COLORS';bpy.ops.object.select_all(action='DESELECT')
for o in O:
    if o.name!='Tank':o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.bake(type='AO')
R=[]
for o in O:
    me=o.data;me.calc_loop_triangles();lo=np.array([t.loops for t in me.loop_triangles]).ravel();pi=np.repeat(np.array([t.polygon_index for t in me.loop_triangles]),3);lv=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',lv);v=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);n=np.empty(len(me.loops)*3);me.corner_normals.foreach_get('vector',n);n=n.reshape(-1,3);uv=np.empty(len(me.loops)*2);me.uv_layers.active.data.foreach_get('uv',uv);uv=uv.reshape(-1,2);ao=np.empty(len(me.vertices)*4);me.color_attributes['ao'].data.foreach_get('color',ao);ao=ao.reshape(-1,4)[:,0] if o.name!='Tank' else np.ones(len(me.vertices))
    mi=np.array([p.material_index for p in me.polygons])[pi];ms=[x.name for x in me.materials];kd=np.array([1 if x=='Team ink' else 2 if x=='Glass' else 0 for x in ms])[mi];I=[INFO[x] for x in ms]
    u=uv[lo].reshape(-1,3,2);u=u-np.floor(u.mean(1,keepdims=True));u=u.reshape(-1,2)
    R.append(np.c_[v[lv[lo]],n[lo],u,kd,np.full(len(lo),PT[o.name]),np.array([x[0] for x in I])[mi],ao[lv[lo]],np.array([x[1] for x in I])[mi],np.array([x[2] for x in I])[mi],np.array([x[3] for x in I])[mi]])
A=np.concatenate(R);SC=6.6/PIV['PitchPivot'][2];g=lambda a:np.stack([-a[:,1],a[:,2],-a[:,0]],1);P=g(A[:,:3])*SC;N=g(A[:,3:6]);uv=A[:,6:8];print('uv',uv.min(0),uv.max(0),'ao',A[:,11].min(),A[:,11].mean(),A[:,11].max())
UV=4096;assert np.abs(uv).max()*UV<32767
f=np.c_[np.round(P*2000),np.round(N*127),np.round(uv*UV),A[:,8:11],np.round(np.clip(A[:,11],0,1)*31)*8,np.round(np.clip(A[:,12:15],0,1)**.4545*255),np.round(A[:,15:17]*255)].astype(np.int64);q,inv=np.unique(f,axis=0,return_inverse=True);inv=inv.ravel().reshape(-1,3);nv=len(q);print('corners',nv,'tris',len(inv));assert nv<65536
out={};blob=io.BytesIO()
def put(k,a):
    a=np.ascontiguousarray(a);blob.write(b'\0'*(-blob.tell()%4));out[k]=[{'i1':'Int8Array','u1':'Uint8Array','i2':'Int16Array','u2':'Uint16Array'}[a.dtype.str[1:]],blob.tell(),a.size];blob.write(a.tobytes())
put('pos',np.c_[q[:,:3],np.zeros(nv)].astype('<i2'));put('nrm',np.c_[q[:,3:6],q[:,16]//2].astype('i1'));u=q[:,6:8].copy();u[:,1]=UV-u[:,1];put('uv',u.astype('<i2'));put('k',q[:,8:12].astype('u1'));put('c',q[:,12:16].astype('u1'));kt=q[inv[:,0],8];put('i0',inv[kt!=2].astype('<u2').ravel());put('i1',inv[kt==2].astype('<u2').ravel())
tot=0
for i,n in enumerate(LAY):
    im=bpy.data.images[n];a=np.empty(im.size[0]*im.size[1]*4,np.float32);im.pixels.foreach_get(a);a=(np.clip(a.reshape(im.size[1],im.size[0],4)[::-1],0,1)*255).astype('u1');a[a[...,3]<10]=0;x=Image.fromarray(a).resize((768,768),Image.LANCZOS);w=io.BytesIO();(x if a[...,3].min()<250 else x.convert('RGB')).save(w,'WEBP',quality=72,alpha_quality=50,method=6);put(f't{i}',np.frombuffer(w.getvalue(),'u1'));tot+=len(w.getvalue());print(n,len(w.getvalue())//1024)
gp=lambda q:(g(np.array([q]))[0]*SC).round(3).tolist();tk=A[:,8]==2;tb=[P[tk].min(0).round(3).tolist(),P[tk].max(0).round(3).tolist()]
h=json.dumps(dict(a=out,verts=nv,layers=len(LAY),needle=gp(PIV['Needle']),pump=gp(PIV['PumpHandle']),tank=tb)).encode();h+=b' '*(-len(h)%4);z=gzip.compress(struct.pack('<I',len(h))+h+blob.getvalue(),9);open('out/cannon.pack','wb').write(z);print('img KB',tot//1024,'pack KB',len(z)//1024)
