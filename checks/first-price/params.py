"""Exact check of the parameter choice in theorem.tex (Fractions; square roots bounded from above)."""
from fractions import Fraction as F
import math
def up(x):   # rational upper bound for sqrt
    s=10**80; return F(math.isqrt(int(x*s*s))+2,s)
bad=0; worst={}
for n in (2,3,5,17,1000):
  for m in (1,2,3,40,10**5):
    for d in (F(1),F(1,2),F(1,10),F(1,10**6)):
      th=d/(8*n); L=d/(32*n); nu=d/(32*n*n*m); r=d**3/(2**18*n**5*m**2); ph=th/4; ta=th/(32*n*m); be=th/2; P=1-th/2
      K=math.ceil(2**33*n**7*m**6/d**5); eps=d**11/(2**74*n**15*m**11)
      g2=eps/ta+F(m)/(4*K*K); g=up(g2); o=4*eps/th; q=4*g2/r**2
      b=(2*m*r/nu+2*q+o+eps)/ph
      e0=n*(o+b+q)+3*n*m*r/nu
      e=up((eps/ta+2*m*(g+o)+F(n*m,K))/L); w=m*(e+g+2*o); h=4*(eps+w)/th
      eta=2*L+n*nu
      loss=n*th+n*eta+n*(eps+3*e0+2*w+m*h)
      # range of utilities, payouts, safe message
      ok=dict(loss=loss<=d, range_low=P+ph+3*ta*m*(1+L)-be<=1, range_up=(1-th)+be+ta*m*n<=1, pay=n*be+ta*m*n<=d/8,
              safe=be-ph*q-2*ta*m>=th/4, nh=n*h<=1, grid=F(1,K)<=r, L=2*L<=1, th=th<=1)
      for k,v in ok.items():
        if not v: bad+=1; print("FAIL",k,n,m,d)
      for k,v in dict(loss=loss/d,e0=3*n*e0/d,w=2*n*w/d,mh=n*m*h/d,th=n*th/d,eta=n*eta/d).items(): worst[k]=max(worst.get(k,0),float(v))
print("failures",bad); print("largest shares of d:",worst)
# the intermediate inequalities printed in the proof
bad=0
for n in (2,3,7,1000):
  for m in (1,2,9,10**4):
    for d in (F(1),F(1,3),F(1,10**5)):
      th=d/(8*n); nu=d/(32*n*n*m); r=d**3/(2**18*n**5*m**2); ta=th/(32*n*m); L=d/(32*n)
      K=math.ceil(2**33*n**7*m**6/d**5); eps=d**11/(2**74*n**15*m**11)
      g2=eps/ta+F(m)/(4*K*K); o=4*eps/th; q=4*g2/r**2; b=(2*m*r/nu+2*q+o+eps)*32*n/d; e0=n*(o+b+q)+3*n*m*r/nu
      e2=(eps/ta+2*m*(up(g2)+o)+F(n*m,K))/L; xi=m*(up(e2)+up(g2)+2*o)
      T=[eps/ta==d**10/(2**66*n**13*m**10), F(m)/(4*K*K)<=d**10/(2**68*n**14*m**11), g2<=d**10/(2**65*n**13*m**10), q<=d**4/(2**27*n**3*m**6),
         o<=d**10/(2**69*n**14*m**11), 2*m*r/nu==d**2/(2**12*n**3), b<=d/(2**6*n**2), e0<=d/(2**5*n),
         g2<=d**10/(2**64*n**12*m**10), e2<=d**4/(2**25*n**5*m**4), xi**2<=d**4/(2**22*n**5*m**2), 2*n*xi<=d/2**10, 32*n*n*m/d*(eps+xi)<=d/32]
      for i,t in enumerate(T):
        if not t: bad+=1; print("FAIL inequality",i,n,m,float(d))
print("printed inequalities, failures:",bad)
