# Acoustic directivity of a line array: a short proof

**Prerequisites.** Complex exponentials and Euler's formula; vectors, matrices, eigenvectors;
real symmetric matrices have real eigenvalues and orthonormal eigenvectors; Cauchy–Schwarz.
For complex column vectors, $x^H$ is the conjugate transpose, $x^H y=\sum_n \bar x_n y_n$,
$\|x\|^2=x^Hx$, and Cauchy–Schwarz reads $|x^Hy|\le\|x\|\,\|y\|$, with equality iff one vector
is a scalar multiple of the other.

**Labels.** *Model* = a physical assumption we adopt, not derived. *Stated* = true, but proved
elsewhere. Everything else is proved here. Every formula and number was checked by
`plans/directivity_proof_check.py` (output in the appendix).

---

## 0. Setup and model

- **M1 (linear acoustics).** Small pressure disturbances $p(\mathbf r,t)$ obey the linear wave
  equation $p_{tt}=c^2\nabla^2 p$, so solutions add (superposition). *Model.*
- **M2 (point source).** For $p$ depending only on the distance $r$, the wave equation becomes
  $(rp)_{tt}=c^2(rp)_{rr}$ (*stated*: the Laplacian in spherical coordinates). Any
  $rp=F(t-r/c)$ solves it (both sides equal $F''$ by the chain rule). Taking $F=Ae^{i\omega t}$:
  $$p=\frac{A\,e^{i(\omega t-kr)}}{r},\qquad k=\frac{\omega}{c}=\frac{2\pi}{\lambda}.$$
  The physical pressure is the real part.
- **M3 (intensity).** Far from the source, an outgoing wave carries power per unit area
  $I=|P|^2/(2\rho c)$, where $P$ is the complex amplitude and $\rho$ the air density. *Model.*
  This is why the amplitude goes as $1/r$: the power through a sphere of radius $r$ is
  $4\pi r^2\cdot|A|^2/(2\rho c\,r^2)$, which does not depend on $r$. Energy is conserved, and
  $1/r$ is the only power law that conserves it.
- **Phasors.** Every source runs at the same $\omega$, so every term carries the same factor
  $e^{i\omega t}$; we drop it and write $P=Ae^{-ikr}/r$. Multiplying a source by $e^{-i\omega\tau}$
  delays it by $\tau$.
- **M4 (elements).** Each array element is a point source (omnidirectional), driven with a
  complex gain $g_n$: an amplitude together with a delay. *Model.*

## 1. Far field

**Result 1.** Put element $n$ at $x_n\hat{\mathbf z}$ and the listener at $r\hat{\mathbf u}$,
with $\cos\theta=\hat{\mathbf u}\cdot\hat{\mathbf z}$ ($\theta$ is measured from the array
axis). Then
$$r_n=|r\hat{\mathbf u}-x_n\hat{\mathbf z}|=r-x_n\cos\theta+\frac{x_n^2\sin^2\theta}{2r}+O\!\left(\frac{x_n^3}{r^2}\right).$$

*Proof.* $r_n=r\sqrt{1+z}$ with $z=-2\eta\cos\theta+\eta^2$ and $\eta=x_n/r$. Expand
$\sqrt{1+z}=1+z/2-z^2/8+O(z^3)$ and collect powers of $\eta$:
$1-\eta\cos\theta+\eta^2(1-\cos^2\theta)/2+O(\eta^3)$. $\square$

