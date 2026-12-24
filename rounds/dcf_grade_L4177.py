"""dcf_grade_L4177.py - grader for L4177. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
res = []
for k in ('D1', 'D2', 'D3', 'D4'):
    v = d[f'{k}_violations']; res.append((k, v == 0, f'violations={v}'))
sd = d['sd_A_over_sqrtL']; res.append(('D5', 2.3 <= sd <= 3.4, f'sd(A/sqrt L)={sd} over {d["even_L_cases"]} cases'))
nl = d['midy2_longL_cases']; sh = d['midy2_longL_share_absA_11']
if nl < 10: res.append(('D6', None, f'only {nl} cases with L>=100: NOT GRADED (share={sh})'))
else: res.append(('D6', sh < 0.25, f'share |A|=11 at L>=100 is {sh} over {nl} cases'))
p = d['midy2_share_A_positive']; res.append(('D7', p > 0.60, f'share A>0 is {p} over {d["midy2_cases"]} cases'))
g = 0; t = 0
for k, ok, why in res:
    print(f'{k}: {why} -> {"NOT GRADED" if ok is None else ("PASS" if ok else "FAIL")}')
    if ok is not None: t += 1; g += ok
print(f'TOTAL {g} of {t}')
