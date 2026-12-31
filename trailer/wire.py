"""The layout as a drawing: edges of the guns and the arena, from the same shot pack and lens."""
import struct,sys,numpy as np
from PIL import Image,ImageDraw
b=open('packs/board.pack','rb').read();W=np.frombuffer(b,'<u4');F=np.frombuffer(b,'<f4');at=5;M=[]
for _ in range(W[1]):
    n,t=int(W[at]),int(W[at+1]);at+=2;M.append((F[at:at+n*8].reshape(-1,8)[:,:3],W[at+n*8:at+n*8+t].reshape(-1,3)));at+=n*8+t
for _ in range(W[2]):at+=1+(int(W[at])+3)//4
at+=16*int(W[3]);k=int(sys.argv[1]);w,h=1280,720
for i in range(k+1):
    p=at;L,D=int(W[at+1]),int(W[at+2]);at+=27+L*16+D*26
e,t,fov=F[p+3:p+6],F[p+6:p+9],F[p+9];f=t-e;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);S=h/2/np.tan(np.radians(fov/2));im=Image.new('RGB',(w,h),(14,16,34));d=ImageDraw.Draw(im)
for x in range(0,w,80):d.line((x,0,x,h),fill=(24,28,56))
for y in range(0,h,80):d.line((0,y,w,y),fill=(24,28,56))
q=p+27+L*16
for j in range(D):
    a=q+j*26;V,T=M[W[a]];gun=j>=D-60 and len(T)<20000
    if len(T)>25000:continue
    X=F[a+2:a+14];P=V@X[:9].reshape(3,3)+X[9:]
    c=np.linalg.norm(P.mean(0)-e);big=c>7 or np.ptp(P,0).max()>3;_,id_=np.unique(np.round(P*2000).astype(int),axis=0,return_inverse=True);id_=id_.ravel();T2=id_[T];n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    E=np.concatenate([np.sort(T2[:,[0,1]],1),np.sort(T2[:,[1,2]],1),np.sort(T2[:,[2,0]],1)]);who=np.tile(np.arange(len(T)),3);o=np.lexsort((E[:,1],E[:,0]));E,who=E[o],who[o];s=(E[1:]==E[:-1]).all(1);keep=np.ones(len(E),bool);i1=np.where(s)[0];flat=(n[who[i1]]*n[who[i1+1]]).sum(1)>.86;keep[i1+1]=False;keep[i1[flat]]=False
    rep=np.zeros((id_.max()+1,3));rep[id_]=P;Q=rep-e;z=Q@f;x=w/2+S*(Q@r)/np.maximum(z,.05);y=h/2-S*(Q@u)/np.maximum(z,.05);col=(70,84,150) if big else (255,140,60)
    if len(E[keep])>9000 and big:continue
    for m,g in E[keep]:
        if z[m]>.2 and z[g]>.2 and abs(x[m])<4000 and abs(x[g])<4000 and abs(y[m])<4000 and abs(y[g])<4000:d.line((x[m],y[m],x[g],y[g]),fill=col,width=1)
im.save('ig/wire.png')
