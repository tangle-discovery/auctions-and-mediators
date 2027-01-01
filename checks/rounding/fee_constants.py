"""Theorem 7 (few bidders per item): constants of the one-request auction with a fee, in exact rational arithmetic;
step (f2) of its proof on random tables; the numbers in Examples 9 and 10. Standard library only."""
from fractions import Fraction as F
from math import isqrt, exp
from itertools import product
import random
def up(x):
    D = 1 << 500
    return F(isqrt(x.numerator * D * D // x.denominator) + 1, D)
def ceil(x): return -((-x.numerator) // x.denominator)
def check(n, m, d):
    th = d / (8 * n); phi = th / 4; tau = th / (32 * n * m); om = d / (16 * n * n * m); L = om / 4
    N = ceil(64 * n**3 * m / d); nu = F(1, N); chi = nu * d * d / (2**12 * n**3 * m)
    K = N * ceil(2**34 * n**9 * m**7 / d**5); r = d / (16 * m); eps = d**11 / (F(2)**77 * n**18 * m**13)
    hk = F(1, 2 * K); g2 = eps / tau + F(m, 4) / K**2; g = up(g2); q0 = 4 * g2 / chi**2; d0 = 4 * eps / th
    b0 = (2 * m * chi / nu + 2 * q0 + d0 + eps) / phi; e0 = n * (d0 + b0 + q0) + 2 * n * m * chi / nu
    e = up((eps / tau + 2 * m * (g + d0) + F(n * m, K)) / L); xi = m * (e + g + 2 * d0); h0 = 4 * (eps + xi) / th
    u = (eps + 2 * xi) / r + m * h0
    T = dict(epstau=eps / tau == d**10 / (F(2)**69 * n**16 * m**12) >= F(m, 4) / K**2,
             g=g**2 <= d**10 / (F(2)**68 * n**16 * m**12), xi=eps + xi <= d**2 / (F(2)**13 * n**3 * m),
             e0=3 * n * e0 <= d / 16, u=4 * n * n * u <= 192 * n**3 * m * (eps + xi) / d <= d / 40,
             nu=4 * n * n * (nu + hk) <= d / 30, last=n * (eps + 2 * xi + 2 * m * h0) <= d / 200,
             cond=d0 + q0 <= F(1, 2) and F(1, K) <= chi and n * h0 <= 1 and 2 * L + n * hk + n * nu <= om,
             b=th / 2 - phi * q0 - 2 * tau * m >= th / 4)
    loss = n * th + n * n * m * (om + hk) + 4 * n * n * (u + nu + hk) + r * m + n * (eps + 3 * e0 + 2 * xi + 2 * m * h0)
    T['loss'] = loss < d / 2
    return T, loss / d
worst = 0; c = 0
for n, m, d in product([2, 3, 4, 5, 7, 10, 30, 100, 1000, 10**5], [1, 2, 3, 5, 10, 100, 10**4, 10**6],
                       [F(1), F(9, 10), F(1, 2), F(1, 3), F(1, 10), F(7, 1000), F(1, 10**4), F(1, 10**8)]):
    T, l = check(n, m, d); assert all(T.values()), (n, m, d, T); worst = max(worst, l); c += 1
print(f'constants: {c} triples (n,m,d), no violation, largest loss {float(worst):.3f} d')
random.seed(2); slack = 9
for _ in range(200000):
    D = random.choice([2, 2, 3, 5]); a = [random.random()**3 for _ in range(D)]; b = [random.random()**4 for _ in range(random.randint(0, 6))]
    s = random.random()**.3 / (sum(a) + sum(b)); a = [x * s for x in a]; b = [x * s for x in b]
    if max(a + b) > 1: continue
    q = 1
    for x in a + b: q *= 1 - x
    slack = min(slack, (1 - q) / sum(a + b) - (1 - (1 - 1 / D)**D - 4 * sum(b)))
print('winning lemma: smallest slack', slack); assert slack > -1e-12
x = .259; w = 1 - (1 - x / 2)**2 * exp(-(1 - x)); opt = x - x * x / 4
print(f'no fee: welfare {x*w:.4f}, OPT {opt:.4f}, share {x*w/opt:.4f}, missing to 3/4: {.75*opt-x*w:.4f}')
print(f'two bidders on average: {(1-exp(-1))/(1-exp(-2)):.4f}')
