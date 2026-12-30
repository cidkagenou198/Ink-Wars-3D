# splits every prop into its loose pieces: one npz per gun with verts, normals, tris, material, object, piece
import bpy,numpy as np,json
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
N=('Amp-Fire','Street-Riot','Bass-Cannon','Cyber-Pulse','Dual-Sync-L','Dual-Sync-R','Synth-Wave');MATS=['Obsidian','Rubber','Worn steel','Bore','Nickel','Team ink','Gunmetal','Brass','Pinstripe','Gauge porcelain','Valve glow','Oxidised bronze','Glass','Reservoir','Oak','Cast iron','Enamel','Red paint']
for n in N:
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'Inkworks/Original/{n}.glb');V=[];NN=[];M=[];O=[];P=[];at=0;names=[]
    for o in bpy.data.objects:
        if o.type!='MESH' or o.name.startswith('Ico'):continue
        me=o.data;me.calc_loop_triangles();v=np.array([x.co for x in me.vertices]);W=np.array(o.matrix_world);v=v@W[:3,:3].T+W[:3,3];t=np.array([x.vertices for x in me.loop_triangles]);lo=np.array([x.loops for x in me.loop_triangles]);cn=np.empty(len(me.loops)*3);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)@W[:3,:3].T;m=np.array([MATS.index(me.materials[x.material_index].name) for x in me.loop_triangles])
        u,inv=np.unique(np.round(v*2e4).astype(int),axis=0,return_inverse=True);inv=inv.ravel();q=inv[t];e=np.r_[q[:,:2],q[:,1:]];c=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(u),len(u))))[1][q[:,0]]
        V.append(v[t]);NN.append(cn[lo]);M.append(m);O.append(np.full(len(t),len(names)));P.append(c+at);at+=c.max()+1;names.append(o.name)
    np.savez(f'{n}.npz',v=np.concatenate(V),n=np.concatenate(NN),m=np.concatenate(M),o=np.concatenate(O),p=np.concatenate(P),names=names);print(n,at,'pieces')
