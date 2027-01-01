"""Exact checks for the auctions of Theorem 2 (test requests and bets) and Theorem 19 (one request).
Standard library only; no floating point decides anything.
1. every inequality between constants, for both auctions, on a grid of (n,m,s,d)
2. the lemma on bets, Lemma 18 (i)-(iv), with an exact simplex for (iv)
3. payoff bounds, outside money and the list (C1)-(C5), on the rules of the auction of Theorem 2
4. Example 21: an exact equilibrium of the auction of Theorem 19, and an approximate one of that of Theorem 2
"""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import random
random.seed(20270101)

def up(x):
    """rational upper bound of sqrt(x)"""
    D = 1 << 500
    return F(isqrt(x.numerator * D * D // x.denominator) + 1, D)
def ceil(x): return -((-x.numerator) // x.denominator)

# ---------------------------------------------------------------- 1. constants
def parA(n, m, s, d):
    N = ceil(128 * s * n**3 * m / d); nu = F(1, N)
    chi = nu * d / (2**12 * n * n * m)
    return dict(rho=F(5, 4), phi=F(1, 4), lam=d / (16 * n * m), om=d / (32 * s * n * n * m),
                tau=d / (2**7 * n * n * m), gam=d / (4 * n), nu=nu, chi=chi,
                K=N * ceil(2**11 * n * m / (d * chi)),
                eps=d**6 / (F(2)**68 * s * s * n**14 * m**5))

def checkA(n, m, s, d):
    c = parA(n, m, s, d)
    rho, phi, lam, om, tau, gam, nu, chi, K, eps = (c[k] for k in
        'rho phi lam om tau gam nu chi K eps'.split())
    T = {}
    g2 = eps / tau + F(m, 4) / K**2; g = up(g2)
    q0 = 4 * g2 / chi**2; d0 = 2 * eps / gam
    b0 = 4 * eps + 8 * m * chi / nu + 10 * s * m * chi + 17 * q0
    r = up(F(m)) * g + m * d0; hk = F(1, 2 * K)
    e0 = n * (d0 + 3 * b0) + 2 * n * m * chi / nu
    e1 = 4 * r + n * d0 + n * n * eps / lam + eps / tau
    e2 = F(m, K) + 2 * d0 + 2 * s * m * chi + 4 * b0 + eps
    e3 = 5 * e2 + 10 * s * m * chi + 25 * b0 + 5 * d0 + 4 * eps
    e4 = eps + rho * (e2 + s * m * hk + 2 * s * m * chi + 5 * b0 + d0)
    # payoffs and money
    T['gain<=4'] = 1 + 2 * rho + gam + 2 * tau * n * m <= 4
    T['loss<=3'] = phi + 2 * rho + 2 * lam * m / n + 5 * tau * m + 2 * tau * n * m <= 3
    T['pieces'] = gam <= F(1, 8) and 2 * tau * n * m <= F(1, 128) and 2 * lam * m / n <= F(1, 32) and 5 * tau * m <= F(5, 512)
    T['money<=d/3'] = n * gam + 2 * tau * n * m <= d / 3
    # sizes
    T['nu'] = d / (256 * s * n**3 * m) <= nu <= om / (4 * n)
    T['chi'] = chi >= d**2 / (F(2)**20 * s * n**5 * m * m)
    T['eps/tau'] = eps / tau == d**5 / (F(2)**61 * s * s * n**12 * m**4) <= chi**2 * d / (2**21 * n * n)
    T['1/K'] = F(1, K) <= d * chi * nu / (2**11 * n * m) and F(m, 4) / K**2 <= eps / tau
    T['g2'] = g2 <= chi**2 * d / (2**20 * n * n)
    T['q0'] = q0 <= d / (2**18 * n * n); T['g'] = g <= chi / 2**11
    T['d0'] = d0 == d**5 / (F(2)**65 * s * s * n**13 * m**5)
    T['smchi'] = s * m * chi <= s * nu * d / (2**12 * n * n) <= d / (2**22 * n * n)
    T['8mchi/nu'] = 8 * m * chi / nu == d / (2**9 * n * n)
    T['b0'] = b0 <= d / (2**8 * n * n); T['r'] = r <= m * chi / 2**10 <= om / 8
    T['e0'] = e0 <= d / (2**6 * n); T['e1'] = e1 <= d / 2**19
    T['e2'] = e2 <= F(401, 100) * d / (2**8 * n * n)
    T['e3'] = e3 <= 46 * d / (2**8 * n * n); T['e4'] = e4 <= d / (20 * n * n)
    # conditions used in the steps
    T['Step1'] = hk <= chi / 2
    T['Step2'] = gam - 2 * q0 - 5 * tau * m >= gam / 2 and phi + rho <= 2
    T['Step3'] = d0 + q0 <= F(1, 2) and 1 + phi + 2 * rho <= 4
    T['Step5'] = (2 - 2 * d0 - 4 * eps / (tau * om) >= F(15, 8) and (1 - d0) * F(15, 8) - g >= F(3, 2)
                  and 2 * n * n * eps / lam + r < 1)
    T['Step7'] = (rho * (e2 + 2 * s * m * chi + 5 * b0 + d0) + eps) / (rho - 1) <= e3
    T['Step8'] = om / 4 + r + n * hk + n * nu <= om and n * hk <= om / 8 and (1 - om) * (1 + nu) < 1 and nu <= om and hk <= om
    loss = [n * lam, e1, n * e0, n * e4, n * n * e3, n * n * s * m * om, n * (s + 1) * m * (om + hk)]
    cap = [d / 16, d / 2**19, d / 64, d / 40, 46 * d / 256, d / 32, d / 16]
    T['terms'] = all(x <= y for x, y in zip(loss, cap))
    T['loss<d/2'] = sum(loss) < d / 2 and sum(cap) < d / 2
    return T, sum(loss) / d

def parB(n, m, d):
    th = d / (8 * n); om = d / (16 * n * n * m); N = ceil(64 * n**3 * m / d); nu = F(1, N)
    return dict(th=th, pb=1 - th / 2, phi=th / 4, tau=th / (32 * n * m), om=om, L=om / 4, nu=nu,
                chi=nu * d * d / (2**12 * n**3 * m), K=N * ceil(2**34 * n**9 * m**7 / d**5),
                eps=d**11 / (F(2)**72 * n**17 * m**13))

def checkB(n, m, d):
    c = parB(n, m, d)
    th, pb, phi, tau, om, L, nu, chi, K, eps = (c[k] for k in 'th pb phi tau om L nu chi K eps'.split())
    T = {}
    g2 = eps / tau + F(m, 4) / K**2; g = up(g2); q0 = 4 * g2 / chi**2; d0 = 4 * eps / th
    b0 = (2 * m * chi / nu + 2 * q0 + d0 + eps) / phi
    e0 = n * (d0 + b0 + q0) + 2 * n * m * chi / nu
    e = up((eps / tau + 2 * m * (g + d0) + F(n * m, K)) / L)
    xi = m * (e + g + 2 * d0); h0 = 4 * (eps + xi) / th; hk = F(1, 2 * K)
    T['loss<=1'] = (pb + phi + th / 16 - th / 2 <= 1 and tau * m + tau * (n + L) * m <= th / 16 and 2 * tau * m <= th / 16)
    T['gain'] = 1 - th / 2 + th / 32 <= 1 and tau * n * m == th / 32 and 1 + 17 * th / 32 <= 1 + d / 30
    T['money<=d/8'] = n * th / 2 + th / 32 <= d / 8
    T['nu'] = d / (128 * n**3 * m) <= nu <= om / (4 * n)
    T['chi'] = chi >= d**3 / (F(2)**19 * n**6 * m * m)
    T['eps/tau'] = eps / tau == d**10 / (F(2)**64 * n**15 * m**12) >= F(m, 4) / K**2
    T['g'] = g**2 <= d**10 / (F(2)**62 * n**15 * m**12)
    T['q0'] = q0 <= d**4 / (F(2)**23 * n**3 * m**8)
    T['d0'] = d0 == d**10 / (F(2)**67 * n**16 * m**13)
    T['b0'] = b0 <= d / (2**6 * n * n) + d / (2**16 * n * n)
    T['e0'] = 3 * n * e0 <= d / 16
    T['e'] = e**4 <= (d**4 / (F(2)**23 * m**4))**2 / F(n)**11
    T['xi'] = xi**2 <= d**4 / (F(2)**22 * n**5 * m * m) and 2 * n * xi <= d / 2**11
    T['h0'] = n * m * h0 <= d / 64 and n * h0 <= 1
    T['cond'] = d0 + q0 <= F(1, 2) and F(1, K) <= chi and 2 * L + n * hk + n * nu <= om and nu <= om
    T['(b)'] = th / 2 - phi * q0 - 2 * tau * m >= th / 4
    T['(d)'] = F(n + 1, 2) <= n and 2 * L <= 1
    loss = n * th + n * n * m * (om + hk) + n * (eps + 3 * e0 + 2 * xi + m * h0)
    T['loss<d/3'] = loss < d / 3
    return T, loss / d

ns = [2, 3, 4, 5, 7, 10, 30, 100, 1000, 10**5]; ms = [1, 2, 3, 5, 10, 100, 10**4, 10**6]
ds = [F(1), F(9, 10), F(1, 2), F(1, 3), F(1, 10), F(7, 1000), F(1, 10**4), F(1, 10**8)]
bad = []; worst = F(0); cnt = 0; sets = 0
for n, m, s, d in product(ns, ms, [1, 2, 3, 8], ds):
    T, l = checkA(n, m, s, d); worst = max(worst, l); cnt += len(T); sets += 1
    bad += [(n, m, s, d, k) for k, v in T.items() if not v]
print(f'1a. average share:  {sets} parameter sets, {cnt} checks, failed {len(bad)}, worst loss {float(worst):.4f} d (claimed < 0.5 d)')
assert not bad, bad[:5]
worst = F(0); cnt = 0; sets = 0
for n, m, d in product(ns, ms, ds):
    T, l = checkB(n, m, d); worst = max(worst, l); cnt += len(T); sets += 1
    bad += [(n, m, d, k) for k, v in T.items() if not v]
print(f'1b. every request:  {sets} parameter sets, {cnt} checks, failed {len(bad)}, worst loss {float(worst):.4f} d (claimed < 0.3334 d)')
assert not bad, bad[:5]

# ---------------------------------------------------------------- 2. lemma on bets
def beta(a, c):
    x = F(1)
    for b in c: x *= a if b else 1 - a
    return x
def psi(h, a, S, pats):
    """S[j] = index of the bit pattern of item j"""
    k = sum(beta(a[j], c) * h[j][u] for j in range(len(a)) for u, c in enumerate(pats))
    return max(F(-1), min(F(1), sum(h[j][S[j]] for j in range(len(a)))) - k)
def simplex(c, A, b):
    """max cx, Ax<=b, x>=0 with b>=0; exact, Bland's rule. Returns value, x, dual y."""
    m, n = len(A), len(c)
    T = [list(map(F, A[i])) + [F(int(i == k)) for k in range(m)] + [F(b[i])] for i in range(m)]
    z = [-F(x) for x in c] + [F(0)] * (m + 1); B = [n + i for i in range(m)]
    while True:
        j = next((j for j in range(n + m) if z[j] < 0), None)
        if j is None: break
        _, _, i = min((T[i][-1] / T[i][j], B[i], i) for i in range(m) if T[i][j] > 0)
        p = T[i][j]; T[i] = [x / p for x in T[i]]; B[i] = j
        for r in range(m):
            if r != i and T[r][j] != 0:
                f = T[r][j]; T[r] = [x - f * y for x, y in zip(T[r], T[i])]
        f = z[j]; z = [x - f * y for x, y in zip(z, T[i])]
    x = [F(0)] * (n + m)
    for i in range(m): x[B[i]] = T[i][-1]
    return z[-1], x[:n], z[n:n + m]
def rfrac(q=12): return F(random.randint(0, q), q)
tight = 0; trials = 0
for m, s, reps in [(1, 1, 60), (2, 1, 80), (3, 1, 40), (1, 2, 60), (2, 2, 25)]:
    pats = list(product((0, 1), repeat=s)); P = len(pats)
    sig = list(product(range(P), repeat=m))
    for _ in range(reps):
        w = [random.choice([0, 0, 1, 2, 5]) for _ in sig]
        if sum(w) == 0: w[0] = 1
        mu = [F(x, sum(w)) for x in w]; a = [rfrac() for _ in range(m)]
        A = [[int(i == k) for k in range(len(sig))] for i in range(len(sig))]; b = list(mu)
        for j in range(m):
            for u, c in enumerate(pats):
                A.append([int(t[j] == u) for t in sig]); b.append(beta(a[j], c))
        val, k, y = simplex([1] * len(sig), A, b)
        alpha = 1 - val
        h = [[min(F(1), y[len(sig) + j * P + u]) for u in range(P)] for j in range(m)]
        # the remaining mass can be completed to an a-regular tuple
        for j in range(m):
            rest = [beta(a[j], c) - sum(k[i] for i, t in enumerate(sig) if t[j] == u) for u, c in enumerate(pats)]
            assert min(rest) >= 0 and sum(rest) == alpha
        bet = sum(q * psi(h, a, t, pats) for q, t in zip(mu, sig))
        assert bet >= alpha >= 0                                    # (iv)
        tight += bet == alpha; trials += 1
        for _ in range(4):                                          # (i)-(iii)
            h1 = [[rfrac() for _ in range(P)] for _ in range(m)]
            h2 = [[min(F(1), x + F(random.randint(0, 2), 12)) for x in row] for row in h1]
            a2 = [rfrac() for _ in range(m)]; t = random.choice(sig)
            assert -1 <= psi(h1, a, t, pats) <= 1
            dh = max(abs(x - y) for p, q in zip(h1, h2) for x, y in zip(p, q))
            assert abs(psi(h1, a, t, pats) - psi(h2, a2, t, pats)) <= 2 * m * dh + s * sum(abs(x - y) for x, y in zip(a, a2))
            # a regular law that is not a product over items: couple items by one uniform number
            cuts = sorted({sum(beta(a[j], c) for c in pats[:u]) for j in range(m) for u in range(P + 1)})
            mean = F(0)
            for lo, hi in zip(cuts, cuts[1:]):
                S = [max(u for u in range(P) if sum(beta(a[j], c) for c in pats[:u]) <= lo) for j in range(m)]
                mean += (hi - lo) * psi(h1, a, S, pats)
            assert mean <= 0                                        # (ii)
print(f'2.  lemma on bets: {trials} exact linear programs, (i)-(iv) hold; the best bet equals the alteration probability in {tight}')

# ---------------------------------------------------------------- 3. rules of the first mechanism, s=1
def payments(M, c, n, m, kap):
    """M[i] = None or dict R,S (sets), A, G, h (about i-1), p or pi. Returns net payments, own parts, balance."""
    pats = [(0,), (1,)]; z0 = [F(0)] * m
    inn = [x is not None for x in M]
    R = [M[i]['R'] if inn[i] else set() for i in range(n)]
    p = M[0]['p'] if inn[0] else z0; pi = M[1]['p'] if inn[1] else z0
    pay = [dict(P1=F(0), P2=F(0), P2pi=F(0), P3=F(0), P4own=F(0), P4rec=F(0), P5=F(0)) for _ in range(n)]
    fail = [False] * n
    for i in range(n):
        g = (i + 1) % n
        if inn[i]:
            pay[i]['P1'] = c['lam'] / n * sum((pi if i == 0 else p)[j] for j in R[i]); pay[i]['P5'] = -c['gam']
        if inn[g]:
            pay[g]['P2'] = c['tau'] * sum((M[g]['G'][j] - (j in R[i]))**2 for j in range(m))
        if inn[i] and inn[g]:
            fail[i] = any(abs(M[i]['A'][j] - M[g]['G'][j]) > c['chi'] for j in range(m))
            q = c['rho'] * psi(M[g]['h'], M[i]['A'], [int(j in M[i]['S']) for j in range(m)], pats)
            pay[g]['P4rec'] = -q; pay[i]['P4own'] = c['phi'] + max(q, F(0)) if fail[i] else q
    if inn[1]: pay[1]['P2pi'] = c['tau'] * sum((pi[j] - p[j])**2 for j in range(m))
    if inn[0]:
        G1 = M[1]['G'] if inn[1] else z0
        pay[0]['P3'] = -c['tau'] * sum(p[j] * (G1[j] + sum(j in R[l] for l in range(1, n)) - kap[j]) for j in range(m))
    return pay, fail
def msg(i, m, K, extreme):
    r = (lambda t=1: F(random.choice([0, K * t]), K)) if extreme else (lambda t=1: F(random.randint(0, K * t), K))
    sub = lambda: {j for j in range(m) if random.random() < random.choice([0, .5, 1])}
    x = dict(R=sub(), S=sub(), A=[r() for _ in range(m)], G=[r() for _ in range(m)], h=[[r(), r()] for _ in range(m)])
    if i < 2: x['p'] = [r(2) for _ in range(m)]
    return x
lo, hi, out = F(9), F(-9), F(-9); chan = 0
allowed = {'R': {'P1'}, 'S': {'P4own'}, 'A': {'P4own'}, 'G': {'P2'}, 'h': {'P4rec'}}
for t in range(6000):
    n = random.choice([2, 2, 3, 4]); m = random.choice([1, 2, 3, 6]); d = random.choice([F(1), F(1, 3)])
    c = parA(n, m, 1, d); kap = [random.randint(1, n) for _ in range(m)]
    M = [None if random.random() < .1 else msg(i, m, c['K'], random.random() < .6) for i in range(n)]
    if random.random() < .5:                                        # let some guesses be right
        for i in range(n):
            if M[i] and M[(i + 1) % n]: M[i]['A'] = list(M[(i + 1) % n]['G'])
    pay, fail = payments(M, c, n, m, kap)
    tot = [sum(q.values()) for q in pay]
    for i in range(n):
        if M[i] is None: assert tot[i] == 0
        lo = min(lo, -tot[i]); hi = max(hi, 1 - tot[i])
    assert -sum(tot) <= d / 3; out = max(out, -sum(tot) / d)
    i = random.randrange(n)
    if M[i]:
        new = msg(i, m, c['K'], random.random() < .6)
        for part in new:
            N = list(M); N[i] = dict(M[i]); N[i][part] = new[part]
            p2, _ = payments(N, c, n, m, kap)
            moved = {k for k in pay[i] if p2[i][k] != pay[i][k]}
            assert moved <= ({'P3'} if i == 0 else {'P2pi'}) if part == 'p' else moved <= allowed[part], (part, moved)
            chan += 1
assert lo >= -3 and hi <= 4
print(f'3.  rules: 6000 profiles; utility between {float(lo):.3f} and {float(hi):.3f} (claimed [-3,4]); money from outside at most {float(out):.3f} d;')
print(f'    {chan} changes of one part of a message moved only the payments listed in (C1)-(C5), also for n=2')

# ---------------------------------------------------------------- 4. one item, two bidders who value it at 1, rule "i wins with probability z_i"
def bump(c): return (c['nu'] + F(1, c['K'])) / 2                    # mean of ceil(x)-x over the shift
print('4.  one item, both values 1, rule that ignores requests (factor 1 on average), d = 1, 1/10:')
for d in (F(1), F(1, 10)):
    c = parB(2, 1, d); a = F((c['chi'] * c['K']).__floor__(), c['K'])
    w = 2 * (1 - c['th']) * (1 - c['om']) * (a + bump(c))
    # exact equilibrium: S=empty, G=0, p=pi=0, A=a. Gains of each part:
    gain_A = (1 - c['th']) * (1 - c['om']) * F(1, c['K'])           # next higher announcement would gain this, but it fails
    assert a + F(1, c['K']) > c['chi'] and gain_A < c['phi'] + (1 - c['th']) * (1 - c['om']) * (a + bump(c))
    assert all(x * (0 + 0 - 1) - c['L'] * x * x <= 0 for x in (F(0), c['pb'] / c['K'], c['pb']))
    assert w <= d / 200
    print(f'    one request:  exact equilibrium with welfare {float(w):.6f}, so b OPT - d fails (b = 1, OPT = 1)')
    c = parA(2, 1, 1, d); K = c['K']
    half = F(K // 2, K); a = half + F((c['chi'] * K).__floor__(), K)
    # R ~ Bernoulli(half), S ~ Bernoulli(a), A = a, G = half, h = 0, p = pi = 1.
    ex = 2 * half - 1                                               # excess demand seen by bidder 1
    regret = c['tau'] * max(2 * ex, -2 * ex, F(0))                  # price part; all other parts are best replies
    z = (1 - c['om']) * (a + c['nu'])
    assert 2 * z <= 1 and regret <= c['eps']
    W = (1 - c['lam']) * 2 * (1 - c['om']) * (a + bump(c)) + c['lam'] * half
    print(f'    two requests: eps-equilibrium with welfare {float(W):.6f}, guaranteed {float(1 - d / 2):.6f}')
    assert W >= 1 - d / 2
print('all checks passed')
