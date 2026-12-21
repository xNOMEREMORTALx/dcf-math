"""dcf_grade_L4161.py - grader for L4161. Reads ONLY the raw tool output. Gary NOMEREMORTAL Mason, DCF. MIT."""
import sys, re
rows, tot = [], {}
for ln in open(sys.argv[1]):
    if ln.startswith('#'):
        m = re.search(r"pairs=(\d+) torus=(\d+) disagreements=(\d+) chi_nonzero=(\d+) share=([\d.]+)", ln)
        if m: tot = dict(pairs=int(m.group(1)), torus=int(m.group(2)), dis=int(m.group(3)), share=float(m.group(5)))
        continue
    n, f, N, ph, pred, pr, cz, d = (int(x) for x in ln.split())
    rows.append(dict(n=n, f=f, N=N, phi=ph, pred=pred, cz=cz, d=d))
PRIMES = {61:840, 67:2046, 71:2310, 73:2448, 79:2886, 83:3198, 89:3696, 97:4416,
          101:4800, 103:4998, 107:5406, 109:5616, 113:6048}
FRAMEWORK = [61, 73, 79, 89, 101, 109, 113]
res = []
res.append(('C1 six-residue criterion = TORUS', tot['dis'] == 0, f"disagreements = {tot['dis']} over {tot['pairs']} pairs"))
bad2 = [r['n'] for r in rows if r['f'] != r['pred']]
res.append(('C2 f(n) = N(n)/2 - phi(n)', not bad2, f"violations = {len(bad2)} {bad2[:6]}"))
bad3 = [r['n'] for r in rows if r['n'] in PRIMES and r['f'] != (r['n'] - 1) * (r['n'] - 5) // 2]
res.append(('C3 primes: f(p) = (p-1)(p-5)/2', not bad3, f"mismatching primes = {bad3}"))
bad4 = {r['n']: r['f'] for r in rows if r['n'] in PRIMES and r['f'] != PRIMES[r['n']]}
res.append(('C4 the 13 predicted values', not bad4, f"mismatches = {bad4}"))
bad5 = [p for p in FRAMEWORK if any(r['n'] == p and r['f'] != (p - 1) * (p - 5) // 2 for r in rows)]
res.append(('C5 framework primes are not special', not bad5, f"exceptions = {bad5}"))
res.append(('C6 chi != 0 share falls below 0.038595', tot['share'] < 0.038595, f"share = {tot['share']:.6f}"))
for name, ok, detail in res: print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
print(f"TOTAL {sum(o for _, o, _ in res)} of {len(res)}")
