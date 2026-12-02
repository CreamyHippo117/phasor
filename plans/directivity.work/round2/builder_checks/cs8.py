import numpy as np
c=343.0
def gamma(x,k):
    D=np.abs(x[:,None]-x[None,:]); return np.sinc(k*D/np.pi)
N=4; f=1000; k=2*np.pi*f/c; dd=0.02
x=np.arange(N)*dd; a0=np.exp(-1j*k*x)
w=np.linalg.solve(gamma(x,k),a0); w=w/np.vdot(a0,w)
print("w",np.round(w,2))
# pattern polynomial: sum conj(w_n) z^n, z=e^{-ik d cos th}... roots
coef=np.conj(w)[::-1]
r=np.roots(coef); print("roots",np.round(r,4),"angles deg",np.round(np.degrees(np.angle(r)),2),"|r|",np.round(abs(r),4))
print("visible arc half-angle deg", np.degrees(k*dd))
sc=abs(w).max(); bits=8
q=lambda v: np.round(v/sc*(2**(bits-1)-1))/(2**(bits-1)-1)*sc
wq=q(w.real)+1j*q(w.imag)
rq=np.roots(np.conj(wq)[::-1]); print("q roots angles",np.round(np.degrees(np.angle(rq)),2),"|r|",np.round(abs(rq),4))
# focus range for 1.37 m demo array at 4 kHz, talker 3 m
for L,f,r0 in [(1.37,4000,3.0),(0.18,4000,1.0)]:
    k=2*np.pi*f/c; xm=np.linspace(-L/2,L/2,16); mics=np.stack([xm,np.zeros(16)],1)
    st=lambda p: np.exp(-1j*k*np.linalg.norm(mics-p,axis=1))
    s=st(np.array([0,r0]))
    rs=np.linspace(0.3,60,6000)
    P=np.array([abs(np.vdot(st(np.array([0,r])),s))**2 for r in rs])/16**2
    ab=rs[P>0.5]; print("L",L,"f",f,"r0",r0,"half power range",ab.min(),ab.max())
