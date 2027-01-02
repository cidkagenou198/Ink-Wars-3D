"""Rebuild the INK WARS title in a clean background Blender session."""
import bpy as b,bmesh,sys
from math import *
from mathutils import Vector,geometry,Matrix
from pathlib import Path
D=Path(__file__).resolve().parent/'build'
D.mkdir(exist_ok=True)
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True
sc.cycles.max_bounces=4
try:
 pref=b.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';ds=pref.get_devices_for_type('OPTIX')
 for dev in ds:dev.use=dev.type=='OPTIX'
 if any(dev.use for dev in ds):sc.cycles.device='GPU'
except:pass
sc.render.resolution_percentage=100;sc.render.film_transparent=True
sc.view_settings.view_transform='Standard'
sc.world=b.data.worlds.new('Midnight steel');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.071,.087,.115,1)
im=b.data.images.load(str(D.parent/'reference.webp'));im.pack();print('plate',list(im.size),flush=True)
def mat(name,c,metal=.0,rough=.32,art=None,glow=0,grain=0):
 m=b.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;nt=m.node_tree;p=nt.nodes.get('Principled BSDF');p.location=(180,0)
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if art:
  tex=nt.nodes.new('ShaderNodeTexImage');tex.image=im;tex.location=(-650,160);tex.extension='EXTEND'
  mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-180,160);mix.inputs[0].default_value=art;mix.inputs[1].default_value=(*c,1)
  nt.links.new(tex.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],p.inputs[0])
  if glow:nt.links.new(tex.outputs[0],p.inputs['Emission Color'])
 elif glow:p.inputs['Emission Color'].default_value=(*c,1)
 p.inputs['Emission Strength'].default_value=glow
 if grain:
  noise=nt.nodes.new('ShaderNodeTexNoise');noise.location=(-600,-250);noise.inputs['Scale'].default_value=grain;noise.inputs['Detail'].default_value=3
  bump=nt.nodes.new('ShaderNodeBump');bump.location=(-160,-280);bump.inputs['Strength'].default_value=.28;bump.inputs['Distance'].default_value=.002
  nt.links.new(noise.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],p.inputs['Normal'])
 return m
iron=mat('01 / Cast gunmetal',(.072,.082,.098),.87,.34,grain=88)
edge=mat('02 / Polished nickel',(.48,.424,.363),.89,.255,grain=52)
trim=mat('03 / Bronze oxide',(.245,.108,.044),.81,.33,grain=48)
shadow=mat('04 / Gasket',(.009,.012,.02),.27,.38)
steel=mat('05 / Tempered steel',(.2,.193,.185),.82,.315,grain=42)
frame=mat('06 / Patinated bezel',(.255,.205,.168),.71,.34,.76,.28,67)
plate=mat('07 / Riveted plates',(.19,.139,.11),.71,.36,.86,.32,46)
glass=mat('08 / Smoky glass reflections',(.018,.026,.049),.48,.216,.95,.68)
orange=mat('09 / Tangerine ink',(.72,.09,.001),.27,.235,.99,.66)
blue=mat('10 / Cobalt ink',(.009,.09,.9),.27,.235,.99,.76)
fire=mat('11 / Amber drops',(.96,.109,.002),.43,.16,glow=.28)
water=mat('12 / Azure drops',(.006,.06,.68),.45,.15,glow=.31)
inkedge=[mat('Hot glass',(.39,.048,.002),.42,.2,glow=.45),mat('Cold glass',(.005,.055,.39),.42,.2,glow=.46)]
S=.005
def P(x,y,z):return Vector(((x-1024)*S,(256-y)*S,z*S))
def group(n):
 global C,parent
 C=b.data.collections.new(n);sc.collection.children.link(C);parent=None
def obj(n,data):
 o=b.data.objects.new(n,data);C.objects.link(o)
 if parent:o.parent=parent
 return o
