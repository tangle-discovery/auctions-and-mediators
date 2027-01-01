"""Exact test of the two-sample rounding with factor 13/17, m=3 items.
The inequality E v(T_i) >= (13/17) E v(S_i) is linear in v, so it is enough to test the 8 extreme rays of the cone of
monotone submodular functions on 3 items. The opponent's two samples are i.i.d. only item by item; across items they are
coupled arbitrarily (one common uniform variable, a random order of the 4 bit pairs per item)."""
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
B=17; b=13/17
bits=np.array([[s>>j&1 for j in range(3)] for s in range(8)])
cnt=lambda mask:np.array([bin(s&mask).count('1') for s in range(8)])
rays=[np.minimum(cnt(mk),1) for mk in range(1,8)]+[np.minimum(cnt(7),2)]
rays=np.array(rays,float)
f=lambda x:4*x/((1-x)*(9-4*x*(1-x)))
phi=lambda x: f(x) if x<=.5 else 1-f(1-x)
# all tuples (S,S',T,T',X)
G=np.indices((8,)*5).reshape(5,-1); S,S1,T,T1,X=G; C=lambda A:7^A
Y=(S&T)|(S1&C(T)); Z=(T&S1)|(T1&C(S1))
rows=[(5,S&C(T&X),T&C(S&C(X))),(4,S1,C(S1)),(4,C(T),T),(4,Y&C(Z&X),Z&C(Y&C(X)))]
assert all(((p&q)==0).all() for _,p,q in rows); print("allocations disjoint in all 8^5 cases")
gain1=sum(w*rays[:,p] for w,p,_ in rows)/B; gain2=sum(w*rays[:,q] for w,_,q in rows)/B   # rays x tuples
def opp(y):
    """joint law (8x8) of two samples, item bit pairs i.i.d. Bernoulli(y_j), arbitrary coupling across items"""
    cuts=[];
    for j in range(3):
        o=rng.permutation(4); pr=np.array([(y[j] if u&1 else 1-y[j])*(y[j] if u&2 else 1-y[j]) for u in range(4)])
        cuts.append((o,np.concatenate([[0],np.cumsum(pr[o])])))
    pts=np.unique(np.clip(np.concatenate([c for _,c in cuts]),0,1)); L=np.zeros((8,8))
    for lo,hi in zip(pts[:-1],pts[1:]):
        mid=(lo+hi)/2; t=t1=0
        for j,(o,c) in enumerate(cuts):
            u=o[min(3,np.searchsorted(c,mid)-1)]; t|=(u&1)<<j; t1|=(u>>1)<<j
        L[t,t1]+=hi-lo
    if rng.random()<.3:
        P=np.array([np.prod(np.where(bits[s],y,1-y)) for s in range(8)]); L=np.outer(P,P)
    return L
worst=[9,9]
def test(D,other_avg,who):
    y=D@bits; L=opp(other_avg)
    a=y if who==0 else other_avg
    ph=[phi(t) for t in a]; PX=np.array([np.prod([ph[j] if bits[s,j] else 1-ph[j] for j in range(3)]) for s in range(8)])
    pr=(D[S]*D[S1]*L[T,T1] if who==0 else L[S,S1]*D[T]*D[T1])*PX[X]
    num=(gain1 if who==0 else gain2)@pr; den=rays@D
    r=np.where(den>1e-9,num/np.maximum(den,1e-9),9); return r.min()
for k in range(700):
    who=k%2
    al=rng.choice([.1,.3,1]); D=rng.dirichlet(np.full(8,al)); 
    if rng.random()<.6:   # half-integral or structured laws
        D=np.zeros(8); 
        for s in rng.integers(0,8,size=rng.integers(1,4)): D[s]+=1
        D/=D.sum()
    y=D@bits; o=(1-y)*(1 if rng.random()<.7 else rng.random(3))
    worst[who]=min(worst[who],test(D,o,who))
print("smallest share found (bidder 1, bidder 2):",worst," 13/17 =",b)
assert min(worst)>=b-1e-9
# the two one-dimensional inequalities of the proof on a fine grid
g=np.linspace(0,1,2001)[1:-1]; m1=m2=9
for a in g:
    d=np.linspace(0,1-a,400); p=phi(a); q=1-p
    c1=5*(1-d*p)+4*(1+(1-d*p*(1-(1-a)*(1-d)))+(1-d)); c2=5*(1-a*q)+4*(1+(1-a*a*q)+(1-a)*(1-a*d*q))
    m1=min(m1,c1.min()/17*1); m2=min(m2,c2.min()/17)
print("min coefficient, bidder 1 / bidder 2:",m1,m2)
