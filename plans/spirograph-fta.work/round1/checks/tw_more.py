import numpy as np
def wind(c, R, N=200000):
    t=np.linspace(0,2*np.pi,N,endpoint=False); w=np.polyval(c,R*np.exp(1j*t)); w=np.append(w,w[0])
    return np.sum(np.angle(w[1:]/w[:-1]))/(2*np.pi)
c=[1,0,2,1j]; print("z^3+2z+i roots",np.round(np.roots(c),4),"radii",np.round(np.abs(np.roots(c)),4),[round(wind(c,R),3) for R in (0.5,0.8,1.3,2)])
print("golden 1/phi, phi:",(np.sqrt(5)-1)/2,(np.sqrt(5)+1)/2)
print("tropical breaks: 1/sqrt3=%.4f, 3^(1/3)=%.4f; geo mean of outer three radii=%.4f"%(1/np.sqrt(3),3**(1/3),(1.4154**2*1.5094)**(1/3)))
print("product of inner pair radii^2 = %.4f (vs 1/3=%.4f)"%(0.5751**2,1/3))
hero=[1,0,0,3,0,1]
for R in [1.6,2,3]: print("R=%.1f owner %.2f leash<=%.2f"%(R,R**5,3*R**2+1))
# at R=root radius 1.5094 at z=-R arms: 
z=-1.5094104565; print("at z=-1.5094: z^5=%.4f 3z^2=%.4f 1 ->sum %.2e"%(z**5,3*z*z,z**5+3*z*z+1))
# each lap of z^5 arm at R=3: tip speed; trace length
t=np.linspace(0,2*np.pi,200001); w=np.polyval(hero,3*np.exp(1j*t)); print("R=3 curve length %.0f, max |p| %.1f min |p| %.1f"%(np.sum(abs(np.diff(w))),abs(w).max(),abs(w).min()))
# z^2+1 at R: circle centre 1 radius R^2
print("z^2+1 at R=1 passes pin at t=pi/2, 3pi/2:",np.round(np.exp(2j*np.pi/2*np.array([1,3]))+1,10))
# Nyquist-ish: none.  winding direction always positive for polynomials? check min winding across many random polys
rng=np.random.default_rng(1); neg=0
for _ in range(200):
    c=rng.normal(size=6)+1j*rng.normal(size=6)
    for R in (0.3,1,2):
        if wind(c,R,20000)< -0.5: neg+=1
print("negative windings in 600 random cases:",neg)
