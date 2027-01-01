from math import log,sqrt,exp,floor,ceil
def bound(n,k=2):
    L=1/n; best=(9,)
    for D in range(1,400):
        # M geometric, continuous check then integer
        for M in list(range(1,200))+[int(200*1.03**i) for i in range(900)]:
            lS=D*log(M)
            if lS>2*log(n)+5: break
            S=exp(lS); c1=sqrt(log(k)/M); c2=L*sqrt((n-1)*k*S)/2
            # min over sigma of c1*(sqrt(1+4s^2)+s*sqrt2)+c2/s
            lo,hi=-14.,6.
            F=lambda x:(lambda s:c1*(sqrt(1+4*s*s)+s*sqrt(2))+c2/s)(exp(x))
            if 1/D+c1>=best[0]: continue
            for _ in range(70):
                a=lo+(hi-lo)*.382;b=lo+(hi-lo)*.618
                if F(a)<F(b): hi=b
                else: lo=a
            v=1/D+F((lo+hi)/2)
            if v<best[0]: best=(v,D,M,exp((lo+hi)/2))
    return best
for p in (4,5,6,8,10,12,20,40): print('1e%d'%p,bound(10.0**p))
def closed(p,k=2):
    La=-(0.5*log(k)-0.5*p*log(10)); return 6*(2+log(La)+.5*log(log(k+2)))/La
for p in (20,25,28,29,29.5,30,30.5,31,32): print('closed 1e',p,closed(p))
# corollary 2: each term <=1/D
from mpmath import mp,mpf
import itertools
bad=0
for k in (2,3,10,10**6):
    for La in [1+.37*i for i in range(3000)]:
        ka=2+log(La)+.5*log(log(k+2)); D=floor(La/ka)
        if D<1: continue
        M=ceil(4.6*D*D*log(k))
        if 3/sqrt(2)*sqrt(log(k)/M)>1/D or -La+D/2*log(M)>-log(D)+1e-9: bad+=1
print('rate corollary violations',bad)
H=-.1*log(.1,2)-.9*log(.9,2); q=1-.082-.2; print('1-H(.1)',1-H,'q',q,'.531q^2',.531*q*q)
print('lower bound bracket',1/sqrt(2)-1/8-1/8-1/32)
