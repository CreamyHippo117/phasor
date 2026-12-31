import numpy as np
def wind(c, R, N=200000):
    t=np.linspace(0,2*np.pi,N,endpoint=False); z=R*np.exp(1j*t)
    w=np.polyval(c,z); w=np.append(w,w[0])
    return np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi)
def root_radii(c): r=np.roots(c); return sorted(zip(np.abs(r),np.round(r,4)), key=lambda x:x[0])
hero=[1,0,0,3,0,1]
print("hero roots:"); [print("  |r|=%.4f r=%s"%(a,b)) for a,b in root_radii(hero)]
for R in [0.3,0.5,0.6,0.8,1.2,1.45,1.6,2,3]: print("  R=%.2f wind=%.3f"%(R,wind(hero,R)))
# big-arm threshold R^5 = 3R^2+1 ; small-arm threshold 1 = 3R^2 + R^5
r1=[x.real for x in np.roots([1,0,0,-3,0,-1]) if abs(x.imag)<1e-9 and x.real>0]
r2=[x.real for x in np.roots([1,0,0,3,0,-1]) if abs(x.imag)<1e-9 and x.real>0]
print("fastest arm beats the rest combined for R >",r1," ; constant arm beats rest for R <",r2)
for R in [0.3,3]: print("  R=%g arms |z^5|=%.5g |3z^2|=%.5g |1|=1"%(R,R**5,3*R**2))
print("Cauchy bound 1+max|a_k/a_n| =",1+3)
# conjugate symmetry
t=np.linspace(0,2*np.pi,7); z=1.2*np.exp(1j*t); print("symmetry max err",np.max(abs(np.polyval(hero,np.conj(z))-np.conj(np.polyval(hero,z)))))
# complex variants
for name,c in [("z^5+3i z^2+1",[1,0,0,3j,0,1]),("z^5+(3+i)z^2+1",[1,0,0,3+1j,0,1]),("z^5+3z^2+i",[1,0,0,3,0,1j]),("z^5+3z^2+z+i",[1,0,0,3,1,1j]),("z^5+3z^2+(1+i)",[1,0,0,3,0,1+1j]),("z^5+2iz^2+1",[1,0,0,2j,0,1]), ("z^5 + 3z^2 + 1 + iz",[1,0,0,3,1j,1])]:
    rr=root_radii(c); print(name, ["%.3f"%a for a,_ in rr])
# z^2+1
for R in [0.9,1.1]: print("z^2+1 R=%.1f wind=%.3f"%(R,wind([1,0,1],R)))
for R in [0.5,1.5,2.5]: print("z^2-3z+2 R=%.1f wind=%.3f"%(R,wind([1,-3,2],R)))
for R in [0.9,1.1]: print("z^3-1 R=%.1f wind=%.3f"%(R,wind([1,0,0,-1],R)))
for R in [0.1,2]: print("z^3+z R=%.1f wind=%.3f"%(R,wind([1,0,1,0],R)))
# d'Alembert at z0=0 for hero
h=0.1j; print("p(0.1i) =",np.polyval(hero,h), "|.|",abs(np.polyval(hero,h)))
# exp: winding on big circle of e^z partial sums vs e^z
import math
for R in [5,10,20]:
    t=np.linspace(0,2*np.pi,400000,endpoint=False); z=R*np.exp(1j*t); w=np.exp(z); w=np.append(w,w[0])
    print("e^z R=%d wind=%.3f; longest arm k=%d (R^k/k!)"%(R,np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi), int(np.argmax([R**k/math.factorial(k) for k in range(60)]))))
# degree-20 Taylor polynomial of e^z: zeros radius
c=[1/math.factorial(k) for k in range(20,-1,-1)]; print("Taylor20 e^z root radii min/max %.2f %.2f"%tuple(np.abs(np.roots(c))[[np.argmin(np.abs(np.roots(c))),np.argmax(np.abs(np.roots(c)))]]))
# winding by ray crossings check: count crossings of positive real axis for hero at R=1.2
t=np.linspace(0,2*np.pi,200001); w=np.polyval(hero,1.2*np.exp(1j*t))
s=np.sign(w.imag); idx=np.where((s[:-1]!=s[1:])&(w.real[:-1]>0))[0]
print("R=1.2 positive-axis crossings:",len(idx)," signed:",int(np.sum(np.sign(w.imag[idx+1]-w.imag[idx]))))
# min |p| along each circle near jumps
for R in [0.575,0.5752,1.4148,1.509]:
    t=np.linspace(0,2*np.pi,400001); print("R=%.4f min|p| on circle %.2e"%(R,np.min(abs(np.polyval(hero,R*np.exp(1j*t))))))
# (z-1)^2 passes pin: jump 2
for R in [0.9,1.1]: print("(z-1)^2 R=%.1f wind=%.3f"%(R,wind([1,-2,1],R)))
# pen angular speed at the jump: average turns per lap
