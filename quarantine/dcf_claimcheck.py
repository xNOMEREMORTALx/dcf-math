"""dcf_claimcheck.py - DCF quarantine harness (L4001). Gary NOMEREMORTAL Mason. MIT.
Checks atomic numerical claims exactly. Input: CSV with columns id,source,type,args,claimed
types:
  const_pos      args=CONST|STRING            claimed=position (Convention A: pos 1 = first digit after the point; 0 = absent in 10,000)
  const_sum      args=CONST|a|b               claimed=digit sum of positions a..b inclusive
  recip_period   args=n                       claimed=period length of 1/n
  recip_sum      args=n                       claimed=digit sum of one period of 1/n
  recip_pos      args=n|STRING                claimed=first position in the expansion of 1/n (pre-period + 2 periods; Convention A)
  prime          args=k                       claimed=k-th prime
  primepi        args=p                       claimed=index of prime p
  D              args=n                       claimed=D(n), digits used writing 1..n
  G              args=n                       claimed=G(n) (sum first two digits, keep rest)
  factor         args=n                       claimed=factorisation like 2^3*7
  fibmod         args=m|r|N                   claimed=first index k<=N with F_k mod m == r
  expr           args=python arithmetic       claimed=value (integers/fractions only; evaluated with Fraction)
Output: one row per claim with PASS/FAIL/ERROR and the computed value."""
import sys, csv, mpmath, sympy
from fractions import Fraction
mpmath.mp.dps = 12000
_C = {}
def digits(name):
    if name not in _C:
        x = {'pi':mpmath.pi,'phi':mpmath.phi,'e':mpmath.e}.get(name) or mpmath.sqrt(int(name[4:]))  # sqrtN
        _C[name] = mpmath.nstr(x, 10050, strip_zeros=False).split('.')[1][:10000]
    return _C[name]
def recip(n):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= 10; ds.append(r // n); r %= n
    if not r: return ''.join(map(str, ds)), ''
    i = seen[r]; return ''.join(map(str, ds[:i])), ''.join(map(str, ds[i:]))
def D(n): return sum(len(str(k)) for k in range(1, n+1))
def G(n):
    s = str(n)
    return sum(map(int, s)) if len(s) <= 2 else int(str(int(s[0])+int(s[1])) + s[2:])
def check(t, a, claimed):
    p = a.split('|')
    if t == 'const_pos': v = digits(p[0]).find(p[1]) + 1
    elif t == 'const_sum': v = sum(int(c) for c in digits(p[0])[int(p[1])-1:int(p[2])])
    elif t == 'recip_period': v = len(recip(int(p[0]))[1])
    elif t == 'recip_sum': v = sum(map(int, recip(int(p[0]))[1]))
    elif t == 'recip_pos':
        pre, b = recip(int(p[0])); v = (pre + b*2).find(p[1]) + 1
    elif t == 'prime': v = sympy.prime(int(p[0]))
    elif t == 'primepi': v = int(sympy.primepi(int(p[0])))
    elif t == 'D': v = D(int(p[0]))
    elif t == 'G': v = G(int(p[0]))
    elif t == 'factor': v = '*'.join(f'{q}^{e}' if e > 1 else str(q) for q, e in sorted(sympy.factorint(int(p[0])).items()))
    elif t == 'fibmod':
        m, r, N = map(int, p); a0, b0, v = 0, 1, 0
        for k in range(N+1):
            if a0 % m == r: v = k; break
            a0, b0 = b0, a0+b0
    elif t == 'expr': v = eval(a, {'__builtins__': {}, 'F': Fraction})
    else: raise ValueError(t)
    ok = str(v).replace(' ', '') == str(claimed).replace(' ', '')
    return ok, v
if __name__ == '__main__':
    w = csv.writer(sys.stdout); w.writerow(['id','source','type','args','claimed','computed','verdict'])
    tally = {}
    for row in csv.DictReader(open(sys.argv[1])):
        try: ok, v = check(row['type'], row['args'], row['claimed']); verdict = 'PASS' if ok else 'FAIL'
        except Exception as ex: v, verdict = repr(ex), 'ERROR'
        w.writerow([row['id'], row['source'], row['type'], row['args'], row['claimed'], v, verdict])
        s = tally.setdefault(row['source'], [0, 0]); s[0] += verdict == 'PASS'; s[1] += 1
    for k, (a, b) in tally.items(): print(f'# {k}: {a}/{b} pass', file=sys.stderr)
