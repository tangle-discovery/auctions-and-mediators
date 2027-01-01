# Constants of Theorem 3, error budget of Theorem 1(a) and Theorem 4 with exact rationals on a grid
from mpmath import mp,mpf,exp,sqrt,e
mp.dps=130
be=mpf(1)/400; de=be/100; la=be/4; ka=de*la; r=mpf(4)*mpf(10)**-40; t=r*r/6; g0=mpf('0.0034')*ka*de*la/10; ze=mpf('2.8')*mpf(10)**-98; mu=mpf(10)**-100; al=1-exp(-1)
n=mp.nstr
print('delta',n(de,6),'lam',n(la,6),'kappa',n(ka,6),'t',n(t,6),'g0',n(g0,6),'t g0',n(t*g0,8))
l=mpf('0.66')*t*sqrt(r); G=t*g0
print('ell/(t g0)',n(l/G,8),'12.65 beta zeta/(t g0)',n(mpf('12.65')*be*ze/G,8))
print('80(1-a)-20a',n(80*(1-al)-20*al,8),'20a',n(20*al,8))
print('case2',n((mpf('16.7')*be*ze-l)/G,8),'case3b',n((G-l-mpf('12.65')*be*ze)/G,8))
om=(1-mu)/(3+ze); print('omega',n(om,8)); print('final excess /1e-100',n((mpf('0.33')*mpf('0.36')*G-mu*al)/mpf(10)**-100,8))
print('case3a',n(mpf('0.26')*mpf('0.65')-(al-exp(-1))/10,8))
f=2*(1-exp(-mpf(1)/2)); print('f',n(f,8),'f/(1+2sqrt e)',n(f/(1+2*sqrt(e)),8),'gain',n(f*exp(-mpf(1)/2)/(2*(1+2*sqrt(e))),8))
a1=mpf('0.01'); print('q2',n((exp(-a1)-exp(-1))/(1-a1),8),'al-.005',n(al-mpf('.005'),8),'q1',n((1-exp(-a1))/a1,8),'al+.36',n(al+mpf('.36'),8))
print('0.0035 vs .0034; Chebyshev1',n(625*r/(mpf('.49')*ka),5),'1/r',n(1/r,5),'slope',n(2*exp(-1)-1,8), 'D',n(exp(-mpf(1)/2)*mpf('.23'),6))
# theorem 1(a)
from fractions import Fraction as F
def th1(n,m,d):
    d=F(d); th=d/(8*n); phi=th/4; tau=th/(32*n*m); L=d/(32*n); nu=d/(32*n*n*m); chi=d**3/(2**18*n**5*m**2)
    K=-((-2**33*n**7*m**6*d.denominator**5)//(d.numerator**5)); eps=d**11/(F(2)**74*n**15*m**11)
    sq=lambda x: mp.sqrt(mpf(x.numerator)/x.denominator); f=lambda x:mpf(x.numerator)/x.denominator
    g2=eps/tau+F(m,4*K*K); g=sq(g2); d0=4*eps/th; q0=4*g2/chi**2; b0=(2*m*chi/nu+2*q0+d0+eps)/phi; e0=n*(d0+b0+q0)+3*n*m*chi/nu
    e=mp.sqrt((f(eps/tau)+2*m*(g+f(d0))+f(F(n*m,K)))/f(L)); xi=m*(e+g+2*f(d0)); h0=4/f(th)*(f(eps)+xi); eta=2*L+n*nu
    tot=f(n*th+n*eta)+n*(f(eps+3*e0)+2*xi+m*h0)
    return tot/f(d), f(q0)<=.5, F(1,K)<=chi, n*h0<=1, f(b0)<=f(d/(64*n*n)), f(e0)<=f(d/(32*n)), e<=f(d)**2/(2**12*mpf(n)**2.5*m*m), xi<=f(d)**2/(2**11*mpf(n)**2.5*m), (1+(K+1)**0)>0
w=0
for N in (2,3,5,20,1000):
  for m in (1,2,7,1000):
    for d in (F(1),F(1,2),F(1,100),F(1,10**6)):
      o=th1(N,m,d); assert all(o[1:]),(N,m,d,o); w=max(w,o[0])
print('Thm1a worst loss/d',n(w,8))
def th4(m,d):
    d=mpf(d); th=d/16; L=d/64; M=32/d; nu=d/(200*m); K=mp.ceil(2**47*mpf(m)**7/d**7); eps=d**4/(2**22*mpf(m)**2)
    ga=2*sqrt(m*M/K); e_=sqrt((2*eps/th+4*m*ga+2*m/K)/L); s=sqrt(m)
    a=2*th+8*L+22*m*nu+4/M; b=4*eps/th+4*m*e_+4*ga**2/nu**4+32*s*ga+8*eps/M+16*M*s*ga+4*eps
    return (a+b)/d, e_<=.25, 2/K<=e_**2, 8*eps/th<=1, a/d
w=0
for m in (1,2,10,1000):
  for d in ('1','0.3','0.01','0.000001'):
    o=th4(m,d); assert all(o[1:4]); w=max(w,o[0])
print('Thm4 worst loss/d',n(w,8),'first bracket',n(o[4],8))
