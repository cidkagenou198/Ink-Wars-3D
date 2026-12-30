"""The six guns from the Inkworks pack, made ready for the game: fitted to the hands and reloads it already has,
cut into parts that can move, small numbers, gzip. Reads the pieces gun_parts.py wrote. python3 guns.py <pieces folder>
Parts: 0 body, 1 magazine, 2 slide, barrels, crank or bolt, 4 hammers, 10 to 16 loose parts that Blood moves (src/motion.blood).
Dual Sync is one pistol; the game mirrors it for the left hand."""
import numpy as np,sys,json,struct,gzip,io,os
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import dijkstra
D=sys.argv[1]+'/';OUT=os.path.dirname(os.path.abspath(__file__))+'/../'
MATS=['Obsidian','Rubber','Worn steel','Bore','Nickel','Team ink','Gunmetal','Brass','Pinstripe','Gauge porcelain','Valve glow','Oxidised bronze','Glass','Reservoir','Oak','Cast iron','Enamel','Red paint']
M={n:i for i,n in enumerate(MATS)};NAME=['Amp-Fire','Street-Riot','Bass-Cannon','Cyber-Pulse','Dual-Sync-R','Synth-Wave']
FIT=[(11.7,-.2,-.88),(15.5,-.9,-.25),(13.5,-.55,-1.35),(17.3,-.6,-1.0),(16.9,-.05,-1.25),(10.7,-.3,-.6)]
def box(a,b,m,part,r=.03):
    # a block with its edges cut off
    a,b=np.array(a,float),np.array(b,float);T=[];N=[]
    for ax in range(3):
        u,w=[(1,2),(2,0),(0,1)][ax]
        for s in(0,1):
            p=np.zeros((4,3));p[:,ax]=(a,b)[s][ax];p[:,u]=[a[u]+r,b[u]-r,b[u]-r,a[u]+r];p[:,w]=[a[w]+r,a[w]+r,b[w]-r,b[w]-r]
            if not s:p=p[::-1]
            n=np.zeros(3);n[ax]=1 if s else -1
            for t in((0,1,2),(0,2,3)):T.append(p[list(t)]);N.append([n]*3)
    for ax in range(3):
        u,w=[(1,2),(2,0),(0,1)][ax]
        for su in(0,1):
            for sw in(0,1):
                nu,nw=(1 if su else -1),(1 if sw else -1);q=np.zeros((4,3));q[:,ax]=[a[ax]+r,b[ax]-r,b[ax]-r,a[ax]+r];U,W=(a,b)[su][u],(a,b)[sw][w]
                q[0,u]=q[1,u]=U;q[0,w]=q[1,w]=W-nw*r;q[2,u]=q[3,u]=U-nu*r;q[2,w]=q[3,w]=W;n=np.zeros(3);n[u]=nu;n[w]=nw;n/=2**.5
                if np.cross(q[1]-q[0],q[2]-q[0])@n<0:q=q[::-1]
                for t in((0,1,2),(0,2,3)):T.append(q[list(t)]);N.append([n]*3)
    T=np.array(T);return T,np.array(N,float),np.full(len(T),m),np.full(len(T),part)
def geodesic(v):
    # how far along a hose every corner is, from 0 at one end to 1 at the other
    f=v.reshape(-1,3);u,inv=np.unique(np.round(f*2000).astype(int),axis=0,return_inverse=True);inv=inv.ravel();P=u/2000.;t=inv.reshape(-1,3);e=np.r_[t[:,:2],t[:,1:],t[:,[2,0]]];w=np.linalg.norm(P[e[:,0]]-P[e[:,1]],axis=1)+1e-6
    g=coo_matrix((w,(e[:,0],e[:,1])),(len(P),len(P))).tocsr();a=dijkstra(g,False,indices=0);i=np.argmax(np.where(np.isfinite(a),a,-1));d=dijkstra(g,False,indices=i);j=np.argmax(np.where(np.isfinite(d),d,-1));d2=dijkstra(g,False,indices=j);k=d/(d+d2);k=(k-k.min())/(k.max()-k.min());return k[inv],P,k
