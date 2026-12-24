"""dcf_siamese_L4201.py - DCF L4201 harness: the closed form of the de la Loubere square, the exact rule for which
lattice directions give offset-independent loop sums (leads E21 and E22), and the -n, 0, +n deviation law.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic."""
import sys, json
from math import gcd
def siamese(n):
    sq = [[0] * n for _ in range(n)]
    i, j = 0, n // 2
    for k in range(1, n * n + 1):
        sq[i][j] = k
        ni, nj = (i - 1) % n, (j + 1) % n
        if sq[ni][nj]: i = (i + 1) % n
        else: i, j = ni, nj
    return sq
def closed(n, i, j):
    """the proposed closed form."""
    return n * ((i + j + (n + 1) // 2) % n) + ((i + 2 * j + 1) % n) + 1
def dir_sums(sq, p, q):
    """the n loop sums in direction (p,q), one per starting offset along the other axis."""
    n = len(sq); out = []
    for s in range(n):
        tot = 0; x, y = 0, s
        for _ in range(n):
            tot += sq[x][y]; x, y = (x + p) % n, (y + q) % n
        out.append(tot)
    return out
def run(ns, dirs):
    R1 = []; R2 = []; R3 = []
    for n in ns:
        sq = siamese(n)
        R1.append({'n': n, 'closed_form_matches': all(sq[i][j] == closed(n, i, j)
                                                      for i in range(n) for j in range(n))})
        M = n * (n * n + 1) // 2
        for (p, q) in dirs:
            if gcd(gcd(p, q), n) != 1: continue      # only primitive loops of full length n
            s = dir_sums(sq, p, q)
            const = len(set(s)) == 1
            # the predicted rule: offset-independent iff both component coefficients are units mod n
            pred = gcd((p + q) % n, n) == 1 and gcd((p + 2 * q) % n, n) == 1
            R2.append({'n': n, 'dir': [p, q], 'constant': const, 'predicted': pred,
                       'agree': const == pred, 'value_is_M': const and s[0] == M,
                       'distinct': len(set(s))})
        if n % 3 == 0:
            s = dir_sums(sq, 1, 1)
            ok = all(s[off] - M == n * (((2 * off + 1) % 3) - 1) for off in range(n))
            R3.append({'n': n, 'deviation_law_holds': ok,
                       'deviations': sorted(set(v - M for v in s))})
    return {'R1_closed_form': R1, 'R2_direction_rule': R2, 'R3_deviation_law': R3,
            'R2_disagreements': sum(1 for r in R2 if not r['agree']), 'R2_cases': len(R2),
            'R2_constant_not_M': sum(1 for r in R2 if r['constant'] and not r['value_is_M'])}
if __name__ == '__main__':
    NS = list(range(17, 46, 2))
    DIRS = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (1, -2), (3, 1), (1, 3), (3, 2), (2, 3), (1, 4), (4, 1)]
    r = run(NS, DIRS)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print(json.dumps({k: v for k, v in r.items() if not k.startswith('R2_direction')}, indent=1)[:1100])
