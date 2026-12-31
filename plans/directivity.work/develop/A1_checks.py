import numpy as np
from scipy.special import j1
from scipy.optimize import brentq
c=343.0
deg=np.degrees
lam=lambda f:c/f
print("lambda 3k,50,1k,100,10k:",lam(3000),lam(50),lam(1000),lam(100),lam(1e4))
k=lambda f:2*np.pi*f/c
print("ka 25cm/2.5cm @3k:",k(3000)*0.125,k(3000)*0.0125, " sub 25cm@50Hz:",k(50)*0.125)
# pair 1 m, 1 kHz
r=lam(1000)/1.0
print("rivers:",[round(deg(np.arcsin((m+.5)*r)),2) for m in range(3)])
print("fringes:",[round(deg(np.arcsin(m*r)),2) for m in range(3)], "m=3 sin:",3*r)
print("far field 2d^2/lam pair:",2*1**2/lam(1000))
# demo array
N=8; d=lam(1000)/2; L=N*d
print("demo d,L,2L^2/lam:",d,L,2*L**2/lam(1000))
AF=lambda u,N=8,kd=np.pi,b=0: np.abs(np.sum(np.exp(1j*np.outer(kd*u-b,np.arange(N))),axis=1))/N
print("first null deg:",deg(np.arcsin(lam(1000)/L)))
u=np.linspace(0,0.25,200001); a=AF(u)
uh=u[np.argmin(np.abs(a**2-0.5))]; print("half-power half-angle",deg(np.arcsin(uh))," full",2*deg(np.arcsin(uh)))
u2=np.linspace(0.25,0.5,200001); s=AF(u2).max(); print("sidelobe",s,20*np.log10(s), " diameter est",1/(8*np.sin(3*np.pi/16)),20*np.log10(1/(8*np.sin(3*np.pi/16))))
# grating lobe for 1 m spacing: psi=2pi at sin=lam/d
# D by averaging over u (sphere: u uniform)
def D(N,kd,b=0,w=None):
    uu=np.linspace(-1,1,400001)
    n=np.arange(N); w=np.ones(N) if w is None else w
    S=np.abs(np.exp(1j*np.outer(kd*uu-b,n))@w)**2
    return S.max()/S.mean()
print("D demo:",D(8,np.pi)," steered 30:",D(8,np.pi,b=np.pi*0.5)," lam/4:",D(8,np.pi/2), " lam/8",D(8,np.pi/4)," d=lam:",D(8,2*np.pi))
for NN in (2,4,16): print(" D N=",NN,D(NN,np.pi))
# continuous line L=4 lam
def Dline(L_over_lam):
    uu=np.linspace(-1,1,400001); x=np.pi*L_over_lam*uu
    S=np.sinc(x/np.pi)**2
    return S.max()/S.mean()
print("continuous line L=4lam D:",Dline(4)," 2L/lam=8; L=10lam:",Dline(10))
# headband 8 mics d=2.14cm L=17.2 at 1 kHz
dh=0.0215
for f in (1000,2000,4000,8000):
    print(f"headband f={f}: kL={k(f)*8*dh:.2f} rad, L/lam={8*dh/lam(f):.3f}, D={D(8,k(f)*dh):.3f}")
print("headband first null freq c/L:",c/(8*dh), " 17cm: lam/L at 1k",lam(1000)/0.17, "kL",k(1000)*0.17)
# steering demo to 30
tau=d*0.5/c; print("steer delay per element ms:",tau*1e3)
print("steered nulls deg:",deg(np.arcsin(0.5-0.25)),deg(np.arcsin(0.5+0.25)))
# piston
z1=brentq(lambda x:j1(x),3,4.5); print("J1 zero",z1, " ratio to pi:",z1/np.pi, " 0.61:",z1/(2*np.pi))
zs=[brentq(j1,a,a+3.1) for a in np.arange(3,30,3.14159)]
print("J1 zeros",np.round(zs,3))
a=0.125
print("25cm onset f:",z1*c/(2*np.pi*a))
for f in (3000,4000,10000):
    ka=k(f)*a; print(f" 25cm f={f} ka={ka:.2f} null={deg(np.arcsin(z1/ka)):.1f} nulls/side={np.sum(np.array(zs)<ka)}")
print("tweeter onset:",z1*c/(2*np.pi*0.0125))
# tapered chain: strips weighted sqrt(1-s^2); zero of integral
s=np.linspace(-1,1,200001); wgt=np.sqrt(1-s**2)
F=lambda Phi: np.trapezoid(wgt*np.cos(Phi*s),s)
Z=brentq(F,3,4.5); print("tapered chain closes at Phi=",Z," turns of curl (2Phi/2pi):",2*Z/(2*np.pi))
# uniform line
Fu=lambda Phi: np.trapezoid(np.cos(Phi*s),s); print("uniform closes Phi:",brentq(Fu,2.5,4)/np.pi,"pi")
# piston sidelobe
x=np.linspace(4,7.5,100001); print("piston sidelobe dB:",20*np.log10(np.max(np.abs(2*j1(x)/x))))
# two-mic subtraction
for dd,f in ((0.02,1000),(0.02,200),(0.17,1000),(0.17,200)):
    kd=k(f)*dd; print(f"diff pair d={dd} f={f}: endfire 2sin(kd/2)={2*np.sin(kd/2):.3f} ({20*np.log10(2*np.sin(kd/2)):.1f} dB re one mic, {20*np.log10(np.sin(kd/2)):.1f} dB re in-step pair)")
# circle radius for 1m pair at fringe/river
for th in (9.87,5.0):
    psi=k(1000)*1.0*np.sin(np.radians(th)); print("psi",psi%(2*np.pi), "R",1/(2*abs(np.sin(psi/2))))
# pair |1+e^ipsi|
psi=np.linspace(0,6,7); print(np.allclose(np.abs(1+np.exp(1j*psi)),2*np.abs(np.cos(psi/2))))
# 1 cm phase at 1kHz, 1/r
print("10 dB / 20 dB: x", 10**(10/20),10**(20/20), " -6dB per doubling",20*np.log10(0.5))
print("D in dB demo",10*np.log10(8))
# opening meters: 25 cm and 2.5 cm cones at 3 kHz, 50 Hz sub (baffled piston)
for a_ in (0.125,0.0125):
    print("cone",a_,[(th,round(20*np.log10(abs(2*j1(k(3000)*a_*np.sin(np.radians(th)))/(k(3000)*a_*np.sin(np.radians(th))))),1)) for th in (15,30,45,60,90)])
x=k(50)*0.125; print("sub at 90 deg dB:",20*np.log10(2*j1(x)/x))
print("woofer far field 2D^2/lam at 3k:",2*0.25**2/lam(3000))
psi=k(1000)*dh; v=np.sin(8*psi/2)/(8*np.sin(psi/2)); print("headband 1k quietest dir dB:",20*np.log10(v))
print("25cm @50Hz curl turns:",k(50)*0.25/(2*np.pi)," L/lam tweeter 3k",0.025/lam(3000)," woofer",0.25/lam(3000))
