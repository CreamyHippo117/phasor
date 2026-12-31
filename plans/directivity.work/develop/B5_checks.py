import numpy as np
from numpy.polynomial import legendre as L
c=343.0
db=lambda x:10*np.log10(x)
k=lambda f:2*np.pi*f/c
print("lambda 1kHz",c/1000, "kd 1cm 1kHz",k(1000)*0.01)
print("box 1cm us",2*0.01/c*1e6,"first zero kHz",c/(2*0.01)/1e3, "2cm",c/(2*0.02)/1e3, "12mm", c/0.024/1e3)
u=np.linspace(-1,1,200001)
avg=lambda g: np.trapezoid(g,u)/2
D=lambda f,u0=1.0: np.interp(u0,u,f)**2/avg(f**2)
print("fig8",D(u),"cardioid",D((1+u)/2),"cos2",D(u**2),"hyper",D(0.25+0.75*u))
a=np.linspace(0,1,100001); Da=1/(a**2+(1-a)**2/3); print("argmax alpha",a[Da.argmax()],Da.max())
print("supercard alpha .366 D",1/(.366**2+(1-.366)**2/3))
P2=(3*u**2-1)/2; P3=(5*u**3-3*u)/2
print("<P2^2>",avg(P2**2),"<P3^2>",avg(P3**2),"<P2>",avg(P2),"null",np.degrees(np.arccos(1/np.sqrt(3))))
print("girdle P2(0)",-0.5)
f3=1+3*u+5*P2; print("N3 best D",D(f3)); f4=f3+7*P3; print("N4 best D",D(f4))
# broadside: sum (2n+1)Pn(0)^2
for N in range(1,7):
    s=sum((2*n+1)*L.legval(0,[0]*n+[1])**2 for n in range(N)); print("broadside N",N,round(s,4))
# box: exact cardioid response vs box area
f=200; kd=k(f)*0.01; th=np.linspace(0,np.pi,7)
ex=np.abs(1-np.exp(-1j*kd*(1+np.cos(th))))/kd; bx=(1+np.cos(th))
print("box vs exact 200Hz max rel err",np.max(np.abs(ex-bx)/np.maximum(bx,1e-9))[()] if True else 0)
for f in [1000,500,250,200]:
    kd=k(f)*0.01; g=2*np.sin(kd); print(f,"cardioid on-axis dB",round(20*np.log10(g),2),"hiss after EQ dB",round(db(2/g**2),2))
# 2nd order cardioid^2: weights (1,-2,1) with delays: response (1-e^{-i kd(1+u)})^2, hiss ||w||^2=6
for f in [1000,500,250]:
    kd=k(f)*0.01; g=np.abs(1-np.exp(-2j*kd))**2; print(f,"cardioid^2 hiss after EQ dB",round(db(6/g**2),2))
# superdirective optimum N mics, spacing d, endfire
def opt(N,kd):
    x=np.arange(N)*kd
    G=np.sinc((x[:,None]-x[None,:])/np.pi)
    a0=np.exp(-1j*x)
    w=np.linalg.solve(G,a0)
    Dm=np.real(a0.conj()@w)
    wng=np.abs(w.conj()@a0)**2/np.real(w.conj()@w)
    return Dm,wng
for kdv in [0.183,0.0916,0.3]:
    print("kd",kdv,[ (round(opt(N,kdv)[0],2),round(db(opt(N,kdv)[1]),1)) for N in [1,2,3,4]])
# WNG slope per octave
for N in [2,3,4]:
    print("N",N,"WNG drop per octave dB", round(db(opt(N,0.2)[1])-db(opt(N,0.1)[1]),2))
print("WNG approx 8/9 kd^2 at 0.183", db(8/9*0.183**2), db(opt(2,0.183)[1]))
# reciprocity: far power per unit drive w^H G w / ||w||^2
for kdv in [0.183]:
    x=np.arange(4)*kdv
    for w in [np.array([1,-1.]),np.array([1,-2,1.]),np.array([1,-3,3,-1.])]:
        n=len(w); xx=x[:n]; G=np.sinc((xx[:,None]-xx[None,:])/np.pi)
        r=w@G@w/(w@w); print("stencil",w,"far/drive",r,round(db(r),1),"vs single 1")
# sum of two mics 1cm: far/drive
x=np.array([0,0.183]);G=np.sinc((x[:,None]-x[None,:])/np.pi); w=np.ones(2); print("sum pair",w@G@w/2)
# delay-and-sum at lambda/2, N=4: D and WNG ; beam first null
N=4; kdv=np.pi; xx=np.arange(N)*kdv; G=np.sinc((xx[:,None]-xx[None,:])/np.pi); print("G at l/2 is I", np.allclose(G,np.eye(N)))
for u0 in [0,1]:
    a0=np.exp(-1j*xx*u0); w=a0; print("u0",u0,"D",np.abs(w.conj()@a0)**2/np.real(w.conj()@G@w),"WNG",np.abs(w.conj()@a0)**2/4)
# array factor first null
psi=np.linspace(1e-6,2*np.pi,100000); AF=np.abs(np.sin(N*psi/2)/(N*np.sin(psi/2)))
print("first null psi/(2pi/N)", psi[np.argmax(AF<1e-3)]/(2*np.pi/N))
# headband example: 8 mics, L? beam width at 4 kHz for L=17cm
for f,Lm in [(4000,0.17),(1000,0.17)]:
    print(f,"lambda/L",c/f/Lm, "deg at broadside", np.degrees(np.arcsin(min(1,c/f/Lm))))
# spreading 4 mics: optimal D and WNG vs spacing at 1 kHz
for d in [0.01,0.02,0.05,0.0858,0.1715]:
    Dm,wn=opt(4,k(1000)*d); print("d",d,"optD",round(Dm,2),"WNG dB",round(db(wn),1))
print("--- extra")
f=(1+u)**2/4; print("cardioid^2 D",D(f))
b=np.polynomial.polynomial.polyroots([-1,2,5]); print("N3 best nulls u",b, np.degrees(np.arccos(b)))
P=0.25; lam=c/5000; print("cone 25cm 5kHz 1.22 lam/L", 1.22*lam/P, np.degrees(np.arcsin(1.22*lam/P)), "100Hz lam/L",c/100/P)
d=c/1000/2; print("16 dots l/2 1kHz L",16*d,"lam/L",(c/1000)/(16*d), np.degrees(np.arcsin((c/1000)/(16*d))))
print("2 mics delay-sum at l/2 WNG dB",db(2))
# independent hiss add in power: monte carlo
rng=np.random.default_rng(0); h=rng.standard_normal((4,10**6)); w=np.array([1,-3,3,-1.]); print("var of weighted hiss",np.var(w@h),"||w||^2",w@w)
print("(kd)^2 1cm1k dB",20*np.log10(0.183**2))
