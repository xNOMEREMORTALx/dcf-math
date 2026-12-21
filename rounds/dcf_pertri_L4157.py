#!/usr/bin/env python3
# DCF L4157 - triangular numbers with exact reciprocal period n, n = 49..56, null v1 vs null v2 (Gary NOMEREMORTAL Mason). MIT. Not for medical use.
# Pre-registration: preregistrations/PREREGISTERED_L4157_period_triangular_null_v2.txt
# Usage: python3 -I dcf_pertri_L4157.py > L4157_tool_output.txt
import math, bisect
from math import gcd, isqrt
import sympy

def lcm(a, b):
    return a // gcd(a, b) * b

def factor_rep(n):
    x = sympy.Symbol('x')
    fac = {}
    for k in sympy.divisors(n):
        val = int(sympy.cyclotomic_poly(k, x).subs(x, 10))
        for p, e in sympy.factorint(val).items():
            fac[p] = fac.get(p, 0) + e
    prod = 1
    for p, e in fac.items():
        assert sympy.isprime(p), p
        prod *= p ** e
    assert prod == 10 ** n - 1
    return fac

def exact_period_set(n):
    fac = factor_rep(n)
    items = []
    for p, e in sorted(fac.items()):
        opts = [(1, 1)]
        for k in range(1, e + 1):
            q = p ** k
            opts.append((q, int(sympy.n_order(10, q))))
        items.append(opts)
    out = []
    def rec(i, val, o):
        if i == len(items):
            if o == n and val > 1:
                out.append(val)
            return
        for q, oq in items[i]:
            no = lcm(o, oq)
            if n % no:
                continue
            rec(i + 1, val * q, no)
    rec(0, 1, 1)
    return fac, out

def r(p):
    return (1 - 2 / p) / (1 - 1 / p)

PR = (3, 5, 7, 11, 13)
def w1(d):
    w = 1.0 / math.sqrt(2.0 * d)
    for p in PR:
        w *= 2.0 if d % p == 0 else r(p)
    return w

LIM = 10 ** 6
PS = list(sympy.primerange(3, LIM))
LOGC = []
_s = 0.0
for _p in PS:
    _s += math.log(r(_p)); LOGC.append(_s)
def logR(y):
    if y < 3:
        return 0.0
    if y < LIM:
        i = bisect.bisect_right(PS, y)
        return LOGC[i - 1] if i else 0.0
    return LOGC[-1] + math.log(math.log(LIM) / math.log(y))

def w2(d, primes):
    x = -0.5 * math.log(2 * d) + logR(math.sqrt(2 * d))
    for p in primes:
        if d % p == 0:
            x += math.log(2 / r(p))
    return math.exp(x)

def is_tri(d):
    s = isqrt(8 * d + 1)
    return s * s == 8 * d + 1

def run(n):
    fac, D = exact_period_set(n)
    primes = sorted(fac)
    tri = sorted(d for d in D if is_tri(d))
    return fac, D, tri, sum(w1(d) for d in D), sum(w2(d, primes) for d in D)

print("DCF L4157 tool output - triangular numbers with exact reciprocal period n = 49..56, nulls v1 and v2")
_, D24, tri24, _, _ = run(24)
_, D16, tri16, _, _ = run(16)
print(f"GATE n=24 |D|={len(D24)} tri={tri24}")
print(f"GATE n=16 |D|={len(D16)} smallest_tri={tri16[0] if tri16 else None}")
E1_41 = 0.0; E2_25 = 0.0; O_seen = 0; E1_seen = 0.0; E2_seen = 0.0
for n in range(2, 49):
    _, D, tri, e1, e2 = run(n)
    O_seen += len(tri); E1_seen += e1; E2_seen += e2
    if 41 <= n <= 48: E1_41 += e1
    if 25 <= n <= 48: E2_25 += e2
print(f"GATE v1_E_41_48={E1_41:.4f} v2_E_25_48={E2_25:.4f}")
print(f"SEEN n=2..48 O={O_seen} E1={E1_seen:.4f} E2={E2_seen:.4f}")
listed = {}
for n in range(49, 57):
    fac, D, tri, e1, e2 = run(n)
    listed[n] = tri
    fs = ' * '.join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(fac.items()))
    print(f"N {n} size {len(D)} O {len(tri)} E1 {e1:.6f} E2 {e2:.6f} tri {tri}")
    print(f"  factors 10^{n}-1 = {fs}")
    for t in tri:
        k = (isqrt(8 * t + 1) - 1) // 2
        print(f"  T {t} = T_{k}")
KMAX = 100000
LIMT = KMAX * (KMAX + 1) // 2
found = {}
for k in range(1, KMAX + 1):
    t = k * (k + 1) // 2
    if t % 2 == 0 or t % 5 == 0 or t == 1:
        continue
    o = int(sympy.n_order(10, t))
    if 49 <= o <= 56:
        found.setdefault(o, []).append(t)
tool_small = {n: [t for t in listed[n] if t <= LIMT] for n in listed}
brute = {n: sorted(found.get(n, [])) for n in range(49, 57)}
print(f"BRUTE kmax {KMAX} limit {LIMT} match {brute == tool_small}")
print("BRUTE lists", brute)
print("END")
