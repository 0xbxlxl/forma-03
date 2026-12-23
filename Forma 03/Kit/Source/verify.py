"""Reopen exports, independently subtract enclosed pockets, check dry geometry."""
from forma import *
def cyl(z,r,h):return M.cylinder(h,r,r,N).translate((0,0,z))
def verify(d,v):
 m=tm.load_mesh(filename(d,v));O,R,S,P,G,B,C,A,H=dims(d,v)
 assert m.is_volume and m.is_watertight and m.is_winding_consistent and len(m.split(only_watertight=False))==1 and m.area_faces.min()>1e-10
 assert np.allclose(m.bounds,np.array(make(d,v).bounding_box()).reshape(2,3),atol=.002) and abs(m.bounds[0,2])<.00001
 p=M(md.Mesh(vert_properties=np.ascontiguousarray(m.vertices,np.float32),tri_verts=np.ascontiguousarray(m.faces,np.uint32)))
 assert p.status()==md.Error.NoError and len(p.decompose())==1
 # Use the upward facing lands on the reloaded print to locate the standpipe lip and floor.
 t=m.triangles;r=np.linalg.norm(t[:,:,:2],axis=2)
 use=((t[:,0,2]>B-.5)&(t[:,0,2]<C+.5))&(np.ptp(t[:,:,2],axis=1)<.00001)&(m.face_normals[:,2]>.999)&(r.min(axis=1)<6.11)&(r.max(axis=1)>6.09)
 b,c=np.unique(np.round(t[use,0,2],5)).tolist()
 assert abs(b-B)<.001 and abs(c-C)<.001
 e=.0001
 ring=(cyl(b+e,R+.28,c-b-2*e)-cyl(b-1,5.55,c-b+2))-p
 assert len(ring.decompose())==1
 # Conservative space between crest and H+3; stop exactly at the plug tip.
 tool=cyl(c+e,R+.28,H+TIP-c-2*e)
 closed=rod(d,v).translate((0,0,SEAT-TRAVEL))
 top=tool-fixed(d,v)-closed-flap(d,v)
 space=max(top.decompose(),key=lambda x:x.volume())
 ml=ring.volume()/1000;inv=space.volume()/1000
 assert abs(ml-v)<.001 and inv>=1.15*v,(ml,inv)
 assert space.bounding_box()[2]<c+.001 and space.bounding_box()[5]>H+TIP-.002
 # Narrow gauges through supply and outlet, not flow simulation. Offset from stem.
 side=cyl(6.65,.73,C-6.55).translate((3.15,0,0))
 assert (side^(fixed(d,v)+closed)).volume()<.001
 neck=cyl(H-3,.98,14).translate((3.4,-5.6,0))
 assert (neck^(fixed(d,v)+rod(d,v).translate((0,0,SEAT)))).volume()<.001
 wall=cyl(0,S-.5,5.3)-cyl(-1,d/2,20)
 assert abs((wall^p).volume())<.001 and (wall.translate((0,0,.7))^p).volume()>.002
 return [filename(d,v).name,'pass',round(ml,5),round(inv,5),round(inv/ml,3),'clear','contact','clear']
if __name__=='__main__':
 with open(OUT/'Checks.csv','w') as f:
  w=csv.writer(f);w.writerow(['STL','one closed mesh / bounds','pocket mL','upper space mL to deck + 3 mm','ratio','5.3 mm insertion','6 mm insertion','1.46 bore + 1.96 lip probes'])
  for d in IDS:
   for v in SIZES:
    row=verify(d,v);print(row,flush=True);w.writerow(row)
