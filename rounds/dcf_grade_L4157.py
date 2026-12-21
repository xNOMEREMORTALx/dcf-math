"""dcf_grade_L4157.py - grader for L4157. Reads ONLY the raw tool output. Gary NOMEREMORTAL Mason, DCF. MIT."""
import sys, re
txt = open(sys.argv[1]).read()
g = lambda p: re.search(p, txt).group(1)
res = []
m = re.search(r"# N12_3_4 V=(\d+) E=(\d+) F=(\d+) chi=(-?\d+) deg6=(\d) edge2=(\d) graphtri=(\d+) nonface=(-?\d+)", txt)
V, E, F, chi, d6, e2, gt, nf = m.groups()
ok1 = (V, E, F, chi, d6, e2, nf) == ('12', '36', '24', '0', '1', '1', '4')
res.append(('T2-1 12-TET reproduces', ok1, f"V={V} E={E} F={F} chi={chi} deg6={d6} edge2={e2} graphtri={gt} nonface={nf}"))
rnt = int(g(r"# REGULAR_not_TORUS=(\d+)")); res.append(('T2-2 REGULAR implies TORUS', rnt == 0, f"REGULAR-but-not-TORUS = {rnt}"))
tnr = int(g(r"# TORUS_not_REGULAR=(\d+)")); res.append(('T2-3 converse fails', tnr >= 1, f"TORUS-but-not-REGULAR = {tnr}"))
sh = float(g(r"# chi_nonzero=\d+ share=([\d.]+)")); res.append(('T2-4 chi != 0 in >= 5%', sh >= 0.05, f"share chi != 0 = {sh:.4f}"))
mis = int(g(r"# n_in_7\.\.\d+_with_no_torus=(\d+)")); res.append(('T2-5 torus for every n in 7..60', mis == 0, f"n with no torus = {mis}"))
cd = int(g(r"# conn_deg6_not_torus=(\d+)")); res.append(('T2-6 degree 6 not sufficient', cd >= 1, f"connected+6-regular but not torus = {cd}"))
for name, ok, detail in res:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
print(f"TOTAL {sum(ok for _, ok, _ in res)} of {len(res)}")
