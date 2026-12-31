"""The INK WARS logo as a 3D model, after the drawing. python3 logo.py stills|move|glb
Everything is placed in the drawing's own pixels (2048 by 512) and scaled at the end."""
import bpy,math,random,struct,io,sys,numpy as np
from shapely.geometry import Polygon,LineString,Point,box as sbox,MultiPolygon
from shapely.ops import unary_union
from shapely import contains_xy,distance,points
from mathutils import Vector as V,noise
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter,distance_transform_edt,map_coordinates
MODE=sys.argv[1];K=1/200.;CX,CY=1036.,250.;W=lambda x,y,z=0:((x-CX)*K,-z*K,(CY-y)*K)   # px -> metres; z towards the viewer
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;rnd=random.Random(7)
# ---------------- shapes
def curve(p,n=10):
    r=[];q=[p[0]]+list(p)+[p[-1]]
    for i in range(1,len(q)-2):
        for k in range(n):
            t=k/n;a,b,c,d=[np.array(x,float) for x in q[i-1:i+3]];r.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return r+[tuple(p[-1])]
rr=lambda x0,y0,x1,y1,r:sbox(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=10)
B={'I':sbox(166,100,276,402),
'N':Polygon([(330,98),(430,98),(488,240),(482,98),(564,98),(564,402),(468,402),(405,240),(405,402),(330,402)]),
'K':Polygon([(604,98),(700,98),(700,190),(758,98),(872,98),(782,238),(852,402),(748,402),(700,292),(700,402),(604,402)]),
'W':Polygon([(924,98),(1006,98),(1034,275),(1072,98),(1156,98),(1190,275),(1216,98),(1300,98),(1236,402),(1136,402),(1112,268),(1084,402),(984,402)]),
'A':Polygon([(1328,98),(1440,98),(1520,402),(1424,402),(1406,342),(1348,342),(1334,402),(1246,402)],[[(1382,180),(1412,292),(1356,292)]]),
'S':LineString(curve([(1968,172),(1938,142),(1878,130),(1818,146),(1794,190),(1818,232),(1872,262),(1926,296),(1944,338),(1912,376),(1850,380),(1796,362),(1762,328)])).buffer(43,cap_style='flat',quad_segs=12)}
B['R']=unary_union([sbox(1524,96,1614,402),rr(1524,92,1738,282,88),sbox(1524,92,1640,282),Polygon([(1606,262),(1700,258),(1760,402),(1660,402),(1614,290)])]).difference(rr(1606,158,1656,222,20))
WIN={k:b.buffer(-15,join_style='mitre' if k in 'NKWA' else 'round') for k,b in B.items()};WIN['I']=Polygon([(200,126),(240,126),(254,142),(254,350),(240,366),(200,366),(186,350),(186,142)])
cut={'N':(126,374),'K':(126,374),'W':(124,374),'A':(126,374),'R':(100,374),'S':(90,420),'I':(90,420)}
for k,(a,b) in cut.items():WIN[k]=WIN[k].intersection(sbox(0,a,2048,b)).buffer(-4).buffer(4)
geoms=lambda g:[g] if g.geom_type=='Polygon' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='Polygon']
# ---------------- materials (looks for the film; the same colours go into the .glb)
MAT={}
def M(n,alb,ro,me,coat=0,tex=None,em=0):
    if n not in MAT:
        m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*alb,1);p.inputs['Roughness'].default_value=ro;p.inputs['Metallic'].default_value=me;p.inputs['Coat Weight'].default_value=coat
        if em:p.inputs['Emission Color'].default_value=(*alb,1);p.inputs['Emission Strength'].default_value=em
        MAT[n]=dict(m=m,alb=alb,ro=ro,me=me,coat=coat,tex=tex,em=em)
    return MAT[n]['m']
