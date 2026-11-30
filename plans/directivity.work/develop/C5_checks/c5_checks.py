import numpy as np
c=343.0
N=8; d=0.1715; L=N*d
db=lambda p:10*np.log10(p)
print("--- arrivals")
for dd,lab in [(0.1715,'demo'),(0.5,'wide'),(0.0214,'headband')]:
    for th in [30,60,90]:
        s=np.sin(np.radians(th)); step=dd*s/c
        print(lab,th,'step ms %.3f'%(step*1e3),'smear (N-1) ms %.3f'%((N-1)*step*1e3),'rep pitch Hz %.0f'%(1/step))
print("16 wide at 90: smear ms",15*0.5/c*1e3)
print("--- energy", N*(1/N)**2, db(1/N))
print("non-overlap u for B=8k demo:", c/(d*8000), np.degrees(np.arcsin(c/(d*8000))))
print("--- tone nulls 1k demo")
lam=c/1000; print("lam",lam,"L",L,"u1",lam/L,[np.degrees(np.arcsin(m*lam/L)) for m in (1,2,3)])
print("no-beam below c/L demo",c/L,"headband",c/(N*0.0214),"4m line",c/4)
# pattern
def P(u,f,dd=d,n=N,w=None):
    x=(np.arange(n)-(n-1)/2)*dd
    w=np.ones(n)/n if w is None else w
    return np.abs(np.exp(-2j*np.pi*f*np.outer(u,x)/c)@w)**2
u=np.linspace(-1,1,400001)
p=P(u,1000); print("D tone 1k λ/2:",p.max()/p.mean())
# sidelobe
pk=np.where((p[1:-1]>p[:-2])&(p[1:-1]>p[2:]))[0]+1; print("max sidelobe dB", db(np.sort(p[pk])[-2]) if len(pk)>1 else None)
# broadband
def PB(u,f1,f2,nf=800):
    fs=np.linspace(f1,f2,nf); acc=np.zeros_like(u)
    for f in fs: acc+=P(u,f)
    return acc/nf
uu=np.linspace(-1,1,40001)
for f1,f2 in [(900,1100),(500,2000),(100,8000),(20,20000)]:
    pb=PB(uu,f1,f2,1200 if f2>5000 else 400)
    th=np.degrees(np.arcsin(uu))
    off=pb[np.abs(uu)>0.3]
    print("band",f1,f2,"off-axis(u>0.3) min %.1f max %.1f dB"%(db(off.min()),db(off.max())),"D=%.2f"%(pb.max()/pb.mean()))
    # FWHM
    m=pb>=0.5*pb.max(); idx=np.where(m)[0]
    # contiguous around center
    c0=len(uu)//2; lo=c0; hi=c0
    while m[lo-1]: lo-=1
    while m[hi+1]: hi+=1
    print("   FWHM deg %.2f"%(th[hi]-th[lo]))
pt=P(uu,1000); m=pt>=0.5; c0=len(uu)//2; lo=c0; hi=c0
while m[lo-1]: lo-=1
while m[hi+1]: hi+=1
th=np.degrees(np.arcsin(uu)); print("tone 1k FWHM deg %.2f"%(th[hi]-th[lo]))
