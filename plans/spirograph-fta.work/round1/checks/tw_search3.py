import numpy as np, itertools
vals=[0,1,-1,2,-2,3,1j,-1j,2j,-2j,3j]
out=[]
for a2,a1,a0 in itertools.product(vals,vals,[1,1j,2,2j,-1,1+1j,3]):
    c=[1,a2,a1,a0]; r=np.sort(np.abs(np.roots(c)))
    nterms=sum(1 for x in c if x!=0)
    if r[0]>0.3: out.append((np.min(np.diff(r))/r[-1],nterms,c,r))
out=[o for o in out if o[1]<=3]; out.sort(key=lambda x:-x[0])
for g,n,c,r in out[:10]: print(np.round(g,3),c,np.round(r,3))
def wind(c, R, N=200000):
    t=np.linspace(0,2*np.pi,N,endpoint=False); w=np.polyval(c,R*np.exp(1j*t)); w=np.append(w,w[0])
    return np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi)
c=[1,0,3j,2]; print("z^3+3iz+2 roots",np.round(np.roots(c),3),np.round(np.abs(np.roots(c)),3),[round(wind(c,R),3) for R in (0.3,1,1.7,2.5)])
