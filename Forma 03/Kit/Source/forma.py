"""FORMA / TEST ONLY. Dry motion only, no liquid. No drugs, dosing or ingestion."""
from pathlib import Path
import math,csv,json
import numpy as np, manifold3d as md,trimesh as tm
M=md.Manifold
OUT=Path(__file__).resolve().parents[1]
# Choose an inside diameter of a smooth test neck and one nominal pocket size.
IDS=[21.4,21,22,23,24,25,26,27]
SIZES=[5,10,15]
N=160
F=N*math.sin(2*math.pi/N)/2
PIPE=6.1
BORE=4.65
legend=json.loads(Path(__file__).with_name('legends.json').read_text())
def filename(d,v):return OUT/'STL'/f'{v}mL'/f'Forma03_{v}mL_ID{d}.stl'
def rev(path):return md.CrossSection([path]).revolve(N)
def arc(r,z,w,a,b,n=14):
 return [(r+w*math.cos(t),z+w*math.sin(t)) for t in np.linspace(math.radians(a),math.radians(b),n)]
# The shoulder ends at H. Coordinates use -Y toward the number.
def offset(v):return 5.6
def dims(d,v):
 assert 21<=d<=27 and v in (5,10,15)
 outer={5:19.8,10:22.3,15:24.8}[v]
 R=outer-2
 skirt=max(16.35,d/2+4)
 plug=(d+.5)/2
 gap=(skirt-plug-1.6)/2
 floor=8+gap+1.85
 crest=floor+v*1000/(F*(R**2-PIPE**2))
 roof=.85*(R+offset(v)-1.9-5.3)
 rise=2.7
 H=crest+rise+roof+1.65
 return outer,R,skirt,plug,gap,floor,crest,rise,H
def profiles(d,v):
 O,R,S,P,G,B,C,A,H=dims(d,v)
 shoulder=O-5.05
 path=[(P-.88,0),(P-.75,.5),(P,8),(P+G,8+G),(S-G,8+G),(S,8),(S,.42),(S+.36,0)]+arc(O-1.32,1.32,1.32,-90,0)+arc(shoulder,H-5.05,5.05,0,90,25)
 wet=[(PIPE,B),(R,B),(R,C),(PIPE,C)]
 inside=[(R,C+A),(R,B),(PIPE,B),(PIPE,C),(BORE,C),(BORE,8.5),(4.0,7.15),(4.0,6.55),(5.18,6.55),(6.94,4.76),(8.95,4),(8.95,0)]
 return path,wet,inside
