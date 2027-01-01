"""The auction of Theorem 2 written from the text of the paper by the fourth referee. Exact rationals, standard library only.
6000 profiles of bids: extreme utilities, outside money, and the list (C1)-(C5) by changing one part of a bid."""
from fractions import Fraction as F
import random, itertools
from math import ceil
def ce(x): return -((-x.numerator)//x.denominator)
def params(n,m,s,d):
    iv=ce(128*s*n**3*m/d); nu=F(1,iv); chi=nu*d/(2**12*n*n*m)
    return dict(n=n,m=m,s=s,rho=F(5,4),phi=F(1,4),lam=d/(16*n*m),om=d/(32*s*n*n*m),tau=d/(2**7*n*n*m),gam=d/(4*n),nu=nu,chi=chi,K=iv*ce(2**11*n*m/(d*chi)),d=d)
def psi(h,a,S,m,s):
    tot=sum(h[j][tuple(int(j in S[t]) for t in range(s))] for j in range(m)); mean=F(0)
    for j in range(m):
        for c in itertools.product((0,1),repeat=s):
            w=F(1)
            for x in c: w*=a[j] if x else 1-a[j]
            mean+=w*h[j][c]
    return max(F(-1),min(F(1),tot)-mean)
def rup(x,z,nu):                      # smallest element of z+nu Z larger than x
    q=(x-z)/nu; return z+nu*(q.numerator//q.denominator+1)
def blank(P):
    m,s=P['m'],P['s']; z=[F(0)]*m
    return dict(on=0,R=frozenset(),S=[frozenset()]*s,A=z[:],G=z[:],h=[{c:F(0) for c in itertools.product((0,1),repeat=s)} for _ in range(m)],p=z[:])
# msg[i]: own R,S,A;  G,h = about the PREVIOUS bidder;  p = prices (bidder 0) or pi (bidder 1)
def pay(P,M,kap):
    """net payment of every bidder (positive = pays); fails list"""
    n,m,s=P['n'],P['m'],P['s']; out=[F(0)]*n; fail=[0]*n
    for i in range(n):
        g=(i+1)%n; a,b=M[i],M[g]
        if a['on'] and b['on']: fail[i]=int(any(abs(a['A'][j]-b['G'][j])>P['chi'] for j in range(m)))
        if a['on']:
            pr=M[1]['p'] if i==0 else M[0]['p']
            out[i]+=P['lam']/n*sum(pr[j] for j in a['R'])-P['gam']
        if b['on']: out[g]+=P['tau']*sum((b['G'][j]-(j in a['R']))**2 for j in range(m))
        if a['on'] and b['on']:
            x=psi(b['h'],a['A'],a['S'],m,s); out[g]-=P['rho']*x
            out[i]+=P['phi']+P['rho']*max(x,0) if fail[i] else P['rho']*x
    if M[1]['on']: out[1]+=P['tau']*sum((M[1]['p'][j]-M[0]['p'][j])**2 for j in range(m))
    if M[0]['on']: out[0]-=P['tau']*sum(M[0]['p'][j]*(M[1]['G'][j]+sum(j in M[l]['R'] for l in range(1,n))-kap[j]) for j in range(m))
    return out,fail
def rule(z,S,kap,seed,P):
    """a deliberately erratic deterministic rule: depends on all digits of the table"""
    rng=random.Random(hash((tuple(map(tuple,z)),tuple(map(tuple,S)),seed))); n=P['n']
    W=[set() for _ in range(n)]
    for j in range(P['m']):
        for i in rng.sample(range(n),rng.randint(0,kap[j])): W[i].add(j)
    return W
def draw(P,M,kap,rng):
    n,m=P['n'],P['m']
    return dict(t=rng.randrange(n),zeta=[[F(rng.randrange(int(P['K']*P['nu'])),P['K']) for _ in range(m)] for _ in range(n)],c=rng.random())
def award(P,M,kap,D,test,fail):
    n,m=P['n'],P['m']
    if test: return [set(M[i]['R']) if i==D['t'] else set() for i in range(n)]
    z=[[(1-P['om'])*rup(M[i]['A'][j],D['zeta'][i][j],P['nu']) for j in range(m)] for i in range(n)]
    assert all(0<x<1 for r in z for x in r)
    if any(sum(z[i][j] for i in range(n))>kap[j] for j in range(m)): return [set()]*n
    W=rule(z,[[frozenset(x) for x in M[i]['S']] for i in range(n)],kap,D['c'],P)
    return [W[i] if M[i]['on'] and M[(i+1)%n]['on'] and not fail[i] else set() for i in range(n)]
def rnd(P,rng,ext):
    m,s,K=P['m'],P['s'],P['K']; M=blank(P)
    if rng.random()<.12: return M
    num=lambda top=1:F(rng.choice([0,top*K,rng.randrange(top*K+1),K//50,K//50+rng.choice([0,1,int(P['chi']*K),int(P['chi']*K)+1])]),K) if ext else F(rng.randrange(top*K+1),K)
    M.update(on=1,R=frozenset(j for j in range(m) if rng.random()<.5),S=[frozenset(j for j in range(m) if rng.random()<.5) for _ in range(s)],
      A=[num() for _ in range(m)],G=[num() for _ in range(m)],p=[num(2) for _ in range(m)],h=[{c:num() for c in itertools.product((0,1),repeat=s)} for _ in range(m)])
    return M
if __name__=='__main__':
    rng=random.Random(4); lo=hi=F(0); mon=F(-9); sep=0; fails=0; passes=0; outp=0
    for it in range(6000):
        n=rng.choice([2,2,2,3,4]); m=rng.choice([1,2,3]); s=rng.choice([1,2]); d=rng.choice([F(1),F(1,3)])
        P=params(n,m,s,d); kap=[rng.randint(1,n) for _ in range(m)]
        M=[rnd(P,rng,1) for _ in range(n)]
        if rng.random()<.5:                       # make some people pass
            for i in range(n):
                if M[i]['on'] and M[(i+1)%n]['on']: M[(i+1)%n]['G']=M[i]['A'][:]
        v=[{frozenset(c):F(rng.randrange(101),100)*(len(c)>0) for r in range(m+1) for c in itertools.combinations(range(m),r)} for _ in range(n)]
        D=draw(P,M,kap,rng); pm,fl=pay(P,M,kap); fails+=sum(fl); mon=max(mon,-sum(pm)/d)
        for i in range(n):
            if M[i]['on'] and M[(i+1)%n]['on'] and not fl[i]: passes+=1
            if not M[i]['on']: assert pm[i]==0; outp+=1
        for test in (0,1):
            W=award(P,M,kap,D,test,fl)
            assert all(sum(j in W[i] for i in range(n))<=kap[j] for j in range(m))
            for i in range(n):
                u=v[i][frozenset(W[i])]-pm[i]; lo=min(lo,u); hi=max(hi,u)
                lo=min(lo,-pm[i]); hi=max(hi,1-pm[i])  # any valuation
        # separability: u_i(change X and Y) - u_i(X) - u_i(Y) + u_i(none) = 0 for parts X,Y from different blocks, for every fixed draw
        i=rng.randrange(n)
        if not M[i]['on']: continue
        N=rnd(P,rng,1)
        while not N['on']: N=rnd(P,rng,1)
        blocks=[['R'],['S','A'],['G'],['h'],['p']]
        def U(keys):
            MM=M[:]; MM[i]=dict(M[i]); 
            for k in keys: MM[i][k]=N[k]
            q,f=pay(P,MM,kap); r=[]
            for test in (0,1): r.append(v[i][frozenset(award(P,MM,kap,D,test,f)[i])]-q[i])
            return r,q[i],f
        base=U([])
        for X,Y in itertools.combinations(blocks,2):
            a,b,c=U(X),U(Y),U(X+Y)
            assert all(c[0][t]-a[0][t]-b[0][t]+base[0][t]==0 for t in (0,1)),(X,Y); sep+=1
        # (C3),(C4),(C5): G,h,p never change the author's own award
        for X in (['G'],['h'],['p']):
            a=U(X); assert all(a[0][t]+a[1]==base[0][t]+base[1] for t in (0,1))
        # C3 exact: G changes the author's payment only by his fine
        pv=(i-1)%n; f=lambda G:P['tau']*sum((G[j]-(j in M[pv]['R']))**2 for j in range(m))
        assert U(['G'])[1]-base[1]==f(N['G'])-f(M[i]['G'])
    print('utility range seen (any valuation)',float(lo),float(hi),'| max outside money / d',float(mon),'| separability checks',sep,'| fails',fails,'passes',passes,'stay-outs',outp)
