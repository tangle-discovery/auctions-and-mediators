"""Constants of Theorem 7 (fee), Theorem 19 (one request) and Theorem 2 (main), exact rationals, written by the eighth referee.
Each error term is rebuilt from the steps of the proof and not copied from the paper's list. Standard library only."""
from fractions import Fraction as F
from math import isqrt
import random
def rt(x):
    D=1<<2500; return F(isqrt(x.numerator*D*D//x.denominator)+1,D)
def cl(x): return -((-x.numerator)//x.denominator)
def one(n,m,d,fee):
    th=d/(8*n); cap=1-th/2; ph=th/4; ta=th/(32*n*m); om=d/(16*n*n*m); L=om/4
    iv=cl(F(64*n**3*m)/d); nu=F(1,iv); ch=nu*d*d/(2**12*n**3*m); K=iv*cl(F(2**34*n**9*m**7)/d**5)
    ep=d**11/(F(2)**77*n**18*m**13) if fee else d**11/(F(2)**72*n**17*m**13)
    g2=ep/ta+F(m)/(4*K*K); g=rt(g2); q0=4*g2/ch**2
    assert F(1,2*K)<=ch/2
    safe=th/2-ph*q0-2*ta*m; assert safe>=th/4; d0=ep/(th/4)
    fail=(ep+d0+q0+2*m*ch/nu)/ph+q0                       # (c)
    e0=n*(d0+fail+q0)+2*n*m*ch/nu
    e=rt((ep/ta+2*m*(g+d0)+F(n*m)/K)/L); xi=m*(e+g+2*d0); h0=(ep+xi)/(th/4)
    assert n*h0<=1 and cap>1-3*th/4 and (1-om)*(1+2*L+F(n)/(2*K)+n*nu)<=1 and (1-om)*(n+2*L+F(n)/(2*K)+n*nu)<=n
    hk=F(1)/(2*K)
    if fee:
        r=d/(16*m); u=(ep+2*xi)/r+m*h0
        br=n*th+n*n*m*(om+hk)+4*n*n*(u+nu+hk)+r*m+n*(ep+3*e0+2*xi+2*m*h0)
        assert ep/ta==d**10/(F(2)**69*n**16*m**12)>=F(m)/(4*K*K)
        chk=[ep+xi<=d*d/(F(2)**13*n**3*m),4*n*n*u<=d/40,4*n*n*(nu+hk)<=d/30,3*n*e0<=d/16,n*(ep+2*xi+2*m*h0)<=d/200,n*n*m*(om+hk)<=d/15]
        assert all(chk),(n,m,float(d),chk,float((ep+xi)*F(2)**13*n**3*m/d**2),float(3*n*e0/d))
        assert g*g<=F(d**10)/(F(2)**68*n**16*m**12)*F(1001,1000)
    else: br=n*th+n*n*m*(om+hk)+n*(ep+3*e0+2*xi+m*h0)
    # payoffs, worst case over the rules
    assert cap+ph+ta*m+ta*(n+L)*m-th/2<=1 and cap+ph+2*ta*m-th/2<=1 and 1-th+th/2+ta*m*(n-1)<=1 and 1+th/2+ta*m*(n-1)<=1+d/30
    assert n*th/2+ta*m*(n-1)<=d/8
    assert br<d/2; return br/d
def main(n,m,s,d):
    rho=F(5,4);ph=F(1,4);la=d/(16*n*m);om=d/(32*s*n*n*m);ta=d/(2**7*n*n*m);ga=d/(4*n)
    iv=cl(F(128*s*n**3*m)/d);nu=F(1,iv);ch=nu*d/(2**12*n*n*m);K=iv*cl(F(2**11*n*m)/(d*ch));ep=d**6/(F(2)**68*s*s*n**14*m**5)
    g2=ep/ta+F(m)/(4*K*K);g=rt(g2);q0=4*g2/ch**2;sm=rt(F(m)); hk=F(1)/(2*K)
    assert ga-2*q0-5*ta*m>=ga/2; d0=2*ep/ga
    b0=4*(ep+2*m*ch/nu+2*rho*s*m*ch+4*q0)+q0; assert d0+q0<=F(1,2)
    e0=n*(d0+3*b0)+2*n*m*ch/nu; r=sm*g+m*d0
    assert 2-2*d0-4*ep/(ta*om)>=F(15,8) and (1-d0)*F(15,8)-g>=F(3,2) and 2*n*n*ep/la+r<1
    e1=4*r+n*d0+n*n*ep/la+ep/ta; e2=2*m*hk+2*d0+2*s*m*ch+4*b0+ep
    e3=4*(ep+rho*e2+rho*(2*s*m*ch+5*b0+d0)); e4=ep+rho*(e2+s*m*hk+2*s*m*ch+5*b0+d0)
    assert om/4+r+n*hk+n*nu<=om and nu<om
    assert e0<=d/(64*n) and e1<=d/2**19 and e2<=F(401,100)*d/(256*n*n) and e3<=46*d/(256*n*n) and e4<=d/(20*n*n)
    br=n*la+e1+n*e0+n*e4+n*n*e3+n*n*s*m*om+n*(s+1)*m*(om+hk); assert br<d/2
    assert 1+2*rho+ga+2*ta*m*(n-1)<4 and ph+2*rho+2*la*m/n+5*ta*m+2*ta*m*n<3 and n*ga+2*ta*m*(n-1)<d/3
    return br/d
random.seed(8); w=[0,0,0]; c=0
G=[(n,m,d) for n in(2,3,4,7,50,10**6) for m in(1,2,9,10**5) for d in(F(1),F(99,100),F(1,7),F(1,10**9))]
G+=[(random.randint(2,10**random.randint(1,8)),random.randint(1,10**random.randint(0,8)),F(random.randint(1,10**6),10**6)**random.randint(1,4)) for _ in range(600)]
for n,m,d in G:
    w[0]=max(w[0],one(n,m,d,True)); w[1]=max(w[1],one(n,m,d,False))
    for s in(1,2,9): w[2]=max(w[2],main(n,m,s,d))
    c+=1
print(c,'triples; worst bracket/d: Thm7 %.4f Thm19 %.4f Thm2 %.4f'%tuple(map(float,w)))