def loft(d,v):
 O,R,S,P,G,B,C,A,H=dims(d,v)
 outer,wet,inside=profiles(d,v);Y=offset(v)
 # Each section is (horizontal radius, depth radius, centre y, z, z slope).
 rows=[(r,r,0,z,0) for r,z in outer]
 # Tangent flare, then forward sweep. The rear eases away below the crown.
 for a in np.linspace(-math.pi/2,-math.pi,15):
  rows.append((11.95+2.25*math.cos(a),9.65+2.25*math.cos(a),-Y+1.9,H+2.25+2.25*math.sin(a),0))
 for t in np.linspace(0,1,16)[1:-1]:
  k=t*t*(3-2*t)
  rows.append((9.70-1.1*k,7.40-.4*k,-Y+1.9*(1-k),H+2.25+4.75*t,.12*k))
 # Continuous 1.6 mm roundover, 17.2 x 14 outside; 10.8 x 7.6 clear throat.
 for a in np.linspace(0,math.pi,25):
  rows.append((7+1.6*math.cos(a),5.4+1.6*math.cos(a),-Y,H+7+1.6*math.sin(a),.12))
 for t in np.linspace(0,1,14)[1:]:
  k=t*t*(3-2*t)
  rows.append((5.4+1.2*k,3.8+1.5*k,-Y+1.9*k,H+7-8.65*t,.12*(1-k)))
 rows.extend([(r,r,0,z,0) for r,z in inside])
 theta=np.arange(N)*math.tau/N
 coords=np.stack([np.c_[rx*np.cos(theta),y+ry*np.sin(theta),z+tilt*ry*np.sin(theta)] for rx,ry,y,z,tilt in rows]).reshape(-1,3)
 a=np.arange(len(coords));b=(a//N)*N+(a+1)%N
 c=(a+N)%len(a);e=(b+N)%len(a)
 faces=np.vstack([np.c_[a,b,e],np.c_[a,e,c]])
 return M(md.Mesh(vert_properties=coords.astype('f'),tri_verts=faces.astype('uint32')))
def letters(t,h):
 lines=[np.array(p) for p in legend[t]]
 points=np.vstack(lines);low=points.min(axis=0);w,l=points.max(axis=0)-low
 return md.CrossSection.even_odd([(p-low-[w/2,l/2])*h/l for p in lines]),w*h/l
def shellbody(d,v):
 O,R,S,P,G,B,C,A,H=dims(d,v)
 body=loft(d,v)
 # A satin grip with round-ended negative flutes on each side.
 cuts=[]
 for a in range(48,137,5):
  for sign in (-1,1):
   x=O+.36
   tool=M.cylinder(H-12.4,.91,.91,24).translate((x,0,3.55))
   for z in [3.55,H-8.85]:
    tool+=M.sphere(.91,20).translate((x,0,z))
   cuts.append(tool.rotate((0,0,90+a*sign)))
 # Legends are engraved into a concentric skin, maintaining uniform radial depth.
 t,w=letters(str(v),10.2 if v==5 else 9.55)
 l,w2=letters('mL',3.65)
 z=(H-5.3)/2
 def glyph(shape,x,y,a=0):
  return shape.translate((x,y)).extrude(O).rotate((90,0,0)).translate((0,-O*.46,0)).rotate((0,0,a))
 text=[glyph(t,0,z+2.55),glyph(l,0,z-5.72)]
 for k,word in enumerate(['PROTO','NO MEDS','NO SIP']):
  t,w=letters(word,3.0);text.append(glyph(t,0,z+5.25-5.26*k,180))
 shell=M.cylinder(H,O-.57,O-.57,N)
 cutters=M.batch_boolean(text,md.OpType.Add)-shell
 return body-M.batch_boolean(cuts,md.OpType.Add)-cutters
def mesh(p):
 assert p.status()==md.Error.NoError and len(p.decompose())==1
 f=p.to_mesh()
 return tm.Trimesh(f.vert_properties[:,:3].copy(),f.tri_verts.copy(),process=True)
# All dimensions in mm. X is the bend axis. -Y is the numbered face.
from math import sin,cos,pi,radians
from functools import lru_cache
OPEN=106
ARM=2.40
SEAT=.90
TRAVEL=1.30
PIV=11.15
L=4.8
TIP=3.0
STEM=2.3
def box(x,y,z,w,l,h):return M.cube((w,l,h)).translate((x-w/2,y-l/2,z))
def cyl(r,z,h,n=80):return M.cylinder(h,r,r,n).translate((0,0,z))
def plate(x,y,z,w,l,h,r):
 return M.batch_hull([cyl(r,z,h,32).translate((x+a*(w*.5-r),y+b*(l*.5-r),0)) for a in [-1,1] for b in [-1,1]])
def side(points,w):
 return md.CrossSection.even_odd([points]).extrude(w).rotate((90,0,90)).translate((-w/2,0,0))
def oval(xr,yr,y,z):return cyl(1,z,.02,96).scale((xr,yr,1)).translate((0,y,0))
def union(parts):return M.batch_boolean(parts,md.OpType.Add)
def radial(path,a,span):
 return md.CrossSection.even_odd([path]).revolve(14,span).rotate((0,0,a-span/2))
def sweep(rad0,rad1,w,a,b,z0,z1,h,steps=34):
 # Flexure centre curve with prescribed smooth end displacements.
 pieces=[]
 for t in np.linspace(0,1,steps):
  k=t*t*(3-2*t);r=rad0+(rad1-rad0)*k;phi=radians(a+(b-a)*t)
  pieces.append(cyl(w/2,z0+(z1-z0)*k,h,12).translate((r*cos(phi),r*sin(phi),0)))
 return union([M.batch_hull([p,q]) for p,q in zip(pieces,pieces[1:])])
def web(d,v,alpha):
 O,*_,H=dims(d,v);Y=O-1.6;A=radians(alpha)
 def point(s,side):
  a=A*s/L
  y=Y-(L*sin(a)/A if A else s)
  z=H+PIV+(L*(1-cos(a))/A if A else 0)
  return y+side*sin(a),z+side*cos(a)
 seq=np.linspace(-.20,L+.24,31)
 return side([point(s,.44) for s in seq]+[point(s,-.44) for s in seq[::-1]],9)
def axis(d,v,alpha):
 O,*_,H=dims(d,v);Y=O-1.6;A=radians(alpha)
 return Y-(L*sin(A)/A if A else L),H+PIV+(L*(1-cos(A))/A if A else 0)
def pose(part,d,v,alpha):
 Y,Z=axis(d,v,0);y,z=axis(d,v,alpha)
 return part.translate((0,-Y,-Z)).rotate((-alpha,0,0)).translate((0,y,z))
def lift(d,v,alpha):
 # Spherical stem tip contacting the actual tilted flat bottom face of plug.
 if alpha>10:return SEAT
 Y,Z=axis(d,v,alpha);H=dims(d,v)[-1];A=radians(alpha)
 # distance from tip sphere centre to moving plane along lid +Z
 r=1.8
 centre=Z+(TIP-PIV-r+sin(A)*(Y+offset(v)))/cos(A)
 return min(SEAT,centre+r-H-TIP+SEAT-TRAVEL)
@lru_cache(maxsize=3)
def fixed(d,v):
 O,R,S,P,G,B,C,A,H=dims(d,v)
 # The four fixed detents have a sloping lead-in for one-time spring arming.
 pieces=[shellbody(d,v)]
 for a in [64,116,244,296]:
  pieces.append(radial([(9.17,.25),(8.88,.25),(6.64,2.1),(6.64,ARM),(7.22,ARM),(7.22,3.8),(8.1,4.7),(9.17,4.7)],a,27))
 # Rear tower carries the hinge at deck + PIV. Front bluff is the snap shoulder.
 pieces.append(plate(0,O-2.7,H-6,11.6,5.4,PIV+6.46,1.3))
 # relieve forward face at the hinge root
 pieces[-1]-=box(0,O-4.1,H+PIV-3.85,13,5.02,6)
 # Deburred catch with ramp and bearing face
 pieces.append(side([(-O+3.1,H-9.6),(-O+.03,H-9.6),(-O-.36,H-2.9),(-O-1.48,H-1.85),(-O-1.48,H-1.4),(-O-.16,H+.08),(-O+3.1,H+.08)],8))
 return union(pieces)
@lru_cache(maxsize=4)
def flap(d,v):
 O,*_,H=dims(d,v);Y=offset(v);end=axis(d,v,0)[0];Z=H+PIV
 # One low oval-ended paddle with a thin hinge tang.
 disc=plate(0,(-O-2.5+end-2.8)/2,Z-1.31,23,O+2.5+end-2.8,2.62,6)
 tang=side([(end+.10,Z-.45),(end-4,Z-1.27),(end-6,Z-1.27),(end-6,Z+1.27),(end-4,Z+1.27),(end+.10,Z+.45)],10.2)
 pad=plate(0,-O-1,Z-1.26,12,10.4,2.52,2.65)
 # A rounded tip and a compliant interference land on the oval stopper.
 rows=[(4.05,2.67,.6,TIP),(4.83,3.45,.53,3.47),(5.18,3.80,.53,3.73),(5.86,4.36,.54,4.18),(5.12,3.63,.37,4.72),(5.04,3.55,.29,5.66),(5.02,3.51,.21,6.46),(5.05,3.44,0,7.3),(5.2,3.51,0,10.1)]
 disks=[oval(rx,ry,-Y+dy,H+z) for rx,ry,dy,z in rows]
 plug=union([M.batch_hull([p,q]) for p,q in zip(disks,disks[1:])])
 ribs=[plate(0,-O-i,Z+1.1,8.0,1,.62,.48) for i in [1.25,2.88,4.48]]
 return union([disc,tang,pad,plug,*ribs])
def hook(d,v,bend=0):
 O,*_,H=dims(d,v)
 # Front finger catch. Load and release by flexing outwards, never operates inlet directly.
 # z in the hook profile is relative to the deck.
 path=[(-3.39,10),(-2.06,10),(-2.06,-2.65),(-.78,-2.63),(-.78,-3.10),(-2.34,-4.26),(-3.39,-4.26)]
 return side([(-O+y-bend*min(1,max(0,(10-z)/11.6))**1.5,H+z) for y,z in path],7.2)
@lru_cache(maxsize=4)
def rod(d,v):
 H=dims(d,v)[-1];Y=offset(v)
 # Valve disc and stem rise from the same print bed as the two flexible webs.
 head=rev([(0.001,0),(3.25,0),(3.25,.84),(2.3,1.25),(2.3,2.25),(5.0,5.18),(5.0,5.65),(2.3,5.65),(2.3,H-13),(.001,H-13)])
 head+=cyl(1,0,H-13)
 top=H+TIP-SEAT+TRAVEL
 p=cyl(STEM,H-13.4,.42);q=cyl(1.8,H-4.4,top-1.8-(H-4.4)).translate((0,-Y,0))
 link=M.batch_hull([p,cyl(1.8,H-4.4,.25).translate((0,-Y,0))])
 return union([head,link,q,M.sphere(1.8,48).translate((0,-Y,top-1.8))])
@lru_cache(maxsize=70)
def spring(base,h):
 parts=[rev([(5.82,base),(7.02,base),(7.02,base+.94),(5.82,base+.94)])]
 for a in (0,120,240):
  parts.append(sweep(3.04,6.1,.94,a,a+95,h,base,.80))
 for a in (0,180):
  parts.append(sweep(9.12,8.0,.8,a-41,a-27,0,base*.03,.78,9))
  parts.append(sweep(8.0,8.0,.8,a-27,a+27,base*.03,base*.97,.78,24))
  parts.append(sweep(8.0,6.88,.8,a+27,a+41,base*.97,base,.78,9))
 return union(parts)
def make(d,v,alpha=OPEN,armed=False):
 h=lift(d,v,alpha) if armed else 0
 return union([fixed(d,v),web(d,v,alpha),pose(flap(d,v)+hook(d,v),d,v,alpha),spring(ARM if armed else 0,h),rod(d,v).translate((0,0,h))])
if __name__=='__main__':
 rows=[]
 for d in IDS:
  for v in SIZES:
   O,R,S,P,G,B,C,A,H=dims(d,v)
   s=make(d,v);print(v,d,s.status(),len(s.decompose()),flush=True)
   m=mesh(s);file=filename(d,v);file.parent.mkdir(exist_ok=True,parents=True);m.export(file)
   with file.open('r+b') as f:f.write(b'DRY MOTION PROTOTYPE. NO LIQUID, MEDICATION, DRINKING OR DOSING. NO CHILD CAP.'.ljust(80))
   m=tm.load_mesh(file)
   print(m.is_volume,m.area_faces.min(),len(m.faces),flush=True)
   assert m.is_volume and len(m.split(only_watertight=False))==1 and m.area_faces.min()>1e-11
   rows.append([v,d,*np.round(m.extents,3),round(B,3),round(C,3),round(S*2,2),round(m.volume/1000,3),len(m.faces)])
 with open(OUT/'Geometry.csv','w') as f:
  w=csv.writer(f);w.writerow(['mL nominal','neck ID mm','X mm','Y mm','height mm','floor Z','crest Z','skirt ID mm','CAD solid cm3','triangles']);w.writerows(rows)
