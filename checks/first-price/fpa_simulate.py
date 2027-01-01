"""Independent simulation of the n-bidder instance: utility of the strategy, of deviations, welfare under two tie rules."""
import numpy as np, itertools, sys, time
rng=np.random.default_rng(7)
def setup(n,ra,la,rb,lb):
    a,b=ra/la,rb/lb; N=n-1
    wa=1/(1-(1-b)**N); wb=1/(1-(1-a)*(1-b)**(n-2))
    C=N*b*(wb-1)-(1-a)*(wa-1); M=N*wa-(n-2)*wb-1
    assert C>=-1e-12 and M>=0,(C,M)
    shape=[tuple(la if k==o else lb for k in range(n)) for o in range(n)]
    xs=np.linspace(0,1,20001); Gb=((wa-1)/(wa-xs))**(1/N); Ga=(wb-1)/(wb-xs)*Gb**(-(n-2))
    Hb=(Gb-1+b)/b; Ha=(Ga-1+a)/a
    assert np.all(np.diff(Ha)>-1e-12) and np.all(np.diff(Hb)>0)
    def draw(i):                      # bids of bidder i in every class, as arrays
        out=[]
        for o in range(n):
            r,l,H=(ra,la,Ha) if o==i else (rb,lb,Hb)
            pick=np.zeros(l); pick[rng.permutation(l)[:r]]=1
            sh=[1]*n; sh[i]=l
            out.append(np.broadcast_to((np.interp(rng.random(),H,xs)*pick).reshape(sh),shape[o]))
        return out
    def value(i,won):
        c1=wa*won[i].sum(); c2=0
        for o in range(n):
            r,w=(ra,wa) if o==i else (rb,wb)
            c2+=w*np.minimum(r,won[o].sum(axis=i)).sum()
        return max(c1,c2)
    K=a*(wa-1)+N*b*(wb-1); size=la*lb**N
    return a,b,wa,wb,K,size,shape,draw,value
def run(n,ra,la,rb,lb,T,secs):
    a,b,wa,wb,K,size,shape,draw,value=setup(n,ra,la,rb,lb)
    t0=time.time()
    samples=[[draw(k) for k in range(n)] for _ in range(T)]
    price=[[np.max([s[k][o] for k in range(1,n)],axis=0) for o in range(n)] for s in samples]   # facing bidder 0
    def U(bid,sam=None):                       # ties at 0 all won by the deviator (best case for him)
        t=[]
        for P in price:
            won=[(bid[o]>P[o])|((bid[o]==0)&(P[o]==0)) for o in range(n)]
            t.append(value(0,won)-sum((bid[o]*won[o]).sum() for o in range(n)))
        return np.mean(t)/size, np.std(t)/size/len(t)**.5
    own=[U([np.array(x) for x in draw(0)]) for _ in range(12)]
    wel=[[],[]]; opt=n*size*wa
    for s in samples:
        for tie in (0,1):
            tot=0; best=[np.max([s[k][o] for k in range(n)],axis=0) for o in range(n)]
            owner=[np.argmax([s[k][o] for k in range(n)],axis=0) for o in range(n)]
            for o in range(n):
                if tie: owner[o]=np.where(best[o]==0,rng.integers(0,n,best[o].shape),owner[o])
                else: owner[o]=np.where(best[o]==0,o,owner[o])
            wel[tie].append(sum(value(k,[owner[o]==k for o in range(n)]) for k in range(n))/opt)
    print(f"n={n} a={ra}/{la} b={rb}/{lb} items={n*size}: K={K:.4f}; strategy earns {np.mean([x[0] for x in own]):.4f} (se {own[0][1]:.4f}); welfare share {np.mean(wel[0]):.4f} / {np.mean(wel[1]):.4f} (two tie rules)")
    # deviations: hedges and hill climbing over product-form and item-wise bids
    best=-9; cnt=0
    def sh(o,v): z=[1]*n; z[0]=len(v); return np.broadcast_to(np.array(v).reshape(z),shape[o]).copy()
    while time.time()-t0<secs:
        kind=cnt%4; cnt+=1
        if kind==0: bid=[rng.random()*(rng.random(shape[o])<rng.random()) for o in range(n)]          # item-wise
        elif kind==1: bid=[sh(o,rng.random()*np.ones(shape[o][0])*(o==0 or rng.random()<.5)) for o in range(n)] # whole classes
        elif kind==2: bid=[sh(o,rng.random(shape[o][0])*(rng.random(shape[o][0])<rng.random())) for o in range(n)]
        else:
            d=draw(0); bid=[np.maximum(d[o],rng.random()*.3*(rng.random(shape[o])<.2)) for o in range(n)]  # strategy plus hedge
        best=max(best,U(bid)[0])
    print(f"   best of {cnt} deviations {best:.4f} against {K:.4f}")
run(3,1,7,2,7,400,14); run(3,1,8,2,7,400,10)
run(4,1,8,1,4,200,18)
