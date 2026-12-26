"""dcf_mult_L4265.py - DCF L4265 harness: the multiplier-offset law in reciprocal periods.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
Claim: if two equal-length windows A, B of the period of 1/n satisfy A = k*B exactly, then their offset
is forced to be the discrete logarithm of k base 10 modulo n."""
import sys, json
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
def pairs_for(s, k, widths):
    """all clean equal-length window pairs with A = k*B, and their offsets."""
    L = len(s); dd = s * 2; out = []
    for w in widths:
        for a in range(L):
            B = int(dd[a:a + w])
            A = k * B
            t = str(A)
            if len(t) != w: continue
            b = dd.find(t)
            if 0 <= b < L: out.append({'w': w, 'posB': a + 1, 'posA': b + 1, 'offset': (b - a) % L})
    return out
def is_full_reptend(p, per):
    return len(per) == p - 1
def primes(lo, hi):
    s = bytearray([1]) * (hi + 1); s[0] = s[1] = 0
    i = 2
    while i * i <= hi:
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(lo, hi + 1) if s[i]]
def run(lo, hi, ks, widths):
    res = []
    for p in primes(lo, hi):
        if p in (2, 5): continue
        per = period(p)
        if not per: continue
        s = ''.join(map(str, per)); L = len(s)
        fr = is_full_reptend(p, per)
        for k in ks:
            d = dlog10(k, p)
            ps = pairs_for(s, k, widths)
            bad = [x for x in ps if d is None or x['offset'] != d % L]
            res.append({'p': p, 'L': L, 'full_reptend': fr, 'k': k, 'dlog': d,
                        'n_pairs': len(ps), 'violations': len(bad),
                        'example_bad': bad[:2]})
    return res
if __name__ == '__main__':
    KS = [2, 3, 5, 7]
    r = run(101, 400, KS, (3, 4, 5, 6))
    tot = sum(x['n_pairs'] for x in r); viol = sum(x['violations'] for x in r)
    fr = [x for x in r if x['full_reptend']]
    nfr = [x for x in r if not x['full_reptend']]
    nolog = [x for x in nfr if x['dlog'] is None]
    out = {'range': [101, 400], 'ks': KS, 'cases': len(r), 'total_pairs': tot, 'total_violations': viol,
           'full_reptend_cases': len(fr), 'non_full_reptend_cases': len(nfr),
           'fr_pairs': sum(x['n_pairs'] for x in fr), 'fr_violations': sum(x['violations'] for x in fr),
           'nfr_pairs': sum(x['n_pairs'] for x in nfr), 'nfr_violations': sum(x['violations'] for x in nfr),
           'no_dlog_cases': len(nolog), 'no_dlog_pairs': sum(x['nn'] if 'nn' in x else x['n_pairs'] for x in nolog),
           'by_k': {str(k): {'pairs': sum(x['n_pairs'] for x in r if x['k'] == k),
                             'violations': sum(x['violations'] for x in r if x['k'] == k)} for k in KS},
           'results': r[:60]}
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print('cases', out['cases'], 'total window pairs', tot, 'violations', viol)
    print('full-reptend: pairs', out['fr_pairs'], 'violations', out['fr_violations'])
    print('non-full-reptend: pairs', out['nfr_pairs'], 'violations', out['nfr_violations'])
    print('cases where k has no discrete log:', out['no_dlog_cases'], 'pairs there:', out['no_dlog_pairs'])
    print('by k:', out['by_k'])