STEEL=M('Steel',(.42,.40,.385),.36,.92,0,'worn');DARK=M('Dark steel',(.11,.115,.125),.45,.85,0,'worn');PLATE=M('Plate',(.36,.335,.32),.40,.9,0,'worn');BOLT=M('Bolt',(.50,.48,.46),.28,1);COPPER=M('Copper',(.62,.25,.115),.30,1,0,'worn');BRASS=M('Brass',(.66,.43,.16),.27,1,0,'worn');IRON=M('Iron',(.16,.165,.17),.38,.9,0,'worn');RAG=M('Rag',(.36,.24,.13),.95,0,0,'worn');LEATHER=M('Leather',(.20,.085,.035),.6,0,.15,'worn');HAZ=M('Hazard',(1,1,1),.5,0,.1,'haz');FACE=M('Gauge face',(.85,.80,.68),.35,0,1);RED=M('Needle',(.75,.03,.01),.4,0);BLACK=M('Black',(.02,.02,.02),.5,0)
OR,BL=(1.,.150,.004),(.012,.075,1.);INKO=M('Ink orange',(.95,.085,.002),.06,0,1,'glow',.02);INKB=M('Ink blue',(.005,.030,.80),.06,0,1,'glow',.04)
OBJ=[]
def reg(o,m):
    if m:o.data.materials.append(m)
    if o.name not in S.collection.objects:S.collection.objects.link(o)
    for c in list(o.users_collection):
        if c!=S.collection:c.objects.unlink(o)
    OBJ.append(o);return o
def slab(g,z0,z1,m,bev=2.2,name='part'):
    """A flat shape made solid from z0 to z1, with soft edges."""
    for q in geoms(g):
        q=q.simplify(.25);c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(.001,(z1-z0)/2*K-bev*K);c.bevel_depth=bev*K;c.bevel_resolution=2;c.offset=-bev*K
        for ring in [q.exterior]+list(q.interiors):
            p=list(ring.coords)[:-1];s=c.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
            for i,(x,y) in enumerate(p):s.points[i].co=((x-CX)*K,(CY-y)*K,0,1)
        o=bpy.data.objects.new(name,c);o.rotation_euler=(math.pi/2,0,0);o.location=(0,-(z0+z1)/2*K,0);reg(o,m)
def lathe(prof,at,axis,m,n=28,name='turned'):
    """Turned part: (distance along the axis, radius) in px."""
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for h,r in prof:v.append((r*K*math.cos(a),r*K*math.sin(a),h*K))
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1):f.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new(name,me);o.location=W(*at);o.rotation_mode='QUATERNION';o.rotation_quaternion=V(axis).to_track_quat('Z','Y');md=o.modifiers.new('e','EDGE_SPLIT');md.split_angle=.7;return reg(o,m)
FRONT=(0,-1,0)
def bolt(x,y,z,r=7,hexa=False):
    lathe([(0,r*1.5),(1.6,r*1.5),(2.2,r*1.35)],(x,y,z),FRONT,PLATE)
    if hexa:lathe([(1.5,r*1.02),(7,r*1.02),(8.2,r*.85),(8.2,0)],(x,y,z),FRONT,BOLT,6)
    else:lathe([(1.5,r),(4,r*.96),(6,r*.7),(7,r*.35),(7.2,0)],(x,y,z),FRONT,BOLT,18)