def me(n,V,F,m,bev=0,flat=False):
 data=b.data.meshes.new(n);data.from_pydata(V,[],F);data.update()
 o=obj(n,data);data.materials.append(m)
 bm=bmesh.new();bm.from_mesh(data);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 if not flat:
  for f in bm.faces:f.smooth=True
  for e in bm.edges:
   if e.calc_face_angle(0)>.65:e.smooth=False
 bm.to_mesh(data);bm.free();data.update()
 if m in [plate,glass,frame,blue,orange]:
  uv=data.uv_layers.new()
  for i,l in enumerate(data.loops):
   x,y,z=data.vertices[l.vertex_index].co;uv.data[i].uv=(.5+x/(2048*S),.5+y/(512*S))
 if bev:
  q=o.modifiers.new('Rolled edges','BEVEL');q.width=bev*S;q.segments=3;q.harden_normals=True;q.limit_method='ANGLE';q.angle_limit=.52
  q=o.modifiers.new('Face highlights','WEIGHTED_NORMAL');q.keep_sharp=True
 return o
def seq(*pts):
 v=[pts[0]]
 for p in pts[1:]:
  if len(p)==2:v.append(p);continue
  a=Vector(v[-1]);c=Vector(p[:2]);d=Vector(p[2:4]);e=Vector(p[4:6])
  for i in range(1,17):
   t=i/16;u=1-t;v.append(tuple(a*u**3+c*3*t*u**2+d*3*t*t*u+e*t**3))
 return v
def winding(L):
 return sum(a[0]*c[1]-a[1]*c[0] for a,c in zip(L,L[1:]+L[:1]))
def inset(L,k):
 V=list(map(Vector,L));R=[]
 for i,a in enumerate(V):
  p=(a-V[i-1]).normalized();q=(V[(i+1)%len(V)]-a).normalized()
  u=(p+q)/max(.25,1+p.dot(q));R.append(tuple(a+k*Vector((-u.y,u.x))))
 for j in range(len(R)):
  a=Vector(R[j]);p=Vector(R[j-1]);u=V[j]-V[j-1]
  if (a-p).dot(u)<0:
   mid=(p+a)*.5;R[j]=tuple(mid+u.normalized()*.22);R[j-1]=tuple(mid-u.normalized()*.22)
 return R
def solid(n,L,z0,z1,m,bev=0,holes=[]):
 paths=[L]+holes
 ps=[l if (winding(l)>0)==(i==0) else l[::-1] for i,l in enumerate(paths)]
 loops=[[P(x,y,z0) for x,y in l] for l in ps];V=sum(loops,[]);N=len(V)
 tri=geometry.tessellate_polygon(loops)
 if not isinstance(tri[0][0],int):
  ix={tuple(p):i for i,p in enumerate(V)};tri=[tuple(ix[tuple(p)] for p in f) for f in tri]
 F=list(tri)+[tuple(i+N for i in f) for f in tri];base=0
 for l in loops:
  for j in range(len(l)):
   i=base+j;k=base+(j+1)%len(l);F.append((i,k,k+N,i+N))
  base+=len(l)
 return me(n,V+[p+Vector((0,0,(z1-z0)*S)) for p in V],F,m,bev,True)
def band(n,L,z0,z1,m,bv,th):
 return solid(n,L,z0,z1,m,bv,[inset(L,th)]) if winding(L)>0 else solid(n,inset(L,th),z0,z1,m,bv,[L])
def lathe(n,A,B,prof,m,N=24,bv=0):
 a=P(*A);axis=P(*B)-a;u=axis.orthogonal().normalized();v=axis.normalized().cross(u)
 V=[a+axis*t+S*r*(cos(2*pi*i/N)*u+sin(2*pi*i/N)*v) for t,r in prof for i in range(N)]
 F=[]
 for j in range(len(prof)-1):
  for i in range(N):
   k=j*N+i;l=j*N+(i+1)%N;F.append((k,l,l+N,k+N))
 F.extend([tuple(range(N)),tuple(range(len(V)-N,len(V)))])
 return me(n,V,F,m,bv,N<=8)
def cyl(n,x,y,z,r,h,m,N=24,bv=.65):
 return lathe(n,(x,y,z),(x,y,z+h),[(0,r),(1,r)],m,N,bv)
def bolt(x,y,r=7,z=12,hex=False):
 cyl('Seat',x,y,z-.8,r*1.12,2,shadow)
 if hex:
  cyl('M16',x,y,z+1,r,5.4,edge,6,1);cyl('Stud',x,y,z+6.4,r*.5,1.5,steel,16)
 else:lathe('Rivet',(x,y,z+1),(x,y,z+5),[(0,r*.94),(.5,r*.92),(.85,r*.74),(1,r*.55)],edge,16)
