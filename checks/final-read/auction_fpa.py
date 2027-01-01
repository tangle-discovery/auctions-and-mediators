# First-price examples: Table 2, conditions, kappa, V2 bound, appendix A derivatives and limits
from fractions import Fraction as Fr
from math import log,exp,e
def par(n,a,b):
    u=(1-b)**(n-1); s=(1-a)*(1-b)**(n-2); wa=1/(1-u); wb=1/(1-s)
    return u,s,wa,wb,a*(wa-1)+(n-1)*b*(wb-1)
def J(n,wa,wb,N=20000):
    f=lambda x:(wb-1)/(wb-x)*((wa-1)/(wa-x))**(1/(n-1))
    h=1/N; S=f(0)+f(1)+4*sum(f((2*i+1)*h/2) for i in range(N))+2*sum(f(i*h) for i in range(1,N)); return S*h/6
def Jleft(n,wa,wb,N=20000):
    f=lambda x:(wb-1)/(wb-x)*((wa-1)/(wa-x))**(1/(n-1)); return sum(f(i/N) for i in range(N))/N
for n,a,b in [(2,Fr(9,28),Fr(3,7)),(3,Fr(1,7),Fr(2,7)),(4,Fr(1,16),Fr(3,14)),(5,Fr(1,15),Fr(2,11))]:
    u,s,wa,wb,k=par(n,a,b)
    C=(n-1)*b*(wb-1)-(1-a)*(wa-1); M=(n-1)*wa-(n-2)*wb-1
    V2=a*wa+(n-1)*b*wb
    r=float((k+1-Fr(0))/wa); r1=(float(k)+1-J(n,float(wa),float(wb)))/float(wa); r2=(float(k)+1-Jleft(n,float(wa),float(wb)))/float(wa)
    print(n,"condC>=0",C>=0,float(C),"condM>=0",M>=0,float(M),"ratio",r1,"left-sum bound",r2,"V2<=wa",V2<=wa,"rho",1-(1-1/n)**n,"gap*n",n*(1-(1-1/n)**n-r1), "items",n*a.denominator*b.denominator**(n-1))
print("n=2 closed form",1-76/49*log(19/16))
# derivatives of Phi at endpoint
def Phi(u,s,g,N=4000):
    f=lambda x:s/(1-(1-s)*x)*(u/(1-(1-u)*x))**g
    h=1/N; S=f(0)+f(1)+4*sum(f((2*i+1)*h/2) for i in range(N))+2*sum(f(i*h) for i in range(1,N)); return (1-u)*S*h/6
for n in (2,3,7,50):
    u0=(1-1/n)**(n-1); g=1/(n-1); h=1e-4
    print(n,Phi(u0,u0,g)-(1-1/n)**n,(Phi(u0,u0+h,g)-Phi(u0,u0-h,g))/2/h,(Phi(u0+h,u0,g)-Phi(u0-h,u0,g))/2/h,u0*(1-1/n)**2/(1-u0))
# curve for lambda slightly above 1/e, big n
def curve(n,a):
    lo,hi=a,1/n
    # largest zero: scan from top
    G=lambda b:(lambda u:u*(b-a)/(n*(1-u))+b-1/n)((1-b)**(n-1))
    for _ in range(200):
        m=(lo+hi)/2
        if G(m)>0: hi=m
        else: lo=m
    return hi
for n in (10,100,1000,10000):
    a=(1/e+.02)/n; b=curve(n,a); u,s,wa,wb,k=par(n,a,b)
    print(n,"n*gain",n*(Phi(u,s,1/(n-1))-(1-1/n)**n),"condM",(n-1)*wa-(n-2)*wb-1, "e^-2",exp(-2))
# gain bounds
for n in (2,3,5,10,100,10**4): print(n,n*(exp(-1)-(1-1/n)**n))