def tube(p,r,m,round_=20,flange=True,z=0,ends=IRON):
    """A pipe round its corners, with a collar at each end."""
    P=[np.array((*q,z) if len(q)==2 else q,float) for q in p];q=[P[0]]
    for i in range(1,len(P)-1):
        a,b,c=P[i-1],P[i],P[i+1];u,w=(a-b),(c-b);lu,lw=np.linalg.norm(u),np.linalg.norm(w);d=min(round_,lu*.48,lw*.48);s,e=b+u/lu*d,b+w/lw*d;q+= [(1-t)**2*s+2*t*(1-t)*b+t*t*e for t in np.linspace(0,1,9)]
        for g,h in((s,u/lu),(e,w/lw)):
            if round_>12:lathe([(-3.5,r),(-3.5,r*1.28),(3.5,r*1.28),(3.5,r)],tuple(g),(h[0],-h[2],-h[1]),m,22)
    q.append(P[-1]);c=bpy.data.curves.new('pipe','CURVE');c.dimensions='3D';c.bevel_depth=r*K;c.bevel_resolution=6;s=c.splines.new('POLY');s.points.add(len(q)-1)
    for i,x in enumerate(q):s.points[i].co=(*W(*x),1)
    s.use_smooth=True;o=bpy.data.objects.new('pipe',c);reg(o,m)
    if flange:
        for a,b in((P[0],P[1]),(P[-1],P[-2])):
            h=(b-a)/np.linalg.norm(b-a);lathe([(-2,r),(-2,r*1.62),(5,r*1.62),(6,r*1.5),(6,r*1.2),(13,r*1.2),(13,r)],tuple(a),(h[0],-h[2],-h[1]),ends,24)
def ring(at,axis,R,r,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=R*K,minor_radius=r*K,major_segments=36,minor_segments=12);o=bpy.context.object;bpy.ops.object.shade_smooth();o.location=W(*at);o.rotation_mode='QUATERNION';o.rotation_quaternion=V(axis).to_track_quat('Z','Y');return reg(o,m)
def valve(at,axis,m=BRASS,wheel=COPPER,R=22,stem=20):
    a=V(axis).normalized();lathe([(-14,0),(-13,9),(-6,14),(5,14),(11,10),(12,6),(stem,5),(stem+1,0)],at,a,m);c=V((at[0],at[1],at[2]))+V((a[0],-a[2],-a[1]))*stem;ring(tuple(c),a,R,3.6,wheel);lathe([(-4,0),(-4,7),(4,7),(5,0)],tuple(c),a,wheel);u=a.orthogonal().normalized()
    for k in range(4):
        d=(u if k%2==0 else a.cross(u))*(1 if k<2 else -1);lathe([(0,2.8),(R,2.8)],tuple(c),d,wheel,10)
def wrap(x0,x1,y,r,z=0):
    n=int((x1-x0)/9)
    for i in range(n):ring((x0+(i+.5)*(x1-x0)/n,y,z),(1,.25*(-1)**i,.12),r*1.02,5.2,RAG)
# ---------------- letters
D=46                              # half as deep as they look
for k,b in B.items():
    slab(b.difference(WIN[k].buffer(-1)),-D,D,STEEL,3,'frame '+k);slab(b.buffer(-3),-D-6,-D+10,DARK,2,'back '+k);slab(b.buffer(5,join_style='mitre'),-D+4,D-26,DARK,2.5,'shell '+k)
    slab(WIN[k].buffer(5).difference(WIN[k].buffer(-3)),D-12,D-2,IRON,1.2,'seal '+k)
def plate(p,bolts,z=D+9,m=PLATE,back=-D-8):
    g=Polygon(p);slab(g,back,z,m,3.2,'plate')
    for x,y in bolts:bolt(x,y,z,5.4)
def quad(x0,y0,x1,y1,sk=0):return [(x0,y0),(x1,y0),(x1+sk,y1),(x0+sk,y1)]
plate([(145,88),(312,88),(312,152),(270,152),(258,136),(182,136),(170,152),(145,152)],[],D+14);plate([(134,414),(306,414),(306,352),(272,352),(256,370),(184,370),(168,352),(134,352)],[],D+14)
for x,y in((167,106),(268,106),(154,391),(268,391)):bolt(x,y,D+14,8.5,True)
for x,y in((158,140),(298,140),(148,364),(292,364)):bolt(x,y,D+14,3.6)
for p,bs in(((318,88,422,122),((336,105),(400,105))),((472,88,576,122),((492,105),(556,105))),((596,88,720,122),((614,105),(698,105))),((1068,88,1160,121),((1086,105),(1140,105))),((1212,88,1304,121),((1232,105),(1284,105))),((1326,88,1442,122),((1344,105),(1420,105))),
  ((308,378,412,411),((328,395),(390,395))),((460,378,574,411),((482,395),(552,395))),((588,378,716,411),((606,395),(690,395))),((1420,378,1524,411),((1440,395),(1502,395))),((1522,378,1628,411),((1542,395),(1606,395))),((1652,378,1764,411),((1674,395),(1742,395)))):plate(quad(*p),bs)
