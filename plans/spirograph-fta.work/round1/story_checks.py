import numpy as np
def wind(f,R,N=200000,c=0):
    t=np.linspace(0,2*np.pi,N+1); w=f(R*np.exp(1j*t))-c
    return round(np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi),3)
P=lambda co: (lambda z: np.polyval(co,z))
cub=P([1,-6,11,-6]); print("cubic",[wind(cub,R) for R in (0.5,1.5,2.5,3.5)])
q=P([1,0,1]); print("z2+1",[wind(q,R) for R in (0.9,1.1)])
f=P([1,0,0,3,0,1]); print("z5+3z2+1",[wind(f,R) for R in (0.3,0.8,1.2,3)], sorted(abs(np.roots([1,0,0,3,0,1]))))
g=[1,0,0,0,-1,-1]; r=np.roots(g); print("z5-z-1 roots",np.round(r,4),"mods",np.round(sorted(abs(r)),4))
print("z5-z-1 wind",[wind(P(g),R) for R in (0.9,1.0,1.1,1.2,1.3)])
print("e^z",[wind(np.exp,R) for R in (1,5,20)])
print("sin",[wind(np.sin,R) for R in (1,4,7,10)])
print("zbar",wind(lambda z: np.conj(z),1))
# hypotrochoid 3e^{it}+d e^{-3it}
for d in (1,2.9,3.1,5):
    print("hypo d",d,wind(lambda z: 3*z+d*np.conj(z)**3,1))
# curls 3 + z + 0.5 z^6
h=lambda z:3+z+0.5*z**6; print("curls wind",wind(h,1))
t=np.linspace(0,2*np.pi,200001); v=1j*np.exp(1j*t)+3j*np.exp(6j*t)
# count retrograde loops: angular direction of velocity: count self intersections approx via tangent winding
tw=np.sum(np.angle(v[1:]/v[:-1]))/(2*np.pi); print("tangent turning number",round(tw,3))
# arm lengths for z5+3z2+1
for R in (0.3,3): print(R,[1*R**5,3*R**2,1])
# z^n-1 at R=1 min |p|
z=np.exp(1j*t); print("min |z^5-1| on R=1", np.min(abs(z**5-1)))
# complex-coefficient example from chosen roots
roots=np.array([0.4*np.exp(1j*2.0),0.9*np.exp(1j*-0.7),1.3*np.exp(1j*3.0),1.8*np.exp(1j*1.1),2.4*np.exp(1j*-2.2)])
co=np.poly(roots); print("complex coeffs",np.round(co,3))
print("steps",[wind(P(co),R) for R in (0.2,0.6,1.1,1.5,2.1,3)])
# pitch: average instantaneous freq of arg p at lap rate 110Hz = winding*110
