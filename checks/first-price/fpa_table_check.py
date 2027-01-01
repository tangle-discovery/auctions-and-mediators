"""Recheck of Table 1 of the paper: conditions in exact fractions, J from below by left Riemann sums, 20000 cells, integer arithmetic rounded down."""
from fractions import Fraction as Q
def iroot(x,k):
    if x<2: return x
    r=1<<(-(-x.bit_length()//k))
    while True:
        s=((k-1)*r+x//r**(k-1))//k
        if s>=r: return r
        r=s
S=10**15; M=20000
for n,a,b,claim in ((2,Q(9,28),Q(3,7),Q(7335,10**4)),(3,Q(1,7),Q(2,7),Q(6841,10**4)),(4,Q(1,16),Q(3,14),Q(6576,10**4)),(5,Q(1,15),Q(2,11),Q(6514,10**4))):
    u=(1-b)**(n-1); s=(1-a)*(1-b)**(n-2); wa=1/(1-u); wb=1/(1-s); k=a*(wa-1)+(n-1)*b*(wb-1)
    C=(n-1)*b*(wb-1)>=(1-a)*(wa-1); Mo=(n-1)*wa-(n-2)*wb>=1; V2=a*wa+(n-1)*b*wb<=wa
    tot=0
    for c in range(M):
        x=Q(c,M); f1=(wb-1)/(wb-x); f2=(wa-1)/(wa-x)
        F1=f1.numerator*S//f1.denominator; F2=iroot(f2.numerator*S**(n-1)//f2.denominator,n-1)
        tot+=F1*F2//S
    J=Q(tot,S*M); r=(k+1-J)/wa
    assert C and Mo and V2 and r<claim
    print(f"n={n} (a,b)=({a},{b}): (C),(M), V2<=w_a N hold; ratio <= {float(r):.6f} < {float(claim)}; items {n*a.denominator*b.denominator**(n-1)}")
