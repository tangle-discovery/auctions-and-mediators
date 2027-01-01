"""Exact checks of two simultaneous first-price equilibria (known valuations, any tie rule).
A: two submodular bidders, 2x2 grid, ratio 3/4.  B: two XOS bidders, 392 items, ratio 1-(76/49)ln(19/16)."""
from fractions import Fraction as Fr
import itertools, math, random
random.seed(1)
# ---------- A. exhaustive over tie rules at bid 0, exact in the bid ----------
cells=[(r,c) for r in range(2) for c in range(2)]
v1=lambda T:len({c for r,c in T}); v2=lambda T:len({r for r,c in T})
def submod(v):
    P=[frozenset(s) for k in range(5) for s in itertools.combinations(cells,k)]
    return all(v(A)+v(B)>=v(A|B)+v(A&B) for A in P for B in P)
opt=max(v1([c for c,o in zip(cells,w) if o==0])+v2([c for c,o in zip(cells,w) if o==1]) for w in itertools.product((0,1),repeat=4))
print("A submodular:",submod(v1),submod(v2)," OPT =",opt)
F=lambda t: Fr(0) if t<=0 else (Fr(1) if t>=Fr(1,2) else t/(1-t))     # law of the positive bid
def util_col(b1,b2,tie0):
    """bidder 1 bids b1,b2 on the two cells of one column; rival bids (z,z), z=0 w.p.1/2 else z~F.
    tie0[k]: probability of winning cell k in a 0-0 tie, as extreme point 0/1. Exact."""
    lo,hi=sorted((b1,b2)); u=Fr(0)
    # rival at 0
    w=[ (b>0) or t for b,t in zip((b1,b2),tie0)]
    u+=Fr(1,2)*((1 if any(w) else 0)-sum(b for b,x in zip((b1,b2),w) if x))
    # rival positive, no atoms: wins cell k iff z<b_k
    u+=Fr(1,2)*(F(hi)*(1-hi)-F(lo)*lo)
    return u
best=Fr(-9)
for t in itertools.product((0,1),repeat=2):
    for i in range(0,121):
        for j in range(0,121): best=max(best,util_col(Fr(i,120),Fr(j,120),t))
    for _ in range(20000):
        best=max(best,util_col(Fr(random.randrange(10**6),10**6),Fr(random.randrange(10**6),10**6),t))
print("A best utility per column over all tie rules:",best,"; prescribed:",util_col(Fr(1,3),Fr(0),(0,0)),util_col(Fr(1,2),Fr(0),(1,1)))
# off-grid argument: for hi>0, u = (1-hi)/2 + F(hi)(1-hi)/2 - [lo-terms>=0] = 1/2 for hi<=1/2, 1-hi<1/2 above.
W=set()
for r in range(2):
    for c in range(2):
        for contested in (1,2):
            for t in (1,2,None):
                A={(r,1-c)};B={(1-r,c)}
                (A if contested==1 else B).add((r,c))
                if t==1:A.add((1-r,1-c))
                if t==2:B.add((1-r,1-c))
                W.add(v1(A)+v2(B))
print("A welfare in every realisation and tie outcome:",W," ratio",Fr(max(W),opt))
# ---------- B ----------
P=lambda s:{(s+k)%28 for k in range(9)}; Q=lambda s:{(s+k)%7 for k in range(3)}
PP=[P(s) for s in range(28)]; QQ=[Q(s) for s in range(28)]
# uncontested sets: value 112 for all rival indices, all own terms tie
ok=True
for s2 in range(28):
    freeA=[(r,c) for r in range(28) for c in range(7) if c not in QQ[s2]]
    freeB=[(r,c) for r in range(7) for c in range(28) if c not in PP[s2]]
    vals={len(freeA)}|{sum(r in PP[s] for r,c in freeA)+Fr(4,3)*sum(r in QQ[s] for r,c in freeB) for s in range(28)}
    ok&=(vals=={Fr(112)})
