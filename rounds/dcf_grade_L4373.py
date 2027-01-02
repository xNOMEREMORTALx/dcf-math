"""dcf_grade_L4373.py - grader for L4373. Reads raw JSON only. Gary NOMEREMORTAL Mason. MIT."""
import sys, json, numpy as np
r = json.load(open(sys.argv[1])); c = np.array(r['control']); obs = r['obs']
ok = r['gate_seen_share'] == 0.12874; print('quality gate', 'PASS' if ok else 'FAIL -> void', r['gate_seen_share'])
E = obs / c.mean(); p = min(1.0, 2 * min((c >= obs).mean(), (c <= obs).mean()))
p1 = 0.6 <= E <= 1.6; p2 = p >= 0.01
print(f"pairs {r['n_pairs']}, obs share {obs:.5f}, control mean {c.mean():.5f}, E = {E:.3f}, permutation p = {p:.4f}")
print('P1 E in [0.6, 1.6] ->', 'PASS' if p1 else 'FAIL'); print('P2 p >= 0.01 ->', 'PASS' if p2 else 'FAIL')
print(f'TOTAL {int(p1) + int(p2)} of 2' + ('' if ok else ' (void)'))
