import numpy as np
rng=np.random.default_rng(2)
N=4
# interference+noise covariance: random but fixed
A=rng.standard_normal((N,N))+1j*rng.standard_normal((N,N))
R=A@A.conj().T/N+np.eye(N)
a=np.exp(1j*np.pi*np.arange(N)*0.2)
wopt=np.linalg.solve(R,a); sopt=abs(np.vdot(wopt,a))**2/np.real(np.vdot(wopt,R@wopt))
L=np.linalg.cholesky(R)
for K in [4,5,8,16,40,100]:
    loss=[]
    for _ in range(3000):
        Z=(rng.standard_normal((N,K))+1j*rng.standard_normal((N,K)))/np.sqrt(2)
        X=L@Z; Rh=X@X.conj().T/K
        w=np.linalg.solve(Rh,a)
        loss.append(abs(np.vdot(w,a))**2/np.real(np.vdot(w,R@w))/sopt)
    print(K,"mean loss dB",10*np.log10(np.mean(loss)),"RMB",10*np.log10((K-N+2)/(K+1)))
# frame lengths
for fsz,fs in [(32,48000),(64,48000),(128,16000),(256,16000),(512,48000)]:
    print(fsz,fs,"ms",fsz/fs*1e3,"bin Hz",fs/fsz)
# MAC count filter-and-sum
print("MAC/s 4x64 taps",4*64*48000/1e6)
# causality floor
c=343
for L in [0.02,0.15,0.18]:
    print("L",L,"min delay ms",L/c*1e3)
# leak + processed comb
for tau_ms in [0.5,1,2,5]:
    print(tau_ms,"first notch Hz",1/(2*tau_ms*1e-3),"spacing",1/(tau_ms*1e-3))
# pseudo-doppler ring
for f in [500,1000,4000]:
    k=2*np.pi*f/c; print(f,"phase swing rad k*r 9cm",k*0.09)
# head turn synthetic aperture
a_=0.0875
for deg in [10,30]:
    print(deg,"ear moves cm (chord)",2*a_*np.sin(np.radians(deg)/2)*100)
# ITD change front vs back with 10 deg turn: Woodworth
itd=lambda th: a_/c*(th+np.sin(th))
th=np.radians(30); dt=np.radians(10)
print("front 30->",itd(th)*1e6, itd(th-dt)*1e6)
