"""Checks for weaves/courses.md. Run: uv run python plans/spirograph-fta.work/weaves/courses_checks.py"""
import numpy as np

def wind(coeffs_low_first, R, N=200000, center=0j):
    t = np.linspace(0, 2*np.pi, N, endpoint=False)
    z = R*np.exp(1j*t)
    p = np.polyval(coeffs_low_first[::-1], z) - center
    d = np.angle(np.roll(p, -1)/p)
    return int(round(d.sum()/(2*np.pi)))

A = [1, 0, 3, 0, 0, 1]  # low first: 1 + 3z^2 + z^5
print("[1] next-power / state matrix of y^(5)+3y''+y=0")
S = np.diag(np.ones(4), 1); S[4] = [-1, 0, -3, 0, 0]
ev = np.linalg.eigvals(S)
print("  eigenvalues", np.round(np.sort_complex(ev), 4), "moduli", np.round(np.sort(abs(ev)), 4))
for r in ev:
    v = r**np.arange(5)
    print("  residual |Sv - rv| =", f"{np.linalg.norm(S@v - r*v):.1e}", " arms at r sum:", f"{abs(1+3*r**2+r**5):.1e}")
r = ev[np.argmin(abs(ev.imag) + (ev.real > 0))]
print("  real root", np.round(r.real, 4), "arms", np.round([1, 3*r.real**2, r.real**5], 3))
S2 = np.array([[0, 1], [-1, 0]]); print("  y''=-y state matrix eig", np.linalg.eigvals(S2), " S2@(1,0) =", S2@[1, 0])

print("[2] spring s^2 + 2 zeta s + 1")
for zeta in [0, 0.25, 0.5, 0.99, 1.0, 1.25, 2.0]:
    rts = np.roots([1, 2*zeta, 1])
    print(f"  zeta={zeta}: roots {np.round(rts,4)} radii {np.round(abs(rts),4)}",
          "counts R=0.4,0.9,1.1,2.5:", [wind([1, 2*zeta, 1], R) for R in (0.4, 0.9, 1.1, 2.5)])
q = np.polymul([1, 0.2, 1], [1, 0.4, 4])  # high first
print("  two springs (s^2+.2s+1)(s^2+.4s+4): radii", np.round(np.sort(abs(np.roots(q))), 4),
      "counts R=0.5,1.5,3:", [wind(q[::-1], R) for R in (0.5, 1.5, 3)])
print("  ringing freq at zeta=0.5:", np.round(np.sqrt(1-0.25), 4), " riser stays at 1")

print("[3] local matrix / orientation")
def jac(f, z, h=1e-6):
    fx = (f(z+h)-f(z-h))/(2*h); fy = (f(z+1j*h)-f(z-1j*h))/(2*h)
    return np.array([[fx.real, fy.real], [fx.imag, fy.imag]])
pA = lambda z: z**5 + 3*z**2 + 1
for z0 in [0.3+0.4j, complex(r.real, 0)] + list(ev[abs(ev) < 1]):
    J = jac(pA, z0); print(f"  A at {np.round(z0,4)}: J={np.round(J,3).tolist()} det={np.linalg.det(J):.3f} |p'|^2={abs(5*z0**4+6*z0)**2:.3f}")
g = lambda z: z**2 + 2*np.conj(z)**3
zz = 0.5*np.exp(1j*np.pi*(2*np.arange(5)+1)/5)
print("  z^2+2conj(z)^3 zeros on |z|=0.5:", np.round(abs(g(zz)), 12).max(), " det at them:",
      np.round([np.linalg.det(jac(g, z)) for z in zz], 4))
def wind_f(f, R, N=200000):
    t = np.linspace(0, 2*np.pi, N, endpoint=False); p = f(R*np.exp(1j*t))
    return int(round(np.angle(np.roll(p, -1)/p).sum()/(2*np.pi)))
print("  its counts R=0.3,0.45,0.55,0.7:", [wind_f(g, R) for R in (0.3, 0.45, 0.55, 0.7)])

print("[4] aliasing: A at R=3 sampled N times")
def wind_sampled(c, R, N):
    t = 2*np.pi*np.arange(N)/N; p = np.polyval(c[::-1], R*np.exp(1j*t))
    return int(round(np.angle(np.roll(p, -1)/p).sum()/(2*np.pi)))
print("  N=4..14:", [wind_sampled(A, 3, N) for N in range(4, 15)])

print("[5] notched crank: p(P) for the cyclic shift P (N x N)")
for N in (9, 4, 11):
    P = np.roll(np.eye(N), 1, axis=0)  # P e_j = e_{j+1}
    C = sum(a*3**k*np.linalg.matrix_power(P, k) for k, a in enumerate(A))
    ev_C = np.linalg.eigvals(C)
    w = np.exp(2j*np.pi*np.arange(N)/N)
    dots = np.polyval(A[::-1], 3*w)
    gap = max(np.abs(ev_C - d).min() for d in dots)
    print(f"  N={N}: every pen dot is an eigenvalue of p(P), worst gap {gap:.1e};",
          "P^N = I:", np.allclose(np.linalg.matrix_power(P, N), np.eye(N)),
          "; P^5 == P^-(N-5):", np.allclose(np.linalg.matrix_power(P, 5), np.linalg.matrix_power(P.T, N-5)),
          f"; |det| = {abs(np.linalg.det(C)):.4g} vs prod|p(dots)| = {np.prod(abs(dots)):.4g}")
print("  eig of P (N=9) = 9th roots of unity:", np.allclose(np.sort_complex(np.linalg.eigvals(np.roll(np.eye(9),1,0))), np.sort_complex(np.exp(2j*np.pi*np.arange(9)/9))))

print("[6] recurrence x_{k+5} = -3 x_{k+2} - x_k")
x = [1.0, 0, 0, 0, 0]
for k in range(400): x.append(-3*x[-3] - x[-5])
print("  ratio x401/x400:", round(x[-1]/x[-2], 5), " count of A at R=1:", wind(A, 1.0),
      " moduli < 1:", int((abs(ev) < 1).sum()))
y = [1.0, 0.0]
for k in range(6): y.append(-y[-2])
print("  x^2+1 recurrence:", y)

print("[7] Mikhailov (s+1)^3 + K")
print("  K=8 at s=i*sqrt3:", abs((1j*np.sqrt(3)+1)**3 + 8))
for K in (4, 8, 10):
    print(f"  K={K}: roots", np.round(np.roots(np.polyadd(np.poly([-1, -1, -1]), [K])), 3))
def quarter_turns(c_high, W=60, N=400000):
    w = np.linspace(0, W, N); p = np.polyval(c_high, 1j*w)
    return np.unwrap(np.angle(p))[-1] - np.angle(p[0])
for K in (4, 10):
    print(f"  K={K}: net angle of p(iw), w 0->60: {quarter_turns(np.polyadd(np.poly([-1,-1,-1]), [K]))/(np.pi/2):.2f} quarter turns")

print("[8] needle spectrum centroid = count (M22)")
for R in (0.3, 0.8, 1.2, 3.0):
    N = 1 << 16; t = 2*np.pi*np.arange(N)/N; p = np.polyval(A[::-1], R*np.exp(1j*t)); u = p/abs(p)
    U = np.fft.fft(u)/N; k = np.fft.fftfreq(N, 1/N)
    print(f"  R={R}: centroid {np.sum(k*abs(U)**2)/np.sum(abs(U)**2):.6f}, count {wind(A, R)}, largest bar share {abs(U).max()**2:.3f}")
