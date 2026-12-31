import numpy as np
np.set_printoptions(precision=4, suppress=True)
def wind(vals, w=0):
    d = np.diff(np.unwrap(np.angle(np.append(vals, vals[0]) - w)))
    return int(round(d.sum()/(2*np.pi)))
t = np.linspace(0, 2*np.pi, 20001)[:-1]
p = np.array([1,0,0,3,0,1.0])  # highest first: z^5+3z^2+1
ev = lambda c, z: np.polyval(c, z)
print("roots", np.abs(np.roots(p)))
for R in [0.3,0.8,1.2,3]: print("R",R,"wind",wind(ev(p,R*np.exp(1j*t))))
# Fourier coefficients = a_k R^k
R=1.2; v=ev(p,R*np.exp(1j*t)); ck=[np.mean(v*np.exp(-1j*k*t)) for k in range(7)]
print("fourier coeffs", np.round(ck,6), "expected a_k R^k:", [1,0,3*R**2,0,0,R**5])
# Newton polygon
print("Newton slopes: 2 roots ~", np.exp(-np.log(3)/2), " 3 roots ~", np.exp(np.log(3)/3))
# dominance ranges
Rs=np.linspace(0.01,3,30000)
d0 = 1 > Rs**5+3*Rs**2; d2 = 3*Rs**2 > Rs**5+1; d5 = Rs**5 > 3*Rs**2+1
for name,d in [("const",d0),("z^2",d2),("z^5",d5)]:
    print(name,"dominates for R in", Rs[d].min().round(3) if d.any() else None, Rs[d].max().round(3) if d.any() else None)
# winding map nonnegative at R=1.2
curve = ev(p,1.2*np.exp(1j*np.linspace(0,2*np.pi,4001)[:-1]))
xs = np.linspace(-6,6,61); ws=set()
for x in xs:
    for y in xs:
        if np.min(np.abs(curve-(x+1j*y)))>0.05: ws.add(wind(curve,x+1j*y))
print("winding values on grid R=1.2:", sorted(ws))
# preimage count check at a point w
w=1.0+0.5j; q=p.copy(); q[-1]-=w; print("w",w,"wind",wind(curve,w),"roots of p-w inside 1.2:", np.sum(np.abs(np.roots(q))<1.2))
# Laurent (backward arm): z^2 + 0.5 + 2 z^-1 : winds negative somewhere?
tt=np.linspace(0,2*np.pi,4001)[:-1]; z=np.exp(1j*tt); L=z**2+0.5+2/z; ws=set()
for x in xs:
    for y in xs:
        if np.min(np.abs(L-(x+1j*y)))>0.05: ws.add(wind(L,x+1j*y))
print("Laurent windings:", sorted(ws))
# roots of unity jump
for n in [5]:
    c=np.zeros(n+1); c[0]=1; c[-1]=-1
    print("z^5-1:", [wind(ev(c,R*np.exp(1j*t))) for R in [0.9,0.99,1.01,1.1]])
# moving average 1+z+z^2+z^3 zeros
print("MA zeros", np.roots([1,1,1,1]))
# mean inst freq = winding
v=ev(p,1.2*np.exp(1j*t)); ph=np.unwrap(np.angle(v)); print("mean inst freq (cycles/lap):", (ph[-1]-ph[0]+ (np.angle(v[0])-ph[-1]+np.pi)%(2*np.pi)-np.pi)/(2*np.pi))
# Nyquist K/(s+1)^3
for K in [4,8,10,27]:
    cp=np.polyadd(np.poly([-1,-1,-1]),[K]); r=np.roots(cp)
    w_=np.linspace(-200,200,400001); Lw=K/(1j*w_+1)**3
    print("K",K,"closed-loop roots",np.round(r,3),"RHP:",np.sum(r.real>1e-9),"encircle -1:",-wind(Lw,-1))
    # Mikhailov: angle of p(iw) for w 0..inf in quarter turns
    ww=np.linspace(0,1000,2000001); pv=np.polyval(cp,1j*ww); print("   Mikhailov quarter-turns:", round((np.unwrap(np.angle(pv))[-1]-np.angle(pv[0]))/(np.pi/2),2))
print("phase crossover: L(i sqrt3) =", 1/(1j*np.sqrt(3)+1)**3, "-> |L|=1/8")
# z-plane vs s-plane: R = e^sigma
# circulant eigenvalues = p at roots of unity
N=8; a=np.array([1,0,3,0,0,1.0]); col=np.zeros(N); col[:6]=a
C=np.array([np.roll(col,j) for j in range(N)]).T
eig=np.linalg.eigvals(C); om=np.exp(2j*np.pi*np.arange(N)/N); pv=np.polyval(a[::-1],om)
print("circulant eig match:", np.allclose(np.sort_complex(np.round(eig,8)), np.sort_complex(np.round(pv,8))))
# companion matrix
comp=np.zeros((5,5)); comp[1:,:-1]=np.eye(4); comp[:,-1]=-np.array([1,0,3,0,0])
print("companion eig |.|", np.sort(np.abs(np.linalg.eigvals(comp))))
# AM: c + R^n e^{int}: overmod at R=c^{1/n}
# Mars from Earth (circular, coplanar): winding of geocentric Mars about Earth over 15 Earth years
T=np.linspace(0,15*2*np.pi,300001); mars=1.524*np.exp(1j*T/1.881)-np.exp(1j*T)
print("Mars geocentric turns in 15y:", (np.unwrap(np.angle(mars))[-1])/(2*np.pi), " heliocentric Mars turns:", 15/1.881)
ang=np.unwrap(np.angle(mars)); retro=np.diff(ang)<0; print("retrograde fraction", retro.mean().round(3))
venus=0.723*np.exp(1j*T/0.615)-np.exp(1j*T); print("Venus geocentric turns 15y:", np.unwrap(np.angle(venus))[-1]/(2*np.pi), "(Sun:15)")
# complex coefficient poly with distinct root radii
roots=[0.5*np.exp(0.7j), 1.0*np.exp(2.5j), 1.6*np.exp(-1.2j)]
c=np.poly(roots); print("complex coeffs", np.round(c,3))
print([ (R,wind(ev(c,R*np.exp(1j*t)))) for R in [0.3,0.7,1.3,2.0]])
# unwrapped-phase staircase across R for z^5+3z^2+1
print("staircase:", [(R,wind(ev(p,R*np.exp(1j*t)))) for R in np.round(np.arange(0.1,2.01,0.1),2)])
# ticks: count signed crossings of positive real axis
v=ev(p,1.2*np.exp(1j*t)); a1=np.angle(v); a2=np.roll(a1,-1); s=np.sum((a1<0)&(a2>=0)&(np.abs(a2-a1)<np.pi)) - np.sum((a1>=0)&(a2<0)&(np.abs(a2-a1)<np.pi)); print("net ray crossings:",s)
total=np.sum(np.abs(np.diff(np.unwrap(np.angle(np.append(v,v[0]))))>0)); 
