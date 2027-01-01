"""Share of the time rule, Proposition 14, written by the eighth referee without the authors' program.
k=2: interval arithmetic (mpmath.iv) for the eight cells. k=3..10: a certificate of its own in double precision, with an
allowance of 1e-10 for rounding errors; this part is not interval arithmetic. Needs numpy and mpmath."""
import numpy as np, math, sys
from mpmath import iv, mpf
iv.prec=80
from fractions import Fraction as F
I=lambda x: iv.mpf(x.numerator)/x.denominator
def G(a,N=2000):
    s=iv.mpf(0)
    for t in range(N-1):
        u=F(t+1,N);V=min(1-a,a*u);A=1-a*u-V;B=1-2*V
        s+=iv.exp(-2*I(F(t,N)))/N*((-iv.log(I(A))+iv.log(I(B))/2) if B>0 else iv.mpf(0))
    h=iv.mpf(1)/N; return s+iv.exp(-2*(1-h))*h*(1-iv.log(h))
M1=(1-3*iv.exp(-2))/4
c=[F(x,100) for x in(50,52,54,56,58,60,64,70,100)]
for a0,a1 in zip(c,c[1:]):
    v=I((1-a0)/a0)*G(a1); assert v.b<M1.a; print('k=2 cell',float(a0),float(a1),'%.5f'%float(v.b),'margin %.5f'%float((M1-v).a))
def psi(a,g,k):
    V=np.minimum(1-a,(k-1)*a*g); return -np.log(1-a*g-V)+(k-1)/k*np.log(1-k*V/(k-1))
def run(k,N=500):
    mid=(np.arange(N)+.5)/N; A=np.concatenate([np.linspace(1e-6,1/k,40),np.linspace(1/k,1,80)[1:-1]])[:,None]
    T=np.vstack([(1-A)/A*psi(A,mid[None,:],k)]); w=np.ones(len(T))/len(T);best=(-1,None)
    for it in range(1,3000):
        h=k*w@T; q=np.exp(-h); q[-2:]=0; q/=q.sum(); H=-np.sum(q[q>0]*np.log(q[q>0]*N)); M=T@q; v=math.exp(H-k*M.max())
        if v>best[0]: best=(v,q.copy())
        w=w*np.exp(3*k/math.sqrt(it)*(M-M.max())); w/=w.sum()
    q=best[1]; H=-np.sum(q[q>0]*np.log(q[q>0]*N))
    up=(np.arange(N)+1)/N; act=q>0; u=up[act]; qq=q[act]; m=u@qq   # a->0 : psi_a(u)/a -> u ; cell handled below
    # a<=1/k : Lambda <= (1-a0) psi_{a1}/a1  (psi_a/a nondecreasing); a>=1/k : <= (1-a0)/a0 psi_{a1}
    lo=np.linspace(0,1/k,1501); hi=np.linspace(1/k,1,12001); m=0
    for a0,a1 in zip(lo,lo[1:]): m=max(m,(1-a0)/a1*(psi(a1,u,k)@qq))
    for a0,a1 in zip(hi,hi[1:]): m=max(m,(1-a0)/a0*(psi(a1,u,k)@qq))
    return math.exp((H-1e-10)-k*(m+1e-10))-1e-10
pr={3:.3110,4:.2376,5:.1914,6:.1600,7:.1374,8:.1202,9:.1068,10:.0961}
for k,v in pr.items():
    c=run(k); print('k',k,'lower %.5f'%c,'printed',v,'limit %.5f'%((1-math.exp(-k))/k),c>=v,flush=True)
# direct value of the integral (upper bounds on beta_k) by scanning y=(a,..,a) and (a,b..b), to see what the rule truly gives
uu=(np.arange(20000)+.5)/20000
for k in(2,3,4,10):
    best=min((np.exp(-( j*(1-a)/a*psi(a,uu,k)+(k-j)*(1-b)/b*psi(b,uu,k))).mean(),round(a,3),round(b,3),j) for j in range(1,k+1) for a in np.linspace(.01,.99,50) for b in(1e-4,.5/k,1/k,min(.9,1.5/k)))
    print('scan k',k,best)
