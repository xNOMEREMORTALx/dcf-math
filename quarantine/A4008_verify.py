"""A4008 verifier v2. Position convention = the DCF rule: 1-based index after the decimal point, mpmath dps >= 12000."""
import json, sys, collections
import mpmath
from sympy import prime, isprime, fibonacci, n_order, composite
D = sys.argv[1]
C = json.load(open(f'{D}/claims2.json'))
CAP = 400000
need = max([c['key'][3] + 50 for c in C if c['key'][0] == 'firstocc' and c['key'][3] < CAP] + [c['key'][2] + 50 for c in C if c['key'][0] == 'digsum' and c['key'][2] < CAP] + [10000])
dps = max(12000, need + 200)
mpmath.mp.dps = dps + 20
CONST = {'pi': mpmath.pi, 'e': mpmath.e, 'phi': (1 + mpmath.sqrt(5)) / 2, 'sqrt2': mpmath.sqrt(2), 'sqrt3': mpmath.sqrt(3), 'sqrt5': mpmath.sqrt(5)}
S = {k: mpmath.nstr(v, dps, strip_zeros=False).split('.') for k, v in CONST.items()}
def rec(n, L):
    q, r, out = n, 1, []
    for _ in range(L): r *= 10; out.append(str(r // n)); r %= n
    return ''.join(out)
def pre_per(n):
    a = b = 0; m = n
    while m % 2 == 0: m //= 2; a += 1
    while m % 5 == 0: m //= 5; b += 1
    return max(a, b), (n_order(10, m) if m > 1 else 0)
def Dn(n):
    t, d, lo = 0, 1, 1
    while lo <= n: hi = min(n, 10 ** d - 1); t += (hi - lo + 1) * d; lo = 10 ** d; d += 1
    return t
def nth_ok(n, k, kind):
    if kind == 'prime': return k < 2_000_000 and prime(k) == n
    if kind == 'composite': return composite(k) == n
    if kind == 'triangular': return k * (k + 1) // 2 == n
    if kind == 'fibonacci': return fibonacci(k) == n or fibonacci(k - 1) == n or fibonacci(k + 1) == n
    if kind == 'square': return k * k == n
    if kind == 'hexagonal': return k * (2 * k - 1) == n
    if kind == 'pentagonal': return k * (3 * k - 1) // 2 == n
    if kind == 'star': return 6 * k * (k - 1) + 1 == n
    if kind == 'centered hexagonal': return 3 * k * (k - 1) + 1 == n
for c in C:
    k = c['key']; t = k[0]; note = ''
    if t == 'firstocc':
        _, cn, s, n = k
        if n >= CAP: c['ok'] = None; c['note'] = 'beyond %d digits: untestable here' % CAP; continue
        dec = S[cn][1]; f = dec.find(str(s)) + 1
        ok = (f == n); c['computed'] = f
        if not ok:
            if f in (n - 1, n + 1): note = 'off by one (counting convention)'
            elif dec[n - 1:n - 1 + len(str(s))] == str(s): note = 'occurs at N but is not the first occurrence'
            elif (S[cn][0] + dec)[n - 1:n - 1 + len(str(s))] == str(s): note = 'true if the integer digit counts as position 1'
    elif t == 'digsum':
        _, cn, K, s = k; dec = S[cn][1]; a = sum(map(int, dec[:K])); b = int(S[cn][0]) + sum(map(int, dec[:K - 1]))
        ok = s in (a, b); c['computed'] = a
        note = '' if s == a else ('true counting the integer digit' if s == b else '')
    elif t == 'recsum':
        _, n, s = k; p0, p = pre_per(n); d = rec(n, p0 + p)[p0:]; ok = sum(map(int, d)) == s; c['computed'] = sum(map(int, d))
    elif t == 'slots':
        _, n, s = k; ok = Dn(n) == s; c['computed'] = Dn(n)
    elif t == 'nth':
        _, n, kk, kind = k; ok = bool(nth_ok(n, kk, kind))
    elif t == 'recip':
        _, n, digs, per = k; true = rec(n, len(digs)); p0, p = pre_per(n)
        dok = true == digs; pok = (per == p); ok = dok and pok; c['computed'] = p
        note = ('digits ok' if dok else 'digits wrong') + ', ' + ('period ok' if pok else 'period wrong (true %d)' % p)
    elif t == 'fivepos':
        _, n, d, pos = k; p0, p = pre_per(n); L = p0 + p; s = rec(n, max(L, max(pos) if pos else 0))
        true = tuple(i + 1 for i, ch in enumerate(s[:L]) if ch == str(d))
        ok = tuple(pos) == true; c['computed'] = list(true)
        if not ok:
            st = set(pos); tt = set(true)
            note = f'claimed {len(pos)}, true {len(true)}, missing {sorted(tt - st)[:8]}, extra {sorted(st - tt)[:8]}'
    c['ok'] = ok; c['note'] = note
json.dump(C, open(f'{D}/verified2.json', 'w'), ensure_ascii=False)
tab = collections.defaultdict(lambda: [0, 0])
tab = collections.defaultdict(lambda: [0, 0, 0])
for c in C: tab[(c['who'], c['key'][0])][0 if c['ok'] else 2 if c['ok'] is None else 1] += 1
for k, (a, b, u) in sorted(tab.items()): print(k, 'true', a, 'false', b, 'untestable', u)
print('dps used', dps)
