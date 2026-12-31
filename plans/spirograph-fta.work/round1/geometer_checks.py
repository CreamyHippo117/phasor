"""Geometer lens checks (round 1). Plain NumPy. Run: python3 geometer_checks.py"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)
def P(c):  # c highest first
    return np.poly1d(c)
def wind(f, R, N=200000, center=0):
    t=np.linspace(0,2*np.pi,N+1); w=f(R*np.exp(1j*t))-center
    return np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi)
p=P([1,0,0,3,0,1]); dp=p.deriv()
print("zeros",p.r, "radii",np.abs(p.r))
print("crit",dp.r,"radii",np.abs(dp.r))
for R in [0.3,0.5,0.8,1.0,1.1,1.2,1.45,2,3]:
    vel=lambda z: 1j*z*dp(z)
    print(R,"wind",round(wind(p,R),3),"heading turns",round(wind(vel,R),3))
# min distance to pin vs R
for R in np.linspace(0.1,2,20):
    t=np.linspace(0,2*np.pi,20001); print(round(R,2), round(np.min(np.abs(p(R*np.exp(1j*t)))),4))

# ---- part 2
p=np.poly1d([1,0,0,3,0,1])
def wind(f,R,center=0,N=100000):
    t=np.linspace(0,2*np.pi,N+1); w=f(R*np.exp(1j*t))-center
    return np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi)
# Gauss: on a big circle, sign changes of Re p and Im p
R=10; t=np.linspace(0,2*np.pi,200001)[:-1]; w=p(R*np.exp(1j*t))
def sc(x): return np.sum(np.sign(x)!=np.sign(np.roll(x,1)))
print("Re sign changes",sc(w.real),"Im sign changes",sc(w.imag))
idx=np.where(np.sign(w.imag)!=np.sign(np.roll(w.imag,1)))[0]; print("Im=0 angles deg",np.round(np.degrees(t[idx]),2))
idx=np.where(np.sign(w.real)!=np.sign(np.roll(w.real,1)))[0]; print("Re=0 angles deg",np.round(np.degrees(t[idx]),2))
# signed area = pi*sum k|a_k|^2 R^2k
for R in [0.5,1,2]:
    t=np.linspace(0,2*np.pi,400001); z=p(R*np.exp(1j*t)); x,y=z.real,z.imag
    A=0.5*np.sum(x[:-1]*np.diff(y)-y[:-1]*np.diff(x))
    print("R",R,"signed area",A, "formula",np.pi*(5*R**10+2*9*R**4))
# region winding numbers of q=z^5+3z^2 on R=1.2 for a few pins w
q=np.poly1d([1,0,0,3,0,0])
for R in [1.2,1.45]:
    print("R",R,[ (w, round(wind(q,R,center=w))) for w in [-1,0.1,1,-3,3,-5,6]])
# z^n+1 jump
r=np.poly1d([1,0,0,0,0,1])
print("z^5+1", [(R,round(wind(r,R))) for R in [0.9,0.99,1.01,1.1]])
# truncated exp zeros radii
import math
for N in [5,10,20,40]:
    c=[1/math.factorial(k) for k in range(N,-1,-1)]
    rr=np.abs(np.roots(c)); print("exp trunc N",N,"min/max radius",rr.min().round(3),rr.max().round(3),"ratio to N",(rr.min()/N).round(3),(rr.max()/N).round(3))
# e^z winding
print("e^z winding R=1,5,10",[round(wind(np.exp,R)) for R in [1,5,10]])
# ---- part 3
def wind(f,R,center=0,N=100000):
    t=np.linspace(0,2*np.pi,N+1); w=f(R*np.exp(1j*t))-center
    return np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi)
p=np.poly1d([1,0,0,3,0,1]); dp=p.deriv()
print("critical values |p(c)|", np.abs(p(dp.r)))
# golden-angle spiral of zeros
ga=np.pi*(3-np.sqrt(5))
rad=np.array([0.6,0.9,1.2,1.5,1.8]); zs=rad*np.exp(1j*ga*np.arange(1,6))
s=np.poly1d(np.poly(zs)); print("spiral coeffs",s.c, "abs",np.abs(s.c))
print([ (R, round(wind(s,R))) for R in [0.3,0.75,1.05,1.35,1.65,2.2]])
# self intersections
def selfint(z):
    a=z[:-1]; b=z[1:]; n=len(a)
    A=a[:,None]; B=b[:,None]; C=a[None,:]; D=b[None,:]
    def cr(u,v): return (u.conjugate()*v).imag
    d1=cr(B-A,C-A); d2=cr(B-A,D-A); d3=cr(D-C,A-C); d4=cr(D-C,B-C)
    m=(d1*d2<0)&(d3*d4<0)
    i,j=np.nonzero(np.triu(m,2)); keep=~((i==0)&(j==n-1))
    return keep.sum()
for R in [0.3,0.8,1.0,1.1,1.2,1.45,2,3]:
    t=np.linspace(0,2*np.pi,3001); print("R",R,"crossings",selfint(p(R*np.exp(1j*t))))
# z^5+5z: cusp check at R=1
e=np.poly1d([1,0,0,0,5,0]); print("z^5+5z crit radii",np.abs(e.deriv().r))
for R in [0.9,1.0,1.1]:
    t=np.linspace(0,2*np.pi,3001); print("z5+5z R",R,"crossings",selfint(e(R*np.exp(1j*t))),"wind",round(wind(e,R)))
print("z^5+5z winds",[(R,round(wind(e,R))) for R in [1.4,1.49,1.5,1.6]], "zero radius",5**0.25)
for R in np.arange(1.2,1.46,0.02):
    t=np.linspace(0,2*np.pi,3001); print(round(R,2),selfint(p(R*np.exp(1j*t))),end="; ")
print()
# local: curl size / extent at R=1.495 for z^5+5z: closest approach
for R in [1.2,1.4,1.495]:
    t=np.linspace(0,2*np.pi,40001); print("z5+5z min|p|",R,np.min(np.abs(e(R*np.exp(1j*t)))).round(4))
for R in [1.405,1.41,1.412,1.414,1.416,1.418]:
    t=np.linspace(0,2*np.pi,6001); print(R,selfint(p(R*np.exp(1j*t))),end="; ")
print()
# ---- part 4
R=np.linspace(0.01,3,300000)
dom2 = 3*R**2 > 1+R**5
dom0 = 1 > 3*R**2 + R**5
dom5 = R**5 > 1+3*R**2
def ivals(m):
    d=np.diff(m.astype(int)); return R[1:][d!=0]
print("const dominates until",ivals(dom0)); print("z^2 dominates on",ivals(dom2)); print("z^5 dominates from",ivals(dom5))
print("crossovers 1/sqrt3",1/np.sqrt(3),"3^(1/3)",3**(1/3), "geo mean big zeros",(1.4154**2*1.5094)**(1/3))
print("latitudes deg", [round(np.degrees(2*np.arctan(r)),1) for r in [0.5751,1.0627,1.4154,1.5094]])
# cardioid (z-1)^2
t=np.linspace(0,2*np.pi,9); print(np.round((np.exp(1j*t)-1)**2,3))