plate([(764,88),(882,88),(862,124),(742,124)],((772,106),(848,106)));plate([(734,378),(858,378),(878,411),(752,411)],((766,395),(842,395)));plate([(1256,378),(1358,378),(1350,411),(1242,411)],((1272,395),(1330,395)))
plate([(912,86),(1006,86),(1003,122),(962,124),(948,152),(926,152)],((934,104),(984,104),(938,138)));plate([(1510,86),(1594,86),(1594,118),(1562,122),(1546,150),(1510,150)],((1526,102),(1578,102),(1526,136)));plate([(1186,378),(1212,344),(1240,344),(1232,411),(1124,411),(1130,378)],((1222,358),(1214,394),(1146,394)))
plate([(1952,304),(1992,304),(1994,352),(1960,370),(1938,350)],((1966,318),(1980,344),(1958,352)));plate([(1902,112),(1930,92),(1972,128),(1978,150),(1938,152)],((1968,142),))
for x,y in((166,244),(276,244),(326,312),(554,250),(588,250),(1486,324)):slab(sbox(x-13,y-15,x+13,y+15),D-8,D+10,PLATE,2.5,'clamp');bolt(x,y,D+10,4.6)
slab(sbox(560,236,584,264),D-14,D-2,LEATHER,2,'strap')
def bar(a,b,w,m,z0=D+4,z1=D+13):
    slab(LineString([a,b]).buffer(w,cap_style='square'),z0,z1,m,2,'bar');[bolt(*q,z1,4.4) for q in(a,b)]
bar((545,312),(648,277),11,LEATHER,D+4,D+12);bar((772,300),(800,292),10,LEATHER);bar((1262,258),(1300,266),11,LEATHER);bar((1262,322),(1290,320),10,LEATHER);bar((1488,218),(1545,213),10,LEATHER);bar((1862,290),(1902,226),10,LEATHER,D+6,D+13)
HZ=[((192,92,250,112),D+15),((176,389,242,408),D+15)]
slab(sbox(192,92,250,111),D+10,D+16,HAZ,.8,'stripe');slab(sbox(176,390,242,408),D+10,D+16,HAZ,.8,'stripe');slab(Polygon([(966,312),(998,310),(1008,376),(984,376)]),D-2,D+7,HAZ,1.5,'stripe');slab(Polygon([(1914,112),(1932,98),(1968,130),(1970,144),(1942,146)]),D+6,D+12,HAZ,1,'stripe')
# ---------------- pipes
r=12;tube([(236,96),(236,60),(316,60)],r,IRON,ends=IRON);tube([(316,60),(538,60),(538,92)],r,COPPER);tube([(382,62),(382,92)],r,IRON);valve((316,56,0),(0,0,1),IRON,COPPER,23,30)
for x in(268,348,404):lathe([(-7,r),(-7,r*1.55),(7,r*1.55),(7,r)],(x,60,0),(1,0,0),IRON,6)
tube([(170,190),(124,190),(124,322),(170,322)],r*.95,COPPER);valve((120,255,0),(-1,-.25,0),BRASS,BRASS,17,24)
for y in(222,290):lathe([(-8,r),(-8,r*1.5),(8,r*1.5),(8,r)],(124,y,0),(0,0,1),BRASS,6)
tube([(222,408),(222,458),(370,458)],r,IRON);tube([(370,458),(478,458),(506,408)],r,COPPER);tube([(396,408),(396,456)],r*.9,COPPER);wrap(272,346,458,r);tube([(526,408),(526,458),(654,458),(654,408)],r*.92,COPPER);tube([(284,316),(320,316)],7,IRON,8)
tube([(806,176),(846,190),(846,300)],r,COPPER);tube([(846,300),(846,350),(822,372)],r,BRASS);tube([(780,266),(842,266)],r*.85,COPPER);tube([(846,314),(912,314),(930,376),(984,376)],r*.95,IRON,24)
for y in(236,292,334):lathe([(-8,r),(-8,r*1.55),(8,r*1.55),(8,r)],(846,y,0),(0,0,1),BRASS,6)
tube([(958,178),(912,186),(912,286),(962,292)],r*.75,IRON,18);lathe([(-10,0),(-10,24),(8,24),(11,22),(11,19.5),(7,19.5)],(914,240,30),FRONT,BRASS,36);lathe([(6.5,20),(6.6,0)],(914,240,30),FRONT,FACE,36)
for k in range(9):
    a=math.radians(-210+k*30);slab(LineString([(914+14*math.cos(a),240+14*math.sin(a)),(914+18*math.cos(a),240+18*math.sin(a))]).buffer(.9),36.6,37.8,BLACK,.2,'mark')
