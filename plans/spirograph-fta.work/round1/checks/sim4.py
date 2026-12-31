import numpy as np, itertools
rng=np.random.default_rng(5)
n=14
signs=np.array(list(itertools.product([1,-1],repeat=n)))
allr=np.concatenate([np.roots(np.concatenate([[1],s])) for s in signs])
allr=allr[allr.imag>=-1e-12]
for th in [0,0.15,0.3,np.pi/3,1.0,np.pi/2,2.0]:
    z0=np.exp(1j*th)
    for rad in (0.03,0.08):
        print(f"theta={th:.3f} rad={rad}: density {np.sum(abs(allr-z0)<rad)/(np.pi*rad*rad):.0f}", end="; ")
    print()
# along real axis radial: roots near real axis between 0.8 and 1.2 by |z|
x=allr[abs(allr.imag)<0.05]
print("near-real roots |z| hist", np.histogram(abs(x),bins=[0.5,0.7,0.85,0.95,1.0,1.05,1.15,1.4,2])[0])
# phase transition slope: d E[count]/d logR at R=1 = n(n+2)/6
for n in (10,20,50):
    k=np.arange(n+1); 
    f=lambda u: (k*np.exp(2*u*k)).sum()/np.exp(2*u*k).sum()
    h=1e-5; print("n",n,"slope",(f(h)-f(-h))/(2*h),"n(n+2)/6",n*(n+2)/6, "width 1->n-1 roots in logR approx", )
# real gaussian n=10: single vs double jumps
n=10; singles=[];doubles=[]
for _ in range(5000):
    rt=np.roots(rng.standard_normal(n+1)); real=abs(rt.imag)<1e-9
    singles.append(real.sum()); doubles.append((~real).sum()//2)
print("real n=10: mean single jumps",np.mean(singles),"mean double jumps",np.mean(doubles))
# Rudin-Shapiro
P=np.array([1.]);Q=np.array([1.])
for m in range(6):
    P,Q=np.concatenate([P,Q]),np.concatenate([P,-Q])
N=len(P); t=np.linspace(0,2*np.pi,20000,endpoint=False)
v=np.abs(np.polyval(P[::-1],np.exp(1j*t)))
print("Rudin-Shapiro N",N,"max|p|",v.max(),"sqrt(2N)",np.sqrt(2*N),"min|p|",v.min(),"sqrt N",np.sqrt(N))
# compare with random signs: max/min on circle
mx=[];mn=[]
for _ in range(500):
    s=rng.choice([-1,1],N); vv=np.abs(np.polyval(s[::-1].astype(float),np.exp(1j*t[::4]))); mx.append(vv.max()); mn.append(vv.min())
print("random ±1 N=64: mean max",np.mean(mx),"mean min",np.mean(mn))
# roots of RS within unit circle count
print("RS roots inside unit disk",np.sum(abs(np.roots(P[::-1]))<1),"of",N-1)
