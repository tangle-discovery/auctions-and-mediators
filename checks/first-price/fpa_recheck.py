"""Re-test the best deviations on FRESH draws, and check the proof's inequality draw by draw (no sampling noise there)."""
import numpy as np, time, re, os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"fpa_simulate.py")).read()
exec(src.split("\nrun(")[0])
def recheck(n,ra,la,rb,lb,T1,T2,secs):
    a,b,wa,wb,K,size,shape,draw,value=setup(n,ra,la,rb,lb); t0=time.time()
    w=[wa if o==0 else wb for o in range(n)]
    G0=[(w[o]-1)/w[o] for o in range(n)]
    def prices(T): return [[np.max([d[o] for d in ds],axis=0) for o in range(n)] for ds in ([draw(k) for k in range(1,n)] for _ in range(T))]
    def G(o,x): x=np.minimum(x,1); return np.where(x>=0,(w[o]-1)/(w[o]-x),0)
    viol=-9
    def U(bid,pr):
        nonlocal viol; t=[]
        for P in pr:
            won=[(bid[o]>P[o])|((bid[o]==0)&(P[o]==0)) for o in range(n)]
            v=value(0,won); con=sum(w[o]*(won[o]&(P[o]>0)).sum() for o in range(n))
            viol=max(viol,(v-K*size-con)/size)                      # claimed <=0 in EVERY draw
            t.append(v-sum((bid[o]*won[o]).sum() for o in range(n)))
        return np.mean(t)/size, np.std(t)/size/len(t)**.5
    def exact_bound(bid):                                           # expectation of the bound, exact
        s=K*size
        for o in range(n):
            g=G(o,bid[o]); s+=np.where(bid[o]>0,w[o]*(g-G0[o])-bid[o]*g,0).sum()
        return s/size
    def sh(o,v): z=[1]*n; z[0]=len(v); return np.broadcast_to(np.array(v).reshape(z),shape[o]).copy()
    pr=prices(T1); cand=[]
    while time.time()-t0<secs:
        kind=len(cand)%4
        if kind==0: bid=[rng.random()*(rng.random(shape[o])<rng.random()) for o in range(n)]
        elif kind==1: bid=[sh(o,rng.random()*np.ones(shape[o][0])*(o==0 or rng.random()<.5)) for o in range(n)]
        elif kind==2: bid=[sh(o,rng.random(shape[o][0])*(rng.random(shape[o][0])<rng.random())) for o in range(n)]
        else: d=draw(0); bid=[np.maximum(d[o],rng.random()*.3*(rng.random(shape[o])<.2)) for o in range(n)]
        cand.append((*U(bid,pr),kind,bid))
    cand.sort(key=lambda c:-c[0]); fresh=prices(T2)
    print(f"n={n} a={ra}/{la} b={rb}/{lb}: K={K:.4f}, {len(cand)} deviations, inequality v<=KN+contested: largest violation {viol:.1e}")
    for m,s,k,bid in cand[:4]:
        f,fs=U(bid,fresh); print(f"   kind {k}: selected on {T1} draws {m:.4f} (se {s:.4f}); fresh {T2} draws {f:.4f} (se {fs:.4f}); exact upper bound {exact_bound(bid):.4f}")
import sys
recheck(*{"3":(3,1,7,2,7,200,1500,4),"4":(4,1,8,1,4,60,600,4),"2":(2,4,15,2,5,300,3000,3)}[sys.argv[1]])