slab(LineString([(911,244),(924,227)]).buffer(1.3),38,39.6,RED,.3,'needle');lathe([(0,0),(0,3),(2.5,3),(3,0)],(914,240,37.5),FRONT,BLACK,14)
tube([(1242,92),(1242,60),(1380,60),(1380,92)],r,IRON);wrap(1288,1336,60,r);tube([(1454,170),(1482,170),(1482,216),(1524,216)],r*.7,IRON,14)
tube([(1638,96),(1638,60),(1776,60)],r,COPPER);tube([(1776,60),(1856,60),(1856,96)],r,IRON);tube([(1722,62),(1716,92),(1686,108)],r*.85,COPPER,14);valve((1776,56,0),(0,0,1),BRASS,BRASS,23,28)
for x in(1690,1742,1808):lathe([(-7,r),(-7,r*1.55),(7,r*1.55),(7,r)],(x,60,0),(1,0,0),BRASS,6)
tube([(1698,284),(1744,286),(1776,256)],r*.75,IRON,14);tube([(1566,408),(1566,456),(1876,456),(1876,412)],r,IRON);tube([(1682,408),(1682,454)],r*.85,IRON);valve((1800,456,0),FRONT,BRASS,BRASS,15,20);lathe([(-24,r),(-22,20),(-8,25),(8,25),(22,20),(24,r)],(1800,456,0),(1,0,0),BRASS)
print('parts',len(OBJ),flush=True)
# ---------------- the glass fronts: domed, with the picture of the ink inside
G=2.0;gx,gy=np.arange(120,2010,G),np.arange(80,430,G);X,Y=np.meshgrid(gx,gy);allw=unary_union([w.buffer(3) for w in WIN.values()]);inside=contains_xy(allw,X,Y)
dist=distance_transform_edt(inside)*G;dome=np.sqrt(np.clip(dist/26,0,1))*9;dome=gaussian_filter(dome,1.1);idx=-np.ones(X.shape,int);idx[inside]=np.arange(inside.sum());c=inside[:-1,:-1]&inside[1:,:-1]&inside[:-1,1:]&inside[1:,1:]
a_,b_,c_,d_=idx[:-1,:-1][c],idx[:-1,1:][c],idx[1:,1:][c],idx[1:,:-1][c];PT=np.r_[np.c_[a_,c_,b_],np.c_[a_,d_,c_]]
PV=np.c_[(X[inside]-CX)*K,-(D-13+dome[inside])*K,(CY-Y[inside])*K];zx,zy=np.gradient(dome,G)[1],np.gradient(dome,G)[0];PN=np.c_[-zx[inside],-np.ones(inside.sum()),zy[inside]];PN/=np.linalg.norm(PN,axis=1,keepdims=True)
TW,TH=1920,360;PUV=np.c_[(X[inside]-110)/1910,1-(Y[inside]-75)/360]
ty,tx=np.mgrid[0:TH,0:TW];px,py=110+tx*1910/TW,75+ty.astype(float);TIN=contains_xy(allw,px,py);TD=distance_transform_edt(TIN);left=px<900
def fbm(seed,sc,n=5):
    q=np.random.default_rng(seed);o=np.zeros((TH*2,TW*2));a=1
    for i in range(n):o+=a*gaussian_filter(q.normal(size=o.shape),sc/2**i,mode='wrap')*(sc/2**i);a*=.5
    return o/o.std()