**Consequence.** Place the origin at the centre of the array, so that $|x_n|\le L/2$, where $L$ is
the array's extent. Then
$$\sum_n g_n\frac{e^{-ikr_n}}{r_n}=\frac{e^{-ikr}}{r}\Big(\mathrm{AF}(\theta)+\text{error}\Big),\qquad
\mathrm{AF}(\theta)=\sum_n g_n e^{ikx_n\cos\theta}.$$
The error comes from two terms we dropped. The first is the phase term
$kx_n^2\sin^2\theta/(2r)\le \pi L^2/(4\lambda r)$; it is $\le\pi/8$ once $r\ge 2L^2/\lambda$. The
second is the amplitude factor $r/r_n=1+O(L/r)$. So the far-field pattern is an
**approximation**, valid when $r\gg L$ and $r\gg L^2/\lambda$, and exact in the limit:
$r e^{ikr}\sum_n g_n e^{-ikr_n}/r_n\to\mathrm{AF}(\theta)$ as $r\to\infty$. Everything below is
about $\mathrm{AF}$.

Two remarks follow.

- Moving the origin along the axis by $c$ multiplies $\mathrm{AF}$ by $e^{ikc\cos\theta}$, which
  has modulus 1, so $|\mathrm{AF}|$ (and $D$ below) does not change. In §2 we may therefore take
  $x_n=nd$.
- **Receiving.** A distant point source in direction $\theta$ produces at a point microphone at
  $x_n$ the phasor $\propto e^{-ikr_n}/r_n\approx (e^{-ikr}/r)\,e^{ikx_n\cos\theta}$, by
  Result 1 again. The weighted sum $\sum g_nP_n$ therefore has the same $\mathrm{AF}$. Everything
  below applies to microphone arrays unchanged.

## 2. Array factor

**Result 2.** Let $x_n=nd$ for $n=0,\dots,N-1$, with gains $g_n=e^{-iknd\cos\theta_0}$. Then
$\mathrm{AF}=\sum_{n=0}^{N-1}e^{in\psi}$ with $\psi=kd(\cos\theta-\cos\theta_0)$, and
$$|\mathrm{AF}|=\left|\frac{\sin(N\psi/2)}{\sin(\psi/2)}\right|\quad(\psi\notin2\pi\mathbb Z),\qquad |\mathrm{AF}|=N\quad(\psi\in2\pi\mathbb Z).$$

*Proof.* The geometric series gives
$\frac{e^{iN\psi}-1}{e^{i\psi}-1}=e^{i(N-1)\psi/2}\,\frac{e^{iN\psi/2}-e^{-iN\psi/2}}{e^{i\psi/2}-e^{-i\psi/2}}=e^{i(N-1)\psi/2}\frac{\sin(N\psi/2)}{\sin(\psi/2)}$.
By the triangle inequality $|\mathrm{AF}|\le N$, with equality iff all the terms are equal,
that is iff $\psi\in2\pi\mathbb Z$. $\square$

The result has four consequences.

**(a) Nulls.** If $\psi=2\pi m/N$ with $m\notin N\mathbb Z$, the terms are $\zeta^n$ with
$\zeta=e^{2\pi im/N}\ne1$ and $\zeta^N=1$. These are $N$-th roots of unity, and
$\sum_{n<N}\zeta^n=(\zeta^N-1)/(\zeta-1)=0$: the arrows close into a polygon.

**(b) Main lobe.** The peak $|\mathrm{AF}|=N$ is at $\psi=0$, i.e. $\theta=\theta_0$. The nearest
nulls are at $\psi=\pm2\pi/N$, i.e.
$$\Delta(\cos\theta)=\pm\frac{\lambda}{Nd}=\pm\frac{\lambda}{L}\qquad(L:=Nd).$$
At broadside ($\theta_0=90^\circ$) the first null lies at an angle $\beta$ off broadside with
$\sin\beta=\lambda/L$. A narrow beam needs $L\gg\lambda$. Off broadside the width in
$\cos\theta$ is the same, but in angle it is wider by about $1/\sin\theta_0$, because
$d(\cos\theta)=-\sin\theta\,d\theta$.

**(c) Steering.** $g_n$ is a delay of $nd\cos\theta_0/c$, which exactly cancels the difference
in path length toward $\theta_0$. This is **delay-and-sum**.

