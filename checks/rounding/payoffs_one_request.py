"""The auction of Theorem 19 written from the text of the paper by the fourth referee. Exact rationals, standard library only.
6000 profiles of bids: range of payoffs, outside money, and which part of a bid affects what. Uses payoffs_main.py."""
from fractions import Fraction as F
import random, itertools
from payoffs_main import rup, rule
rng=random.Random(9); ce=lambda x:-((-x.numerator)//x.denominator)
def par(n,m,d):
    th=d/(8*n); om=d/(16*n*n*m); iv=ce(64*n**3*m/d); nu=F(1,iv); chi=nu*d*d/(2**12*n**3*m)
    return dict(n=n,m=m,s=1,d=d,th=th,pb=1-th/2,phi=th/4,tau=th/(32*n*m),om=om,L=om/4,nu=nu,chi=chi,K=iv*ce(2**34*n**9*m**7/d**5))
lo=hi=him=F(0);mon=F(-9);N=sep=0
for it in range(6000):
    n=rng.choice([2,2,3,4]);m=rng.choice([1,2,3]);d=rng.choice([F(1),F(1,3)]);P=par(n,m,d);K,tau,pb=P['K'],P['tau'],P['pb'];kap=[rng.randint(1,n) for _ in range(m)]
    num=lambda:F(rng.choice([0,0,K,K,K//9,rng.randrange(K+1)]),K)
    def new(): return dict(on=1,S=frozenset(j for j in range(m) if rng.random()<.6),A=[num() for _ in range(m)],G=[num() for _ in range(m)],p=[num()*pb for _ in range(m)])
    z0=[F(0)]*m; M=[new() if rng.random()<.9 else dict(on=0,S=frozenset(),A=z0,G=z0,p=z0) for _ in range(n)]
    if rng.random()<.5:
        for i in range(n):
            if M[i]['on'] and M[(i+1)%n]['on']: M[(i+1)%n]['G']=M[i]['A'][:]
    zeta=[[F(rng.randrange(int(K*P['nu'])),K) for _ in range(m)] for _ in range(n)]; seed=rng.random()
    v=[{c:F(rng.randrange(101),100)*bool(c) for r in range(m+1) for c in map(frozenset,itertools.combinations(range(m),r))} for _ in range(n)]
    def play(M):
        out=[F(0)]*n; fail=[0]*n
        for i in range(n):
            g=(i+1)%n
            if M[i]['on']:
                fail[i]=int(M[g]['on'] and any(abs(a-b)>P['chi'] for a,b in zip(M[i]['A'],M[g]['G'])))
                out[i]+=min(pb,sum(M[1 if i==0 else 0]['p'][j] for j in M[i]['S']))+P['phi']*fail[i]-P['th']/2
            if M[g]['on']: out[g]+=tau*sum((M[g]['G'][j]-(j in M[i]['S']))**2 for j in range(m))
        if M[1]['on']: out[1]+=tau*sum((a-b)**2 for a,b in zip(M[1]['p'],M[0]['p']))
        if M[0]['on']: out[0]-=tau*sum(M[0]['p'][j]*(M[1]['G'][j]+sum(j in M[l]['S'] for l in range(1,n))-kap[j])-P['L']*M[0]['p'][j]**2 for j in range(m))
        z=[[(1-P['om'])*rup(M[i]['A'][j],zeta[i][j],P['nu']) for j in range(m)] for i in range(n)]
        W=[set()]*n if any(sum(r[j] for r in z)>kap[j] for j in range(m)) else rule(z,[[M[i]['S']] for i in range(n)],kap,seed,P)
        return out,[v[i][frozenset(W[i])] if M[i]['on'] and not fail[i] else F(0) for i in range(n)]
    o,w=play(M); mon=max(mon,-sum(o)/d); N+=1
    for i in range(n):
        lo=min(lo,-o[i]); hi=max(hi,(1-o[i]-1)/d); him=max(him,1-P['th']-o[i]); assert M[i]['on'] or o[i]==0
    i=rng.randrange(n)
    if M[i]['on']:
        X=new()
        def U(k):
            Q=M[:];Q[i]=dict(M[i]);[Q[i].__setitem__(q,X[q]) for q in k]; a,b=play(Q); return a[i],b[i]
        b=U([])
        for k in ('G','p'): assert U([k])[1]==b[1]                     # never the own award
        for a,c in itertools.combinations(('S','A','G','p'),2):
            x,y,t=U([a]),U([c]),U([a,c]); assert t[0]-x[0]-y[0]+b[0]==0; sep+=1   # payments separate even between S and A
print('profiles',N,'lowest utility',float(lo),'largest gain above 1 after draw, / d',float(hi),'(claimed 1/30 =',1/30,') largest mean-over-draw',float(him),'outside money / d',float(mon),'separability',sep)
