import numpy as np
c=343.0
# SRP symmetry: ULA 8 at lambda/2
N=8; n=np.arange(N)
a=lambda u: np.exp(1j*np.pi*n*u)
us=0.3; grid=np.linspace(-1,1,401)
srp=np.array([abs(np.vdot(a(g),a(us)))**2 for g in grid])
pat=np.array([abs(np.vdot(a(us),a(g)))**2 for g in grid])
print("srp==pattern",np.allclose(srp,pat))
# argmax
print("argmax u",grid[srp.argmax()])
# near-field focusing: 8 mics across 18 cm, talker at 1 m
for f in [1000,4000,8000]:
    k=2*np.pi*f/c
    xm=np.linspace(-0.09,0.09,8); mics=np.stack([xm,np.zeros(8)],1)
    src=np.array([0,1.0])
    def steer(p):
        r=np.linalg.norm(mics-p,axis=1); return np.exp(-1j*k*r)/r
    s=steer(src)
    rs=np.linspace(0.2,20,4000)
    P=np.array([abs(np.vdot(steer(np.array([0,r]))/np.linalg.norm(steer(np.array([0,r]))),s))**2 for r in rs])
    P/=P.max()
    above=rs[P>0.5]
    print(f,"half-power range from",above.min(),"to",above.max(), "P at 20m",P[-1])
# TDOA per degree
for d in [0.02,0.18]:
    print("d",d,"us per degree at broadside",d/c*np.pi/180*1e6, "samples@48k",d/c*np.pi/180*48000)
# clock drift 20 ppm
fs=48000; ppm=20e-6
print("seconds per sample slip",1/(fs*ppm))
tau=1/fs; print("slip us",tau*1e6, "path mm",c*tau*1e3, "angle deg 18cm",np.degrees(np.arcsin(c*tau/0.18)))
print("after 60 s drift ms",60*ppm*1e3, "max ITD free 18cm ms",0.18/c*1e3)
print("time to 1 deg slip at 18cm", (0.18/c*np.sin(np.radians(1)))/ppm, "s")
