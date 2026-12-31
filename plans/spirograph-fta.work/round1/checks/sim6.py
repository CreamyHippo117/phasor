import numpy as np
rng=np.random.default_rng(2)
n=12; N=1<<14; t=np.linspace(0,2*np.pi,N,endpoint=False); k=np.arange(n+1)
for trial in range(4):
    a=(rng.standard_normal(n+1)+1j*rng.standard_normal(n+1))
    for R in (0.8,1.0,1.2):
        c=a*R**k
        p=np.polyval(c[::-1],np.exp(1j*t)); dp=np.polyval((c*k)[::-1],np.exp(1j*t))  # dp = sum k c_k e^{ikt}
        inst=np.real(dp*np.conj(p))/abs(p)**2      # d(phase)/dt
        wind=inst.mean()
        wavg=(inst*abs(p)**2).mean()/(abs(p)**2).mean()
        cent=(k*abs(c)**2).sum()/(abs(c)**2).sum()
        roots=np.sum(abs(np.roots(a[::-1]))<R)
        print(f"trial{trial} R={R}: roots inside {roots}, plain avg inst.freq {wind:.3f}, power-weighted {wavg:.3f}, spectral centroid {cent:.3f}")
