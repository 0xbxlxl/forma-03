"""Diagnostic section checks at layer midplanes. CAD islands only. Does not predict sag or adhesion."""
from forma import *
def scan(d,v):
 p=make(d,v)
 H=dims(d,v)[-1];z=0.1;prior=p.slice(z)
 print('ID',d,'volume',v,'first layer components',len(prior.decompose()))
 for z in np.arange(.28,p.bounding_box()[-1],.16):
  now=p.slice(z)
  if z<10 or z>H-1:
   for island in now.decompose():
    if (island^prior).area()<1e-6 and island.area()>.0001:print('   new disconnected region at Z',round(z,3),'XY bounds',np.round(island.bounds(),3),'area',round(island.area(),3))
   over=now-prior.offset(.32)
   if over.area()>10:print('   projection beyond 0.32 mm at Z',round(z,3),'area',round(over.area(),3))
  prior=now
def snap():
 d=21.4;v=10
 p=fixed(d,v)
 print('Nominal rigid interference along arming stroke, excluding outer tether joints. Compression required.')
 print('ring Z    centre Z    volume inside detents mm3   spring/head common volume including intended hub mm3')
 for z in np.arange(0,2.41,.2):
  h=min(z,.9);s=spring(z,h)
  print(round(z,3),round(h,3),round((s^p^cyl(8.7,-1,7)).volume(),4),round((s^rod(d,v).translate((0,0,h))).volume(),4))
 for h in [-.4,0,.4,.9]:
  s=spring(ARM,h)
  print('armed at hub Z',h,'detents',round((s^p^cyl(8.7,-1,7)).volume(),6),'hub',round((s^rod(d,v).translate((0,0,h))).volume(),4),'tether bond',round((s^p).volume(),4))
if __name__=='__main__':
 snap()
 for v in SIZES:scan(21.4,v)
