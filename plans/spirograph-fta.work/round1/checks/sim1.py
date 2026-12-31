import numpy as np
rng=np.random.default_rng(1)
def wind(c,R,N=4096):
    # c: coeffs low->high
    t=np.linspace(0,2*np.pi,N,endpoint=False)
    z=R*np.exp(1j*t)
    p=np.polyval(c[::-1],z)
    ang=np.unwrap(np.angle(np.append(p,p[0])))
    return int(round((ang[-1]-ang[0])/(2*np.pi)))
# 1 check brief example
c=np.array([1,0,3,0,0,1.0])
print("brief ex", [wind(c,R) for R in (0.3,0.8,1.2,3)])
# 2 Kac complex gaussian: root radii concentration
for n in (10,20,50,100):
    radii=[]
    for _ in range(2000):
        a=(rng.standard_normal(n+1)+1j*rng.standard_normal(n+1))/np.sqrt(2)
        radii.append(np.abs(np.roots(a[::-1])))
    r=np.concatenate(radii)
    print(f"n={n}: frac |r-1|<0.1 {np.mean(abs(r-1)<0.1):.3f} <0.2 {np.mean(abs(r-1)<0.2):.3f}; frac<0.5 {np.mean(r<0.5):.4f}; mean inside unit {np.mean(r<1)*n:.2f}")
# 3 expected count formula sum k s^k / sum s^k vs sim, n=10
n=10
for R in (0.5,0.8,0.9,1.0,1.1,1.25,2):
    s=R*R; k=np.arange(n+1)
    f=(k*s**k).sum()/(s**k).sum()
    cnt=[]
    for _ in range(4000):
        a=(rng.standard_normal(n+1)+1j*rng.standard_normal(n+1))
        cnt.append(np.sum(np.abs(np.roots(a[::-1]))<R))
    print(f"R={R} formula {f:.3f} sim {np.mean(cnt):.3f}")