N1,N2,N3=fbm(1,60),fbm(2,60),fbm(3,58,3);samp=lambda f,x,y:map_coordinates(f,[y%(TH*2),x%(TW*2)],order=1,mode='wrap')
rc=random.Random(11);CR=[]
for cx,cy,s in((214,262,42),(360,304,40),(768,318,40),(994,232,38),(1446,322,42),(1566,318,38),(1690,328,42)):
    n=rc.randint(6,8);q=[]
    for i in range(n):
        a=6.283*i/n+rc.uniform(-.3,.3);p=[(cx,cy)];L=s*rc.uniform(.6,1.25)
        for j in range(1,4):p.append((cx+math.cos(a+rc.uniform(-.25,.25))*L*j/3,cy+math.sin(a+rc.uniform(-.25,.25))*L*j/3))
        q.append(p)
    CR.append((q,(cx,cy,s)))
def cracks():
    im=Image.new('L',(TW*2,TH*2));d=ImageDraw.Draw(im);f=lambda p:((p[0]-110)*TW/1910*2,(p[1]-75)*2)
    for q,(cx,cy,s) in CR:
        for p in q:
            for j in range(3):d.line([f(p[j]),f(p[j+1])],fill=255,width=7-2*j)
        for j in(1,2):
            for u,w in zip(q,q[1:]+q[:1]):
                if (j+len(u))%2==0 or j==1:d.line([f(u[j]),f(w[j])],fill=200,width=3)
    return np.asarray(im.resize((TW,TH),Image.LANCZOS),float)/255
CK=cracks();rb=random.Random(5);BUB=[]
for k,w in WIN.items():
    x0,y0,x1,y1=w.bounds;n=0
    while n<(10 if k=='I' else 22):
        x,y=rb.uniform(x0,x1),rb.uniform(y0,y1);rad=rb.uniform(1.6,7.5) if rb.random()<.5 else rb.uniform(1.2,3)
        if w.buffer(-rad-3).contains(Point(x,y)):BUB.append((x,y,rad,rb.uniform(14,34),k));n+=1
