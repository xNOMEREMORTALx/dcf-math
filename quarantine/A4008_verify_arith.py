"""A4008 verifier for extracted claims (development audit, not a round)."""
import json, re, sys, collections
from fractions import Fraction
from sympy import isprime, fibonacci, n_order
D = sys.argv[1]
C = json.load(open(f'{D}/claims.json'))
OPS = {'+': '+', '-': '-', '−': '-', '×': '*', 'x': '*', '*': '*', '÷': '/', '/': '/'}
tok = re.compile(r'(\d[\d,]*)|([+\-−×x\*÷=])')
def ev_ident(s):
    parts = [m.group(0) for m in tok.finditer(s)]
    lhs, rhs = parts[:parts.index('=')], parts[parts.index('=') + 1:]
    expr = ''.join(('Fraction(%d)' % int(p.replace(',', ''))) if p[0].isdigit() else OPS[p] for p in lhs)
    return eval(expr, {'Fraction': Fraction}) == int(rhs[0].replace(',', ''))
out = []
for c in C:
    k, s = c['kind'], c['claim']
    try:
        if k == 'ident':
            ok = ev_ident(s)
        elif k == 'prime':
            n, w = s.split('|'); n = int(n)
            ok = isprime(n) if w == 'prime' else (not isprime(n))
        elif k == 'period':
            p, t = map(int, s.split('|'))
            q = p
            while q % 2 == 0: q //= 2
            while q % 5 == 0: q //= 5
            ok = (q > 1 and n_order(10, q) == t)
        elif k == 'fib':
            n, v = map(int, s.split('|')); ok = fibonacci(n) == v
        elif k == 'tri':
            n, v = map(int, s.split('|')); ok = n * (n + 1) // 2 == v
        elif k == 'pos':
            ok = None
        c['ok'] = ok
    except Exception as e:
        c['ok'] = None; c['err'] = str(e)[:60]
    out.append(c)
json.dump(out, open(f'{D}/verified.json', 'w'))
tab = collections.defaultdict(lambda: [0, 0, 0])
for c in out:
    t = tab[(c['who'], c['kind'])]
    t[0 if c['ok'] is True else 1 if c['ok'] is False else 2] += 1
for k, (a, b, n) in sorted(tab.items()):
    print(k, 'true', a, 'false', b, 'unparsed', n, ' false-rate %.1f%%' % (100 * b / max(1, a + b)))
