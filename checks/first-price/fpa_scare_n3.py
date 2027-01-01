"""The n=3 deviation that scored above the maximum: replay of fpa_simulate.py run(3,1,7,2,7) with the same seed, bid vector kept.
For every deviation with bids in [0,1], utility <= K*N + X in each draw, X = sum_j w*1[j won and contested] - beta_j*1[j won],
and E X = 0 exactly. So the sample mean of X shows how much of a score is sampling error."""
import numpy as np, time, sys
src=open(sys.argv[1]).read().split("def run(")[0]; exec(src)          # rng seed 7 and setup() exactly as in the original
n,ra,la,rb,lb,T=3,1,7,2,7,400; t0=time.time(); secs=float(sys.argv[2])
a,b,wa,wb,K,size,shape,draw,value=setup(n,ra,la,rb,lb)
samples=[[draw(k) for k in range(n)] for _ in range(T)]
price=np.array([[np.max([s[k][o] for k in range(1,n)],axis=0) for o in range(n)] for s in samples])      # T,o,7,7,7
for _ in range(12): draw(0)
for s in samples:
    for o in range(n): rng.integers(0,n,shape[o])
def U(bid,P):
    B=np.array(bid)[None]; won=(B>P)|((B==0)&(P==0))
    v1=wa*won[:,0].sum((1,2,3)); v2=sum((wa if o==0 else wb)*np.minimum(ra if o==0 else rb,won[:,o].sum(1)).sum((1,2)) for o in range(n))
    pay=(B*won).sum((1,2,3,4)); con=won&(P>0)
    X=wa*con[:,0].sum((1,2,3))+wb*con[:,1:].sum((1,2,3,4))-pay
    return (np.maximum(v1,v2)-pay)/size, X/size
def sh(o,v): z=[1]*n; z[0]=len(v); return np.broadcast_to(np.array(v).reshape(z),shape[o]).copy()
best=(-9,); cnt=0
while cnt<108 and time.time()-t0<secs:
    kind=cnt%4; cnt+=1
    if kind==0: bid=[rng.random()*(rng.random(shape[o])<rng.random()) for o in range(n)]
    elif kind==1: bid=[sh(o,rng.random()*np.ones(shape[o][0])*(o==0 or rng.random()<.5)) for o in range(n)]
    elif kind==2: bid=[sh(o,rng.random(shape[o][0])*(rng.random(shape[o][0])<rng.random())) for o in range(n)]
    else:
        d=draw(0); bid=[np.maximum(d[o],rng.random()*.3*(rng.random(shape[o])<.2)) for o in range(n)]
    u,X=U(bid,price)
    if u.mean()>best[0]: best=(u.mean(),cnt,kind,bid,u,X)
m,c,kind,bid,u,X=best
print(f"replay n=3 a=1/7 b=2/7: {cnt} deviations, best sample score {m:.4f} (number {c}, kind {kind}) against the maximum {K:.4f}")
print("   its bids, class by class:",[sorted(set(np.round(x,4).ravel().tolist()))[:4] for x in bid])
print(f"   sample mean of X on these 400 draws {X.mean():+.4f} (exact mean 0, se {X.std()/T**.5:.4f}); score minus X {m-X.mean():.4f}; largest u-(K+X) in any draw {np.max(u-K-X):.1e}")
