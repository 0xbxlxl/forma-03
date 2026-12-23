"""Prescribed kinematics, millimetres. No seal, stiffness or tolerance inference."""
from forma import *
from scipy.optimize import brentq
d=21.4
def land(v,a):
 # 720 generators on the largest stopper ellipse, against the smooth loft definition.
 H=dims(d,v)[-1];Y=offset(v);A=radians(a);y,z=axis(d,v,a);k=axis(d,v,0)[0];b=np.linspace(0,math.tau,720,endpoint=False)
 x=5.86*np.cos(b);p=4.36*np.sin(b)-Y+.54-k
 yy=y+cos(A)*p+sin(A)*(4.18-PIV)
 zz=z-sin(A)*p+cos(A)*(4.18-PIV)-H
 l=(7-zz+.12*(yy+Y))/8.65
 for i in range(8):
  q=np.clip(l,0,1);s=q*q*(3-2*q);cy=-Y+1.9*s
  l=(7-zz+.12*(1-s)*(yy-cy))/8.65
 scale=np.sqrt((x/(5.4+1.2*s))**2+((yy-cy)/(3.8+1.5*s))**2)
 interference=np.hypot(x,yy-cy)*(1-1/scale)
 return l.min()*8.65,interference.min(),interference.max()
def engagement(v,a):
 # First departure of any edge of interference ring from inner throat, ignoring roundover.
 return min(land(v,a)[:2])
def study(v,w):
 H=dims(d,v)[-1]
 close=brentq(lambda a:SEAT-lift(d,v,a)-1e-8,0,8)
 leave=brentq(lambda a:engagement(v,a),close,10)
 summary=[]
 for a in list(np.arange(0,12.001,.05))+list(range(13,OPEN+1)):
  h=lift(d,v,a);gap=SEAT-h
  # Tangency for a spherical follower under the flat oval tip.
  A=radians(a);y,z=axis(d,v,a);Y,Z=axis(d,v,0)
  t=-offset(v)-y;u=H+TIP-1.8+SEAT*-1+TRAVEL+h-z
  tipgap=TIP-PIV-1.8-t*sin(A)-u*cos(A)
  dy=Y+t*cos(A)-u*sin(A)+offset(v)-.6
  if gap>1e-7:assert abs(tipgap)<.00001 and abs(dy)<2.67
  assert gap>=0 and tipgap>=-1e-6
  ll,ir,ix=land(v,a)
  inside=ll>=0 and ir>=0
  if gap>1e-7:assert inside
  summary.append([a,h,gap,tipgap if abs(dy)<=2.67 else None,ll if a<11 else None,ir if ll>=0 else None,ix if ll>=0 else None,inside])
 for key,rows in [('lift',summary),('close',reversed(summary))]:
  for row in rows:w.writerow([v,key]+[round(x,5) if x!=None else '' for x in row[:-1]]+[int(row[-1])])
 print(v,round(close,3),round(leave,3),round(leave-close,3),'closed radial',np.round(land(v,0),3),'max through full engagement',round(max(q[6] for q in summary if q[7]),3),flush=True)
def solids(v,w):
 # Intersections of rigid bodies away from intentional compliant interfaces.
 p=fixed(d,v);H=dims(d,v)[-1]
 for a in (0,1,2.5,3.2,4,6,9,12,16,30,65,90,106):
  h=lift(d,v,a)
  m=rod(d,v).translate((0,0,h));q=pose(flap(d,v),d,v,a)
  bend=1.45 if 0<a<=6 else .725 if a==9 else 0
  hookpart=pose(hook(d,v,bend),d,v,a)
  b=q^p
  if b.volume()>1e-6:
   x,y,z,X,Y,Z=b.bounding_box()
   assert z>H+3 and Z<H+9.4 and x>-6 and X<6 and y>-12 and Y<1
  checks=[(p^m).volume(),(p^hookpart).volume(),(q^m).volume()]
  assert max(checks)<1e-5,(v,a,checks)
  # Structural continuity across web roots and between latch and lid.
  connection=web(d,v,a)
  roots=[(connection^p).volume(),(connection^q).volume(),(q^hookpart).volume()]
  assert min(roots)>.001
  w.writerow([v,a,bend,*np.round([b.volume(),*checks,*roots],6)])
if __name__=='__main__':
 with open(OUT/'Travel.csv','w') as f,open(OUT/'Contact.csv','w') as g:
  w=csv.writer(f);w.writerow(['mL','motion','degrees','hub Z','inlet gap','plug to follower normal gap if aligned','minimum depth at land','minimum radial overlap','maximum radial overlap','all land inside'])
  q=csv.writer(g);q.writerow(['mL','degrees','latch bend mm','plug interference mm3','stem vs housing','hook vs housing','plug vs stem','web to body union','web to lid union','hook to lid union'])
  for v in SIZES:study(v,w)
  for v in SIZES:solids(v,q)
