"""First-price auctions, n XOS bidders: family of theorem.tex. R(a,b)=(K+1-J)/w_a, constraints (C),(M)."""
import math, sys
from fractions import Fraction as Fr
def parts(n,a,b):
    N=n-1; wa=1/(1-(1-b)**N); wb=1/(1-(1-a)*(1-b)**(n-2))
    K=a*(wa-1)+N*b*(wb-1)
    return wa,wb,K, N*b*(wb-1)-(1-a)*(wa-1), N*wa-(n-2)*wb-1
def J(n,wa,wb,k=4000,left=False):
    N=n-1; f=lambda x:(wb-1)/(wb-x)*((wa-1)/(wa-x))**(1/N)
    if left: return sum(f(i/k) for i in range(k))/k          # increasing integrand: rigorous lower bound
    k//=10; h=1/(2*k)
    return h/3*(f(0)+f(1)+4*sum(f((2*i+1)*h) for i in range(k))+2*sum(f(2*i*h) for i in range(1,k)))
def R(n,a,b,**kw):
    wa,wb,K,C,M=parts(n,a,b); return (K+1-J(n,wa,wb,**kw))/wa
def bC(n,a):                       # b on the curve C=0, nearest to 1/n
    lo,hi=1e-9,1/n
    while parts(n,a,hi)[3]<0: hi=min(hi*1.05,(1+hi)/2)
    for _ in range(80):
        mid=(lo+hi)/2
        if parts(n,a,mid)[3]<0: lo=mid
        else: hi=mid
    return hi
rho=lambda n:1-(1-1/n)**n
al=1-1/math.e
print("exact (C),(M) in rationals; ratio bounded above by a left Riemann sum")
for n,a,b in [(2,Fr(4,15),Fr(2,5)),(3,Fr(1,7),Fr(2,7)),(4,Fr(1,16),Fr(3,14)),(5,Fr(1,15),Fr(2,11))]:
    wa,wb,K,C,M=parts(n,a,b); assert C>=0 and M>=0
    j=J(n,float(wa),float(wb),k=200000,left=True)
    print(n,a,b,"C",C,"M",float(M),"ratio<=",(float(K)+1-j)/float(wa),"rho",rho(n))
print("derivative of the ratio along C=0 at a=1/n: numeric vs formula")
for n in (2,3,4,10,50):
    h=1e-4/n; u=(1-1/n)**(n-1); k=u/(1+(n-1)*(1-u))
    print(n,(R(n,1/n+h,bC(n,1/n+h))-R(n,1/n-h,bC(n,1/n-h)))/(2*h), u*u*(1-k)*(n-1)/n/(1-u)*n/(n-1)*(n-1)/n*n/(n-1)*(n-1)/n)
print("best on C=0 within (M): n, a*n, b*n, ratio, n(rho-ratio), n(ratio-alpha), n(rho-alpha)")
worst=9
for n in list(range(2,21))+[30,50,100,200,500,1000]:
    best=(9,)
    for i in range(1,400):
        a=i/400/n; b=bC(n,a)
        if parts(n,a,b)[4]<0: continue
        best=min(best,(R(n,a,b),a*n,b*n))
    worst=min(worst,n*(rho(n)-best[0]))
    print(n,*("%.5f"%t for t in (best[1],best[2],best[0],n*(rho(n)-best[0]),n*(best[0]-al),n*(rho(n)-al))))
print("limits: e^-2 =",math.exp(-2)," 1/(2e)-e^-2 =",1/(2*math.e)-math.exp(-2)," smallest n*gap",worst)
