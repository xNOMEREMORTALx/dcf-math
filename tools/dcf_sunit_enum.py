"""dcf_sunit_enum.py - development tool (lead L4373-S1, not a graded round). Gary NOMEREMORTAL Mason. MIT.
Enumerates every coprime S-unit triple a + b = c (1 <= a <= b, gcd(a,b) = 1, a, b, c S-smooth, c <= B)
for S = {2,3,5} and S = {2,3,5,7}, then derives the primitive hydrogen pairs (n1, n2): coprime, with
n1, n2, n2-n1, n2+n1 all S-smooth. Every such pair is a triple with c = n2 and {a, b} = {n1, n2-n1}
plus the extra condition that n2 + n1 is S-smooth.
Usage: python3 -I dcf_sunit_enum.py BOUND_EXPONENT OUT.json"""
import sys, json
import numpy as np

def smooth(P, B):
    out = [1]
    for p in P:
        nxt = []
        for v in out:
            while v <= B:
                nxt.append(v); v *= p
        out = nxt
    return sorted(out)

def support(v, P):
    m = 0
    for i, p in enumerate(P):
        if v % p == 0: m |= 1 << i
    return m

def is_smooth(n, P):
    for p in P:
        while n % p == 0: n //= p
    return n == 1

def triples(P, B):
    S = smooth(P, B)
    arr = np.array(S, dtype=np.int64)
    masks = np.array([support(v, P) for v in S])
    groups = {m: arr[masks == m] for m in range(1 << len(P))}
    found = []
    for ma, A in groups.items():
        for mb, Bv in groups.items():
            if ma & mb: continue
            if len(A) == 0 or len(Bv) == 0: continue
            for a in A.tolist():
                bb = Bv[(Bv >= a) & (Bv <= B - a)]
                if len(bb) == 0: continue
                c = bb + a
                hit = np.isin(c, arr, assume_unique=False)
                for b in bb[hit].tolist():
                    if a == b and a != 1: continue
                    found.append((a, b, a + b))
    found = sorted(set(found), key=lambda t: (t[2], t[0]))
    return found, len(S)

def pairs_from(tri, P):
    out = set()
    for a, b, c in tri:
        for n1 in {a, b}:
            if is_smooth(c + n1, P): out.add((n1, c))
    return sorted(out, key=lambda t: (t[1], t[0]))

def main(exp, out):
    B = 10 ** int(exp)
    res = {'bound': B}
    for name, P in (('S5', (2, 3, 5)), ('S7', (2, 3, 5, 7))):
        tri, ns = triples(P, B)
        res[name] = {'n_smooth': ns, 'triples': tri, 'pairs': pairs_from(tri, P)}
    json.dump(res, open(out, 'w'))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
