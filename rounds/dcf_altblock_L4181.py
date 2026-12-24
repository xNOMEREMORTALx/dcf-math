"""dcf_altblock_L4181.py - DCF L4181 harness: the b^a + 1 companion to Midy/Martin block sums.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic only.
Convention: A(period) = sum_i (-1)^i d_i over i = 1..L (first digit negative), as in L4177.
Block version: split the period into c blocks of a digits (L = a*c); B_k is the k-th block read as a
base-b number; S = sum_k (-1)^k B_k, the first block negative."""
import sys, json
def gcd(x, y):
    while y: x, y = y, x % y
    return x
def period_b(n, b):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= b; ds.append(r // n); r %= n
    if not r: return []
    return ds[seen[r]:]
def A(p): return sum((-1) ** (i + 1) * d for i, d in enumerate(p))
def is_midy(p, b):
    L = len(p)
    return L % 2 == 0 and all(p[j] + p[j + L // 2] == b - 1 for j in range(L // 2))
def blocks(p, a, b):
    out = []
    for i in range(len(p) // a):
        v = 0
        for d in p[i * a:(i + 1) * a]: v = v * b + d
        out.append(v)
    return out
def part_A(lo, hi, bases):
    g1 = g2 = g3 = g4 = 0; ex = []; cases = 0
    for b in bases:
        for n in range(lo, hi + 1):
            if gcd(n, b) != 1: continue
            p = period_b(n, b); L = len(p)
            if not p or L % 2: continue
            a = A(p); md = is_midy(p, b); cases += 1
            if gcd(n, b + 1) == 1 and a % (b + 1): g1 += 1; ex.append(['G1', b, n, a])
            if md and L % 4 == 0 and a != 0: g2 += 1; ex.append(['G2', b, n, a])
            if md and L % 4 == 2 and a % 2 != (b - 1) % 2: g3 += 1; ex.append(['G3', b, n, a])
            if A(p[::-1]) != -a: g4 += 1; ex.append(['G4', b, n, a])
    return {'cases': cases, 'G1': g1, 'G2': g2, 'G3': g3, 'G4': g4, 'examples': ex[:20]}
def part_B(lo, hi, amax=8):
    viol = []; cases = 0; zero = 0; c0 = z0 = c2 = z2 = 0
    e73 = {'div_but_gcd_gt1': 0, 'notdiv_but_gcd_1': 0, 'checked': 0, 'exception_ns': []}
    for n in range(lo, hi + 1):
        if n % 2 == 0 or n % 5 == 0: continue
        p = period_b(n, 10); L = len(p)
        if not p: continue
        for a in range(1, amax + 1):
            if L % a: continue
            c = L // a
            if c % 2: continue
            M = 10 ** a + 1
            B = blocks(p, a, 10); S = sum((-1) ** (k + 1) * v for k, v in enumerate(B))
            if gcd(n, M) == 1:
                cases += 1
                if S % M: viol.append([n, a, c, S, M])
                zero += (S == 0)
                if c % 4 == 0: c0 += 1; z0 += (S == 0)
                else: c2 += 1; z2 += (S == 0)
            if a == 4:
                e73['checked'] += 1
                d = (S % 10001 == 0); g = (gcd(n, 10001) == 1)
                if d and not g: e73['div_but_gcd_gt1'] += 1
                if (not d) and g: e73['notdiv_but_gcd_1'] += 1
                if not g and len(e73['exception_ns']) < 12: e73['exception_ns'].append([n, gcd(n, 10001), d])
    return {'cases': cases, 'G5_violations': len(viol), 'examples': viol[:10],
            'share_zero': round(zero / cases, 6) if cases else None,
            'share_zero_c0mod4': round(z0 / c0, 6) if c0 else None,
            'share_zero_c2mod4': round(z2 / c2, 6) if c2 else None,
            'c0_cases': c0, 'c2_cases': c2, 'G6_73_137': e73}
if __name__ == '__main__':
    out = {'partA': part_A(400, 2000, list(range(2, 17))), 'partB': part_B(3001, 30000)}
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print(json.dumps(out, indent=1)[:1600])
