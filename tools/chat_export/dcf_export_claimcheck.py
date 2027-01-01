#!/usr/bin/env python3
"""dcf_export_claimcheck.py - pull checkable numeric claims out of a Claude chat export and recompute them.
Gary NOMEREMORTAL Mason / DCF. Usage: python3 -I dcf_export_claimcheck.py EXPORT.json OUTDIR
Writes claims only (numbers and verdicts), never message text, names or ids other than conversation.message index.
Convention A: position 1 = first digit after the decimal point. mp.dps is set before any constant is evaluated."""
import sys, json, re, csv, os, collections
from fractions import Fraction
import mpmath, sympy
ND = 200000
mpmath.mp.dps = ND + 2000
def digs(x): return mpmath.nstr(x, ND + 50, strip_zeros=False).split('.')[1][:ND]
CONST = {'pi': digs(mpmath.pi), 'phi': digs((1 + mpmath.sqrt(5)) / 2), 'e': digs(mpmath.e)}
NUM = r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?'
def n_(s): return int(s.replace(',', ''))
def q_(s): return Fraction(s.replace(',', ''))
TRI = lambda k: k*(k+1)//2
STAR = lambda k: 6*k*(k-1)+1
HEX = lambda k: k*(2*k-1)
CHEX = lambda k: 3*k*(k-1)+1
SUBS = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')
out = collections.OrderedDict()
def add(fam, claim, ok, actual, role, ref):
    k = (fam, claim)
    r = out.setdefault(k, {'ok': ok, 'actual': actual, 'roles': set(), 'refs': []})
    r['roles'].add(role)
    if ref not in r['refs']: r['refs'].append(ref)
OPS = {'+':'+','-':'-','−':'-','–':'-','×':'*','*':'*','÷':'/','/':'/','x':'*','X':'*','·':'*'}
EQ = re.compile(r'(?<![\w.,:+\-−–×*÷/^(=·√φπ%%$])(?<![+\-−–×*÷/^=·xX\]\)] )((?:%s)(?:[ \t]*[+\-−–×*÷/xX·][ \t]*(?:%s))+)[ \t]*(=|≈)[ \t]*(%s)(?![\d,]*\d)(?!\.\d)(?!\s*[+\-−–×*÷/xX^·(φπ√%%:]\s*[\dφπ√(])(?![a-zA-Zφπ°²³])' % (NUM, NUM, NUM))
def std(t):
    terms, cur, sign = [], t[0], 1
    i = 1
    while i < len(t):
        o, v = t[i], t[i+1]
        if o == '*': cur *= v
        elif o == '/':
            if v == 0: return None
            cur /= v
        else: terms.append(sign*cur); sign = 1 if o == '+' else -1; cur = v
        i += 2
    return sum(terms) + sign*cur
def eqs(txt, role, ref):
    for m in EQ.finditer(txt):
        raw, rel, rhs = m.groups()
        toks = re.findall(r'%s|[+\-−–×*÷/xX·]' % NUM, raw)
        if len(toks) % 2 == 0 or len(toks) < 3: continue
        t = [q_(x) if i % 2 == 0 else OPS[x] for i, x in enumerate(toks)]
        v = std(t)
        if v is None: continue
        r = q_(rhs); dp = len(rhs.split('.')[1]) if '.' in rhs else 0
        exact = v == r
        ok = exact or ((dp > 0 or rel == '≈') and abs(v - r) < Fraction(1, 10**dp))
        note = ''
        if not ok:
            ops = set(toks[1::2]); ints = all(x.denominator == 1 for x in t[::2])
            if len(toks) == 3 and toks[1] in '-−–' and t[0] < t[2]: continue      # a range such as 1-300
            if len(toks) == 3 and toks[1] == '/' and len(rhs) > 12: continue        # digits quoted without '0.'
            l = t[0]
            for a in range(1, len(t), 2):
                l = l + t[a+1] if t[a] == '+' else l - t[a+1] if t[a] == '-' else l * t[a+1] if t[a] == '*' else (l / t[a+1] if t[a+1] else l)
            pw = lambda z: int(z[:-1]) ** int(z[-1]) if z.isdigit() and len(z) > 1 else None
            if l == r: ok, note = None, ' (true read left to right)'
            elif ints and rhs.isdigit() and all(x.isdigit() for x in toks[::2]):
                for mask in range(1, 2 ** (len(toks[::2]) + 1)) if len(toks) <= 7 else []:
                    vals = [pw(x) if mask >> b & 1 else int(x) for b, x in enumerate(toks[::2] + [rhs])]
                    if None in vals: continue
                    tt = list(t); tt[::2] = [Fraction(z) for z in vals[:-1]]
                    try: w = std(tt)
                    except Exception: w = None
                    if w == vals[-1]: ok, note = None, ' (true if lost exponents are restored)'; break
            if ok is False and abs(v - r) < 1 and v.denominator != 1 and dp == 0: ok, note = None, ' (rounded to an integer)'
        add('equation', ' '.join(toks) + f' {rel} {rhs}', ok, (str(v) if v.denominator == 1 else f'{float(v):.10g}') + note, role, ref)
