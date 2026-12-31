import numpy as np
rng=np.random.default_rng(0)
print("== E1 conga line: DFT beams orthogonal; walk closes at other beams")
N=8
for k in range(N):
    for j in [0,3]:
        psi=2*np.pi*(j-k)/N
        end=np.sum(np.exp(1j*psi*np.arange(N)))
    pass
W=np.exp(-2j*np.pi*np.outer(range(N),range(N))/N)
print(" max |offdiag of W W^H|/N:", np.abs(W@W.conj().T/N-np.eye(N)).max())
print("== E1 green wave: fraction of greens vs speed")
d=200.0; T=60.0; g=0.5; n=10
v_design=12.5; tau=d/v_design % T   # 16 s offset
vs=np.linspace(2,40,3801)
frac=[]
for v in vs:
    t=np.arange(n)*d/v - np.arange(n)*tau
    ph=(t % T)/T
    frac.append(np.mean(ph<g))   # green window [0,gT) (car enters at phase 0 at light 0)
frac=np.array(frac)
full=vs[frac==1.0]
# group contiguous runs
runs=[]
if len(full):
    s=full[0];p=full[0]
    for x in full[1:]:
        if x-p>0.02: runs.append((s,p)); s=x
        p=x
    runs.append((s,p))
print(" speeds (m/s) hitting all", n, "greens:", [(round(a,2),round(b,2)) for a,b in runs])
print(" predicted grating speeds d/(tau+kT):", [round(d/(tau+k*T),2) for k in range(0,4)], " and d/(tau-kT) if >0")
print("== E1 stadium focused clap")
N=60000
# ellipse annulus stands 100x75 m semi-axes (inner 60x40)
u=rng.random(N); th=rng.random(N)*2*np.pi
r=np.sqrt(0.36+u*(1-0.36))
pos=np.c_[100*r*np.cos(th),75*r*np.sin(th)]
target=np.array([60.0,0.0]); other=np.array([-60.0,0.0])
c=343.0
dist_t=np.linalg.norm(pos-target,axis=1)
tclap=1.0-dist_t/c + rng.normal(0,0.020,N)  # 20 ms human jitter
for name,pt in [("target",target),("opposite seat",other),("centre",np.array([0,0.]))]:
    arr=tclap+np.linalg.norm(pos-pt,axis=1)/c
    h,_=np.histogram(arr,bins=np.arange(arr.min(),arr.max()+0.01,0.01))
    print(f" {name}: arrivals spread {arr.max()-arr.min():.2f}s, peak claps in a 10 ms bin {h.max()} of {N}")
print(" max travel time across bowl:", round(200/343,2),"s")
print("== E1 Mexican wave trace velocity")
v_wave=12.0
print(" wave 12 m/s vs sound 343 -> sin(theta)=c/v =",round(c/v_wave,1),"(>1: no beam, evanescent)")
print(" delay per 0.5 m seat for beam at 60 deg from row axis... v=c/cos? using sin from broadside: tau=d*sin/c =", round(0.5*np.sin(np.radians(30))/c*1e3,2),"ms at 30deg off broadside")
print("== E1 ears")
for f in [500,1000,2000,4000]:
    lam=c/f; print(f" f={f}: d/lambda={0.18/lam:.2f}  max ITD={0.18/c*1e6:.0f} us")
print("== E4 Langton")
S=400; g=np.zeros((S,S),bool); x=y=S//2; dx,dy=0,-1
hist=[]
xs=[];ys=[]
for step in range(12000):
    if g[y,x]: dx,dy=dy,-dx   # left
    else: dx,dy=-dy,dx        # right
    g[y,x]=~g[y,x]; x+=dx; y+=dy
    xs.append(x);ys.append(y)
xs=np.array(xs);ys=np.array(ys)
# detect highway onset: period 104 displacement (2,2)
onset=None
for s in range(0,11000):
    seg=slice(s,s+104*10+1)
    dX=xs[s+104:s+1040+104]-xs[s:s+1040]; dY=ys[s+104:s+1040+104]-ys[s:s+1040]
    if np.all(np.abs(dX)==2) and np.all(np.abs(dY)==2): onset=s;break
print(" highway onset ~ step",onset)
b=slice(0,onset)
print(" bounding box before highway:",xs[b].max()-xs[b].min()+1,"x",ys[b].max()-ys[b].min()+1)
print(" black cells at onset:", None)
print("== E5 stadium wave aliasing")
for wl in [6,2.5,1.2]:
    dphi=(2*np.pi/wl)%(2*np.pi)
    app=np.angle(np.exp(1j*dphi))
    print(f" wavelength {wl} seats: phase/seat {np.degrees(dphi):.0f} deg -> appears {np.degrees(app):.0f} deg/seat, apparent wavelength {2*np.pi/abs(app):.1f} seats, direction {'same' if app>0 else 'REVERSED'}")
print("== E5 birthday", 365%7, 366%7, "364->",364%7)
print("== E3 stadium cards sampling: winding count from boundary samples")
zs=np.array([0.3+0.2j,-0.5+0.1j,0.1-0.4j,0.6-0.3j,-0.2+0.5j]) # 5 zeros inside unit-ish square
f=lambda z: np.prod(z[:,None]-zs[None,:],axis=1)*np.exp(8j*z)  # extra fast phase (zero-free factor)
def boundary(n):
    s=np.linspace(0,1,n,endpoint=False)
    sides=[(-1-1j)+2*s,(1-1j)+2j*s,(1+1j)-2*s,(-1+1j)-2j*s]
    return np.concatenate(sides)
for n in [5,10,20,80]:
    z=boundary(n); w=f(z); dph=np.angle(np.roll(w,-1)/w)
    print(f" {4*n} seats on concourse: counted {np.sum(dph)/(2*np.pi):.2f} zeros (true 5)")
