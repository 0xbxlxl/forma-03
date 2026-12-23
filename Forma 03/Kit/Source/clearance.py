"""Centre section of actual hook and stop. Loads and springback unknown."""
from forma import *
from scipy.optimize import brentq
def profile(p):return p.transform([[0,1,0,0],[0,0,1,0],[1,0,0,0]]).slice(.0008).simplify(.0002)
def scan(v):
 d=21.4;O,R,S,P,G,B,C,A,H=dims(d,v)
 stop=profile(fixed(d,v))
 Y,Z=axis(d,v,0)
 def check(a,bend):
  y,z=axis(d,v,a)
  latch=profile(hook(d,v,bend)).translate((-Y,-Z)).rotate(-a).translate((y,z))
  return (latch^stop).area()
 v1=next(a/100 for a in range(1,151) if check(a/100,0)>1e-6)
 a=np.arange(0,12.01,.05)
 area=[check(u,1.45*min(1,(12-u)/6)) for u in a]
 assert max(area)<1e-6
 assert max(check(0,x) for x in np.linspace(0,1.45,31))<1e-6
 bore=cyl(BORE,6.55,C-6.55,160)-fixed(d,v)-rod(d,v).translate((0,0,.9))
 closed=pose(flap(d,v),d,v,0)+hook(d,v)
 print(v,'mL | closed Z max',round(closed.bounding_box()[-1],3),'| unflexed catch hits by',v1,'deg | remaining inlet gap',round(SEAT-lift(d,v,v1),3),'mm | flexed collision area',round(max(area),5),'mm2')
 print('  aperture front OD tangent to rear of fixed catch (plan)',round(O-3.1-12.6,3),'mm | leading crown above stop',round(7-.12*5.4+1.6*math.sqrt(1+.12**2)-.08,3),'mm | open column void above seated valve',round(bore.volume()/1000,4),'mL')
if __name__=='__main__':
 for v in SIZES:scan(v)
