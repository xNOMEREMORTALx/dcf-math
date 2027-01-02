import json, re, math
from collections import Counter
F = {17,19,23,29,37,47,59,71,73,79,89,97,109,127,137,157,181,401,
     115,121,153,216,298,541,666,703,888,1197,1201,1440,2368,2701,4181,6328,9697}
o = json.load(open('extracted.json'))
def val(raw):
    m = re.match(r'^([0-9.]+)(?:[e×x]10?\^?(-?\d+)|e(-?\d+))?$', raw)
    if not m: return None
    v = float(m.group(1)); e = m.group(2) or m.group(3)
    return v * 10**int(e) if e else v
def sig(raw):
    mant = re.match(r'^([0-9.]+)', raw).group(1)
    s = mant.replace('.', '').lstrip('0')
    return s.rstrip('0') if '.' in mant else s
def dedupe(rows, kind):
    if kind == 'graded': key = lambda r: (r['repo'], r['file'], r['raw'])
    else: key = lambda r: (r['repo'], r['raw'])
    d = {}
    for r in rows: d.setdefault(key(r), r)
    return list(d.values())
res = {}
for kind in ('graded', 'dev'):
    rows = dedupe([r for r in o if r['type']=='p' and r['kind']==kind and r['op']=='='], kind)
    vals = [(r, val(r['raw'])) for r in rows]; vals = [(r, v) for r, v in vals if v is not None and 0 <= v <= 1]
    n = len(vals)
    bins = Counter()
    for r, v in vals:
        for lo, hi, name in [(0.03,0.04,'a'),(0.04,0.05,'b'),(0.05,0.06,'c'),(0.06,0.07,'d'),(0.005,0.01,'e'),(0.01,0.015,'f')]:
            if lo < v <= hi: bins[name] += 1
    # framework membership of significant strings, matched null by length and leading digit
    obs = exp = 0; hits = []; m2 = 0
    for r, v in vals:
        s = sig(r['raw'])
        if len(s) < 2: continue
        m2 += 1; k, L = len(s), s[0]
        pool = [f for f in F if len(str(f)) == k and str(f)[0] == L]
        exp += len(pool) / 10**(k-1)
        if int(s) in F: obs += 1; hits.append((r['raw'], r['file']))
    var = exp  # Poisson approx
    z = (obs - exp) / math.sqrt(var) if var else 0
    res[kind] = dict(n=n, bins=dict(bins), n_multi=m2, fw_obs=obs, fw_exp=round(exp,2), z=round(z,2), hits=hits[:40])
    print(kind, 'p-values', n, 'bins', dict(sorted(bins.items())))
    print(' multi-digit', m2, 'in F observed', obs, 'expected', round(exp,2), 'z', round(z,2))
    for h in hits: print('   ', h)
ivs = [r for r in o if r['type']=='iv']
ends = [int(float(x)) for r in ivs for x in (r['lo'], r['hi']) if float(x).is_integer()]
print('interval endpoints', ends, 'in F:', [e for e in ends if e in F])
json.dump(res, open('results.json','w'), indent=1)
