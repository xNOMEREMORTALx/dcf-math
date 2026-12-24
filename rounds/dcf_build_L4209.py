"""dcf_build_L4209.py - DCF L4209 harness: which constant-direction sets a linear magic-square construction can
realise (leads E28 and E29). Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
Construction: A(i,j) = n*((a1 i + b1 j + c1) mod n) + ((a2 i + b2 j + c2) mod n) + 1, determinant D = a1 b2 - a2 b1."""
import sys, json
from math import gcd
def primes_of(n):
    fs = set(); m = n; p = 2
    while p * p <= m:
        while m % p == 0: fs.add(p); m //= p
        p += 1
    if m > 1: fs.add(m)
    return sorted(fs)
def P1_mod(n):
    seen = set(); out = []
    units = [l for l in range(1, n) if gcd(l, n) == 1]
    for p in range(n):
        for q in range(n):
            if gcd(gcd(p, q), n) != 1 or (p, q) in seen: continue
            out.append((p, q))
            for l in units: seen.add((l * p % n, l * q % n))
    return out
def is_const(n, m, p, q):
    a1, b1, a2, b2 = m
    return gcd((a1 * p + b1 * q) % n, n) == 1 and gcd((a2 * p + b2 * q) % n, n) == 1
def square_from(n, m):
    a1, b1, a2, b2 = m
    return [[n * ((a1 * i + b1 * j) % n) + ((a2 * i + b2 * j) % n) + 1 for j in range(n)] for i in range(n)]
def is_perm(n, m):
    return sorted(v for row in square_from(n, m) for v in row) == list(range(1, n * n + 1))
def excluded_count_mod_primes(n, m):
    """for each prime l | n, how many P1(F_l) points are excluded (killed by u or v mod l)."""
    a1, b1, a2, b2 = m; out = {}
    for l in primes_of(n):
        pts = [(1, q) for q in range(l)] + [(0, 1)]
        bad = sum(1 for (p, q) in pts if (a1 * p + b1 * q) % l == 0 or (a2 * p + b2 * q) % l == 0)
        out[l] = bad
    return out
def search(n, want):
    """exhaustive search for a unit-determinant matrix making every direction in `want` constant."""
    for a1 in range(n):
        for b1 in range(n):
            for a2 in range(n):
                for b2 in range(n):
                    D = a1 * b2 - a2 * b1
                    if gcd(abs(D) % n if D % n else n, n) != 1: continue
                    if all(is_const(n, (a1, b1, a2, b2), p, q) for (p, q) in want):
                        return [a1, b1, a2, b2]
    return None
ROW, COL, DIAG, ANTI = (1, 0), (0, 1), (1, 1), (1, -1)
def run(ns, mats_for_U1):
    U1 = []
    for n in ns:
        for m in mats_for_U1:
            D = m[0] * m[3] - m[2] * m[1]
            U1.append({'n': n, 'mat': list(m), 'det': D, 'coprime': gcd(abs(D), n) == 1 if D else False,
                       'is_perm': is_perm(n, m)})
    U2 = []
    for n in ns:
        for m in mats_for_U1:
            D = m[0] * m[3] - m[2] * m[1]
            if not D or gcd(abs(D), n) != 1: continue
            ec = excluded_count_mod_primes(n, m)
            U2.append({'n': n, 'mat': list(m), 'excluded_per_prime': ec, 'all_two': all(v == 2 for v in ec.values())})
    U3 = []   # even n: can rows and columns both be constant?
    for n in [x for x in ns if x % 2 == 0]:
        U3.append({'n': n, 'found': search(n, [ROW, COL])})
    U4 = []   # 3 | n: rows, columns and a diagonal
    for n in [x for x in ns if x % 3 == 0]:
        U4.append({'n': n, 'found_diag': search(n, [ROW, COL, DIAG]), 'found_anti': search(n, [ROW, COL, ANTI])})
    U5 = []   # gcd(n,6)=1: fully pandiagonal
    for n in [x for x in ns if gcd(x, 6) == 1 and x > 1]:
        U5.append({'n': n, 'found': search(n, [ROW, COL, DIAG, ANTI])})
    U6 = []   # de la Loubere's excluded pair mod 3
    for n in [x for x in ns if x % 3 == 0]:
        l = 3; pts = [(1, q) for q in range(l)] + [(0, 1)]
        bad = [list(pt) for pt in pts if (pt[0] + pt[1]) % l == 0 or (pt[0] + 2 * pt[1]) % l == 0]
        U6.append({'n': n, 'dlL_excluded_mod_3': bad, 'is_the_two_diagonals': sorted(bad) == sorted([[1, 1], [1, 2]])})
    return {'U1': U1, 'U2': U2, 'U3': U3, 'U4': U4, 'U5': U5, 'U6': U6}
if __name__ == '__main__':
    NS = list(range(4, 26))
    MATS = [(1, 1, 1, 2), (1, 2, 2, 1), (1, 1, 2, 3), (2, 1, 1, 1), (1, 1, 2, 2), (1, 3, 2, 1), (1, 0, 0, 1), (2, 3, 3, 5)]
    r = run(NS, MATS)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print('U3 even-n rows+cols found:', [(x['n'], x['found']) for x in r['U3']][:4])
    print('U4 3|n rows+cols+diag found:', [(x['n'], x['found_diag']) for x in r['U4']][:4])
    print('U5 pandiagonal found:', [(x['n'], x['found']) for x in r['U5']][:4])
