"""dcf_ident_L4189.py - DCF L4189 harness: the exact remainder identity behind the alternating block sum,
and the master weighted-digit-sum law in bases 2..16. Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
Claim: for the strict period of 1/n in base b split into c = L/a blocks of a digits with c even,
  n * S  =  T * (b^a + 1),   where  S = sum_k (-1)^k B_k  and  T = sum_k (-1)^k (b^(ak) mod n)."""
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
def blocks(p, a, b):
    out = []
    for i in range(len(p) // a):
        v = 0
        for d in p[i * a:(i + 1) * a]: v = v * b + d
        out.append(v)
    return out
def S_of(p, a, b): return sum((-1) ** k * v for k, v in enumerate(blocks(p, a, b)))
def T_of(n, a, c, b): return sum((-1) ** k * pow(b, a * k, n) for k in range(c))
def W(p, x, m):
    L = len(p); s = 0
    for i, d in enumerate(p): s = (s + d * pow(x, L - 1 - i, m)) % m
    return s
def run(lo, hi, bases, amax, ms):
    k1 = k2 = k6 = 0; cases = 0; zero = 0; expl = 0; k3 = 0; mcases = 0
    ex1 = []; ex6 = []
    for b in bases:
        for n in range(lo, hi + 1):
            if gcd(n, b) != 1: continue
            p = period_b(n, b); L = len(p)
            if not p: continue
            for a in range(1, amax + 1):
                if L % a: continue
                c = L // a
                if c % 2: continue
                cases += 1
                S = S_of(p, a, b); T = T_of(n, a, c, b); M = b ** a + 1
                if n * S != T * M:
                    k1 += 1
                    if len(ex1) < 5: ex1.append([b, n, a, S, T])
                if (S == 0) != (T == 0): k2 += 1
                if gcd(n, M) == 1 and S % M:
                    k6 += 1
                    if len(ex6) < 5: ex6.append([b, n, a, S])
                if S == 0:
                    zero += 1
                    if c % 4 == 0 and (pow(b, L // 2, n) + 1) % n == 0: expl += 1
            for m in ms:
                t = ordm(b, m)
                if not t or L % t or gcd(n, m) != 1: continue
                mcases += 1
                if W(p, b % m, m): k3 += 1
    return {'range': [lo, hi], 'bases': bases, 'amax': amax, 'master_moduli': ms,
            'cases': cases, 'K1_identity_violations': k1, 'K1_examples': ex1,
            'K2_vanish_disagreements': k2, 'K6_L4181_violations': k6, 'K6_examples': ex6,
            'K3_master_cases': mcases, 'K3_master_violations': k3,
            'K4_zero_count': zero, 'K4_share_zero': round(zero / cases, 6) if cases else None,
            'K5_explained': expl, 'K5_share_explained': round(expl / zero, 6) if zero else None}
if __name__ == '__main__':
    json.dump(run(400, 1500, list(range(2, 17)), 6, [3, 7, 11, 13, 17, 19, 23, 37, 41, 73, 101, 137]),
              open(sys.argv[1], 'w'), indent=1)
    print(open(sys.argv[1]).read()[:1200])
