"""dcf_master_L4185.py - DCF L4185 harness: the master weighted-digit-sum law.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
For the strict period d_1..d_L of 1/n in base b, define the digit polynomial D(x) = sum_i d_i x^(L-i).
Then D(b) = R, the repetend integer. For any modulus m coprime to b, taking x = b mod m gives
D(x) = R (mod m). The law tested here: if ord_m(b) divides L and gcd(n, m) = 1, then m divides D(b mod m)."""
import sys, json
def gcd(x, y):
    while y: x, y = y, x % y
    return x
def period_b(n, b=10):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= b; ds.append(r // n); r %= n
    if not r: return []
    return ds[seen[r]:]
def ordm(b, m):
    if gcd(b, m) != 1: return None
    k, r = 1, b % m
    while r != 1:
        r = r * b % m; k += 1
        if k > m: return None
    return k
def W(p, x, m):
    L = len(p); s = 0
    for i, d in enumerate(p): s = (s + d * pow(x, L - 1 - i, m)) % m
    return s
def blocksum(p, a, b, sign):
    out = []
    for i in range(len(p) // a):
        v = 0
        for d in p[i * a:(i + 1) * a]: v = v * b + d
        out.append(v)
    return sum((sign ** (k + 1)) * v for k, v in enumerate(out))
def run(ms, lo, hi, b=10):
    viol = []; cases = 0
    fail_cases = 0; fail_zero = 0
    disagree = 0; checked_special = 0
    for m in ms:
        t = ordm(b, m)
        if not t: continue
        for n in range(lo, hi + 1):
            if gcd(n, b) != 1: continue
            p = period_b(n, b); L = len(p)
            if not p or L % t: continue
            w = W(p, b % m, m)
            if gcd(n, m) == 1:
                cases += 1
                if w: viol.append([m, n, L, w])
            else:
                fail_cases += 1; fail_zero += (w == 0)
    # cross-check against the L4177 / L4181 special cases
    for n in range(lo, hi + 1):
        if gcd(n, b) != 1: continue
        p = period_b(n, b); L = len(p)
        if not p: continue
        for a in (1, 2, 3, 4):
            if L % a: continue
            c = L // a
            if c % 2: continue
            M = b ** a + 1
            if gcd(n, M) != 1: continue
            checked_special += 1
            S = blocksum(p, a, b, -1)
            if (S % M == 0) != (W(p, b % M, M) == 0): disagree += 1
    return {'range': [lo, hi], 'moduli': ms, 'cases': cases, 'H1_violations': len(viol),
            'examples': viol[:10], 'H2_special_checked': checked_special, 'H2_disagreements': disagree,
            'H3_hypothesis_fails_cases': fail_cases,
            'H3_share_W_zero': round(fail_zero / fail_cases, 6) if fail_cases else None}
if __name__ == '__main__':
    MS = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 73, 89, 101, 137, 239, 271, 353, 449, 9091]
    json.dump(run(MS, 601, 6000), open(sys.argv[1], 'w'), indent=1)
    print(open(sys.argv[1]).read()[:900])
