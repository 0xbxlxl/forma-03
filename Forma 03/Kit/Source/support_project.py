"""Optional PrusaSlicer 2.8.1 lid support enforcer. No printer profile or G-code.
Open in PrusaSlicer only. Verify SupportEnforcer and enable supports for enforcers only.
"""
import re,zipfile,subprocess as sp,sys
from forma import *
folder=OUT/'LocalSupport'
def enforcer(v,d=21.4):
 f=filename(d,v);dest=folder/(f.stem+'.3mf')
 H=dims(d,v)[-1]
 sp.run([exe,'--export-3mf','-o',str(dest),str(f)],check=True)
 with zipfile.ZipFile(dest) as z:files={n:z.read(n) for n in z.namelist()}
 name='3D/3dmodel.model';meta='Metadata/Slic3r_PE_model.config';s=files[name].decode();config=files[meta].decode()
 p=mesh(box(0,22,H+8,26,38,64))
 nf=s.count('<triangle ');nv=s.count('<vertex ')
 verts=''.join('     <vertex x="%.5f" y="%.5f" z="%.5f"/>\n'%tuple(q) for q in p.vertices)
 faces=''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(q+nv) for q in p.faces)
 s=s.replace('    </vertices>',verts+'    </vertices>').replace('    </triangles>',faces+'    </triangles>')
 extra=f"""  <volume firstid="{nf}" lastid="{nf+len(p.faces)-1}">
   <metadata type="volume" key="name" value="Lid support ENFORCER ONLY"/>
   <metadata type="volume" key="volume_type" value="SupportEnforcer"/>
   <metadata type="volume" key="matrix" value="1 0 0 0 0 1 0 22 0 0 1 {H+40} 0 0 0 1"/>
   <mesh edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>
  </volume>
"""
 files[name]=s.encode();files[meta]=config.replace(' </object>',extra+' </object>').encode()
 with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for k,val in files.items():z.writestr(k,val)
 return dest

if __name__=="__main__":
 if len(sys.argv)!=4:raise SystemExit('Pass the PrusaSlicer executable, mL, then ID e.g. /path/to/prusa-slicer 10 21.4')
 exe=sys.argv[1]
 v=int(sys.argv[2]);d=float(sys.argv[3])
 if d.is_integer():d=int(d)
 assert filename(d,v).exists()
 folder.mkdir(exist_ok=True)
 dest=folder/(filename(d,v).stem+'.3mf')
 if dest.exists():raise SystemExit('Destination exists. Move it before regenerating.')
 print(enforcer(v,d))
