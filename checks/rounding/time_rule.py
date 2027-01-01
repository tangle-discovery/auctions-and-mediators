"""Checks for the time rule, Lemma 13 and Proposition 14 (bidders with limited complements). Standard library only, double precision.
psi_a(g) is evaluated from its definition as a maximum over V (the maximiser is V = min(1-a, (k-1)ag)).
A. k = 2, a in [1/2,1]: (1-a)/a * int_0^1 e^{-2u} psi_a(u) du <= (1-3e^{-2})/4, by a few cells in a.
   psi_a is nondecreasing in a and u, so on a cell [a0,a1] the left side is at most (1-a0)/a0 * G(a1),
   and upper sums in u bound G(a1) from above.
B. k = 3..10: lower bounds for beta_k = inf int_0^1 exp(-sum_j L_{y_j}(u)) du from the inequality
   int e^{-h} >= exp(H(q) - int q h) for densities q that are constant on cells.
C. Lemma 13: random search for a violation."""
import math, random
def P(v, k): return -math.log(1 - k * v) / k
def psi(a, g, k):
    if g >= 1 and k * a >= 1: return math.inf
    V = min(1 - a, (k - 1) * a * g)
    return -math.log(1 - a * g - V) - (k - 1) * P(V / (k - 1), k)

# ---- A
M1 = (1 - 3 * math.exp(-2)) / 4
def G(a, N=20000):
    h = 1 / N                                  # last cell: psi_a(u) <= -ln(1-u), whose integral there is h(1-ln h)
    return sum(math.exp(-2 * t * h) * h * psi(a, (t + 1) * h, 2) for t in range(N - 1)) + math.exp(-2 * (1 - h)) * h * (1 - math.log(h))
cells = [.5, .52, .54, .56, .58, .6, .64, .7, 1]
worst = -9
for a0, a1 in zip(cells, cells[1:]):
    v = (1 - a0) / a0 * G(a1); worst = max(worst, v - M1)
    print(f'A. cell [{a0},{a1}]: {v:.5f} against {M1:.5f}')
assert worst < 0
print('A. largest difference', round(worst, 5))

# ---- B
def up(a0, a1, u, k):                          # >= L_a(u) for a in [a0,a1]; psi_a/a is nondecreasing for a <= 1/k
    if k * a1 <= 1 + 1e-12: return (1 - a0) * psi(min(a1, 1 / k), u, k) / min(a1, 1 / k)
    return (1 - a0) / a0 * psi(a1, u, k)
def certify(k, N=400, NA=80, its=500):
    mid = [(t + .5) / N for t in range(N)]; A = [(i + .5) / NA for i in range(NA)]
    T = [[(1 - a) * psi(a, u, k) / a for u in mid] for a in A]
    T.append(mid); w = [1 / len(T)] * len(T); best = (-1,)
    for it in range(1, its):                   # search for a good density; correctness does not depend on it
        h = [k * sum(w[i] * T[i][t] for i in range(len(T)) if w[i] > 1e-7) for t in range(N)]
        q = [math.exp(-x) for x in h]; q[-1] = q[-2] = 0; Z = sum(q); q = [x / Z for x in q]
        H = -sum(x * math.log(x * N) for x in q if x > 0)
        M = [sum(x * y for x, y in zip(q, r)) for r in T]; m = max(M)
        if math.exp(H - k * m) > best[0]: best = (math.exp(H - k * m), q, H)
        w = [x * math.exp(3 * k / it**.5 * (y - m)) for x, y in zip(w, M)]; s = sum(w); w = [x / s for x in w]
    _, q, H = best
    act = [t for t in range(N) if q[t] > 1e-13]
    drop = sum(q[t] for t in range(N)) - sum(q[t] for t in act); assert drop < 1e-9
    grid = [i / (200 * k) for i in range(201)] + [1 / k + (1 - 1 / k) * i / 3000 for i in range(1, 3001)]
    m = 0
    for a0, a1 in zip(grid, grid[1:]):
        if a0 == 0: f = lambda u: psi(a1, u, k) / a1
        else: f = lambda u, a0=a0, a1=a1: up(a0, a1, u, k)
        m = max(m, sum(q[t] * f((t + 1) / N) for t in act))
    return math.exp(H - k * m)
PRINTED = {3: .3110, 4: .2376, 5: .1914, 6: .1600, 7: .1374, 8: .1202, 9: .1068, 10: .0961}
for k, v in PRINTED.items():
    c = certify(k); cap = (1 - math.exp(-k)) / k
    print(f'B. k={k}: certified {c:.5f}, printed {v:.4f}, limit {cap:.4f}', 'ok' if c > v + 2e-5 else 'NOT CERTIFIED HERE', flush=True)

# ---- C
random.seed(1); slack = 9
for _ in range(200000):
    k = random.choice([2, 3, 4, 6]); r = random.randint(1, k)
    a = [random.random()**random.choice([1, 3]) for _ in range(r)]; g = [random.random() * .9999 for _ in range(r)]
    left = 1; kill = 0
    for gg, aa in sorted(zip(g, a), reverse=True):
        c = min(aa, left); left -= c; kill += c * gg
    slack = min(slack, 1 - math.exp(-sum(psi(x, y, k) for x, y in zip(a, g))) - kill)
print('C. smallest slack in the lemma', slack); assert slack > -1e-9
