import numpy as np
rng=np.random.default_rng(11)
n=20; t=np.linspace(0,2*np.pi,4000,endpoint=False)
for R in (0.5,0.8,0.9,1.0,1.1,1.25,2.0):
    rel=[]
    k=np.arange(n+1)
    for _ in range(1000):
        a=(rng.standard_normal(n+1)+1j*rng.standard_normal(n+1))/np.sqrt(2)
        p=np.polyval(a[::-1],R*np.exp(1j*t))
        rel.append(abs(p).min()/np.sqrt((R**(2*k)).sum()))
    print(f"R={R}: mean min|p| / typical|p| = {np.mean(rel):.3f}")
# typical loop count picture numbers: a fixed degree-8 complex example for the knob
a=np.array([1,-0.6+0.8j,0.3-1.1j,0.9j,-1.2,0.5+0.5j,1.1-0.2j,-0.7j,1])
r=np.sort(abs(np.roots(a[::-1]))); print("deg8 example radii",np.round(r,3))
