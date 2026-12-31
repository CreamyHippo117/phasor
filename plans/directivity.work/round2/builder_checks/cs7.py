import numpy as np
rng=np.random.default_rng(3); fs=48000; c=343; Nn=48000
x=rng.standard_normal(Nn)
X=np.fft.rfft(x); f=np.fft.rfftfreq(Nn,1/fs)
shape=np.where((f>100)&(f<4000),1/np.sqrt(np.maximum(f,1)),0)  # pink-ish speech band
d=0.18; th=np.radians(40); tau=d*np.sin(th)/c
S=X*shape
X1=S; X2=S*np.exp(-2j*np.pi*f*tau)
X2=X2+0.3*np.abs(S).mean()*np.fft.rfft(rng.standard_normal(Nn))*shape*0  # no noise
def corr(G,up=8):
    cc=np.fft.irfft(G,n=Nn*up); cc=np.roll(cc,Nn*up//2); lags=(np.arange(Nn*up)-Nn*up//2)/(fs*up)
    return lags,cc
G=X2*np.conj(X1)
for name,GG in [("plain",G),("phat",np.where(np.abs(G)>1e-12,G/np.maximum(np.abs(G),1e-12),0))]:
    lags,cc=corr(GG)
    m=np.abs(lags)<1e-3; l=lags[m]; v=cc[m]; v=v/v.max()
    pk=l[v.argmax()]
    above=l[v>0.5]
    # contiguous around peak
    i=v.argmax(); j=i
    while j>0 and v[j]>0.5: j-=1
    k=i
    while k<len(v)-1 and v[k]>0.5: k+=1
    print(name,"peak us",pk*1e6,"true",tau*1e6,"half width us",(l[k]-l[j])*1e6, "angle",np.degrees(np.arcsin(pk*c/d)))
