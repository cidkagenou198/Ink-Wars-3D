"""Packs a character for the game: small numbers, soft corners first, gzip. Usage: pack.py folder name"""
import json,struct,sys,gzip,io,re,numpy as np
from PIL import Image
H,name=sys.argv[1:3]; b=open(f'{H}/{name}_final.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[20+n+8:]
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
def acc(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); t=np.dtype(CT[a['componentType']]); c=NC[a['type']]; s=v.get('byteStride',0)
    if s and s!=t.itemsize*c: return np.stack([np.frombuffer(B,t,c,o+k*s) for k in range(a['count'])])
    x=np.frombuffer(B,t,a['count']*c,o).reshape(-1,c); return x/np.iinfo(t).max if a.get('normalized') else x
S=json.load(open(f'{H}/soft2.json')); import base64; F=lambda k,t:np.frombuffer(base64.b64decode(S[k]),t)
key=lambda p:tuple(np.round(p*2e4).astype(int)); sp=F('bpos','<f4').reshape(-1,3); sn=F('bni','<u4').reshape(-1,4); sw=F('bnw','<f4').reshape(-1,4); so=F('boff','<f4').reshape(-1,3); look={key(np.asarray(p,np.float64)):i for i,p in enumerate(sp)}
names=[re.sub('[^A-Za-z0-9]','',j['nodes'][i]['name']) for i in j['skins'][0]['joints']]; JM=np.array([S['alias'][x] for x in names])
V=[];I={0:[],1:[],2:[]};at=0
for nd in j['nodes']:
    if 'mesh' not in nd: continue
    m=j['meshes'][nd['mesh']]
    for p in m['primitives']:
        A=p['attributes']; P=acc(A['POSITION']).astype(np.float64); k=len(P); q=j['materials'][p['material']]['name']; g=1 if 'Coat' in q else 2 if 'Hood' in q else 0
        soft=np.zeros((k,11)); s_=np.zeros(k,bool)
        if re.search('Jacket|Braid|bob|Denim|mane|Belt|Trousers|Chains|Necklace',m['name']+nd['name']):
            for i in range(k):
                t=look.get(key(P[i]))
                if t is not None and sw[t].sum()>0: soft[i,:4]=sn[t]; soft[i,4:8]=sw[t]; soft[i,8:]=so[t]; s_[i]=1
        V.append((P,acc(A['NORMAL']),acc(A['TEXCOORD_0']),JM[acc(A['JOINTS_0']).astype(int)],acc(A['WEIGHTS_0']),soft,s_)); I[g].append(acc(p['indices']).ravel().astype(np.int64)+at); at+=k
C=[np.concatenate([v[i] for v in V]) for i in range(7)]; od=np.argsort(~C[6],kind='stable'); inv=np.empty(at,int); inv[od]=np.arange(at); C=[c[od] for c in C]; ns=int(C[6].sum()); assert at<65536
out={}; blob=io.BytesIO()
def put(n,a):
    a=np.ascontiguousarray(a); blob.write(b'\0'*(-blob.tell()%4)); out[n]=[{'i1':'Int8Array','u1':'Uint8Array','i2':'Int16Array','u2':'Uint16Array','u4':'Uint32Array','f4':'Float32Array'}[a.dtype.str[1:]],blob.tell(),a.size]; blob.write(a.tobytes())
K=32767/2.048; assert np.abs(C[0]).max()<2.04
nr=C[1]/np.linalg.norm(C[1],axis=1,keepdims=True); put('pos',np.hstack([np.round(C[0]*K),np.zeros((at,1))]).astype('<i2')); put('nrm',np.hstack([np.round(nr*127),np.zeros((at,1))]).astype('i1')); uv=C[2]; print('uv',uv.min(),uv.max()); put('uv',np.round(np.clip(uv,0,1)*65535).astype('<u2')); put('si',C[3].astype('u1')); put('sw',np.round(C[4]*255).astype('u1'))
for g in(0,1,2): x=inv[np.concatenate(I[g])] if I[g] else np.zeros(0,int); put(f'i{g}',x.astype('<u2')); print('group',g,len(x)//3)
s=C[5][:ns]; put('ni',s[:,:4].astype('<u2')); put('nw',np.round(s[:,4:8]*65535).astype('<u2')); put('off',np.round(s[:,8:]*K).astype('<i2'))
f=lambda x:np.array(x,'<f4').ravel(); u=lambda x:np.array(x,'<i8').ravel().astype('<u4'); con=np.array(S['cons'],float)
put('joint',np.concatenate([f(S['joint']),f(S['axis'])])); put('parent',u(np.maximum(0,S['parent'])))
for k,v in(('rest',S['pos']),('nor',S['nor']),('bw',S['bw']),('maxd',S['maxd']),('stiff',S['stiff'])): put(k,f(v))
put('bi',u(S['bi'])); put('att',u([4294967295 if x<0 else x for x in S['att']])); put('rope',u(S['rope'])); put('ci',u(con[:,:2])); put('cl',f(con[:,2])); put('cs',f(con[:,3]))
im=Image.open(f'{H}/{name}_paint.jpg') if name=='volt' else Image.open(f'{H}/ash_paint.jpg'); print(im.size); w=io.BytesIO(); im.save(w,'WEBP',quality=80,method=6); put('img',np.frombuffer(w.getvalue(),'u1'))
h=json.dumps(dict(a=out,verts=at,soft=ns,nodes=len(S['pos']),links=len(con),garment=S['garment'])).encode(); h+=b' '*(-len(h)%4); raw=struct.pack('<I',len(h))+h+blob.getvalue(); z=gzip.compress(raw,9); open(f'{name}.pack','wb').write(z); print(name,at,'soft',ns,'img',len(w.getvalue())//1024,'KB raw',len(raw)//1024,'gz',len(z)//1024)