def ink(t):
    """What is inside the glass at time t: swirls, the surface, bubbles, cracks. Light in linear colours."""
    lv=186+4.5*np.sin(px*.020+t*2.1)+3*np.sin(px*.047-t*3.1)+1.6*np.sin(px*.11+t*4.7);wx=samp(N1,tx*.9+t*16,ty*.9);wy=samp(N2,tx*.9,ty*.9-t*18);s=samp(N3,tx+wx*34,ty+wy*34+t*14);sw=np.exp(-(s/.30)**2);s2=samp(N3,tx*1.7+300+wx*26,ty*1.7+wy*26-t*20);sw=np.clip(sw+.28*np.exp(-(s2/.2)**2),0,1.15);deep=np.clip((py-lv)/200,0,1);edge=np.clip(TD/20,0,1)
    o=np.array([.92,.10,.003])*(1-.50*deep[...,None])+np.array([.60,.30,.020])*sw[...,None];b=np.array([.004,.030,.72])*(1-.45*deep[...,None])+np.array([.015,.26,.62])*sw[...,None]
    c=np.where(left[...,None],o,b)*(.34+.66*edge[...,None]);air=np.where(left[...,None],np.array([.050,.017,.012]),np.array([.012,.022,.050]))*(.5+edge[...,None]*.8);h=np.clip((py-lv)/1.5+.5,0,1)[...,None];c=air*(1-h)+c*h
    rim=np.exp(-((py-lv-1.5)/2.6)**2)[...,None]*np.where(left[...,None],np.array([1.,.62,.22]),np.array([.30,.75,1.]));under=np.exp(-np.clip(py-lv,0,99)/14)[...,None]*h*np.where(left[...,None],np.array([.35,.16,.03]),np.array([.03,.16,.30]));c=c+rim*.95+under
    for x,y,rad,v,k in BUB:
        y0,y1=192,WIN[k].bounds[3]-6;yy=y1-((y1-y+t*v)%(y1-y0));xx=x+2.5*math.sin(t*2.3+x);ix,iy=int((xx-110)*TW/1910),int(yy-75);R=int(rad)+4
        if ix<R or iy<R or ix>TW-R-1 or iy>TH-R-1 or not WIN[k].buffer(-rad).contains(Point(xx,yy)):continue
        gy_,gx_=np.mgrid[-R:R+1,-R:R+1];q=np.hypot(gx_,gy_);ringy=np.exp(-((q-rad)/.9)**2)*.7+np.exp(-((gx_+rad*.38)**2+(gy_+rad*.42)**2)/(rad*.32+.4)**2)*1.1;c[iy-R:iy+R+1,ix-R:ix+R+1]+=ringy[...,None]*(np.array([1.,.55,.18]) if xx<900 else np.array([.35,.75,1.]))
    c=c*(1-.88*CK[...,None])+gaussian_filter(CK,2.2)[...,None]*(1-CK[...,None])*np.where(left[...,None],np.array([1.,.55,.15]),np.array([.25,.65,1.]))*.75
    c[~TIN]=0;c=np.clip(c,0,1.6)/1.6;return Image.fromarray((np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-9),1/2.4)-.055)*255).round().astype('u1'))
# ---------------- drips: hang, stretch, let go
DR=[(355,372,1.0,1.7,.0,1.25,0),(523,376,.55,2.3,.9,.6,0),(450,466,.45,2.6,1.6,.5,0),(803,372,1.05,1.9,1.1,1.2,0),(774,410,.4,2.9,.4,.4,0),(1042,372,.75,2.1,.6,.9,1),(1298,374,.55,2.5,1.5,.7,1),(1470,372,.85,2.0,.2,.95,1),(1708,372,1.1,1.8,1.3,1.35,1),(1942,392,.55,2.4,.8,.6,1),(1796,404,.35,2.8,1.9,.35,1)]
def rev(prof,n=20):
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for h,r_ in prof:v.append((r_*math.cos(a),r_*math.sin(a),h))
    for i in range(n):
        j=(i+1)%n;f+=[t for q in range(k-1) for t in((i*k+q,i*k+q+1,j*k+q+1),(i*k+q,j*k+q+1,j*k+q))]
    p=np.array(v);t=np.array(f);m=np.zeros_like(p);fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);[np.add.at(m,t[:,c],fn) for c in range(3)];l=np.linalg.norm(m,axis=1,keepdims=True);return p,m/np.maximum(l,1e-12),t