O = r'(?:st|nd|rd|th)'
def ordinal(txt, role, ref):
    def chk(fam, k, N, f):
        if 0 < k < 2000000 and N > 0: 
            a = f(k); ok = a == N; note = ''
            if not ok and fam == 'nth prime' and k > 1 and f(k-1) == N: ok, note = None, f' (true if 1 is counted as the first prime; standard index {k-1})'
            add(fam, f'#{k} = {N}', ok, str(a) + note, role, ref)
    K = r'(\d[\d,]*)\s*' + O + r'[ \t]+'
    for w, fam, f in (('prime(?: number)?', 'nth prime', lambda k: sympy.prime(k)), ('triang(?:le|ular)(?: number)?', 'nth triangular', TRI),
                      ('star(?: number)?', 'nth star', STAR), ('composite(?: number)?', 'nth composite', lambda k: int(sympy.composite(k))),
                      ('hexagonal number', 'nth hexagonal', HEX),
                      ('centered hexagon(?:al)?(?: number)?', 'nth centred hexagonal', CHEX), ('fibonacci(?: number)?', 'nth Fibonacci', lambda k: int(sympy.fibonacci(k)))):
        for m in re.finditer(r'(?<![\d,.+×*/-])(\d[\d,]*\d)[ \t]*(?:is|=|:|\()[ \t]*(?:also\s+)?(?:the\s+)?' + K + w + r'\b(?!\s*(?:plus|\+|times|factor|super|twin|and))', txt, re.I):
            chk(fam, n_(m[2]), n_(m[1]), f)
        for m in re.finditer(r'(?<![\d,.])' + K + w + r'[ \t]*(?:is|=|:|\()[ \t]*(?:the number\s*)?(\d[\d,]*\d)(?![\d.]|,\d|\s*[+×*/\-]|\s*(?:\d))(?!\s*(?:dots|rows|counters|deep|digits|st|nd|rd|th))', txt, re.I):
            chk(fam, n_(m[1]), n_(m[2]), f)
    t2 = txt.translate(SUBS)
    for m in re.finditer(r'(?<![A-Za-z\d])(?<![+\-.…])T_?\(?(\d{1,5})\)?[ \t]*=[ \t]*(\d[\d,]*\d)(?![\d.]|\s*[+×*/\-])', t2): chk('nth triangular', int(m[1]), n_(m[2]), TRI)
    for m in re.finditer(r'(?<![A-Za-z\d])F_?\(?(\d{1,3})\)?[ \t]*=[ \t]*(\d[\d,]*)(?![\d.]|\s*[+×*/\-]|[a-z])', t2): chk('nth Fibonacci', int(m[1]), n_(m[2]), lambda k: int(sympy.fibonacci(k)))
def period(n):
    m = n
    for p in (2, 5):
        while m % p == 0: m //= p
    return 1 if m == 1 else int(sympy.n_order(10, m))
