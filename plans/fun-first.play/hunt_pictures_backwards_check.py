"""Truth checks for hunt_pictures_backwards.md (plain NumPy; run: python3 this_file).
The piston directivity numbers need scipy: see the note at the end."""

# ======================================================================
# 1. E1-E4: beams, Nim, football polynomial, Langton's ant
# ======================================================================
def section_1():
    import numpy as np
    from math import gcd
    print("== E1 DFT beams: crosstalk at beam centres")
    N=8; d=0.5  # wavelengths
    n=np.arange(N)
    s_k = (np.arange(N)-N//2)/(N*d)   # sin theta of beam k (wrap)
    W = np.exp(-2j*np.pi*np.outer(np.arange(N), n)/N)/N   # beam weights row k: steer to u=k/(N d)
    u = np.arange(N)/(N*d); u=np.where(u>1/(2*d), u-1/d, u)
    A = np.exp(2j*np.pi*d*np.outer(n,u))   # element n response toward u_j
    X = W@A  # [beam k, direction j]
    print(np.round(np.abs(X),6))
    print("== phones grating lobe free max f for spacing d:", [ (dd, 343/(2*dd)) for dd in (0.1,0.17,0.5)])
    print("timing for 1/10 period at 1kHz (ms):", 0.1)
    # mexican wave: required speed v>=c ; wave speed 20 seats/s at 0.5 m/seat
    print("Mexican wave speed m/s:", 20*0.5, " needed:",343, " seats/s needed at 0.5 m:",343/0.5)
    # human jitter coherence
    for sig in (0.005,0.01,0.03):
        # coherent gain factor exp(-(2 pi f sig)^2/2) = 0.5 -> f
        f = np.sqrt(2*np.log(2))/(2*np.pi*sig)
        print("jitter",sig,"s -> coherence halves at f=%.1f Hz"%f)
    # stadium broadside beamwidth
    L=100; f=500; lam=343/f; print("lambda",lam,"beamwidth deg ~", np.degrees(lam/L))

    print("== E2 Nim: surface a^b^c=0 hits each axis line once; from any N-position a line hits below")
    M=32
    ok_once=True; ok_below=True
    for a in range(M):
      for b in range(M):
        c=a^b
        # line in c: exactly one
      for b in range(M):
        for c in range(M):
          if a^b^c:
            moves=[(x,b,c) for x in range(a) if x^b^c==0]+[(a,y,c) for y in range(b) if a^y^c==0]+[(a,b,z) for z in range(c) if a^b^z==0]
            if not moves: ok_below=False
            if len(moves)>3: print("more",a,b,c)
    print("below exists for all winning:",ok_below)
    cnt=[0,0,0,0]
    for a in range(M):
      for b in range(M):
        for c in range(M):
          if a^b^c:
            k=sum([ (a^b^c)^a < a, (a^b^c)^b < b, (a^b^c)^c < c]); cnt[k]+=1
    print("number of winning moves dist (0..3):",cnt, " total N:",sum(cnt))
    # crowd size
    print("1000 piles of up to 1e6: people =",1000*20, "  positions ~ 10^%d"%(1000*6))

    print("== E3 phase = sum of pointing angles; 22 players")
    rng=np.random.default_rng(1)
    Z = rng.uniform(0,105,22)+1j*rng.uniform(0,68,22)
    # touchline loop
    t=np.linspace(0,1,40001)
    def rect(t):
        per=2*(105+68); s=t*per
        out=np.empty_like(s,dtype=complex)
        for i,x in enumerate(s):
            if x<105: out[i]=x
            elif x<173: out[i]=105+1j*(x-105)
            elif x<278: out[i]=105-(x-173)+68j
            else: out[i]=1j*(68-(x-278))
        return out
    C=rect(t)
    f = np.prod(C[:,None]-Z[None,:],axis=1)
    w = np.sum(np.diff(np.unwrap(np.angle(f))))/(2*np.pi)
    w2 = np.sum([np.sum(np.diff(np.unwrap(np.angle(C-z))))/(2*np.pi) for z in Z])
    print("winding of product %.4f, sum of pointing turns %.4f"%(w,w2))
    Z2=Z.copy(); Z2[0]=120+30j  # sent off
    f2 = np.prod(C[:,None]-Z2[None,:],axis=1)
    print("after red card:", np.sum(np.diff(np.unwrap(np.angle(f2))))/(2*np.pi))
    print("degree 22 polynomial value magnitude range at touchline (log10):", np.log10(np.abs(f)).min(), np.log10(np.abs(f)).max())

    print("== E4 Langton's ant")
    G=np.zeros((400,400),np.uint8); x=y=200; dx,dy=0,-1
    pos=[]
    for step in range(15000):
        if G[y,x]==0: dx,dy=-dy,dx   # turn right (screen coords)
        else: dx,dy=dy,-dx
        G[y,x]^=1; x+=dx; y+=dy; pos.append((x,y))
    pos=np.array(pos)
    # highway detection: displacement over 104 steps constant thereafter
    disp = pos[104:]-pos[:-104]
    same = np.all(disp==disp[-1],axis=1)
    # find first index from which all same
    idx = len(same)-np.argmin(same[::-1]) if not same.all() else 0
    print("highway (period 104 displacement",disp[-1],") locked from step ~",idx)
    p=pos[:idx]; print("bounding box before highway:", p[:,0].ptp() if hasattr(p[:,0],'ptp') else np.ptp(p[:,0]), np.ptp(p[:,1]))
    print("black cells at onset:", None)
    print("human 2 s/step hours:", idx*2/3600)

# ======================================================================
# 2. E5 and toys: rolling shutter, wagon wheel, Spirograph, shuffles, Rubik, Steiner
# ======================================================================
def section_2():
    import numpy as np
    from math import gcd
    print("== E5 rolling shutter guitar")
    rows=1080; fps=30; readout=1/30  # full-frame readout time
    rowrate=rows/readout
    for name,f in [("low E",82.41),("A",110),("high E",329.6)]:
        print(name, "rows per wave %.0f, waves across frame %.2f"%(rowrate/f, rows/(rowrate/f)))
    # apparent wagon wheel: 5-spoke wheel at speed s rps filmed at 24 fps: apparent spoke rate
    def apparent(f,fs): return (f+fs/2)%fs - fs/2
    for s in [4.6,4.8,5.0]:
        print("wheel 5 spokes at %.1f rps -> spoke freq %.1f Hz -> apparent %.2f Hz"%(s,5*s,apparent(5*s,24)))
    # rolling shutter propeller: count blades seen
    def prop(blades, rps, readout, N=400):
        yy,xx=np.mgrid[-1:1:N*1j,-1:1:N*1j]
        t = (yy+1)/2*readout
        ang = np.arctan2(yy,xx) - 2*np.pi*rps*t
        r=np.hypot(xx,yy)
        img = (np.cos(blades*ang)>0.97)&(r<1)&(r>0.1)
        # count connected components cheaply via labeling
        from collections import deque
        lab=np.zeros_like(img,int); k=0
        for i in range(N):
            for j in range(N):
                if img[i,j] and not lab[i,j]:
                    k+=1; q=deque([(i,j)]); lab[i,j]=k
                    while q:
                        a,b=q.popleft()
                        for da,db in ((1,0),(-1,0),(0,1),(0,-1)):
                            c,d=a+da,b+db
                            if 0<=c<N and 0<=d<N and img[c,d] and not lab[c,d]:
                                lab[c,d]=k; q.append((c,d))
        return k
    print("propeller pieces 3 blades, 0 rps:",prop(3,0,1/30)," 20 rps:",prop(3,20,1/30))

    print("== Spirograph petals")
    for R,r in [(96,84),(96,95),(96,52),(105,63)]:
        g=gcd(R,r); print(R,r,"petals",R//g,"trips",r//g)
    print("double generation (hypocycloid R=5, r=2 vs r=3):")
    t=np.linspace(0,2*np.pi*6,20000)
    def hypo(R,r,d,t): return (R-r)*np.exp(1j*t)+d*np.exp(-1j*(R-r)/r*t)
    A=hypo(5,2,2,np.linspace(0,4*np.pi,4000))
    B=hypo(5,3,3,np.linspace(0,6*np.pi,4000))
    dist = np.abs(A[:,None]-B[None,::4]).min(axis=1).max()
    print(" (coarse sampling, see the refined check below) max dist A to B: %.4f"%dist)
    # trochoid double generation: (R,r,d) vs (R, R-r, d') : curve = a e^{it} + b e^{-i m t}; swap roles of two phasors
    # hypotrochoid: (R-r) e^{it} + d e^{-i(R-r)/r t}. Other: (R-r') e^{is}+d' e^{-i(R-r')/r' s} with r'=R-r: r e^{is} + d' e^{-i r/(R-r) s}
    # set s = -(R-r)/r t : second = r e^{-i (R-r)/r t} + d' e^{i t}. Equal if d'=R-r and r=d -> pen at rim only (d=r).
    print(" trochoid: double generation only when pen is on the rim (d=r) - pen inside gives a scaled match? check scale")
    R,r,d=5,2,1.2
    A=hypo(R,r,d,np.linspace(0,4*np.pi,4000))
    # want r' with  (R'-r') = k d , d' = k (R-r)  and ratio (R'-r')/r' = r/(R-r) -> r' = (R'-r')(R-r)/r
    k=1.0
    Rp_minus_rp = d; rp = d*(R-r)/r; Rp = Rp_minus_rp+rp; dp=(R-r)
    B=hypo(Rp,rp,dp,np.linspace(0,2*np.pi*rp*2,8000))
    print(" scaled partner ring %.3f wheel %.3f pen %.3f, max dist %.4f"%(Rp,rp,dp,np.abs(A[:,None]-B[None,::2]).min(axis=1).max()))

    print("== Shuffles")
    def out_sh(n): p=np.arange(n); h=n//2; d=np.empty(n,int); d[0::2]=p[:h]; d[1::2]=p[h:]; return d
    def in_sh(n): p=np.arange(n); h=n//2; d=np.empty(n,int); d[0::2]=p[h:]; d[1::2]=p[:h]; return d
    def order(perm):
        x=np.arange(len(perm)); k=0
        while True:
            x=x[perm]; k+=1
            if (x==np.arange(len(perm))).all(): return k
    print("out-shuffle order 52:",order(out_sh(52)),"in-shuffle order:",order(in_sh(52)))
    # binary trick: move top card (index 0) to position p using in=1,out=0 bits of p
    ok=True
    for p in range(52):
        deck=np.arange(52)
        bits=bin(p)[2:] if p>0 else ""
        for b in bits:
            deck = deck[in_sh(52)] if b=="1" else deck[out_sh(52)]
        if np.where(deck==0)[0][0]!=p: ok=False
    print("binary in/out trick moves top card to any position 0..51:",ok)

    print("== Rubik order")
    # sticker model: points with one coord +-3 and others in {-2,0,2}
    pts=[]
    for ax in range(3):
        for s in (-3,3):
            for a in (-2,0,2):
                for b in (-2,0,2):
                    p=[0,0,0]; o=[i for i in range(3) if i!=ax]; p[ax]=s; p[o[0]]=a; p[o[1]]=b; pts.append(tuple(p))
    pts=np.array(pts); idx={tuple(p):i for i,p in enumerate(pts)}
    def move(axis, sign):
        # quarter turn clockwise looking at face (axis,sign)
        perm=np.arange(len(pts))
        for i,p in enumerate(pts):
            if p[axis]*sign>=2:
                q=p.copy(); a,b=[j for j in range(3) if j!=axis]
                # rotate (a,b) -> (b,-a) * sign orientation
                if sign>0: q[a],q[b]=p[b],-p[a]
                else: q[a],q[b]=-p[b],p[a]
                perm[idx[tuple(q)]]=i
        return perm
    R=move(0,1); U=move(2,1)
    def compose(*ps):
        x=np.arange(len(pts))
        for p in ps: x=x[p]
        return x
    def inv(p): q=np.empty_like(p); q[p]=np.arange(len(p)); return q
    print("order R:",order(R),"RU:",order(compose(R,U)),"RU':",order(compose(R,inv(U))),"R U R' U':",order(compose(R,U,inv(R),inv(U))))
    print("positions per person:",43252003274489856000/8.1e9)

    print("== Steiner square")
    print("spanning tree 3, X 2.828, Steiner %.4f"%(1+np.sqrt(3)))

# ======================================================================
# 3. Toys: double generation, Newton's cradle, dragon curve, wobbly table
# ======================================================================
def section_3():
    import numpy as np
    def hypo(R,r,d,t): return (R-r)*np.exp(1j*t)+d*np.exp(-1j*(R-r)/r*t)
    A=hypo(5,2,2,np.linspace(0,4*np.pi,20000)); B=hypo(5,3,3,np.linspace(0,6*np.pi,20000))
    print("hypocycloid double generation max gap: %.5f"%np.abs(A[::10,None]-B[None,:]).min(axis=1).max())

    print("== Newton's cradle 5 balls: one-sided linear vs Hertz contact")
    def cradle(p, nb=5, v0=1.0, T=0.05):
        x=np.arange(nb)*1.0; v=np.zeros(nb); v[0]=v0; x[0]-=1e-3
        dt=1e-6; kk=1e5 if p==1 else 1e6
        for _ in range(int(T/dt)):
            ov=np.maximum(0,-(np.diff(x)-1.0))
            f=kk*ov**p
            a=np.zeros(nb); a[:-1]-=f; a[1:]+=f
            v+=a*dt; x+=v*dt
        return v
    print(" linear springs, final velocities:",np.round(cradle(1),3))
    print(" Hertz 3/2,     final velocities:",np.round(cradle(1.5),3))

    print("== Dragon curve: fold strip n times, open to 90 deg")
    n=14
    seq=[]
    for _ in range(n):
        seq = seq+[1]+[-s for s in seq[::-1]]
    d=0; p=(0,0); edges=set(); rep=False; pts={p}
    dirs=[(1,0),(0,1),(-1,0),(0,-1)]
    cur=(0,0)
    for i in range(len(seq)+1):
        nx=(cur[0]+dirs[d][0],cur[1]+dirs[d][1]); e=frozenset([cur,nx])
        if e in edges: rep=True
        edges.add(e); cur=nx
        if i<len(seq): d=(d+seq[i])%4
    print(" segments",len(edges)," any edge repeated:",rep, "  2^42 folds *0.1mm =", 2**42*1e-4/1000,"km")

    print("== Wobbly table: f(theta)=h1+h3-h2-h4 on a random smooth floor")
    rng=np.random.default_rng(3)
    K=rng.normal(size=(6,6)); ph=rng.uniform(0,2*np.pi,(6,6))
    def F(x,y):
        s=0
        for a in range(6):
            for b in range(6):
                s+=K[a,b]*np.cos(0.6*a*x+0.6*b*y+ph[a,b])/(1+a+b)**2
        return 0.05*s
    th=np.linspace(0,np.pi/2,2001); h=[]
    for t in th:
        c=[0.5*np.exp(1j*(t+q*np.pi/2)) for q in range(4)]
        hh=[F(z.real,z.imag) for z in c]; h.append(hh[0]+hh[2]-hh[1]-hh[3])
    h=np.array(h); print(" f(0)=%.4f f(90deg)=%.4f sign change -> zero at %.1f deg"%(h[0],h[-1],np.degrees(th[np.argmax(np.sign(h)!=np.sign(h[0]))])))
    # coplanarity check: square corners heights coplanar iff h1+h3=h2+h4
    P=np.array([[1,0],[0,1],[-1,0],[0,-1]],float)
    hs=P@np.array([0.3,-0.2])+0.7; print(" plane heights h1+h3-h2-h4:",hs[0]+hs[2]-hs[1]-hs[3])

# ======================================================================
# 4. Slinky drop (ideal zero-rest-length chain)
# ======================================================================
def section_4():
    import numpy as np
    g=9.81
    for n,coll in [(60,False),(200,False)]:
        m=1.0/n; k=n*30.0
        ext=np.array([(n-1-i)*m*g/k for i in range(n-1)])
        x=np.concatenate([[0],np.cumsum(ext)]); v=np.zeros(n)
        dt=0.2*np.sqrt(m/k)/ (np.sqrt(50) if coll else 1); t=0; x0=x[-1]; rec={}
        marks=[0.05,0.1,0.15,0.17,0.18,0.19,0.2,0.22]
        while t<0.23:
            s=np.diff(x)
            f=np.where((s>0)|(not coll), k*s, 50*k*s)
            F=m*g*np.ones(n); F[:-1]+=f; F[1:]-=f
            v+=F/m*dt; x+=v*dt; t+=dt
            for mk in marks:
                if mk not in rec and t>=mk: rec[mk]=x[-1]-x0
        print(n,"coll" if coll else "linear", {k:round(v,5) for k,v in rec.items()}, "hang length %.3f"%x0)

# ======================================================================
# 5. Ant seed wall and the party floor map
# ======================================================================
def section_5():
    import numpy as np
    rng=np.random.default_rng(0)
    def ant(init, cap=60000):
        G=np.zeros((800,800),np.uint8); G[398:402,398:402]=init
        x=y=400; dx,dy=0,-1; P=np.zeros((cap,2),int)
        for s in range(cap):
            if G[y,x]==0: dx,dy=-dy,dx
            else: dx,dy=dy,-dx
            G[y,x]^=1; x+=dx; y+=dy; P[s]=(x,y)
            if s>2000 and s%1000==0:
                d=P[s-1500+104:s+1]-P[s-1500:s+1-104]
                if np.all(d==d[-1]) and np.abs(d[-1]).sum()==4:
                    # back off to find onset
                    dd=P[104:s+1]-P[:s+1-104]; same=np.all(dd==d[-1],axis=1)
                    return len(same)-np.argmin(same[::-1])
        return None
    on=[ant(rng.integers(0,2,(4,4))) for _ in range(120)]
    ok=[o for o in on if o is not None]
    print("random 4x4 seeds: highway found in",len(ok),"of",len(on),"; onset min/median/max", min(ok), int(np.median(ok)), max(ok))

    # E1 room floor plan: 8 speakers 0.5 lambda spaced at 1 kHz (d=0.17 m), room 6x6 m in front; fraction of floor where best song is >=10 dB above the rest
    c=343; f=1000; lam=c/f; d=lam/2; N=8
    xs=(np.arange(N)-3.5)*d
    X,Y=np.meshgrid(np.linspace(-3,3,301),np.linspace(0.5,6,276))
    r=np.hypot(X[...,None]-xs,Y[...,None]); Hn=np.exp(-2j*np.pi*r/lam)/r
    W=np.exp(2j*np.pi*np.outer(np.arange(N),np.arange(N))/N)  # beam k weights
    P=np.abs(Hn@W.T)**2   # power of each song at each point
    best=P.max(-1); rest=P.sum(-1)-best
    sir=10*np.log10(best/rest)
    print("8-speaker table, 1 kHz: floor fraction with one song >=10 dB above all others: %.2f; >=20 dB: %.2f"%((sir>=10).mean(),(sir>=20).mean()))

# Piston (needs scipy): Q = (ka)^2 / (1 - J1(2ka)/(ka)), baffled circular piston.

if __name__ == '__main__':
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
