"""dcf_qameah_L4213.py - DCF L4213 harness: can a linear construction be pandiagonal AND complement-paired at once
(lead E30)? Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
A(i,j) = n*((a1 i + b1 j + c1) mod n) + ((a2 i + b2 j + c2) mod n) + 1."""
import sys, json
from math import gcd
def sq_of(n, m, c1, c2):
    a1, b1, a2, b2 = m
    return [[n * ((a1 * i + b1 * j + c1) % n) + ((a2 * i + b2 * j + c2) % n) + 1 for j in range(n)] for i in range(n)]
def dir_sums(n, sq, step):
    out = []
    for t in range(n):
        tot = 0; x, y = 0, t
        for _ in range(n):
            tot += sq[x][y]; x, y = (x + step[0]) % n, (y + step[1]) % n
        out.append(tot)
    return out
def is_perm(n, sq): return sorted(v for row in sq for v in row) == list(range(1, n * n + 1))
def pandiagonal(n, sq):
    M = n * (n * n + 1) // 2
    return all(len(set(dir_sums(n, sq, st))) == 1 and dir_sums(n, sq, st)[0] == M
               for st in [(1, 0), (0, 1), (1, 1), (1, -1)])
def complement(n, sq, r, s):
    return all(sq[i][j] + sq[(2 * r - i) % n][(2 * s - j) % n] == n * n + 1
               for i in range(n) for j in range(n))
def pair_count(n, sq, r, s):
    return sum(1 for i in range(n) for j in range(n)
               if sq[i][j] + sq[(2 * r - i) % n][(2 * s - j) % n] == n * n + 1)
def constants_for(n, m, r, s):
    a1, b1, a2, b2 = m; inv2 = pow(2, -1, n)
    return (inv2 * ((n - 1) - 2 * r * a1 - 2 * s * b1)) % n, (inv2 * ((n - 1) - 2 * r * a2 - 2 * s * b2)) % n
def count_pandiagonal_matrices(n):
    tot = 0
    for a1 in range(n):
        for b1 in range(n):
            for a2 in range(n):
                for b2 in range(n):
                    D = a1 * b2 - a2 * b1
                    if gcd(abs(D) % n if D % n else n, n) != 1: continue
                    ok = True
                    for (p, q) in [(1, 0), (0, 1), (1, 1), (1, -1)]:
                        if gcd((a1 * p + b1 * q) % n, n) != 1 or gcd((a2 * p + b2 * q) % n, n) != 1:
                            ok = False; break
                    tot += ok
    return tot
def run(ns, mats):
    V1 = []; V3 = []; V4 = []; V5 = []
    for n in ns:
        r = s = n // 2
        for m in mats:
            a1, b1, a2, b2 = m; D = a1 * b2 - a2 * b1
            if gcd(abs(D) % n if D % n else n, n) != 1: continue
            c1, c2 = constants_for(n, m, r, s)
            sq = sq_of(n, m, c1, c2)
            V1.append({'n': n, 'mat': list(m), 'c1': c1, 'c2': c2,
                       'complement': complement(n, sq, r, s),
                       'centre': sq[r][s], 'want_centre': (n * n + 1) // 2,
                       'is_perm': is_perm(n, sq)})
        # V3: the payoff square, matrix (1,2,1,3)
        if gcd(n, 6) == 1:
            m = (1, 2, 1, 3); c1, c2 = constants_for(n, m, r, s)
            sq = sq_of(n, m, c1, c2)
            V3.append({'n': n, 'c1': c1, 'c2': c2, 'is_perm': is_perm(n, sq),
                       'pandiagonal': pandiagonal(n, sq), 'complement': complement(n, sq, r, s),
                       'centre': sq[r][s], 'want_centre': (n * n + 1) // 2,
                       'lines_at_M': 4 * n if pandiagonal(n, sq) else None,
                       'n_matrices': count_pandiagonal_matrices(n) if n <= 13 else None})
            # V5: the L4209 square used c1 = c2 = 0; how many cells paired then?
            sq0 = sq_of(n, m, 0, 0)
            V5.append({'n': n, 'paired_with_zero_constants': pair_count(n, sq0, r, s),
                       'paired_with_correct_constants': pair_count(n, sq, r, s), 'cells': n * n})
        # V4: de la Loubere also complement-pairs, about a unique centre
        if n % 2 == 1:
            m = (1, 1, 1, 2); c1, c2 = (n + 1) // 2, 1
            sq = sq_of(n, m, c1, c2)
            hits = [[rr, ss, sq[rr][ss]] for rr in range(n) for ss in range(n) if complement(n, sq, rr, ss)]
            V4.append({'n': n, 'centres': hits, 'unique': len(hits) == 1,
                       'centre_is_half': len(hits) == 1 and hits[0][2] == (n * n + 1) // 2})
    return {'V1': V1, 'V3': V3, 'V4': V4, 'V5': V5}
if __name__ == '__main__':
    NS = [11, 13, 17, 19, 23, 25, 29, 31]
    MATS = [(1, 2, 1, 3), (1, 1, 1, 2), (2, 1, 1, 1), (1, 3, 2, 1), (2, 3, 3, 5)]
    r = run(NS, MATS)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print(json.dumps(r['V3'], indent=1)[:900])
