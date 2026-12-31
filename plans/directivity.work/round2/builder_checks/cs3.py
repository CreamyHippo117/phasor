import numpy as np
c=343.0
rng=np.random.default_rng(1)
# 1) 0.5 dB gain mismatch on cardioid pair 1 cm at 500 Hz
d=0.01; f=500; k=2*np.pi*f/c
g=10**(-0.5/20)
th=np.linspace(0,np.pi,2001)
H=lambda g,th: 1-g*np.exp(-1j*k*(d+d*np.cos(th)))
fr=abs(H(g,0))/abs(H(g,np.pi)); print("1cm 500Hz 0.5dB front/back dB",20*np.log10(fr), "ideal front",abs(H(1,0)), "rear resid",abs(H(g,np.pi)))
# 2) 8-mic lambda/2 broadside DAS with 0.5 dB rms random gain errors: depth at first null
N=8; sig=np.log(10)/20*0.5
u0=2/N  # first null at sin=2/N for d=lambda/2 -> psi=pi u
n=np.arange(N)
deps=[]
for _ in range(2000):
    e=np.exp(sig*rng.standard_normal(N))
    s=abs(np.sum(e*np.exp(1j*np.pi*n*u0)))**2/abs(np.sum(e))**2
    deps.append(s)
print("DAS8 null mean power dB",10*np.log10(np.mean(deps)), "predicted sig^2/N",10*np.log10(sig**2/N))
# 3) superdirective 4 mic endfire, weights quantised
def gamma(x,k):
    D=np.abs(x[:,None]-x[None,:]); return np.sinc(k*D/np.pi)
def Dof(w,x,k,a0):
    return abs(np.vdot(w,a0))**2/np.real(np.vdot(w,gamma(x,k)@w))
N=4; f=1000; k=2*np.pi*f/c
for dd in [0.02,0.01]:
    x=np.arange(N)*dd
    a0=np.exp(-1j*k*x)  # endfire
    G=gamma(x,k)
    w=np.linalg.solve(G,a0)
    w=w/np.vdot(a0,w).conj()  # wHa0 = 1
    wng=abs(np.vdot(w,a0))**2/np.real(np.vdot(w,w))
    print("d",dd,"D opt",Dof(w,x,k,a0),"WNG dB",10*np.log10(wng),"max|w|",abs(w).max())
    for bits in [8,12,16,24]:
        sc=abs(w).max()
        q=lambda v: np.round(v/sc*(2**(bits-1)-1))/(2**(bits-1)-1)*sc
        wq=q(w.real)+1j*q(w.imag)
        print("   bits",bits,"D",round(Dof(wq,x,k,a0),3))
# 4) ADC bits lost = -WNG/6.02
for wdb in [-6,-16,-32,-46]:
    print("WNG",wdb,"bits lost",-wdb/6.02)
