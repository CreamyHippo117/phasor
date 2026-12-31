import numpy as np
A = np.array([1,0,0,3,0,1.0])  # highest first: z^5+3z^2+1
def p(z, c=A): return np.polyval(c, z)
def wind(w):
    d = np.diff(np.unwrap(np.angle(np.append(w, w[0]))))
    return d.sum()/(2*np.pi)
t = np.linspace(0, 2*np.pi, 200001)[:-1]
print("== Venus cone")
print("arcsin(0.7233) deg", np.degrees(np.arcsin(0.7233)))
for R in [3.0, 0.3, 1.0, 1.45, 2.0, 1.6, 0.5]:
    z = R*np.exp(1j*t); w = p(z)
    # walker = longest arm
    arms = [abs(1), 3*R**2, R**5]
    k = int(np.argmax(arms)); exps=[0,2,5]; coef=[1,3,1]
    walker = coef[k]*z**exps[k]
    L = sum(arms)-arms[k]
    ang = np.degrees(np.abs(np.angle(w/walker))).max()
    bound = np.degrees(np.arcsin(min(1, L/arms[k])))
    print(f"R={R}: walker k={exps[k]} len {arms[k]:.4f} leash {L:.4f} max dev {ang:.2f} deg bound {bound:.2f}  W={wind(w):.3f}")
from scipy.optimize import brentq
print("low tight", brentq(lambda R: 3*R**2+R**5-1, 0.3, 0.8), "high tight", brentq(lambda R: R**5-3*R**2-1, 1.2, 2))
print("z2 arm wins window", brentq(lambda R: 3*R**2-1-R**5, 0.4,0.8), brentq(lambda R: 3*R**2-1-R**5, 1.1,1.45))
print("== aliasing interpolant")
R=3
for N in range(4, 15):
    tj = 2*np.pi*np.arange(N)/N
    s = p(R*np.exp(1j*tj))
    # polygon winding
    poly = wind(s)
    # interpolating trig poly, freqs folded into (-N/2, N/2]
    C = np.fft.fft(s)/N
    freqs = np.fft.fftfreq(N, 1/N)
    tt = np.linspace(0,2*np.pi,20001)[:-1]
    interp = sum(C[m]*np.exp(1j*freqs[m]*tt) for m in range(N))
    big = [(int(freqs[m]), round(abs(C[m]),2)) for m in range(N) if abs(C[m])>1e-9]
    print(N, "polygon", round(poly,3), "interp W", round(wind(interp),3), big)
print("== moving pin along rays at R=1.2")
R=1.2; z=R*np.exp(1j*t); w=p(z)
for name, d in [("left",-1),("up",1j),("right",1),("down",-1j)]:
    # crossings of ray {s*d, s>0}: points where w/d is positive real
    u = w/d
    idx = np.where((np.sign(u.imag[:-1])!=np.sign(u.imag[1:])) & (u.real[:-1]>0))[0]
    out=[]
    for i in idx:
        s = u.real[i]; sgn = np.sign(u.imag[i+1]-u.imag[i])  # anticlockwise crossing => +1
        out.append((round(float(s),3), int(sgn), round(float(np.degrees(t[i])),1)))
    print(name, sorted(out), "net", sum(o[1] for o in out))
    # winding round pin at s*d for s along ray
    for s in [0, 1, 3, 4.9, 5.1, 8, 12, 20]:
        print("   pin at", s, "*", d, "W=", round(wind(w - s*d),3))
print("A+5 root moduli", np.sort(abs(np.roots([1,0,0,3,0,6]))))
print("== c-plane shop toy")
for R in [0.3,0.8,1.2,1.45,3]:
    z=R*np.exp(1j*t)
    b = -(z**3 + z**-2)
    print(R, "A count", round(wind(p(z)),3), "2+W(b-3)", round(2+wind(b-3),3), " pen-hole ratio d/(Rr-r)=R^-5", round(R**-5,4))
print("== back-drive: lifts of a straight drag from far w to 0")
w0 = 1000*np.exp(0.3j)
roots0 = np.roots(np.array([1,0,0,3,0,1-w0]))
ends=[]
for z in roots0:
    zz=z
    for s in np.linspace(1,0,20001)[1:]:
        target = s*w0
        for _ in range(3):
            zz = zz - (p(zz)-target)/np.polyval(np.polyder(A), zz)
    ends.append(zz)
print(np.round(ends,4)); print("roots", np.round(np.roots(A),4))
