"""Numbers in the paper, recomputed by the eighth referee: Lemma 4 and step (f2) in exact fractions, Examples 9 and 10,
Table 1, the limits for two bidders, the coefficients behind 13/17, and brute force over all allocations for the limit on roundings.
Standard library only."""
from math import *
from fractions import Fraction as F
from itertools import product,combinations,permutations
import random
# Lemma 4, Theorem 7 (f2), exact
random.seed(3); worst=9
for _ in range(20000):
    n=random.randint(2,7);D=random.randint(2,n);p=[F(random.randint(0,50)**random.choice([1,2]),1) for _ in range(n)];P=sum(p)
    if P==0: continue
    sc=F(random.randint(1,100),100)/P;p=[x*sc for x in p]
    if max(p)>1: continue
    P=sum(p);q=F(1)
    for x in p:q*=1-x
    worst=min(worst,(1-q)/P-(1-(1-F(1,D))**D)+4*sum(p[D:]))
print('f2 slack',float(worst))
for _ in range(40):
    n=random.randint(2,5);p=[F(random.randint(1,9),10*n) for _ in range(n)];P=sum(p);pr=F(0)
    for bits in product([0,1],repeat=n-1):
        A=[0]+[i+1 for i,b in enumerate(bits) if b];w=F(1)
        for i,b in enumerate(bits): w*=p[i+1] if b else 1-p[i+1]
        a=len(A); pr+=w*(1 if a==1 else (F(sum(p[l] for l in A if l))/(a-1)+F(sum(p[l] for l in range(n) if l not in A))/a)/P)
    q=F(1)
    for x in p:q*=1-x
    assert pr==(1-q)/P
# Example fee
best=max(((.75*(x-x*x/4)-x*(1-(1-x/2)**2*exp(-(1-x)))),x) for x in [i/1e5 for i in range(1,99999)]);print('fee example',best)
x=.259;W=x*(1-(1-x/2)**2*exp(-(1-x)));print(W/(x-x*x/4),W,.75*(x-x*x/4)-W)
print('ex avg',(1-exp(-1))/(1-exp(-2)),'FPA',1-76/49*log(19/16))
for n in (3,10,1000): print(n,(1-(1-2/n)**(n/2))/(1-(1-2/n)**n))
print('beta2',(1-exp(-2))/2,'M1',(1-3*exp(-2))/4)
for k in range(2,11): print(k,round(1/(k+1),5),round((1-exp(-k))/k,5),round(1-(k-1)*log(k/(k-1)),5), 'two',F(1,2)+F(1,2*comb(2*k,k)))
print('eps',.1**6/(2**68*2**14*10**5), (2+1)**1)
# two-sample lemma: exact grid of C, C'
def f(x): return 4*x/((1-x)*(9-4*x*(1-x)))
def phi(x): return f(x) if x<=F(1,2) else 1-f(1-x)
mn=9
for i in range(1,200):
    a=F(i,200)
    for j in range(1,200-i+1):
        c=F(j,200);ph=phi(a);ps=1-ph
        C=5*(1-c*ph)+4*(2-c*ph*(1-(1-a)*(1-c))+1-c);D=5*(1-a*ps)+4*(1+1-a*a*ps+(1-a)*(1-a*c*ps));mn=min(mn,C-13,D-13)
print('13/17 slack',mn)
# 1/2 example, exhaustive
b=0
for al in product([0,1],repeat=4):
    X={i+1 for i in range(4) if al[i]==0};Y={1,2,3,4}-X
    b=max(b,({1,2}<=X or {3,4}<=X)+({1,3}<=Y or {2,4}<=Y))
print('OPT of the half example',b)
# Prop cap: n=2,k=2,H=1..: brute force items=Z_2^2 x [H]
for n,k,H in((2,2,1),(2,2,2),(2,1,2),(2,3,2)):
    it=list(product(range(n),repeat=n));it=[(w,h) for w in it for h in range(H)];mu=len(it)//n
    o=0
    for al in product(range(n),repeat=len(it)):
        o=max(o,sum(max(F(comb(sum(1 for x,(w,h) in zip(al,it) if x==i and w[i]==c),k),comb(mu,k)) for c in range(n)) for i in range(n)))
    U=sum((1-F(1,n))**(k*r) for r in range(n))/n
    print('cap',n,k,H,'OPT',o,'<=',n*U);assert o<=n*U