print("B free cells worth 112 in every term and state:",ok)
H=lambda t: Fr(4,7)+Fr(3,7)*min(Fr(1),4*t/(3*(1-t))) if t<Fr(3,7) else Fr(1)      # rival's bid law on A
L=lambda t: Fr(19,28)+Fr(9,28)*min(Fr(1),19*t/(3*(4-3*t))) if t<Fr(3,7) else Fr(1) # rival's bid law on B
mx=max(max((1-t)*H(t)-Fr(4,7),(Fr(4,3)-t)*L(t)-Fr(19,21)) for t in (Fr(i,7000) for i in range(1,10001)))
print("B largest per-cell gain bracket (must be 0):",mx)
print("B prescribed utility:",63*Fr(4,7)+84*Fr(19,21))
N=200000; tot=0
for k in range(N):
    t=(k+.5)/N*3/7; tot+=1-(4/7)/(1-t)*(19/21)/(4/3-t)
print("B ratio by quadrature:",224/392+tot/N*3/7," closed form:",1-76/49*math.log(19/16))
# B simulation with full XOS values and hill-climbing over arbitrary 392-vectors of bids
import numpy as np
rng=np.random.default_rng(2)
rA=np.repeat(np.arange(28),7);cA=np.tile(np.arange(7),28);rB=np.repeat(np.arange(7),28);cB=np.tile(np.arange(28),7)
TA=np.array([[r in PP[s] for r in rA] for s in range(28)],float); TB=np.array([[r in QQ[s] for r in rB] for s in range(28)],float)
S2A=np.array([[c in QQ[s] for c in cA] for s in range(28)],float); S2B=np.array([[c in PP[s] for c in cB] for s in range(28)],float)
# For given bids the outcome depends on the rival's level only through the interval between consecutive distinct own bids,
# so the expectation below is an exact finite sum (floating point only in the arithmetic).
cdfx=lambda t: np.clip(19*t/(3*(4-3*t)),0,1); cdfxp=lambda t: np.clip(4*t/(3*(1-t)),0,1)
def cells_of(b,cdf):
    c=np.unique(np.concatenate([[0.],np.minimum(b,3/7),[3/7]])); return (c[1:]+c[:-1])/2,np.diff(cdf(c))
def util(bA,bB):
    xa,wa=cells_of(bA,cdfxp); xb,wb=cells_of(bB,cdfx); u=0
    for s in range(28):
        WA=(bA[None]>S2A[s]*xa[:,None])|((S2A[s]==0)[None]); WB=(bB[None]>S2B[s]*xb[:,None])|((S2B[s]==0)[None])
        val=np.maximum(WA.sum(1)[:,None],((WA@TA.T)[:,None,:]+4/3*(WB@TB.T)[None,:,:]).max(2))
        u+=wa@val@wb-wa@(WA*bA).sum(1)-wb@(WB*bB).sum(1)
    return u/28
def bound(bA,bB):
    H=np.where(bA<3/7,4/7/(1-bA),1); L=np.where(bB<3/7,19/21/(4/3-bB),1)
    return 112+np.where(bA>0,(1-bA)*H-4/7,0).sum()+np.where(bB>0,(4/3-bB)*L-19/21,0).sum()
print("B exact utility of prescribed bids (must be 112):",[round(util(TA[s]*y,TB[s]*yp),9) for s,y,yp in ((5,.3,.2),(0,.01,.42),(20,3/7,.1))])
best=-9; slack=9
for trial in range(8):
    bA=rng.choice([0,.2,.4],196)*(rng.random()<.8); bB=rng.choice([0,.2,.4],196)*(rng.random()<.8); cur=util(bA,bB)
    for it in range(120):
        a,b=bA.copy(),bB.copy(); lev=rng.random()*.5*(rng.random()<.8)
        if rng.random()<.5: a[TA[rng.integers(28)]>0]=lev
        else: a[rng.random(196)<.2]=lev
        lev=rng.random()*.5*(rng.random()<.8)
        if rng.random()<.5: b[TB[rng.integers(28)]>0]=lev
        else: b[rng.random(196)<.2]=lev
        n=util(a,b); slack=min(slack,bound(a,b)-n)
        if n>cur: bA,bB,cur=a,b,n
    best=max(best,cur)
print("B best exact utility found by hill climbing (must be <=112):",best,"; smallest slack of the proven bound:",slack)
assert best<=112+1e-8 and slack>=-1e-8
