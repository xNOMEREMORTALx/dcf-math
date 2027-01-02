"""dcf_grade_L4361.py - grader for L4361. Reads raw JSON only. Gary NOMEREMORTAL Mason. MIT."""
import sys, json, numpy as np
r = json.load(open(sys.argv[1])); n = np.array(r['null']); H = r['H']
ok = r['gate_pi_82'] == 2701; print('quality gate', 'PASS' if ok else 'FAIL -> void')
a, b = np.percentile(n, [2.5, 97.5]); p99 = np.percentile(n, 99)
p1 = a <= H <= b; p2 = H <= p99
print(f'H = {H}, null mean {n.mean():.2f}, 95% [{a:g}, {b:g}], 99th pct {p99:g}, P(null>=H) {(n>=H).mean():.3f}')
print('P1', 'PASS' if p1 else 'FAIL'); print('P2', 'PASS' if p2 else 'FAIL')
print(f'{int(p1)+int(p2)} of 2 passed' + ('' if ok else ' (void)'))
