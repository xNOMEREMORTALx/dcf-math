"""dcf_grade_L4229.py - grader for L4229. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
F = d['frames']
d1 = all(r['valid'] for r in F)
st = [r for r in F if r['stable'] and r['valid']]
un = [r for r in F if not r['stable'] and r['valid']]
ok_st = sum(1 for r in st if r['radial_minima'] == r['radial_pred'])
ok_un = sum(1 for r in un if r['radial_minima'] == r['radial_pred'])
rate_st = ok_st / len(st) if st else 0.0
rate_un = ok_un / len(un) if un else 0.0
d2 = rate_st >= 0.80
d3 = (1 - rate_un) > (1 - rate_st)
d4 = d['max_n'] == 6
res = [('D1', d1, f"{sum(1 for r in F if r['valid'])}/{len(F)} frames satisfy l<=n-1 and |m|<=l"),
       ('D2', d2, f"radial law holds on {ok_st}/{len(st)} stable frames = {rate_st:.3f}"),
       ('D3', d3, f"failure rate unstable {1-rate_un:.3f} vs stable {1-rate_st:.3f}"),
       ('D4', d4, f"max n over all frames = {d['max_n']}; distinct states {len(d['distinct_states'])}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