def expand(n):
    m, a, b = n, 0, 0
    while m % 2 == 0: m //= 2; a += 1
    while m % 5 == 0: m //= 5; b += 1
    pre = max(a, b); L = pre + (period(n) if m > 1 else 0)
    return str(10**L // n).zfill(L), pre, (0 if m == 1 else period(n))
def recips(txt, role, ref):
    for m in re.finditer(r'(?<![\d/])1/(\d{1,4})\s*=\s*0?\.(\d+)\s*\(repeats every (\d*)\s*digits?\)([^\n•]*)', txt):
        n = int(m[1]); 
        if n < 2: continue
        d, pre, T = expand(n); g, k, rest = m[2], m[3], m[4]
        # a block is accepted if it equals pre-period + one period, allowing trailing zeros dropped or the block cut before its first zeros
        infinite = d + (d[pre:] * 3 if T else '')
        add('reciprocal digits', f'1/{n} block of {len(g)} digits', infinite.startswith(g) and len(g) >= len(d.rstrip('0')) , f'pre-period {pre}, period {T}', role, ref)
        if k: add('reciprocal period', f'1/{n} repeats every {k}', True if int(k) == T else (None if int(k) == len(d) else False), str(T) + ('' if int(k) == T or int(k) != len(d) else f' (claim counts the {pre}-digit pre-period)'), role, ref)
        s = re.search(r'sums? (?:to|of the reciprocal of \d+ is|of [^\d]{0,30}is)\s*(\d+)', rest)
        if s: 
            S = sum(map(int, d)); add('reciprocal digit sum', f'1/{n} sums to {s[1]}', int(s[1]) == S, str(S), role, ref)
        f5 = re.search(r'5s?\s*(?:occurs?|ocurrs?)\s*at\s*positions?\s*([\d, and]+\d)', rest)
        if f5:
            P = [int(x) for x in re.findall(r'\d+', f5[1])]; A = [i+1 for i, c in enumerate(d) if c == '5']
            add('reciprocal 5-positions', f'1/{n}: ' + ' '.join(map(str, P)), P == A, ' '.join(map(str, A)), role, ref)
CN = {'pi':'pi','π':'pi','phi':'phi','φ':'phi','e':'e'}
C = r'(pi|π|phi|φ|e)\b'
def poss(txt, role, ref):
    def chk(X, S, N):
        X = CN[X.lower()]; d = CONST[X]
        if not 1 <= N <= ND - 20 or not 2 <= len(S) <= 12: return
        first = d.find(S) + 1
        if first == N: v, ok = 'first', True
        elif d[N-1:N-1+len(S)] == S: v, ok = f'occurs at {N}, first at {first}', None
        elif first == N-1: v, ok = f'{first} (source counts the integer digit)', None
        else: v, ok = str(first) if first else f'not in {ND}', False
        add('position', f"'{S}' first at {N} in {X}", ok, v, role, ref)
    for m in re.finditer(r'first (?:occurrence|instance|appearance) of (?:the (?:number|digits|sequence|string) )?["\']?(\d[\d,]*)["\']? in ' + C + r' (?:begins|starts|occurs|appears|is)?\s*(?:from|at|starting at)?\s*(?:the\s*)?(?:decimal\s*)?(?:position|digit)\s*(\d[\d,]*)', txt, re.I):
        chk(m[2], m[1].rstrip(',').replace(',', ''), n_(m[3].rstrip(',')))
    for m in re.finditer(r'(?:PHI|PI|φ|π) position (\d+)\s*=\s*(\d+)', txt, re.I):
        chk(m[0].split()[0], m[1], int(m[2]))
    for m in re.finditer(r'(squar\w+ )?(?:the )?first\s+(\d[\d,]*) digits of (pi, phi,? and e|pi|π|phi|φ|e)\b( squared)?([^.\n]{0,40}?)\bsums? (?:to(?: a total of)?|of|is)\s*(\d[\d,]*\d)', txt, re.I):
        k, S, W = n_(m[2]), n_(m[6]), m[3].lower(); sq = 2 if m[1] or m[4] else 1
        if k > ND or re.search(r'\d|\bpi\b|phi', m[5]): continue
        XS = ['pi', 'phi', 'e'] if ',' in W else [CN[W]]; I = {'pi': '3', 'phi': '1', 'e': '2'}
        a = sum(int(c)**sq for X in XS for c in CONST[X][:k]); b = sum(int(c)**sq for X in XS for c in I[X] + CONST[X][:k-1])
        add('prefix digit sum', f"first {k} {'squared ' if sq == 2 else ''}digits of {'+'.join(XS)} sum to {S}", a == S or (None if b == S else False), f'{a} after the point' + (f'; {b} counting the integer digit' if b == S else ''), role, ref)
    for m in re.finditer(r'(?:beginning|starting) (?:from|at|with) (?:position )?(\d[\d,]*) in ' + C + r' (?:are|is) the (?:\w+ )?digits (\d{2,12})\b', txt, re.I):
        N = n_(m[1]); X = CN[m[2].lower()]
        if N < ND - 20: 
            g = CONST[X][N-1:N-1+len(m[3])]; add('digits at position', f'{X}[{N}] = {m[3]}', g == m[3], g, role, ref)
    for m in re.finditer(r'(?<![\d.,])(\d[\d,]*) (?:itself )?(?:has|=) ?(\d[\d,]*) ?(?:digital )?slots', txt, re.I):
        k, N = n_(m[1]), n_(m[2])
        if k < 10**9: 
            D = sum(9 * 10**(L-1) * L for L in range(1, len(str(k)))) + (k - 10**(len(str(k))-1) + 1) * len(str(k))
            add('digit slots D(n)', f'D({k}) = {N}', D == N, str(D), role, ref)
def main():
    d = json.load(open(sys.argv[1])); od = sys.argv[2]; os.makedirs(od, exist_ok=True)
    for i, c in enumerate(d):
        for j, m in enumerate(c['chat_messages']):
            role = 'H' if m['sender'] == 'human' else 'A'
            tx = [m['text']] + [a.get('extracted_content') or '' for a in m['attachments']]
            for t in tx:
                for f in (eqs, ordinal, recips, poss): f(t, role, f'{i}.{j}')
    S = collections.defaultdict(collections.Counter)
    with open(os.path.join(od, 'claims.csv'), 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['family', 'claim', 'verdict', 'recomputed', 'turn', 'n_messages', 'first_ref'])
        for (fam, cl), r in out.items():
            v = {True: 'VERIFIED', False: 'FAILED', None: 'PARTLY'}[r['ok']]
            who = 'both' if len(r['roles']) == 2 else ('human' if 'H' in r['roles'] else 'assistant')
            w.writerow([fam, cl, v, r['actual'], who, len(r['refs']), r['refs'][0]]); S[fam, who][v] += 1; 
    for k in sorted(S): print(k, dict(S[k]))
main()
