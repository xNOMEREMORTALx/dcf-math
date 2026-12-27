"""dcf_bound_L4269.py - DCF L4269 harness: the window-width bound that governs the multiplier-offset law.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
THEOREM CANDIDATE: for equal-length windows A, B of the period of 1/p with A = k*B exactly, if 10^w > k*p then
the offset is forced to be dlog10(k) mod L. Below that bound, carry accidents are possible."""
import sys, json
from collections import defaultdict
def period(n, b=10):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= b; ds.append(r // n); r %= n
    return ds[seen[r]:] if r else []
def dlog10(t, n):
    if t % n == 0: return None
    r = 1
    for k in range(1, n + 1):
        r = r * 10 % n
        if r == t % n: return k
    return None
def primes(lo, hi):
    s = bytearray([1]) * (hi + 1); s[0] = s[1] = 0
    i = 2
    while i * i <= hi:
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(lo, hi + 1) if s[i]]
def run(lo, hi, ks, widths):
    inb_pairs = inb_viol = out_pairs = out_viol = 0
    k2_small_p = k2_large_p = 0
    by_k = defaultdict(lambda: {'in_bound_pairs': 0, 'in_bound_viol': 0, 'out_pairs': 0, 'out_viol': 0})
    examples = []
    for p in primes(lo, hi):
        if p in (2, 5): continue
        per = period(p)
        if not per: continue
        s = ''.join(map(str, per)); L = len(s); dd = s * 2
        idx = defaultdict(list)
        for w in widths:
            for i in range(L): idx[(w, dd[i:i + w])].append(i)
        for k in ks:
            d = dlog10(k, p)
            for w in widths:
                for a in range(L):
                    B = int(dd[a:a + w]); A = k * B; t = str(A)
                    if len(t) != w: continue
                    for b in idx.get((w, t), ()):
                        ok = (d is not None and (b - a) % L == d % L)
                        applies = 10 ** w > k * p
                        if applies:
                            inb_pairs += 1; by_k[k]['in_bound_pairs'] += 1
                            if not ok:
                                inb_viol += 1; by_k[k]['in_bound_viol'] += 1
                                if len(examples) < 5: examples.append({'p': p, 'k': k, 'w': w, 'a': a + 1, 'b': b + 1, 'dlog': d, 'offset': (b - a) % L})
                        else:
                            out_pairs += 1; by_k[k]['out_pairs'] += 1
                            if not ok: out_viol += 1; by_k[k]['out_viol'] += 1
                        if k == 2 and w == 3 and not ok:
                            if p < 500: k2_small_p += 1
                            else: k2_large_p += 1
    return {'range': [lo, hi], 'ks': ks, 'widths': list(widths),
            'in_bound_pairs': inb_pairs, 'in_bound_violations': inb_viol,
            'out_of_bound_pairs': out_pairs, 'out_of_bound_violations': out_viol,
            'examples_in_bound_violations': examples,
            'k2_w3_violations_p_lt_500': k2_small_p, 'k2_w3_violations_p_ge_500': k2_large_p,
            'by_k': {str(k): dict(v) for k, v in by_k.items()}}
if __name__ == '__main__':
    r = run(401, 900, [2, 3, 5, 7, 11], (2, 3, 4, 5, 6))
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print('in-bound pairs', r['in_bound_pairs'], 'violations', r['in_bound_violations'])
    print('out-of-bound pairs', r['out_of_bound_pairs'], 'violations', r['out_of_bound_violations'])
    print('k=2 w=3 violations: p<500', r['k2_w3_violations_p_lt_500'], ' p>=500', r['k2_w3_violations_p_ge_500'])
