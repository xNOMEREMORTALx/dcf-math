"""dcf_grade_L4381.py - grader for L4381. Reads raw JSON only. Gary NOMEREMORTAL Mason. MIT."""
import sys, json, numpy as np
r = json.load(open(sys.argv[1])); g = r['gate']
ok = g['obs5_121_240'] == 0.00306 and g['coprime7'] == 0; print('quality gate', 'PASS' if ok else 'FAIL -> void', g)
obs = r['obs']; n = np.array(r['naive']); s = np.array(r['strat'])
En, Es = obs / n.mean(), obs / s.mean(); ps = min(1.0, 2 * min((s >= obs).mean(), (s <= obs).mean()))
print(f"pairs {r['n_pairs']}, all-smooth {r['n_allsmooth']}, obs {obs:.5f}; naive E {En:.3f}; strat E {Es:.3f}, p {ps:.4f}")
res = [('P1 naive E >= 2.0', En >= 2.0, round(En, 3)), ('P2 strat E <= 0.8', Es <= 0.8, round(Es, 3)), ('P3 strat p < 0.01', ps < 0.01, round(ps, 4))]
for name, p, v in res: print(f'{name}: {v} ->', 'PASS' if p else 'FAIL')
print(f'TOTAL {sum(p for _, p, _ in res)} of 3' + ('' if ok else ' (void)'))