def nodes(P,k,n=16):
    q=np.linspace(0,1,n);out=[]
    for x in q:
        w=np.exp(-((k-x)/.035)**2);out.append((P*w[:,None]).sum(0)/w.sum())
    return np.array(out)
def ears(P):
    # cuts a flat outline into triangles that stay inside it
    idx=list(range(len(P)));T=[];cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);guard=0
    while len(idx)>3 and guard<999:
        guard+=1;best=None
        for i in range(len(idx)):
            a,b,c=idx[i-1],idx[i],idx[(i+1)%len(idx)];k=cr(P[a],P[b],P[c])
            if k<=1e-9:
                if abs(k)<1e-9:best=(9e9,i,False);break
                continue
            if any(cr(P[a],P[b],P[j])>-1e-9 and cr(P[b],P[c],P[j])>-1e-9 and cr(P[c],P[a],P[j])>-1e-9 for j in idx if j not in(a,b,c)):continue
            q=k/max(np.linalg.norm(P[a]-P[b]),np.linalg.norm(P[b]-P[c]),np.linalg.norm(P[c]-P[a]))**2
            if best is None or q>best[0]:best=(q,i,True)
        if best is None:break
        if best[2]:T.append((idx[best[1]-1],idx[best[1]],idx[(best[1]+1)%len(idx)]))
        idx.pop(best[1])
    if len(idx)==3:T.append(tuple(idx))
    return T
def mend(v,nn,keys):
    # flat faces with a dent in their outline came as fans that fold over themselves; cut those again
    g=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);n=nn.mean(1);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);bad=((g*n).sum(1)<-1e-9);kill=np.zeros(len(v),bool);new=[]
    # and some of those folds were given a normal that points the wrong way too: a flat neighbour that faces backwards
    G=g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-12);area=np.linalg.norm(g,axis=1);seen={}
    for q in range(len(v)):
        r=[tuple(np.round(x,3)) for x in v[q]]
        for a,b in((0,1),(1,2),(2,0)):seen.setdefault((keys[q],frozenset((r[a],r[b]))),[]).append(q)
    for L in seen.values():
        for a in L:
            for b in L:
                if a<b and G[a]@G[b]<-.9999 and area[a]>1e-6 and area[b]>1e-6 and abs((v[b].mean(0)-v[a].mean(0))@G[a])<1e-3:bad[a if area[a]<area[b] else b]=True
    for t in np.where(bad)[0]:
        if kill[t]:continue
        flat=(keys==keys[t])&(np.abs(np.abs(G@G[t])-1)<1e-3)&(np.abs((v-v[t,0])@G[t]).max(1)<2e-3);way=g[flat].sum(0);n[t]=way/np.linalg.norm(way);same=flat;_=(keys==keys[t])&(np.abs(n@n[t]-1)<1e-3)&(np.abs((v[:,0]-v[t,0])@n[t])<2e-3);E={}
        for q in np.where(same)[0]:
            r=[tuple(np.round(x,3)) for x in v[q]]
            for a,b in((0,1),(1,2),(2,0)):
                if (r[b],r[a]) in E and E[(r[b],r[a])]>0:E[(r[b],r[a])]-=1
                else:E[(r[a],r[b])]=E.get((r[a],r[b]),0)+1
        nx={a:b for (a,b),c in E.items() if c>0 and a!=b};loops=[]
        while nx:
            a=next(iter(nx));L=[a];b=nx.pop(a)
            while b!=a and b in nx:L.append(b);b=nx.pop(b)
            loops.append((L,b==a))
        if len(loops)!=1 or not loops[0][1]:print('  left as it was',keys[t],[len(l[0]) for l in loops]);continue
        L=np.array(loops[0][0]);u=np.cross(n[t],[0,0,1.] if abs(n[t][2])<.9 else [1.,0,0]);u/=np.linalg.norm(u);w=np.cross(n[t],u);T=ears(np.c_[L@u,L@w]);kill|=same;new.append((L[np.array(T)],n[t],t))
    return kill,new
