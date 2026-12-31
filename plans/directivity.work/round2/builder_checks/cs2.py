import numpy as np
c=343.0; fs=48000; d=0.02
T=d/c*fs  # samples
def lin(w):
    n=np.floor(T); fr=T-n
    return (1-fr)*np.exp(-1j*w*n)+fr*np.exp(-1j*w*(n+1))
def wsinc(w,L=8):
    # windowed sinc fractional delay, taps centred near T
    n0=int(np.floor(T))-L//2+1
    n=np.arange(n0,n0+L)
    h=np.sinc(n-T)*np.hanning(L+2)[1:-1]
    h/=h.sum()
    return (h[None,:]*np.exp(-1j*np.outer(w,n))).sum(1), h, n
def lag(w,L=4):
    n0=int(np.floor(T))-L//2+1; n=np.arange(n0,n0+L)
    h=np.ones(L)
    for k in range(L):
        for j in range(L):
            if j!=k: h[k]*= (T-n[j])/(n[k]-n[j])
    return (h[None,:]*np.exp(-1j*np.outer(w,n))).sum(1)
for f in [250,500,1000,2000,4000,6000,8000]:
    w=np.array([2*np.pi*f/fs])
    tau=d/c*fs
    ideal=np.exp(-1j*w*T)
    def fb(F):
        front=abs(1-F*np.exp(-1j*w*tau)); rear=abs(1-F*np.exp(1j*w*tau))
        return 20*np.log10(front/rear)[0]
    print(f,"lin fb %.1f"%fb(lin(w)),"lagr4 fb %.1f"%fb(lag(w,4)),"wsinc8 %.1f"%fb(wsinc(w)[0]), "|lin| dB %.2f"%(20*np.log10(abs(lin(w)[0]))))
