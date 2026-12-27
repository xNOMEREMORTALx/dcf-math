"""dcf_baseb_L4273.py - DCF L4273 harness: is the multiplier-offset bound base-general?
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
Claim: in base b, a clean equal-length window pair A = k*B in the period of 1/p has offset dlog_b(k) mod L,
provided b^w > k*p. Base 4 matters here because a genome is a base-4 string."""
import sys, json
from collections import defaultdict
def period(n, b):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= b; ds.append(r // n); r %= n
    return ds[seen[r]:] if r else []
def dlogb(t, n, b):
    if t % n == 0: return None
    r = 1
    for k in range(1, n + 1):
        r = r * b % n
        if r == t % n: return k
    return None
def digits_to_int(ds, b):
    v = 0
    for d in ds: v = v * b + d
    return v
def int_to_digits(v, b, w):
    out = []
    for _ in range(w): out.append(v % b); v //= b
    return out[::-1] if v == 0 else None
def primes(lo, hi):
    s = bytearray([1]) * (hi + 1); s[0] = s[1] = 0
    i = 2
    while i * i <= hi:
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(lo, hi + 1) if s[i]]
def run(bases, lo, hi, ks, widths):  # L4277: w<=L guard added
    inb = inbv = out = outv = 0
    by_b = defaultdict(lambda: {'in': 0, 'inv': 0, 'out': 0, 'outv': 0})
    for b in bases:
        for p in primes(lo, hi):
            if b % p == 0: continue
            per = period(p, b)
            if not per: continue
            L = len(per); dd = per + per
            idx = defaultdict(list)
            for w in widths:
                if w > L: continue
                for i in range(L): idx[(w, tuple(dd[i:i + w]))].append(i)
            for k in ks:
                d = dlogb(k, p, b)
                for w in widths:
                    if b ** w > 10 ** 12: continue
                if w > L: continue  # L4277 guard: a window must fit inside one period
                    for a in range(L):
                        B = digits_to_int(dd[a:a + w], b)
                        A = k * B
                        t = int_to_digits(A, b, w)
                        if t is None: continue
                        for q in idx.get((w, tuple(t)), ()):
                            ok = (d is not None and (q - a) % L == d % L)
                            applies = b ** w > k * p
                            if applies:
                                inb += 1; by_b[b]['in'] += 1
                                if not ok: inbv += 1; by_b[b]['inv'] += 1
                            else:
                                out += 1; by_b[b]['out'] += 1
                                if not ok: outv += 1; by_b[b]['outv'] += 1
    return {'bases': bases, 'range': [lo, hi], 'ks': ks, 'widths': list(widths),
            'in_bound_pairs': inb, 'in_bound_violations': inbv,
            'out_pairs': out, 'out_violations': outv,
            'by_base': {str(k): dict(v) for k, v in by_b.items()},
            'base4': dict(by_b[4]) if 4 in by_b else None}
if __name__ == '__main__':
    r = run([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], 301, 700, [2, 3, 5, 7, 11], (3, 4, 5, 6, 8, 10, 12))
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print('in-bound pairs', r['in_bound_pairs'], 'violations', r['in_bound_violations'])
    print('out-of-bound pairs', r['out_pairs'], 'violations', r['out_violations'])
    print('base 4 specifically:', r['base4'])
