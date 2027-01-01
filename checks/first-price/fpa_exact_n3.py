"""n=3, smallest instance of the family: a=b=1/2, three classes of 2x2x2 items (24 items), w=4/3, K*N=4. Exact arithmetic.
(1) Finite check that covers ALL bid vectors: in every state of the others and for every set D of contested items won,
    v(free u D) <= K*N + w|D|; and each item bid in (0,1] adds exactly 0 to the expectation of the right side minus payments.
(2) Exact best response by exhaustion over all bid vectors in {0,x,1}^24, for several x at which the bid law is rational."""
from fractions import Fraction as Q
import itertools, numpy as np, sys
from math import gcd
w=Q(4,3); C=Q(1); items=list(itertools.product((0,1),repeat=3)); lines=[[k for k,t in enumerate(items) if t[1:]==c] for c in itertools.product((0,1),repeat=2)]
assert 2*Q(1,2)*(w-1)>=Q(1,2)*(w-1) and 2*w-w>=1            # (C) and (M)
def jk(W): return len(W),sum(any(t in W for t in l) for l in lines)   # items won, lines met (unit: w)
# (1) per class: for each state (picks of bidders 2,3) and |D|: which (items,lines) can be reached
reach={}
for p2,p3 in itertools.product((0,1),repeat=2):
    free=[k for k,t in enumerate(items) if t[1]!=p2 and t[2]!=p3]; con=[k for k in range(8) if k not in free]
    assert len(free)==2
    for r in range(len(con)+1):
        for D in itertools.combinations(con,r): reach.setdefault(r,set()).add(jk(set(free)|set(D)))
bad=0;tight=0;cnt=0
for r1,r2,r3 in itertools.product(reach,repeat=3):
    for j,k1 in reach[r1]:
        for _,k2 in reach[r2]:
            for _,k3 in reach[r3]:
                cnt+=1; l=w*max(j,k1+k2+k3); R=4+w*(r1+r2+r3); bad+=l>R; tight+=l==R
print(f"exact n=3, 24 items: value <= K*N + w|D| in all {cnt} reachable cases, violations {bad}, equalities {tight}")
F=lambda x:(w-1)/(w-x)
assert all((w-x)*F(x)-(w-1)==0 for x in (Q(i,997) for i in range(1,998))) and w*F(0)==w-1
# (2) law of one opponent's bid on a picked item: G=2*Fb-1, Fb=1/k at x=(4-k^2)/3
def best(k):
    x=(4-k*k)/3; f=1/k; assert 0<x<1 and f*f==F(x)
    g=2*f-1                                   # P(bid<=x | picked)
    st=[(p2,p3,h2,h3,Q(1,4)*(g if h2==1 else 1-g)*(g if h3==1 else 1-g)) for p2,p3,h2,h3 in itertools.product((0,1),(0,1),(1,2),(1,2))]
    cls={}
    for lev in itertools.product((0,1,2),repeat=8):
        # orbit representative under swapping the two values of each coordinate and swapping bidders 2 and 3
        orb=[]
        for s in itertools.product((0,1),repeat=3):
            for sw in (0,1):
                orb.append(tuple(lev[(t[0]^s[0])*4+((t[2] if sw else t[1])^s[1])*2+((t[1] if sw else t[2])^s[2])] for t in items))
        if lev!=min(orb): continue
        pay=sum((x*F(x) if l==1 else Q(1)) for l in lev if l)
        law={}
        for p2,p3,h2,h3,pr in st:
            # rival level on item: max over the opponents that picked it; level 1 means in (0,x], 2 means in (x,1]
            W=[i for i,t in enumerate(items) if lev[i]>=max(h2 if t[1]==p2 else 0,h3 if t[2]==p3 else 0)]   # 0-0 ties go to the deviator
            q=jk(W); law[q]=law.get(q,0)+pr
        cls[lev]=(pay,law)
    L=list(cls.values()); den=1
    for pay,law in L:
        for v in [pay*Q(3,4)]+list(law.values()): den=den*v.denominator//gcd(den,v.denominator)
    # utility in units of w: E max(j,k1+k2+k3)-pay/w, integers after multiplying by den^3
    c=len(L); pay=np.array([int(p*Q(3,4)*den) for p,_ in L],dtype=np.int64)
    Pk=np.zeros((c,5),dtype=np.int64); G=np.zeros((c,9),dtype=np.int64)
    for i,(_,law) in enumerate(L):
        for (j,kk),pr in law.items():
            q=int(pr*den); Pk[i,kk]+=q
            for R in range(9): G[i,R]+=q*max(j,kk+R)
    assert den**3*12<2**62
    ii,jj=np.triu_indices(c); top=None;hits=0
    for s in range(0,len(ii),20000):
        A,B=Pk[ii[s:s+20000]],Pk[jj[s:s+20000]]; conv=np.zeros((len(A),9),dtype=np.int64)
        for u in range(5):
            for v in range(5): conv[:,u+v]+=A[:,u]*B[:,v]
        U=conv@G.T-(pay[ii[s:s+20000]]+pay[jj[s:s+20000]])[:,None]*den*den-pay[None]*den*den
        m=int(U.max()); 
        if top is None or m>top: top,hits=m,0
        if m==top: hits+=int((U==m).sum())
    return x,c,len(ii)*c,w*Q(top,den**3),hits
for k in [Q(z) for z in sys.argv[1:]]:
    x,c,N,val,h=best(k); print(f"   x={x}: exact maximum over all of {{0,x,1}}^24 = {val} (K*N = 4), reached by {h} of {N} classes of bid vectors up to symmetry",flush=True)