**(d) Grating lobes.** As $\cos\theta$ runs over $[-1,1]$, $\psi$ runs over
$[kd(-1-\cos\theta_0),\,kd(1-\cos\theta_0)]$. This interval contains 0, and its endpoint of
largest modulus is $kd(1+|\cos\theta_0|)$. A second full peak ($|\mathrm{AF}|=N$) appears iff the
interval contains a nonzero multiple of $2\pi$. So there is **no grating lobe iff
$d<\lambda/(1+|\cos\theta_0|)$**, and none for any steering iff $d<\lambda/2$. At $d=\lambda/2$,
steered to endfire, a twin beam appears at the opposite endfire. The condition only keeps the
*full* lobe out. Numerically, at $0.98$ of the limit ($N=8$, steered $40^\circ$ off broadside),
the lobe's shoulder still reaches $7.67$ against a main peak of $8$.

## 3. Directivity

**Definition.** By M3 and Result 1, at fixed large $r$ the intensity in direction
$\hat{\mathbf u}$ is $|\mathrm{AF}(\hat{\mathbf u})|^2$ times a factor common to all directions.
The directivity toward $\theta_0$ is
$$D=\frac{|\mathrm{AF}(\theta_0)|^2}{\langle|\mathrm{AF}|^2\rangle}=\frac{4\pi\,|\mathrm{AF}(\theta_0)|^2}{\int|\mathrm{AF}|^2\,d\Omega},\qquad \langle f\rangle=\frac1{4\pi}\int f\,d\Omega .$$
This is the intensity toward $\theta_0$ divided by the intensity of an isotropic source that
radiates the same total power. When $\theta_0$ is the peak, it is "max over mean". An isotropic
source has $D=1$.

**Lemma 3 (Archimedes).** $d\Omega=d\varphi\,du$ with $u=\cos\theta$. Hence, for any $f$,
$$\langle f(\cos\theta)\rangle=\tfrac12\int_{-1}^{1}f(u)\,du .$$

*Proof.* On the unit sphere the circle of latitude at $\theta$ has radius $\sin\theta$, so
$d\Omega=\sin\theta\,d\theta\,d\varphi$. Substituting $u=\cos\theta$, $du=-\sin\theta\,d\theta$,
gives $\int_0^{2\pi}\!\int_0^\pi f(\cos\theta)\sin\theta\,d\theta\,d\varphi=2\pi\int_{-1}^1f(u)\,du$.
Divide by $4\pi$. $\square$

In words: slabs of equal thickness in $u$ cut equal areas from the sphere.

## 4. Directivity as a Rayleigh quotient

Name the *conjugated* gains $w:=\bar g$, and let $a(u)=(e^{ikx_1u},\dots,e^{ikx_Nu})^T$ and
$a_0=a(\cos\theta_0)$ (the steering vector). Then $\mathrm{AF}(u)=\sum_n\bar w_na_n(u)=w^Ha(u)$.
The delay-and-sum gains of §2 are exactly $w=a_0$.

**Result 4.**
$$D(w)=\frac{|w^Ha_0|^2}{w^H\Gamma w},\qquad \Gamma_{mn}=\frac{\sin(k(x_m-x_n))}{k(x_m-x_n)}\quad(\Gamma_{nn}=1).$$

*Proof.* The numerator is $|\mathrm{AF}(\theta_0)|^2=|w^Ha_0|^2$. For the denominator,
$|w^Ha|^2=w^H(aa^H)w$ and $(aa^H)_{mn}=e^{iks_{mn}u}$ with $s_{mn}=x_m-x_n$. By Lemma 3,
$\langle|\mathrm{AF}|^2\rangle=\sum_{m,n}\bar w_mw_n\cdot\frac12\int_{-1}^1e^{iksu}du$, and
$\frac12\int_{-1}^1e^{iksu}du=\frac{e^{iks}-e^{-iks}}{2iks}=\frac{\sin ks}{ks}$ (and $=1$ when $s=0$). $\square$

$\Gamma$ has three properties.

