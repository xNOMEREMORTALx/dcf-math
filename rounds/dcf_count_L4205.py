"""dcf_count_L4205.py - DCF L4205 harness: closed-form count of the constant-sum directions of a linear magic-square
construction (leads E24 and E25). Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
A construction is a pair of linear forms u = a1 p + b1 q, v = a2 p + b2 q with determinant D = a1 b2 - a2 b1.
A direction (p,q) gives an offset-independent loop sum iff both forms are units mod n."""
import sys, json
from math import gcd
def phi(n):
    r = n; m = n; p = 2; fs = set()
    while p * p <= m:
        while m % p == 0: fs.add(p); m //= p
        p += 1
    if m > 1: fs.add(m)
    for q in fs: r -= r // q
    return r
def primes_of(n):
    fs = set(); m = n; p = 2
    while p * p <= m:
        while m % p == 0: fs.add(p); m //= p
        p += 1
    if m > 1: fs.add(m)
    return sorted(fs)
def count_pairs(n, a1, b1, a2, b2):
    return sum(1 for p in range(n) for q in range(n)
               if gcd((a1 * p + b1 * q) % n, n) == 1 and gcd((a2 * p + b2 * q) % n, n) == 1)
def count_lines(n, a1, b1, a2, b2):
    seen = set(); lines = 0
    units = [l for l in range(1, n) if gcd(l, n) == 1]
    for p in range(n):
        for q in range(n):
            if gcd((a1 * p + b1 * q) % n, n) != 1 or gcd((a2 * p + b2 * q) % n, n) != 1: continue
            if (p, q) in seen: continue
            lines += 1
            for l in units: seen.add((l * p % n, l * q % n))
    return lines
def predicted(n, a1, b1, a2, b2):
    """phi(n)^2 times prod over primes l | gcd(D,n) of l/(l-1); 0 if a row vanishes mod such an l."""
    D = a1 * b2 - a2 * b1
    val = phi(n) ** 2
    for l in primes_of(n):
        if D % l == 0:
            if (a1 % l == 0 and b1 % l == 0) or (a2 % l == 0 and b2 % l == 0): return 0
            val = val * l // (l - 1)
    return val
def run(ns, mats):
    out = []
    for (a1, b1, a2, b2) in mats:
        D = a1 * b2 - a2 * b1
        for n in ns:
            cp = count_pairs(n, a1, b1, a2, b2)
            pr = predicted(n, a1, b1, a2, b2)
            rec = {'n': n, 'mat': [a1, b1, a2, b2], 'det': D, 'gcd_det_n': gcd(abs(D), n) if D else n,
                   'pairs': cp, 'predicted': pr, 'agree': cp == pr, 'phi2': phi(n) ** 2}
            if (a1, b1, a2, b2) == (1, 1, 1, 2):
                rec['lines'] = count_lines(n, a1, b1, a2, b2); rec['phi'] = phi(n)
                rec['lines_eq_phi'] = rec['lines'] == rec['phi']
                rec['diag_11_constant'] = gcd((1 + 1) % n, n) == 1 and gcd((1 + 2) % n, n) == 1
                rec['gcd_n_6_is_1'] = gcd(n, 6) == 1
                rec['antidiag_constant'] = gcd((1 - 1) % n, n) == 1 and gcd((1 - 2) % n, n) == 1
            out.append(rec)
    return out
if __name__ == '__main__':
    NS = list(range(26, 81))
    MATS = [(1, 1, 1, 2), (1, 2, 2, 1), (1, 1, 2, 3), (1, 3, 2, 1), (2, 1, 1, 3), (1, 1, 3, 1), (1, 4, 2, 3), (3, 1, 1, 2)]
    r = run(NS, MATS)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    dl = [x for x in r if x['mat'] == [1, 1, 1, 2]]
    print('de la Loubere rows:', len(dl), ' lines==phi all:', all(x['lines_eq_phi'] for x in dl),
          ' pairs==phi^2 all:', all(x['pairs'] == x['phi2'] for x in dl))
    print('all mats: disagreements =', sum(1 for x in r if not x['agree']), 'of', len(r))
