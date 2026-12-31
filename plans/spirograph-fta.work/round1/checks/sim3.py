import numpy as np, itertools
rng=np.random.default_rng(3)
# Littlewood degree 14: all 2^15 sign patterns (leading +1 wlog -> 2^14)
n=14
signs=np.array(list(itertools.product([1,-1],repeat=n)))
allr=[]
for s in signs:
    c=np.concatenate([[1],s])  # high->low
    allr.append(np.roots(c))
allr=np.concatenate(allr); r=abs(allr)
print("Littlewood n=14 count roots",len(allr),"min|z|",r.min(),"max|z|",r.max())
print(" frac within 0.1 of unit circle",np.mean(abs(r-1)<0.1))
for z0,name in [(1,'1'),(1j,'i'),(np.exp(2j*np.pi/3),'w3'),(np.exp(1j*1.0),'e^i')]:
    d=abs(allr-z0)
    print(f" roots within 0.05 of {name}: {np.sum(d<0.05)}  within 0.15: {np.sum(d<0.15)}  exactly at (<1e-6) {np.sum(d<1e-6)}")
# real roots of Littlewood
print(" mean real roots per poly", np.sum(abs(allr.imag)<1e-9)/len(signs))
# elliptic & Weyl expected count formula vs sim
from math import comb, factorial
n=10
for R in (0.5,1,2):
    s=R*R;k=np.arange(n+1)
    for name,w in [('elliptic',np.array([comb(n,j) for j in k],float)),('weyl',np.array([1/factorial(j) for j in k]))]:
        f=(k*w*s**k).sum()/(w*s**k).sum()
        cnt=[np.sum(abs(np.roots((np.sqrt(w)*(rng.standard_normal(n+1)+1j*rng.standard_normal(n+1)))[::-1]))<R) for _ in range(3000)]
        print(f"{name} R={R} formula {f:.3f} sim {np.mean(cnt):.3f}", "nR^2/(1+R^2)=%.3f"%(n*s/(1+s)) if name=='elliptic' else "")
# longest arm rule: coefficients with wildly varying sizes, random phases
n=6
mags=np.array([1,1e1,1e-1,1e2,1e2,1e-3,1e0])  # a0..a6
for trial in range(3):
    a=mags*np.exp(2j*np.pi*rng.random(n+1))
    r=np.sort(abs(np.roots(a[::-1])))
    print("radii",np.round(r,4))
    for R in [0.01,0.05,0.2,1,3,10,100,1e4]:
        arms=mags*R**np.arange(n+1)
        print(f"  R={R}: longest arm k={np.argmax(arms)}, roots inside {np.sum(r<R)}, longest/rest {arms.max()/(arms.sum()-arms.max()):.2f}")