- **(i)** It is real and symmetric (sinc is even and real), with $\Gamma_{nn}=1$, so
  $\operatorname{tr}\Gamma=N$.
- **(ii)** It is positive semidefinite, because $w^H\Gamma w=\langle|\mathrm{AF}|^2\rangle\ge0$.
- **(iii)** It is positive definite if the positions are distinct. Suppose $w^H\Gamma w=0$. Then
  $|\mathrm{AF}(u)|^2$ is continuous, $\ge0$ and has zero integral, so
  $\mathrm{AF}(u)=\sum_n\bar w_ne^{ikx_nu}=0$ on $[-1,1]$. Differentiating $j$ times at $u=0$
  gives $\sum_n\bar w_n(ikx_n)^j=0$ for $j=0,\dots,N-1$. This is a Vandermonde system with
  distinct $x_n$, which is invertible, so $w=0$.

Hence $\Gamma=Q\,\mathrm{diag}(\mu_1,\dots,\mu_N)\,Q^T$ with real orthonormal eigenvectors
$q_j$, eigenvalues $\mu_j>0$ and $\sum_j\mu_j=N$. (The eigenvalues are written $\mu$ so that they
are not confused with the wavelength $\lambda$.)

## 5. The half-wavelength theorem

**Theorem 5.** Suppose every spacing $x_m-x_n$ ($m\ne n$) is a nonzero multiple of $\lambda/2$;
for example, a uniform line with $d=\lambda/2$ (or $\lambda,\,3\lambda/2,\dots$). Then for every
look direction $\theta_0$ and all weights $w\neq 0$,
$$D(w)\le N,$$
with equality iff $w\propto a_0$ (delay-and-sum).

*Proof.* $k(x_m-x_n)\in\pi\mathbb Z\setminus\{0\}$, so the off-diagonal sines vanish and
$\Gamma=I$. Then $D(w)=|w^Ha_0|^2/\|w\|^2\le\|a_0\|^2$ by Cauchy–Schwarz, with equality iff
$w\propto a_0$. Finally $\|a_0\|^2=\sum_n|e^{ikx_n\cos\theta_0}|^2=N$, whatever $\theta_0$
is. $\square$

Two remarks.

- The theorem ignores grating lobes. At $d=\lambda$ the bound is still $D=N$: the main lobe is
  half as wide, and the power it loses goes into grating lobes.
- **"$D\le N$ for every array" is false.** The bound is a theorem only when $\Gamma=I$. At
  $d=0.4\lambda$, $N=8$, steered to endfire, plain delay-and-sum already gives $D=12.17$ (see
  the appendix).

## 6. Long lines: $D\approx 2L/\lambda$

**Corollary 6a (sampled line).** A uniform line with $d=\lambda/2$, $N$ elements and $L:=Nd$
has $D=N=2L/\lambda$ under delay-and-sum, for every steering direction. (If $L$ is measured as
the physical extent $(N-1)d$ instead, then $D=2L/\lambda+1$.) *Proof:* Theorem 5. $\square$

**Corollary 6b (continuous line).** Take a uniform line source on $[-L/2,L/2]$ (gain density 1)
radiating at broadside. Then
$$D=\frac{(kL)^2}{2kL\,\mathrm{Si}(kL)-2(1-\cos kL)},\qquad \mathrm{Si}(x)=\int_0^x\frac{\sin t}{t}dt,$$
$$\text{and}\qquad \frac{2L}{\lambda}\;\le\;D\;\le\;\frac{2L}{\lambda}+\frac{4/\pi^2}{1-4/(\pi kL)}\qquad(kL>4/\pi).$$

