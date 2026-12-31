import numpy as np
p = np.poly1d([1,0,0,3,0,1])
def wsq(x0,y0,s,N=4000):
    t=np.linspace(0,1,N,endpoint=False)
    pts=np.concatenate([x0+s*t+1j*y0, x0+s+1j*(y0+s*t), x0+s*(1-t)+1j*(y0+s), x0+1j*(y0+s*(1-t))])
    w=p(pts); d=np.diff(np.unwrap(np.angle(np.append(w,w[0])))); return round(d.sum()/(2*np.pi),3)
x0=y0=-1.97; s=4
print("big",wsq(x0,y0,s))
h=s/2
for name,(a,b) in {"LL":(x0,y0),"LR":(x0+h,y0),"UL":(x0,y0+h),"UR":(x0+h,y0+h)}.items(): print(name,wsq(a,b,h))
# a tiny square at a root vs tiny empty square
z=-0.018+0.5748j; print("tiny at root",wsq(z.real-0.005,z.imag-0.005,0.01),"tiny empty",wsq(0.3,0.3,0.01))
