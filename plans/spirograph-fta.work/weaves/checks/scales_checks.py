import numpy as np
p = np.poly1d([1,0,0,3,0,1]); dp = p.deriv()
r = np.roots(p.coeffs)
for z in sorted(r, key=abs):
    print("root", np.round(z,4), "|z|=%.4f"%abs(z), "angle=%.1f"%np.degrees(np.angle(z)%(2*np.pi)), "p'=",np.round(dp(z),3), "det=%.3f"%abs(dp(z))**2)
# sub-machine predictions
print("1+3z^2 zeros", np.roots([3,0,1]), abs(np.roots([3,0,1])))
s = np.roots([1,0,0,3]); print("3+z^3 zeros", np.round(s,4), abs(s), np.degrees(np.angle(s))%360)
# local spirograph at 0: downhill directions where 3h^2 points to -1: h = +-i
for h in [0.1j,-0.1j,0.1,0.05+0.05j]: print("|p(%s)|=%.4f"%(h,abs(p(h))))
# winding helper
def wind(f, R, c=0, N=20000):
    t=np.linspace(0,2*np.pi,N,endpoint=False); w=f(c+R*np.exp(1j*t))
    d=np.diff(np.unwrap(np.angle(np.append(w,w[0])))); return d.sum()/(2*np.pi)
z0 = sorted(r,key=abs)[0]
for eps in [1e-2,1e-3]: print("tiny loop round inner zero eps",eps, round(wind(p,eps,z0),4))
for eps in [1e-2]: print("tiny loop round non-zero 0.3", round(wind(p,eps,0.3),4))
# crescent: count just before/after 0.5751
print("W(0.574)",round(wind(p,0.574)),"W(0.5765)",round(wind(p,0.5765)))
# double zero (z-1)^2 tiny loop
q=np.poly1d([1,-2,1]); print("(z-1)^2 tiny loop", round(wind(q,1e-2,1),4))
# critical values & level-set pieces
cps = np.roots(dp.coeffs); print("crit pts",np.round(cps,4),"vals",np.round(p(cps),3), np.round(abs(p(cps)),3))
from scipy import ndimage
xs=np.linspace(-2,2,1601); X,Y=np.meshgrid(xs,xs); Z=X+1j*Y; P=np.abs(p(Z))
for c in [4,2.5,1.4,0.6]:
    lab,n=ndimage.label(P<c)
    counts=[]
    for k in range(1,n+1):
        m=lab==k
        cnt=sum(1 for z in r if m[np.argmin(abs(xs-z.imag)), np.argmin(abs(xs-z.real))])
        counts.append(cnt)
    print("c=",c,"pieces",n,"roots per piece",sorted(counts))
# back-driven: push pen round |w|=c ; how many pushes to close per piece = roots inside piece (by argument)
# tower symmetry: count by R real coeffs
for R in [0.3,0.8,1.2,1.45,3]: print("W",R,round(wind(p,R)))
# q complex
qq=np.poly1d([1,0,0,3,0.4j,1]); print("q radii", np.round(sorted(abs(np.roots(qq.coeffs))),3))
# peeled chain joints
for R in [1,1.45,3]:
    j2=np.poly1d([3,0,1]); print("R",R,"joint2 wind",round(wind(j2,R)),"pen",round(wind(p,R)), "arms",1,3*R**2,R**5)
