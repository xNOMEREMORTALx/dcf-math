"""dcf_grade_L4357.py - grader for L4357. Reads raw JSON only. Gary NOMEREMORTAL Mason. MIT."""
import sys, json, numpy as np
r = json.load(open(sys.argv[1]))
ok = r['gate']['pi_O2_82'] == 2701
print('quality gate', 'PASS' if ok else 'FAIL -> void', r['gate'])
n = {o: np.array(v) for o, v in r['null'].items()}
n['ALL'] = sum(n[o] for o in ('O1','O2','O3','O4'))
obs = dict(r['obs']); obs['ALL'] = sum(obs.values())
npass = 0
for i, o in enumerate(['O1','O2','O3','O4','ALL'], 1):
    a, b = np.percentile(n[o], [2.5, 97.5]); p = a <= obs[o] <= b; npass += p
    tail = float((n[o] >= obs[o]).mean())
    print(f'P{i} {o}: observed {obs[o]}, null mean {n[o].mean():.2f}, 95% [{a:g}, {b:g}], P(null>=obs) {tail:.3f} -> {"PASS" if p else "FAIL"}')
print(f'{npass} of 5 passed' + ('' if ok else ' (void)'))
