"""dcf_grade_L4365.py - grader for the standing L4365 forward round. Gary NOMEREMORTAL Mason. MIT.
Usage: python3 -I tools/dcf_grade_L4365.py MATH_REPO GENE_REPO [--force]   (--force grades before the trigger)"""
import sys, os, re, math
from scipy.stats import poisson, binomtest
F = {17,19,23,29,37,47,59,71,73,79,89,97,109,127,137,157,181,401,115,121,153,216,298,541,666,703,888,1197,1201,1440,2368,2701,4181,6328,9697}
F2 = {f for f in F if f < 100}
P = re.compile(r'\bp\s?=\s?((?:0?\.\d+|\d\.\d+))')
R = re.compile(r'\b(\d{1,3}) of (\d{1,3}) (?:predictions )?(?:passed|pass)\b')
def files(root):
    for top in ('rounds', 'rounds_out'):
        d = os.path.join(root, top)
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            m = re.match(r'L(\d{4})', f)
            if m and int(m.group(1)) > 4365 and f.endswith(('.md', '.txt')): yield m.group(0), os.path.join(d, f)
ps, recs = [], {}
for root in sys.argv[1:3]:
    for rnd, path in files(root):
        t = open(path, errors='ignore').read()
        ps += [float(s) for s in set(P.findall(t)) if 0 <= float(s) <= 1]
        m = R.search(t)
        if m and rnd not in recs: recs[rnd] = (int(m.group(1)), int(m.group(2)))
strings = []
for root in sys.argv[1:3]:
    for rnd, path in files(root):
        for s in set(P.findall(open(path, errors='ignore').read())):
            z = s.replace('.', '').lstrip('0').rstrip('0') if '.' in s else s.lstrip('0')
            if len(z) >= 2: strings.append(z)
n = len(strings); print('blind multi-digit p strings', n, '; all p', len(ps), '; rounds with pass lines', len(recs))
if n < 60 and '--force' not in sys.argv: print('TRIGGER NOT MET: not graded'); sys.exit(0)
exp = sum(len([f for f in F if len(str(f)) == len(s) and str(f)[0] == s[0]]) / 10**(len(s)-1) for s in strings)
obs = sum(int(s) in F for s in strings); lo, hi = poisson.ppf(0.025, exp), poisson.ppf(0.975, exp)
p1 = lo <= obs <= hi; print(f'P1 F-hits {obs} vs expected {exp:.2f}, 95% [{lo:g}, {hi:g}] ->', 'PASS' if p1 else 'FAIL')
a = sum(0.04 < x <= 0.05 for x in ps); b = sum(0.05 < x <= 0.06 for x in ps)
if a + b < 6: p2 = None; print(f'P2 caliper {a} vs {b}: VOID (total < 6)')
else:
    pv = binomtest(a, a + b, 0.5).pvalue; p2 = pv >= 0.05; print(f'P2 caliper {a} vs {b}, p = {pv:.3f} ->', 'PASS' if p2 else 'FAIL')
e3 = o3 = 0
for A, B in recs.values():
    if B < 2: continue
    poss = [round(100 * x / B) for x in range(1, B)]; e3 += sum(p in F2 for p in poss) / len(poss)
    o3 += (0 < A < B and round(100 * A / B) in F2)
l3, h3 = poisson.ppf(0.025, e3), poisson.ppf(0.975, e3); p3 = l3 <= o3 <= h3
print(f'P3 pass-percentages in F {o3} vs expected {e3:.2f}, 95% [{l3:g}, {h3:g}] ->', 'PASS' if p3 else 'FAIL')
res = [x for x in (p1, p2, p3) if x is not None]
print(f'TOTAL {sum(res)} of {len(res)}')