def line(n,pts,r,m):
 cr=b.data.curves.new(n,'CURVE');cr.dimensions='3D';cr.resolution_u=4;cr.bevel_depth=r*S;cr.bevel_resolution=3;cr.use_fill_caps=True
 sp=cr.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,v in zip(sp.points,pts):p.co=(*P(*v[:3]),1);p.radius=v[3] if len(v)>3 else 1
 cr.materials.append(m);return obj(n,cr)
def roundline(n,pts,r,m,z,rad=22):
 v=list(map(Vector,pts));curve=[v[0]]
 for i,p in enumerate(v[1:-1],1):
  a=v[i-1]-p;d=v[i+1]-p;l=min(a.length*.48,d.length*.48,rad)
  for j in range(11):
   t=j/10;curve.append(p+l*(a.normalized()*(1-t)**2+d.normalized()*t*t))
 curve.append(v[-1]);return line(n,[(x,y,z) for x,y in curve],r,m)

letters=[
([(181,124),(253,124),(249,381),(173,381)],[]),
([(344,115),(398,115),(483,272),(490,275),(493,115),(551,115),(549,389),(486,389),(406,232),(399,232),(394,388),(334,388)],[]),
([(615,114),(667,114),(667,230),(677,234),(765,116),(822,116),(739,237),(827,388),(763,388),(701,277),(694,277),(666,311),(666,387),(610,387)],[]),
([(939,114),(1002,114),(1036,283),(1043,283),(1087,115),(1132,115),(1172,283),(1179,283),(1219,114),(1277,114),(1208,389),(1146,389),(1112,240),(1105,240),(1068,389),(1011,389)],[]),
([(1267,388),(1342,115),(1424,115),(1490,387),(1432,387),(1419,335),(1341,335),(1325,388)], [[(1349,299),(1416,299),(1384,174),(1378,174)]]),
(seq((1533,106),(1634,106),(1695,106,1718,137,1718,191),(1718,231,1699,251,1672,263),(1731,388),(1671,388),(1620,272),(1590,272),(1593,388),(1536,388)),[seq((1589,145),(1589,242),(1625,242),(1654,242,1665,222,1665,192),(1665,160,1653,145,1624,145))]),
(seq((1958,174),(1907,174),(1906,151,1894,142,1869,142),(1849,142,1830,151,1830,174),(1830,226,1979,220,1979,322),(1979,377,1931,402,1871,402),(1809,402,1769,375,1769,320),(1825,320),(1825,351,1845,363,1876,363),(1901,363,1919,351,1919,328),(1919,269,1769,283,1769,177),(1769,125,1811,102,1868,102),(1927,102,1958,133,1958,174))[:-1],[])]
caps=[
[([(144,88),(295,88),(294,150),(248,150),(235,135),(201,135),(184,150),(142,150)],[(165,108,12),(266,108,12),(157,138,4),(277,138,4)]), ([(135,352),(177,352),(193,368),(228,368),(246,352),(289,352),(287,414),(131,414)],[(155,392,12),(260,392,12),(147,362,5),(268,362,5)])],
[([(318,88),(409,88),(428,121),(384,121),(365,109),(369,121),(318,121)],[(336,104),(399,104)]), ([(474,88),(570,88),(570,121),(472,121)],[(492,105),(551,105)]), ([(308,378),(409,378),(409,414),(308,414)],[(324,395),(388,395)]), ([(458,378),(567,378),(567,414),(475,414)],[(486,395),(546,395)]), ([(534,306),(656,266),(663,285),(540,325)],[(547,311,5),(646,279,5)])],
[([(594,88),(641,88),(646,100),(651,88),(694,88),(694,121),(594,121)],[(612,104),(674,104)]), ([(735,121),(758,88),(867,88),(843,121)],[(767,104),(833,104)]), ([(589,378),(632,378),(639,395),(647,378),(691,378),(691,414),(589,414)],[(607,395),(670,395)]), ([(730,378),(844,378),(862,412),(748,412)],[(758,395),(832,395)]), ([(760,293),(795,279),(806,300),(770,314)],[(774,299,5)])],
[([(913,88),(1015,88),(1024,121),(975,121),(963,149),(928,149)],[(937,105),(1000,105),(941,139,5)]), ([(1062,121),(1069,88),(1148,88),(1156,121)],[(1086,105),(1132,105)]), ([(1192,121),(1200,88),(1301,88),(1293,121)],[(1217,104),(1277,104)]), ([(965,312),(1007,308),(1025,378),(1094,378),(1085,413),(991,413)],[(1007,395),(1067,395),(980,318,4),(1007,370,4)]), ([(1125,378),(1185,378),(1197,343),(1239,343),(1220,414),(1134,414)],[(1149,394),(1204,394),(1206,351,4),(1228,351,4)])],
[([(1318,121),(1330,88),(1436,88),(1445,121)],[(1346,105),(1421,105)]), ([(1255,378),(1354,378),(1344,413),(1244,413)],[(1270,395),(1327,395)]), ([(1411,378),(1510,378),(1517,413),(1418,413)],[(1434,395),(1495,395)]), ([(1276,248),(1321,258),(1316,281),(1270,272)],[(1305,264,5)]), ([(1261,307),(1300,311),(1296,332),(1256,325)],[(1285,319,5)])],
[([(1511,87),(1590,87),(1590,112),(1563,129),(1548,145),(1514,145)],[(1533,105,9),(1576,99,5),(1527,135,5)]), ([(1523,378),(1618,378),(1619,413),(1524,413)],[(1544,395),(1601,395)]), ([(1650,378),(1752,378),(1767,413),(1667,413)],[(1680,395),(1743,395)]), ([(1506,206),(1553,204),(1554,227),(1505,230)],[(1543,214,5)])],
[(seq((1923,93),(1954,102,1969,125,1977,148),(1931,154),(1922,138),(1902,125)),[(1926,106,4),(1964,141,4)]), ([(1952,307),(1992,304),(1993,338),(1987,370),(1945,352)],[(1960,316,4),(1983,314,4),(1956,348,4),(1979,356,4)]), ([(1862,251),(1890,215),(1909,224),(1881,263)],[(1883,242,4)])]]
def fluid(L,H,i):
 o=solid('Ink • '+('cobalt' if i>2 else 'tangerine'),L,-23,1,blue if i>2 else orange,0,H)
 bm=bmesh.new();bm.from_mesh(o.data)
 geom=list(bm.verts)+list(bm.edges)+list(bm.faces)
 cut=bmesh.ops.bisect_plane(bm,geom=geom,dist=1e-6,plane_co=P(0,181,0),plane_no=(0,1,0),clear_outer=True)
 edges=[e for e in cut['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_valid and e.is_boundary]
 bmesh.ops.holes_fill(bm,edges=edges)
 bm.to_mesh(o.data);bm.free();o.data.update()
 return o
for i,(L,H) in enumerate(letters):
 char='INKWARS'[i];group('%02d   /   %s'%(i+1,char));parent=obj('Letter '+char,None);parent.empty_display_size=.1
 if winding(L)<0:L=L[::-1]
 H=[l[::-1] if winding(l)>0 else l for l in H]
 out=inset(L,-15);inn=[inset(l,-15) for l in H]
 solid('Rib / aft',inset(L,-16),-74,-69,steel,1,[inset(l,-16) for l in H])
 solid('Rib / forward',inset(L,-16),-29,-25,steel,1,[inset(l,-16) for l in H])
 solid('Deep casing '+char,out,-81,-15,iron,2.6,inn)
 solid('Back plate '+char,inset(L,-11),-86,-78,steel,1.8,[inset(l,-11) for l in H])
 for ring in [L]+H:
  band('Steel channel',inset(ring,-15),-17,4,frame,1.6,16)
  band('Lip / brushed',inset(ring,-15.4),1,5.3,edge,.74,2.6)
  band('Inner seal',inset(ring,-2.3),0,5,shadow,.7,3.3)
  band('Glass edge',inset(ring,.8),-.5,3.2,frame,.5,2.3)
 solid('Smoked glass '+char,L,-16,0,glass,.75,H)
 fluid(L,H,i)
 for poly,studs in caps[i]:
  solid('Armour '+char,poly,-14,12,plate,2.1)
  for x,y,*r in studs:bolt(x,y,r[0] if r else 7.8,12,bool(r and r[0]>=10))
 print('formed',char,flush=True)
group('08   /   Joint hardware')
for x,y in [(165,244),(264,244),(327,312),(555,250),(607,250),(1485,323)]:
 solid('Clamp',[(x-14,y-14),(x+14,y-14),(x+14,y+14),(x-14,y+14)],-25,10,frame,2)
 bolt(x,y,5,10)
group('99   /   Studio')
cam=obj('Title camera',b.data.cameras.new('Telephoto'));sc.camera=cam
def light(n,pos,energy,wh,color):
 l=b.data.lights.new(n,'AREA');l.energy=energy*.74;l.color=color;l.shape='RECTANGLE';l.size,l.size_y=wh;o=obj(n,l);o.location=pos;o.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler()
light('Strip',(-2,4,3),390,(7,.65),(1,.925,.81))
light('Glint',(6,1,2),94,(1,4),(.65,.79,1))
light('Left',(-6,-1,2),135,(.8,3),(.98,.79,.59))
light('Kicker',(0,3,-2),530,(9,1),(.72,.84,1))
light('Bounce',(1,-4,2),110,(5,.6),(.62,.76,1))
def shot(n,angle,w,h,size):
 cam.data.type='ORTHO';cam.data.ortho_scale=size
 cam.location=Vector((sin(angle),-.18*abs(angle),cos(angle)))*15
 cam.rotation_mode='YXZ';cam.rotation_euler=(atan(.18*abs(angle)),angle,0)
 sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.filepath=str(D/(n+'.png'))
 b.ops.render.render(write_still=True)

group('09   /   Manifolds and valves')
def spool(x,y,r=11,m=steel,vertical=False,z=-39,len1=15):
 l=len1*.5
 a=(x,y-l,z) if vertical else (x-l,y,z);d=(x,y+l,z) if vertical else (x+l,y,z)
 lathe('Pipe fitting',a,d,[(0,r),(.14,r*1.18),(.28,r*1.18),(.29,r*1.08),(.71,r*1.08),(.72,r*1.18),(.86,r*1.18),(1,r)],m,32)
def pipe(pt,r,m,parts=[],z=-39):
 roundline('Return pipe',pt,r,m,z,r*2.3)
 for x,y,v in parts:spool(x,y,r*1.13,m,v,z,r*1.28)
def valve(x,y,m):
 lathe('Gate valve',(x-24,y,-39),(x+24,y,-39),[(0,12),(.23,13),(.39,16),(.61,16),(.77,13),(1,12)],m)
 for s in [-1,1]:spool(x+s*27,y,12,m,False,-39,13)
 lathe('Spindle',(x,y-11,-39),(x,y-34,-39),[(0,8),(.38,8),(.39,5),(1,5)],trim)
 line('Valve wheel',[(x+21*cos(t*pi/40),y-32+3.8*sin(t*pi/40),-39+21*sin(t*pi/40)) for t in range(81)],3.7,trim)
 for i in range(4):
  a=i*pi/2+.44;line('Wheel spokes',[(x,y-32,-39),(x+20*cos(a),y-32+3.8*sin(a),-39+20*sin(a))],2.4,trim)
pipe([(231,110),(231,61),(420,61)],10,steel,[(231,85,1),(266,61,0),(402,61,0)])
pipe([(405,61),(533,61),(533,112)],9,trim,[(503,61,0),(533,85,1)])
pipe([(381,61),(381,110)],8,steel,[(381,85,1)])
valve(312,61,steel)
pipe([(188,193),(126,193),(126,318),(183,318)],10,trim,[(155,193,0),(126,217,1),(126,300,1),(153,318,0)])
spool(126,254,16,trim,True,-39,43)
cyl('Bleed valve',120,254,-40,10,29,trim)
bolt(120,254,8,-11,True)
line('Side wheel',[(88+6*sin(t*pi/40),254+16*cos(t*pi/40),-33+16*sin(t*pi/40)) for t in range(81)],3,trim)
line('Spindle',[(88,254,-33),(126,254,-33)],5,trim)
pipe([(220,397),(220,457),(325,457)],11,iron,[(220,428,1),(254,457,0)])
pipe([(311,457),(465,457),(504,420),(504,396)],10,trim,[(400,457,0),(346,457,0)])
pipe([(390,405),(390,457)],8,trim,[(390,430,1)])
pipe([(538,401),(538,458),(655,458),(655,404)],10,trim,[(563,458,0),(627,458,0),(655,428,1),(538,428,1)])
pipe([(250,317),(347,317)],6,steel,[(289,317,0)])
pipe([(545,250),(628,250)],11,trim,[(587,250,0)])
pipe([(795,166),(847,195),(847,318),(870,346),(823,373)],10,trim,[(819,177,0),(847,210,1),(847,248,1),(847,279,1),(838,363,0)])
pipe([(755,274),(805,261),(847,261)],7,trim,[(814,261,0)])
pipe([(844,314),(912,314),(937,374),(1000,374)],9,steel,[(879,314,0),(933,354,1),(973,374,0)])
pipe([(957,178),(898,183),(923,290),(997,290)],8,steel,[(908,209,1),(921,275,1),(955,290,0)])
pipe([(1241,107),(1241,60),(1378,60),(1378,110)],11,steel,[(1241,83,1),(1271,60,0),(1349,60,0),(1378,83,1)])
pipe([(1438,169),(1483,169),(1484,224),(1541,224)],7,steel,[(1455,169,0),(1484,191,1)])
pipe([(1634,110),(1634,61),(1826,61)],9,trim,[(1634,85,1),(1664,61,0),(1711,61,0),(1819,61,0)])
pipe([(1725,61),(1725,96),(1684,122)],6,trim,[(1725,79,1)])
valve(1776,61,trim)
pipe([(1824,61),(1854,61),(1854,109)],10,steel,[(1854,83,1)])
pipe([(1677,285),(1744,285),(1795,237)],8,steel,[(1713,285,0)])
pipe([(1559,396),(1559,457),(1870,457),(1870,391)],10,iron,[(1559,430,1),(1590,457,0),(1670,457,0),(1740,457,0),(1844,457,0),(1870,430,1)])
pipe([(1685,400),(1685,457)],8,iron,[(1685,437,1)])
spool(1795,457,15,steel,False,-39,77)
for r,z,m in [(19,-36,iron),(16,-30,trim),(12,-24,edge),(9,-18,steel)]:cyl('Regulator',1795,457,z,r,7,m)
bolt(1795,457,7,-11,True)
for x,y,r in [(1300,60,12),(1317,60,12),(278,457,11),(298,457,11),(319,457,11)]:
 lathe('Binding',(x-6,y,-39),(x+6,y,-39),[(0,r+.5),(1,r+.5)],trim,32,.8)
cyl('Instrument',914,241,-43,23,25,iron,48,1.8)
cyl('Brass rim',914,241,-18,21,4,trim,48)
ivory=mat('Enamel',(.82,.73,.52),.14,.42,glow=.24)
cyl('Dial',914,241,-14,17,2,ivory,48)
for i in range(19):
 t=pi*(.76+1.46*i/18);line('Tick',[(914+r*cos(t),241+r*sin(t),-11) for r in (11 if i%3==0 else 13,15)],.65,shadow if i<15 else trim)
line('Needle',[(907,248,-10),(924,231,-10)],1.3,shadow);cyl('Pin',914,241,-10,2.5,1,trim)
group('10   /   Flow')
def drip(x,y,width,bottom,m):
 h=bottom-y
 prof=[(0,width),(.06,width*.75),(.14,width*.42),(.25,width*.22),(.52,width*.12),(.68,width*.115),(.78,width*.17),(.86,width*.25),(.92,width*.265),(.97,width*.2),(1,.32)]
 z=-33 if x==449 else (1 if x==1943 else 11)
 lathe('Gravity drop',(x,y,z),(x,bottom,z+6),prof,m,32)
def blob(x,y,z,r,m):
 lathe('Suspended bead',(x,y-r,z),(x,y+r,z),[((1-cos(pi*i/12))/2,max(.06,r*sin(pi*i/12))) for i in range(13)],m,20)
for x,y,w,end in [(354,378,21,498),(803,377,23,495),(1042,378,19,460),(1298,378,12,433),(1470,378,18,455),(1709,378,23,505),(1943,380,13,442),(523,378,12,415),(821,398,8,438),(371,392,7,420),(449,453,9,490)]:
 m=fire if x<900 else water
 drip(x,y,w,end,m)
for x,y,r in [(773,452,3),(449,504,2.5),(1042,482,2.1),(1299,455,3.8),(1471,478,5.5),(1795,417,3.3)]:
 blob(x,y,19,r,fire if x<900 else water)

for i,(px,py) in enumerate([(216,251),(442,251),(716,251),(1108,251),(1383,251),(1618,251),(1874,251)]):
 char='INKWARS'[i];parent=b.data.objects['Letter '+char];C=parent.users_collection[0]
 for o in list(b.data.objects):
  if o.type not in ('CURVE','MESH') or o.parent:continue
  if o.users_collection[0].name.startswith(('08','10')):
   x=o.data.vertices[0].co.x/S+1024 if o.type=='MESH' else o.data.splines[0].points[0].co.x/S+1024
   if o.users_collection[0].name.startswith('10') and abs(x-449)<1:continue
   if i==sum(x>k for k in [299,581,900,1246,1516,1769]):o.parent=parent
 point=P(px,py,-33);parent.location=point
 for o in parent.children:
  if o.type=='MESH':o.data.transform(Matrix.Translation(-point))
  elif o.type=='CURVE':o.data.transform(Matrix.Translation(-point))
parent=None
for c in sc.collection.children:
 if c.name.startswith('09'):
  C=c;par=obj('Plumbing',None);par.empty_display_size=.15
  for o in list(C.objects):
   if o!=par:o.parent=par
master=b.data.objects.new('INK WARS    /    Master',None);sc.collection.objects.link(master);master.empty_display_size=.22
for o in list(sc.objects):
 if not o.parent and o.type not in ('CAMERA','LIGHT') and o!=master:o.parent=master
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.overlay.show_overlays=False
  sp.shading.type='SOLID';sp.shading.color_type='TEXTURE';sp.shading.light='STUDIO';sp.shading.studio_light='paint.sl';sp.shading.show_cavity=True;sp.shading.show_object_outline=False
  v=sp.region_3d;v.view_perspective='ORTHO';v.view_distance=6.65;v.view_location=(0,0,0)
  from mathutils import Euler
  v.view_rotation=Euler((.04,.21,0),'YXZ').to_quaternion()
b.context.preferences.filepaths.save_version=0
b.context.view_layer.update()
def save():
 cam.rotation_mode='YXZ';cam.location=(0,0,15);cam.rotation_euler=(0,0,0);cam.data.ortho_scale=10.62
 sc.cycles.samples=32;sc.render.resolution_x=4096;sc.render.resolution_y=1120;sc.render.filepath='//renders/InkWars_'
 sc.render.image_settings.color_mode='RGBA';sc.render.image_settings.color_depth='16'
 b.ops.wm.save_as_mainfile(filepath=str(D/'InkWars-Title.blend'),compress=True)
save()
def export():
 import json,struct
 for m in [plate,glass,frame,blue,orange]:
  nt=m.node_tree;p=nt.nodes.get('Principled BSDF');tex=next(x for x in nt.nodes if x.type=='TEX_IMAGE')
  nt.links.new(tex.outputs[0],p.inputs[0])
  if m in (orange,blue,glass):p.inputs['Emission Strength'].default_value=.6
 for m in b.data.materials:
  if m.node_tree:
   p=m.node_tree.nodes.get('Principled BSDF')
   if p:
    for l in list(p.inputs['Normal'].links):m.node_tree.links.remove(l)
 b.ops.object.select_all(action='DESELECT')
 for o in sc.objects:
  if o.type=='CURVE':o.select_set(True);b.context.view_layer.objects.active=o
 b.ops.object.convert(target='MESH')
 b.ops.object.select_all(action='DESELECT')
 for o in sc.objects:
  if o.type in ('MESH','EMPTY'):o.select_set(True)
 path=D/'InkWars-Title.glb'
 b.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,export_apply=True,export_image_format='AUTO',export_animations=False)
 with path.open('rb') as f:
  hdr=f.read(20);data=json.loads(f.read(struct.unpack_from('<I',hdr,12)[0]))
  print('Verified',len(data['meshes']),len(data['images']),[n['name'] for n in data['nodes'] if n['name'].startswith('Letter')],flush=True)

if 'proof' in sys.argv:
 sc.cycles.samples=8
 shot('Proof',0,1810,500,10.62)
 shot('Side',-.41,1500,480,10.05)
else:
 sc.cycles.samples=12
 shot('InkWars-Angle',.54,2450,800,9.9)
 sc.cycles.samples=14;sc.render.image_settings.color_depth='16'
 shot('InkWars-Title',0,4096,1120,10.62)
 export()


