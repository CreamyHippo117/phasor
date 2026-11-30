import numpy as np
c=343.0; rng=np.random.default_rng(0)
def gamma(x,k):
    D=np.abs(x[:,None]-x[None,:]); return np.sinc(k*D/np.pi)
# eigenvalues of Gamma for 2 mics 12mm 1kHz
k=2*np.pi*1000/c
print("2mic 12mm eig",np.linalg.eigvalsh(gamma(np.array([0,0.012]),k)))
# LMS modes for 3 mics 1 cm endfire 1 kHz, constrained
x=np.arange(3)*0.01; a=np.exp(-1j*k*x); G=gamma(x,k)
P=np.eye(3)-np.outer(a,a.conj())/3
ev=np.linalg.eigvalsh(P@G@P); print("3mic PGP eig",ev)
ev=np.sort(ev)[1:]
print("time const ratio", ev.max()/ev.min())
# with hiss sigma2
for s2 in [0,1e-3,1e-2]:
    R=G+s2*np.eye(3); ev=np.sort(np.linalg.eigvalsh(P@R@P))[1:]
    print("hiss",s2,"modes",ev,"ratio",ev.max()/ev.min())
# Simulate stochastic constrained LMS (Frost) on 2 mics 2 cm, 1 kHz, diffuse + hiss; compare to loaded solution
x=np.array([0,0.02]); a=np.exp(-1j*k*x)  # endfire look
s2=10**(-20/10)
M=400
def snapshot(K):
    u=rng.standard_normal((K,M,3)); u/=np.linalg.norm(u,axis=2,keepdims=True)
    s=(rng.standard_normal((K,M))+1j*rng.standard_normal((K,M)))/np.sqrt(2*M)
    X=np.einsum('km,kmn->kn',s,np.exp(-1j*k*u[:,:,0:1]*x[None,None,:]))
    X+=np.sqrt(s2/2)*(rng.standard_normal(X.shape)+1j*rng.standard_normal(X.shape))
    return X
X=snapshot(20000)
R=X.T@X.conj()/len(X)
G=gamma(x,k)+s2*np.eye(2)
print("R est vs model\n",np.round(R,3),"\n",np.round(G,3))
wopt=np.linalg.solve(G,a); wopt/=np.vdot(wopt,a).conj()*0+np.vdot(a,wopt)  # a^H w =1
wopt=np.linalg.solve(G,a); wopt=wopt/np.vdot(a,wopt)
w=a/2; P=np.eye(2)-np.outer(a,a.conj())/2; mu=0.5
traj=[]
for t,xx in enumerate(X):
    y=np.vdot(w,xx)  # w^H x
    grad=xx*np.conj(y)  # d/dw* of |w^H x|^2 = x x^H w
    w=w-mu*P@grad
    traj.append(w.copy())
traj=np.array(traj)
print("wopt",wopt,"w lms end",traj[-2000:].mean(0))
def Dof(w): return abs(np.vdot(w,a))**2/np.real(np.vdot(w,gamma(x,k)@w))
def WNG(w): return abs(np.vdot(w,a))**2/np.real(np.vdot(w,w))
print("D opt",Dof(wopt),"WNG dB",10*np.log10(WNG(wopt)/1))
print("D lms",Dof(traj[-2000:].mean(0)))
lam=np.sort(np.linalg.eigvalsh(P@G@P))[1]
print("mode eig",lam,"tau snapshots",1/(mu*lam))
err=np.linalg.norm(traj-wopt,axis=1)
for t in [0,10,30,100,300,1000,3000]:
    print(t,err[t])
