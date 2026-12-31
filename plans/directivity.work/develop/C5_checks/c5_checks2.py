import numpy as np
c=343.0; db=lambda p:10*np.log10(p)
# sinc half-power point
x=np.linspace(1e-6,1,2000001); s=np.sin(np.pi*x)/(np.pi*x)
print("sinc -3dB at fT =",x[np.argmin(abs(s**2-0.5))])
def corner(N,d,th):
    xs=(np.arange(N)-(N-1)/2)*d; u=np.sin(np.radians(th))
    f=np.linspace(1,20000,400001)
    H=np.abs(np.exp(-2j*np.pi*np.outer(f,xs)*u/c).mean(1))**2
    return f[np.argmax(H<0.5)]
for th in (30,60,90): print("headband corner",th,corner(8,0.0214,th), "cont 0.443c/(Nd u)",0.443*c/(8*0.0214*np.sin(np.radians(th))))
for th in (30,90): print("demo corner",th,corner(8,0.1715,th))
# box
d=0.01; tmax=2*d/c; print("box max us",tmax*1e6,"first zero kHz",1/tmax/1e3)
for dd in (0.012,0.02): print(dd,"first zero kHz",c/(2*dd)/1e3)
w=2*np.pi*200
for th in (0,90,180):
    tau=d/c+d*np.cos(np.radians(th))/c
    exact=abs(1-np.exp(-1j*w*tau))/w
    print("200Hz th",th,"tau us %.2f"%(tau*1e6),"exact/tau",exact/tau if tau>0 else exact)
# cardioid D
mu=np.linspace(-1,1,2000001)
for name,pat in [("cardioid",(1+mu)/2),("card^2",((1+mu)/2)**2),("fig8",mu),("hyper",(1+3*mu)/4)]:
    print(name,"D=",pat.max()**2/np.mean(pat**2), "DI dB", db(pat.max()**2/np.mean(pat**2)))
# hiss: 1cm cardioid after EQ, two mics
for dd in (0.01,0.02):
  for f in (250,500,1000,2000):
    k=2*np.pi*f/c
    g1=1/(2*np.sin(k*dd)**2)   # first order: sum w^2 =2 ; front gain 2 sin kd
    print("d",dd,"f",f,"signal loss before EQ %.1f dB"%(20*np.log10(2*np.sin(k*dd))),"hiss after EQ +%.1f dB"%db(g1))
# second order (1,-2,1), each T=d/c
for f in (250,500,1000):
    k=2*np.pi*f/c; dd=0.01
    front=(2*np.sin(k*dd))**2
    print("2nd order 1cm f",f,"hiss after EQ +%.1f dB"%db(6/front**2))
# second order area check: box*box area = tau1*tau2
t1,t2=30e-6,45e-6; dt=1e-8
b1=np.ones(int(t1/dt)); b2=np.ones(int(t2/dt)); conv=np.convolve(b1,b2)*dt*dt
print("area ratio", conv.sum()/(t1*t2))
# headband fill time, ghost-free
print("headband fill endfire ms",7*0.0214/c*1e3,"Nd",8*0.0214/c*1e3,"lam/2 freq",c/(2*0.0214))
# continuous bowtie: row height c/(L|u|), energy