STR=np.zeros((6,2,16,3));INFO=[];blob=io.BytesIO();head={};SOLID=[]
def put(k,a):
    a=np.ascontiguousarray(a);blob.write(b'\0'*(-blob.tell()%4));head[k]=[{'i1':'Int8Array','u1':'Uint8Array','i2':'Int16Array','u2':'Uint16Array'}[a.dtype.str[1:]],blob.tell(),a.size];blob.write(a.tobytes())
Q=3400
for g,n in enumerate(NAME):
    z=np.load(D+n+'.npz');S,x,y=FIT[g];v=z['v'].astype(float);nn=z['n'].astype(float);v=np.stack([-v[...,0]*S+x,v[...,2]*S+y,v[...,1]*S],-1);nn=np.stack([-nn[...,0],nn[...,2],nn[...,1]],-1);m=z['m'].copy();p=z['p'];o=z['names'][z['o']];kill,new=mend(v,nn,p)
    for V,N1,t in new:k=len(V);v=np.r_[v[~kill],V] if 0 else np.r_[v,V];nn=np.r_[nn,np.broadcast_to(N1,(k,3,3))];m=np.r_[m,np.full(k,m[t])];p=np.r_[p,np.full(k,p[t])];o=np.r_[o,np.full(k,o[t])];kill=np.r_[kill,np.zeros(k,bool)]
    if kill.any():print(n,'cut again',kill.sum());v,nn,m,p,o=v[~kill],nn[~kill],m[~kill],p[~kill],o[~kill]
    part=np.zeros(len(m),int);T=np.zeros((len(m),3));sid=np.zeros(len(m),int);tank=np.full(len(m),-1);drop=np.zeros(len(m),bool)
    lo=np.zeros((p.max()+1,3));hi=lo.copy()
    for q in range(p.max()+1):a=v[p==q].reshape(-1,3);lo[q],hi[q]=a.min(0),a.max(0)
    LO,HI=lo[p],hi[p];C=(LO+HI)/2;is_=lambda *q:np.isin(p,q)
    def fit(k,c0,c1,s):v[k]=(v[k]-c0)*s+np.array(c1)
    ropes=[];needle=pump=None
    if g==0:
        mag=(o=='Woofer drum')&~is_(319,320,322);fit(mag,np.array([2.25,-1.695,0]),[2.10,-1.46,0],np.array([.95,.90,.90]));part[mag]=1
        cone=is_(300)&np.isin(m,[M['Obsidian'],M['Rubber'],M['Worn steel'],M['Nickel'],M['Gunmetal']]);part[cone]=10
        ropes=[322,320];part[(C[:,0]>.7)&(C[:,2]>.6)&(C[:,1]>.6)&(C[:,1]<1.2)&np.isin(m,[M['Worn steel'],M['Nickel']])&(LO[:,2]>.55)&(C[:,0]<2.2)]=2
        extra=[box([.75,.92,-1.16],[1.05,1.16,-.78],M['Worn steel'],2),box([.68,.86,-1.30],[1.12,1.22,-1.12],M['Nickel'],2)]
    if g==1:
        part[o=='Twin bells']=2;part[(o=='Walnut')&(np.abs(C[:,2])>1.1)]=2;mag=(o=='Glass')&~is_(34,49);part[is_(34,49)]=2;fit(mag,np.array([2.97,-1.265,0]),[3.10,-.94,0],np.array([.885,.84,.84]));part[mag]=1;part[is_(106,107)]=4;ropes='chain';extra=[]
    if g==2:
        part[(o=='Tank')&~is_(177,211,185,202)]=1;part[is_(37,40,43,45)]=2;part[is_(56,64,74)]=10;part[is_(100,102)]=11;part[is_(122,123,124,125,126)]=12;part[(m==M['Brass'])&(o=='Horn')&(C[:,0]>4.6)]=12;ropes=[46,92];extra=[]
    if g==3:
        mag=(o=='Cartridge')&~is_(19);v[mag]+=[.10,.08,0];part[mag]=1;part[is_(125)]=10;part[is_(130)]=11;part[is_(139)]=12;ropes=[120,189]
        part[(LO[:,2]>.62)&(HI[:,2]<.9)&(m==M['Worn steel'])&(C[:,0]>.2)&(C[:,0]<2.1)&(C[:,1]>.5)&(C[:,1]<1.1)]=2
        extra=[box([3.36,.98,-.74],[3.62,1.20,-.56],M['Worn steel'],2),box([3.28,.92,-.92],[3.70,1.26,-.72],M['Nickel'],2)]
    if g==4:
        part[is_(0,1,9)|((m==M['Bore'])&(C[:,0]>4.4))]=2;part[is_(10,18,20,21,22,23,31,32)]=10;part[is_(135,138)]=12;part[is_(106,109)]=14;part[is_(95)]=1
        c,s=np.cos(-.30),np.sin(-.30);turn=lambda b:((lambda a:np.stack([a[...,0]*c-a[...,1]*s,a[...,0]*s+a[...,1]*c,a[...,2]],-1))(b[0]-np.array([-.35,-1.6,0]))+np.array([-.35,-1.6,0]),(lambda a:np.stack([a[...,0]*c-a[...,1]*s,a[...,0]*s+a[...,1]*c,a[...,2]],-1))(b[1]),b[2],b[3])
        extra=[turn(box([-.78,-2.72,-.27],[.08,-.45,.27],M['Glass'],1,.05)),turn(box([-.80,-.62,-.30],[.10,-.44,.30],M['Worn steel'],1)),turn(box([-.81,-1.7,-.30],[-.74,-.5,.30],M['Gunmetal'],1,.01))]
    if g==5:
        drop|=(o=='Mixer')&(m==M['Team ink'])&(C[:,1]<-.35)&(C[:,2]<-.2)
        mag=is_(1,2,3,6,7,8,9,13,14,15,16,17,18,19,50,52,53,54,55,56,57,73,78)
        v[mag]=(v[mag]-np.array([1.01,-.533,0]))*np.array([.66,1.18,1.18])+np.array([1.02,-.66,0]);k=is_(0);w=np.clip((4.45-v[k][...,0])/.7,0,1);w=w*w*(3-2*w);v[k]-=np.stack([w*.96,w*.13,w*0],-1);part[mag]=1;part[is_(97,88,69)]=2
        keys=[q for q in range(p.max()+1) if (p==q).sum()==28 and m[p==q][0] in(M['Gauge porcelain'],M['Bore']) and lo[q][1]>.6 and hi[q][2]<-.6]
        keys.sort(key=lambda q:lo[q][0]+hi[q][0]);print('keys',len(keys));[part.__setitem__(p==q,10+(i*5)%6) for i,q in enumerate(keys)];part[o=='Optics']=16;extra=[]
    # glass doubles as the ink inside; the still ink of the model goes
    drop|=(m==M['Reservoir']);tanks=[]
    for q in np.unique(p[m==M['Glass']]):
        k=(p==q)&(m==M['Glass']);a=v[k].reshape(-1,3);tank[k]=len(tanks);tanks.append([*((a.min(0)+a.max(0))/2).round(3).tolist(),round(float((a.max(0)-a.min(0))[1]/2),3)])
    if ropes=='chain':
        k=np.where(o=='Chain')[0];ids=np.unique(p[k]);cen=np.array([v[p==q].reshape(-1,3).mean(0) for q in ids]);i=np.argmax(cen[:,0]);order=[i];left=set(range(len(ids)))-{i}
        while left:j=min(left,key=lambda j:np.linalg.norm(cen[j]-cen[order[-1]]));order.append(j);left-={j}
        L=cen[order];seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];seg/=seg[-1];nd=np.stack([np.interp(np.linspace(0,1,16),seg,L[:,a]) for a in range(3)],1);STR[g,0]=nd
        A,B=nd[:-1],nd[1:];f=v[k].reshape(-1,3);ab=B-A;t=np.clip(((f[:,None]-A)*ab).sum(2)/(ab*ab).sum(1),0,1);dd=np.linalg.norm(f[:,None]-(A+t[...,None]*ab),axis=2);j=dd.argmin(1);T[k]=((j+t[np.arange(len(f)),j])/15).reshape(-1,3);sid[k]=1
    else:
        for r,q in enumerate(ropes):
            k=np.where(p==q)[0];t,P,kk=geodesic(v[k]);T[k]=t.reshape(-1,3);sid[k]=r+1;STR[g,r]=nodes(P,kk)
    keep=~drop;v,nn,m,part,T,sid,tank=v[keep],nn[keep],m[keep],part[keep],T[keep],sid[keep],tank[keep]
    for V,NN,mm,pp in extra:
        t=np.full(len(mm),-1)
        if mm[0]==M['Glass']:a=V.reshape(-1,3);t[:]=len(tanks);tanks.append([*((a.min(0)+a.max(0))/2).round(3).tolist(),round(float((a.max(0)-a.min(0))[1]/2),3)])
        v=np.r_[v,V];nn=np.r_[nn,NN];m=np.r_[m,mm];part=np.r_[part,pp];T=np.r_[T,np.zeros((len(mm),3))];sid=np.r_[sid,np.zeros(len(mm),int)];tank=np.r_[tank,t]
    SOLID.append(dict(v=np.round(v,3).ravel().tolist(),n=np.round(nn.mean(1),2).ravel().tolist()))
    # a soft normal for the drawn outline
    f=v.reshape(-1,3);key=np.c_[np.round(f*500).astype(int),np.repeat(part,3)];_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();N=nn.reshape(-1,3);N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);sm=np.stack([np.bincount(inv,N[:,a]) for a in range(3)],1);sm/=np.maximum(np.linalg.norm(sm,axis=1,keepdims=True),1e-6);sm=sm[inv]
    # extra byte: strand 1 or 2 with the way along it, or which tank a glass belongs to
    e=np.where(np.repeat(sid,3)>0,np.round(T.ravel()*32000)+np.repeat(sid,3)*0,0);e=np.where(np.repeat(sid,3)==2,-1-np.round(T.ravel()*32000),e);e=np.where(np.repeat(sid,3)==1,1+np.round(T.ravel()*32000),e);e=np.where(np.repeat(tank,3)>=0,np.repeat(tank,3),e)
    row=np.c_[np.round(f*Q),e,np.round(N*127),np.repeat(m,3),np.round(sm*127),np.repeat(part,3)].astype(int);q,inv=np.unique(row,axis=0,return_inverse=True);inv=inv.ravel().reshape(-1,3);assert len(q)<65536 and np.abs(q[:,:4]).max()<32768,(len(q),np.abs(q[:,:4]).max(0))
    bad=(inv[:,0]==inv[:,1])|(inv[:,1]==inv[:,2])|(inv[:,0]==inv[:,2]);inv,m,part=inv[~bad],m[~bad],part[~bad]
    put(f'{g}p',q[:,:4].astype('<i2'));put(f'{g}n',q[:,4:12].astype('i1'));inmag=np.isin(part,[1]+([10] if g==0 else []));gl=m==M['Glass'];runs=[]
    I=[inv[~gl&~inmag],inv[~gl&inmag],inv[gl&~inmag],inv[gl&inmag]]
    for k,a in enumerate(I):put(f'{g}i{k}',a.astype('<u2').ravel())
    a=v.reshape(-1,3);INFO.append(dict(lo=round(float(a[:,0].min()),3),hi=round(float(a[:,0].max()),3),tanks=tanks,verts=len(q),tris=len(inv)));print(n,'corners',len(q),'tris',[len(a) for a in I],'parts',{int(k):int((part==k).sum()) for k in np.unique(part)},'tanks',tanks)
h=json.dumps(dict(a=head,g=INFO)).encode();h+=b' '*(-len(h)%4);z=gzip.compress(struct.pack('<I',len(h))+h+blob.getvalue(),9);open(OUT+'guns.pack','wb').write(z);print('pack',len(z)//1024,'KB')
json.dump(SOLID,open('/tmp/solid.json','w'))
open(OUT+'../src/strands.blood','w').write('/// The hoses and the chain of the guns at rest, in gun space: six guns, two strands, sixteen points. Written by gen/models/guns.py.\nnamespace ink\n\npub const STRANDS: [f32; 576] = [\n'+'\n'.join('    '+', '.join(f'{x:.3f}' for x in r)+',' for r in STR.reshape(-1,12))+'\n]\n')
