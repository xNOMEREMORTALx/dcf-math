"""dcf_grade_L4165.py - grader for L4165. Reads raw harness output and the formula module only."""
import sys, importlib.util
spec = importlib.util.spec_from_file_location('F', sys.argv[2]); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
rows = {}; tot = None
for l in open(sys.argv[1]):
    if l.startswith('# TOTALS'): tot = dict(kv.split('=') for kv in l.split()[2:])
    elif not l.startswith('#'):
        n, f, pr, cz, d = map(int, l.split()); rows[n] = (f, pr, cz, d)
rng = range(126, 401)
assert all(n in rows for n in rng), 'quality gate: missing n'
viol = [n for n in rng if rows[n][0] != F.f_closed_all(n)]
dis = sum(rows[n][3] for n in rng)
share = sum(rows[n][2] for n in rng) / sum(rows[n][1] for n in rng)
k1 = len(viol) == 0; k2 = dis == 0; k3 = 0.0025 <= share <= 0.0065
print(f"K1 closed form: violations={len(viol)} {viol[:10]} -> {'PASS' if k1 else 'FAIL'}")
print(f"K2 criterion vs TORUS: disagreements={dis} -> {'PASS' if k2 else 'FAIL'}")
print(f"K3 chi!=0 share={share:.6f} in [0.0025,0.0065] -> {'PASS' if k3 else 'FAIL'}")
print(f"TOTAL {k1+k2+k3} of 3")
