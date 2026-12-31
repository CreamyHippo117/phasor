import numpy as np
rng=np.random.default_rng(7)
def cg(m): return (rng.standard_normal(m)+1j*rng.standard_normal(m))/np.sqrt(2)
# single random degree-20 and 50 spirograph: count vs R
for n in (12,20,50):
    a=cg(n+1); r=np.sort(np.abs(np.roots(a[::-1])))
    print(n,"radii",np.round(r,3))
    Rs=[0.5,0.7,0.8,0.9,0.95,1.0,1.05,1.1,1.2,1.5,2]
    print("  counts",[int(np.sum(r<R)) for R in Rs])
# distribution of count at R=1, n=20
n=20; c=[]
for _ in range(20000):
    c.append(np.sum(np.abs(np.roots(cg(n+1)[::-1]))<1))
c=np.array(c); print("n=20 count in unit disk mean",c.mean(),"sd",c.std(),"P(=10)",np.mean(c==10), "min",c.min(),"max",c.max())
# real gaussian: expected real roots vs (2/pi)ln n + 0.6257
for n in (2,5,10,20,50,100):
    nr=[]
    for _ in range(4000 if n<50 else 1500):
        rt=np.roots(rng.standard_normal(n+1))
        nr.append(np.sum(abs(rt.imag)<1e-7*np.maximum(1,abs(rt))))
    print(f"real n={n} mean real roots {np.mean(nr):.3f}  asymptotic {(2/np.pi)*np.log(n)+0.6257:.3f}")
# quadratic real roots prob
M=4_000_000
a,b,cc=rng.standard_normal((3,M)); print("P real roots normal quad",np.mean(b*b>=4*a*cc))
a,b,cc=rng.uniform(-1,1,(3,M)); print("P real roots unif quad",np.mean(b*b>=4*a*cc),"exact",(41+6*np.log(2))/72)
# random walk length at R=1
n=20; t=np.linspace(0,2*np.pi,2000,endpoint=False)
L=[]
for _ in range(2000):
    a=cg(n+1); p=np.polyval(a[::-1],np.exp(1j*t)); L.append(np.sqrt(np.mean(abs(p)**2)))
print("rms |p| at R=1, n=20:",np.mean(L),"sqrt(n+1)=",np.sqrt(21))