*Proof.* Here $\mathrm{AF}(u)=\int_{-L/2}^{L/2}e^{ikxu}dx$, so $\mathrm{AF}(0)=L$. Redo
Result 4 with sums replaced by integrals:
$\langle|\mathrm{AF}|^2\rangle=\iint\mathrm{sinc}(k(x-x'))\,dx\,dx'=\int_{-L}^{L}(L-|s|)\frac{\sin ks}{ks}ds$.
The weight $L-|s|$ is the length of the set of pairs with $x-x'=s$. The two pieces are
$L\int_{-L}^{L}\frac{\sin ks}{ks}ds=\frac{2L}{k}\mathrm{Si}(kL)$ and
$\int_{-L}^{L}|s|\frac{\sin ks}{ks}ds=\frac2k\int_0^L\sin ks\,ds=\frac{2(1-\cos kL)}{k^2}$.
This gives the closed form.

For the bounds, use the Dirichlet integral $\int_0^\infty\frac{\sin t}{t}dt=\frac\pi2$
(*stated*). Integrating by parts,
$\mathrm{Si}(x)=\frac\pi2-\frac{\cos x}{x}+\rho$ with $\rho=\int_x^\infty\frac{\cos t}{t^2}dt$ and
$|\rho|\le\frac1x$. With $x=kL$ the $\cos x$ terms cancel, and the denominator becomes
$2x(\frac\pi2-\frac1x+\rho)=\pi x(1+\frac{2\delta}{\pi})$ with $\delta=-\frac1x+\rho\in[-\frac2x,0]$.
So $D=\frac{x/\pi}{1+2\delta/\pi}$, and $x/\pi=kL/\pi=2L/\lambda$. Since $\delta\le0$,
$D\ge2L/\lambda$. Since $\delta\ge-2/x$,
$D\le\frac{2L/\lambda}{1-4/(\pi x)}=\frac{2L}{\lambda}+\frac{4/\pi^2}{1-4/(\pi kL)}$, because
$\frac{2L}{\lambda}\cdot\frac{4}{\pi kL}=\frac4{\pi^2}$. $\square$

For $L=10\lambda$ the bounds give $20\le D\le20.41$; the exact value is $D=20.205$ (the
sphere integral agrees). The continuous line therefore beats the $\lambda/2$-sampled line by
less than $0.41$: half-wavelength sampling already captures essentially all the directivity.

## 7. General spacing and superdirectivity

**Result 7.** For any distinct positions,
$$\max_{w\ne0}D(w)=a_0^H\Gamma^{-1}a_0=\sum_j\frac{|q_j^Ta_0|^2}{\mu_j},$$
attained iff $w\propto\Gamma^{-1}a_0$.

*Proof.* Let $\Gamma^{1/2}=Q\,\mathrm{diag}(\sqrt{\mu_j})\,Q^T$; it is real, symmetric and
invertible, and squares to $\Gamma$. Set $z=\Gamma^{1/2}w$ and $b=\Gamma^{-1/2}a_0$. Then
$w^H\Gamma w=\|z\|^2$ and $w^Ha_0=(\Gamma^{1/2}w)^H\Gamma^{-1/2}a_0=z^Hb$, so by
Cauchy–Schwarz $D=|z^Hb|^2/\|z\|^2\le\|b\|^2=a_0^H\Gamma^{-1}a_0$. Equality holds iff
$z\propto b$, i.e. $w\propto\Gamma^{-1}a_0$. Expanding $a_0$ in the eigenvectors gives the sum. $\square$

The maximum is the largest generalized eigenvalue of the pair $(a_0a_0^H,\Gamma)$; since
$a_0a_0^H$ has rank one, that eigenvalue is this single number. When $\Gamma=I$ the result
reduces to Theorem 5.

**Close spacing.** As $d\to0$ every entry of $\Gamma$ tends to 1, so $\Gamma\to\mathbf 1\mathbf 1^T$,
whose eigenvalues are $N,0,\dots,0$. Eigenvalues depend continuously on the entries (*stated*),
so $\mu_2,\dots,\mu_N\to0$. Small $\mu_j$ in the denominators let $a_0^H\Gamma^{-1}a_0$ exceed
$N$. This is **superdirectivity**.

*Stated:* for $N$ elements steered to endfire, $\max D\to N^2$ as $d\to0$. (A sketch, not a
proof: in the limit, the achievable patterns are the polynomials in $u$ of degree $<N$. Expand
them in Legendre polynomials, which are orthogonal with $\langle P_j^2\rangle=1/(2j+1)$ and have
$P_j(1)=1$; Cauchy–Schwarz then gives $\sum_{j<N}(2j+1)=N^2$. At broadside the same argument
gives $\sum(2j+1)P_j(0)^2$, which is $1$ for $N=2$ and $2.25$ for $N=3$.) The appendix verifies
the limits $4$ and $9$ for $N=2,3$, and $1$ and $2.25$ at broadside.

**Proved for $N=2$, endfire.** Put the elements at $\pm d/2$, with $\varepsilon=kd$ and
$s=\sin\varepsilon/\varepsilon$. Then $\Gamma=\begin{pmatrix}1&s\\s&1\end{pmatrix}$, with
$q_\pm=(1,\pm1)/\sqrt2$ and $\mu_\pm=1\pm s$, and
$a_0=(e^{-i\varepsilon/2},e^{i\varepsilon/2})$, so $|q_\pm^Ta_0|^2=1\pm\cos\varepsilon$. Hence
$$\max D=\frac{1+\cos\varepsilon}{1+s}+\frac{1-\cos\varepsilon}{1-s}\;\longrightarrow\;\frac22+\frac{1/2}{1/6}=4 ,$$
using $1-\cos\varepsilon=\varepsilon^2/2+O(\varepsilon^4)$ and $1-s=\varepsilon^2/6+O(\varepsilon^4)$.
Four is the directivity of the hypercardioid $f(u)=\frac14+\frac34u$: by Lemma 3,
$\langle f^2\rangle=\frac1{16}+\frac{9}{16}\cdot\frac13=\frac14$ and $f(1)=1$, so $D=4$. (That
the optimal pattern tends to this one is *stated*; the numbers agree.)

**The cost: white-noise gain.** *Model M5:* each element adds its own self-noise, of equal power
$\sigma^2$ and uncorrelated between elements, so the cross terms average to zero and the output
noise power is $\sigma^2\|w\|^2$. The SNR gain over a single element is then
$$\mathrm{WNG}(w)=\frac{|w^Ha_0|^2}{w^Hw}=D(w)\cdot\frac{w^H\Gamma w}{w^Hw},$$
and the last factor is the Rayleigh quotient of $\Gamma$, which lies in $[\mu_N,\mu_1]$. If we
normalise the response so that $w^Ha_0=1$, then $\mathrm{WNG}=1/\|w\|^2$ and $D=1/(w^H\Gamma w)$.
The optimal weights $\Gamma^{-1}a_0=\sum_jq_j(q_j^Ta_0)/\mu_j$ have components that grow like
$1/\mu_j$, so $\|w\|$ blows up and the WNG collapses. For $N=2$ at endfire:
$\|\Gamma^{-1}a_0\|^2=\frac{1+\cos\varepsilon}{(1+s)^2}+\frac{1-\cos\varepsilon}{(1-s)^2}=\frac{18}{\varepsilon^2}+O(1)$,
so $\mathrm{WNG}_{\rm opt}=(\max D)^2/\|\Gamma^{-1}a_0\|^2\to\frac{16\,\varepsilon^2}{18}$, i.e.
$\mathrm{WNG}_{\rm opt}\approx\frac89(kd)^2$.

The plain **differential pair**, with gains $(1,-1)$ and no delay, behaves the same way. Its
pattern is $|\mathrm{AF}(u)|=2|\sin(kdu/2)|\approx kd\,|u|$, so its response is
$\propto kd$, and $\mathrm{WNG}=2\sin^2(kd/2)\approx(kd)^2/2$. Both are $\propto(kd)^2$. At fixed
$d$, halving the frequency halves $kd$ and divides the WNG by 4, which is **6 dB per octave**.
Equalising the response to flat (dividing by $\approx kd$) therefore boosts the microphones'
self-noise by 6 dB per octave toward the bass. (Numerically, the $N=3$ optimum loses 12 dB per
octave; this is observed, not proved.)

## 8. What this means, and numbers

**Meaning.** Corollaries 6a and 6b say that directivity is aperture counted in half-wavelengths:
$D\approx2L/\lambda$. A long source beams because $L\gg\lambda$. The same source at bass
frequencies, where $L\lesssim\lambda$, is close to omnidirectional, because $\Gamma$ is nearly
$\mathbf 1\mathbf 1^T$ and only one pattern ("all in phase") radiates efficiently. The only way
around this is superdirectivity, which pays in amplified self-noise (and, for a loudspeaker, in
huge element drive for little radiated power; *stated*). A microphone array listens with the
same pattern. For point microphones this was derived in §1; for general transducers it is
**reciprocity** (*stated*). For a microphone array, $D$ is also the SNR gain against diffuse
noise. Model diffuse noise as uncorrelated plane waves arriving equally from all directions:
the noise covariance across microphones is then $\langle aa^H\rangle=\Gamma$ (the computation in
Result 4), so the diffuse-noise output is $w^H\Gamma w$. Two kinds of noise give two matrices:
$\Gamma$ for diffuse noise, $I$ for self-noise. Theorem 5 says that at $\lambda/2$ spacing they
coincide, so the beam that is best against one is best against the other.

**Worked numbers.** Take $c=343$ m/s and $f=1$ kHz, so $\lambda=34.30$ cm. An 8-microphone line
with $d=\lambda/2=17.15$ cm has $L=Nd=1.372$ m (physical extent $1.20$ m).

- **Directivity.** $D=8=9.03$ dB, for every steering angle.
- **Broadside beam.** The first null is at $\sin\beta=\lambda/(Nd)=1/4$, i.e. $\beta=14.48^\circ$
  off broadside ($28.96^\circ$ null to null). The $-3$ dB half-width is $6.40^\circ$ (solving
  $|\sin 4\psi/(8\sin\frac\psi2)|^2=\frac12$ gives $\psi=0.3503$).
- **Steered $40^\circ$ off broadside** ($\theta_0=50^\circ$). The nulls are at $26.77^\circ$ and
  $66.87^\circ$ from the axis: the beam is asymmetric and wider ($40.1^\circ$ null to null), and
  $D$ is still 8.
- **Grating lobes.** There are none at 1 kHz for any steering short of exact endfire. At 2 kHz
  ($d=\lambda$) full grating lobes appear at endfire even for a broadside beam, yet $D$ is still 8
  (Theorem 5).
- **Far field.** $2L^2/\lambda=8.4$ m for $L=1.20$ m.
- **Frequency sweep** (same array, broadside delay-and-sum). $D=1.29,\,2.20,\,4.16,\,8.00$ at
  $125,\,250,\,500,\,1000$ Hz, close to $2Nd/\lambda=1,2,4,8$.
- **Superdirective rescue at 125 Hz.** It would raise $D$ to $4.82$, at a WNG of $-88$ dB
  against $+9$ dB for delay-and-sum.

---

## Appendix: numerical check

`python3 plans/directivity_proof_check.py` (NumPy only, runs in about 7 s). Every "sphere" value
is a brute-force midpoint-rule integral over $(\theta,\varphi)$ ($6000\times48$ grid), with true
3D element positions and the $\sin\theta$ area weight. It uses neither Lemma 3 nor $\Gamma$, so
it checks them independently. Summary of the output ($\lambda=1$):

| check | result |
|---|---|
| Lemma 3: $\langle u^2\rangle,\langle e^u\rangle,\langle\cos5u\rangle$ vs $\frac12\int$ | agree to $<10^{-6}$ |
| Result 1: residual / $\frac{x^2\sin^2\theta}{2r}$ at $r=10,100,1000$ ($x=0.6$) | 1.027, 1.0027, 1.00027 (left over $O(x^3/r^2)$) |
| Result 2: closed form vs direct sum; roots of unity; null at $\cos\theta=1/(Nd)$ | agree to $10^{-14}$ |
| Grating lobe, $d=\lambda$, broadside: $\lvert\mathrm{AF}(\text{endfire})\rvert$ | 8 |
| Steered $40^\circ$, $d=0.98$ / $1.02\times\lambda/(1+\lvert\cos\theta_0\rvert)$: largest off-main $\lvert\mathrm{AF}\rvert$ | 7.67 / 8.00 |
| Result 4: $\frac12\int e^{iksu}du$ vs sinc; $D$ via $\Gamma$ vs sphere ($N=8$, $d=0.4$) | agree; 6.50065 both |
| Theorem 5, $N=8$, $d=\lambda/2$: broadside / steered $40^\circ$ / endfire (sphere) | 8.000 / 8.000 / 8.000 |
| Theorem 5, $N=8$, $d=\lambda$: broadside / steered $40^\circ$ (sphere) | 8.000 / 8.000 |
| 2000 random complex weights, $N=8$, $d=\lambda/2$: largest $D$ | 6.31 ($<8$) |
| $N=8$, $d=0.4\lambda$, broadside: delay-and-sum / optimum (both sphere-checked) | 6.50 / 6.62 |
| $N=8$, $d=0.4\lambda$, steered $40^\circ$: delay-and-sum / optimum | 6.64 / 7.10 |
| $N=8$, $d=0.4\lambda$, endfire: delay-and-sum / optimum | 12.17 / 27.15 |
| Continuous line $L=3,10,30$: sphere = closed form | 6.2085, 20.2046, 60.2033 |
| Corollary 6b bounds hold for $L=3,10,30$ | yes (e.g. $20\le20.205\le20.414$) |
| Sampled at $\lambda/2$, $N=6,20,60$ (sphere) | 6, 20, 60 |
| $N=2$ endfire optimum, $d=0.1,0.05,0.02,0.01$ | 3.895, 3.974, 3.996, 3.999 (WNG $-4.9,-10.6,-18.5,-24.6$ dB) |
| $N=3$ endfire optimum, same $d$ | 8.728, 8.932, 8.989, 8.997 (WNG $-14.5,-26.4,-42.2,-54.3$ dB) |
| Limits at $d=0.001$: $N=2,3$ endfire; $N=2,3$ broadside | 4.000, 9.000; 1.000, 2.250 |
| Hypercardioid $\frac14+\frac34\cos\theta$ (sphere) | 4.000 |
| $N=2$ closed form $\max D$ vs $a_0^H\Gamma^{-1}a_0$ | agree to $10^{-6}$ |
| $\mathrm{WNG}_{\rm opt}/(kd)^2$ at $kd=1.26\to0.079$ | 0.673, 0.829, 0.873, 0.885, 0.888 ($\to8/9$) |
| Differential pair $\mathrm{WNG}/(kd)^2$ | 0.438, 0.484, 0.496, 0.499, 0.4997 ($\to1/2$) |
| $N=2$ optimum WNG drop per octave | 6.01 dB ($N=3$: 12.04 dB, observed) |
| §8 numbers | $\lambda=34.30$ cm; 9.03 dB; $14.48^\circ$; $6.40^\circ$; $26.77^\circ/66.87^\circ$; 8.40 m; $D$ = 1.29, 2.20, 4.16, 8.00, 8.00 at 125 Hz to 2 kHz; 125 Hz optimum $D=4.82$, WNG $-88.4$ dB |

Result: **ALL CHECKS PASSED.** The first run of the script had five failures. All of them came
from a conjugation slip in the script's sphere integrator: it applied $a_0$ as the gains instead
of $\bar a_0=g$. They were fixed in the script, not in the proof. The proof's convention,
$\mathrm{AF}=w^Ha$ with $w=\bar g$, is the one the corrected script uses.