FLOOR=618
def drips(t):
    """(points, normals, triangles) of orange and of blue at time t."""
    out=[[],[]]
    for x,y,s,T,ph,L,who in DR:
        u=((t+ph)%T)/T;z=D+14;hold=.80;grow=u/hold if u<hold else max(0,1-(u-hold)/(1-hold)*1.4);base=78*L;len_=base*(.55+.75*grow**1.6);rb_=8.5*s*(.55+.45*grow);neck=4.6*s*(1-.55*max(0,(grow-.7)/.3))
        prof=[]
        for q in np.linspace(0,1,34):
            h=q*len_;fun=13.5*s*math.exp(-(h/(17*s+5))**1.6);bul=rb_*math.exp(-((h-len_+rb_)/(rb_*1.05))**2)*1.0 if h<len_-rb_ else math.sqrt(max(0,rb_**2-(h-len_+rb_)**2));prof.append((-h,max(fun+neck*(1-.25*q),bul) if h<len_-rb_*.8 else bul))
        prof[-1]=(-len_,0);R0=prof[0][1];prof=[(R0*.95*math.cos(a_),max(0,R0*math.sin(a_)**.8)) for a_ in np.linspace(0,math.pi/2,9)][:-1]+prof;p,n,f=rev(prof);sq=np.clip(1-(-p[:,2])/(38*s),0,1);p[:,1]*=1-.62*sq;p[:,0]*=1+.60*sq;out[who].append((np.c_[p[:,0]+x,p[:,1]+z,p[:,2]],y,n,f))
        if u>hold:
            dt=(u-hold)*T;fall=y+base*1.3+.5*9.8*dt*dt/K*.35
            if fall<FLOOR-4:
                r_=7.5*s;p,n,f=rev([(r_*1.9*(1-(q/10)) if q<4 else r_*math.cos(math.pi*(q-4)/6)*1.0,0 if q in(0,10) else r_*(.16*q if q<4 else math.sin(math.pi*max(.18,(q-4)/6)))) for q in range(11)]);out[who].append((np.c_[p[:,0]+x,p[:,1]+z,p[:,2]],fall,n,f))
    res=[]
    for q in out:
        P=[];N_=[];F_=[];o=0
        for p,y,n,f in q:P.append(np.c_[(p[:,0]-CX)*K,-p[:,1]*K,(CY-y+p[:,2])*K]);N_.append(np.c_[n[:,0],-n[:,1],n[:,2]]);F_.append(f[:,::-1]+o);o+=len(p)
        res.append((np.concatenate(P),np.concatenate(N_),np.concatenate(F_)))
    return res
# ---------------- pictures for the metal
def worn():
    q=np.random.default_rng(9);f=lambda s:(lambda a:a/a.std())(gaussian_filter(q.normal(size=(1024,1024)),s,mode='wrap'));a=f(40)*.5+f(14)*.35+f(4)*.25;k=np.clip(.80+.13*a,.30,1.);rust=np.clip((f(22)+.5*f(5)-1.25)/1.0,0,1)[...,None];c=k[...,None]*np.array([1,1,1.]);c=c*(1-rust*.75)+rust*.75*np.array([.62,.36,.22]);im=Image.fromarray((np.clip(c,0,1)*255).astype('u1'));d=ImageDraw.Draw(im);z=random.Random(3)
    for _ in range(260):
        x,y=z.uniform(0,1024),z.uniform(0,1024);a_=z.uniform(-.5,.5);l=z.uniform(10,80);v=z.choice((255,235,110));d.line((x,y,x+l*math.cos(a_),y+l*math.sin(a_)),fill=(v,v,v))
    return im
def bump():
    q=np.random.default_rng(19);h=sum(w*(lambda a:a/a.std())(gaussian_filter(q.normal(size=(1024,1024)),s,mode='wrap')) for s,w in((18,1.),(6,.45),(2,.16)));gx_=(np.roll(h,-1,1)-np.roll(h,1,1))*.9;gy_=(np.roll(h,-1,0)-np.roll(h,1,0))*.9;v=np.stack([-gx_,gy_,np.ones_like(h)],2);v/=np.linalg.norm(v,axis=2,keepdims=True);return Image.fromarray(((v*.5+.5)*255).round().astype('u1'))
def haz():
    y,x=np.mgrid[0:256,0:256];k=((x+y)//64)%2;return Image.fromarray(np.where(k[...,None]>0,np.array([255,190,30]),np.array([24,22,24])).astype('u1'))
exec(open('logo_out.py').read())
