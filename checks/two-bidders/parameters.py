"""Total loss of the two-bidder mechanism for known submodular valuations, relative to d (must be <=1)."""
from math import sqrt
w=0
for m in (1,2,3,10,100,10**4,10**6):
    for d in (1,.5,.1,.03,1e-3,1e-6):
        th=d/16;L=d/64;M=32/d;nu=d/(200*m);K=2**47*m**7/d**7;eps=d**4/(2**22*m**2)
        g=sqrt(4*m*M/K);e=sqrt((2*eps/th+4*m*g+2*m/K)/L)
        assert 1+3*m*M+eps+m/K<=4*m*M and e<=.25 and 8*eps/th<=1 and 2/K<=e*e and M*m>=3
        r=sqrt(m)*g
        loss=2*th+8*L+22*m*nu+4/M+4*eps/th+4*m*e+4*g*g/nu**4+32*r+8*eps/M+16*M*r+4*eps
        w=max(w,loss/d)
print("largest loss/d:",w); assert w<=1
print("two known submodular bidders, values scaled to [0,1], OPT=2: gap for d <",2*(13/17-3/4))
