"""dcf_grade_L4377.py - grader for L4377. Reads raw JSON only. Gary NOMEREMORTAL Mason. MIT."""
import sys, json, numpy as np
r = json.load(open(sys.argv[1])); g = r['gate']
ok = g['obs_31_60'] == 0.02772 and g['coprime_2_30'] == 8; print('quality gate', 'PASS' if ok else 'FAIL -> void', g)
obs = r['obs']; n = np.array(r['naive']); s = np.array(r['strat'])
En, Es = obs / n.mean(), obs / s.mean(); ps = min(1.0, 2 * min((s >= obs).mean(), (s <= obs).mean()))
print(f"pairs {r['n_pairs']}, all-smooth {r['n_allsmooth']}, obs {obs:.5f}; naive mean {n.mean():.5f} E {En:.3f}; strat mean {s.mean():.5f} E {Es:.3f} p {ps:.4f}")
res = [('P1 coprime all-smooth = 0', r['coprime_allsmooth'] == 0, r['coprime_allsmooth']),
       ('P2 naive E >= 2.0', En >= 2.0, round(En, 3)), ('P3 strat E <= 0.8', Es <= 0.8, round(Es, 3)),
       ('P4 strat p < 0.01', ps < 0.01, round(ps, 4))]
for name, p, v in res: print(f'{name}: {v} ->', 'PASS' if p else 'FAIL')
print(f'TOTAL {sum(p for _, p, _ in res)} of 4' + ('' if ok else ' (void)'))
