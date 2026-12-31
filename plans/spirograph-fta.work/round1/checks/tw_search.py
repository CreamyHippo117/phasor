import numpy as np, itertools
vals=[0,1,-1,2,-2,3,1j,-1j,2j,-2j,3j,1+1j,1-1j]
best=[]
for a4,a3,a2,a1,a0 in itertools.product([0],[0,1,1j,-1j],vals,vals,[1,1j,2,2j,-1,1+1j]):
    c=[1,a4,a3,a2,a1,a0]; r=np.sort(np.abs(np.roots(c)))
    g=np.min(np.diff(r)); 
    if r[0]>0.3 and r[-1]<2.5: best.append((g/ r[-1],c,r))
best.sort(key=lambda x:-x[0])
for g,c,r in best[:8]: print(np.round(g,3),c,np.round(r,3))
