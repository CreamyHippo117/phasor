import numpy as np
c=343.0; fs=48000
print("sample mm", c/fs*1000)
# integer delays for 2 cm endfire pair
d=0.02
for m in range(-3,4):
    x=m*(c/fs)/d
    print(m, x, np.degrees(np.arccos(x)) if abs(x)<=1 else None)
# cardioid needs tau=d/c samples
print("d/c samples", d/c*fs)
for m in [2,3]:
    cT=m*c/fs; alpha=cT/(cT+d)
    D=1/(alpha**2+(1-alpha)**2/3)
    nullc=-cT/d
    print("round",m,"alpha",alpha,"D",D,"nullcos",nullc, np.degrees(np.arccos(nullc)) if abs(nullc)<=1 else None)
# exact
cT=d; alpha=0.5; print("card D",1/(alpha**2+(1-alpha)**2/3))
# low-freq pattern front/back for rounding
for m in [2,2.8,3]:
    cT=m*c/fs
    f=lambda th: abs(cT/d+np.cos(th))
    print(m,"front/back dB",20*np.log10(f(0)/max(f(np.pi),1e-12)))
