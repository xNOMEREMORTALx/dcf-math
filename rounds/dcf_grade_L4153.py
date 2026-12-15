#!/usr/bin/env python3
# DCF L4153 grader (separate from the tool). Reads L4153_tool_output.txt. Gary NOMEREMORTAL Mason. MIT.
import re, sys, math

def pois_cdf(k, lam):
    s, t = 0.0, math.exp(-lam)
    for i in range(k + 1):
        if i > 0:
            t *= lam / i
        s += t
    return s

def pois_ge(k, lam):
    return 1.0 if k <= 0 else 1.0 - pois_cdf(k - 1, lam)

def interval_from_cdf(cdf, a=0.05):
    lo = 0
    while cdf(lo) < a / 2:
        lo += 1
    hi = lo
    while cdf(hi) < 1 - a / 2:
        hi += 1
    return lo, hi

txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4153_tool_output.txt').read()
g24 = re.search(r"GATE n=24 \|D\|=(\d+) tri=\[([^\]]*)\] E=([\d.]+)", txt)
g16 = re.search(r"GATE n=16 \|D\|=\d+ smallest_tri=(\d+)", txt)
tri24 = [int(x) for x in g24.group(2).split(',')]
G0 = int(g24.group(1)) == 1756 and tri24 == [2701, 37401, 862641] and int(g16.group(1)) == 153
g1 = re.search(r"BRUTE kmax \d+ limit \d+ match (True|False)", txt)
G1 = g1 is not None and g1.group(1) == 'True'
print(f"G0 gate: |D24|={g24.group(1)} tri24={tri24} smallest16={g16.group(1)} -> {'PASS' if G0 else 'FAIL (round void)'}")
print(f"G1 gate: brute force vs divisor enumeration -> {'PASS' if G1 else 'FAIL (round void)'}")
rows = [(int(a), int(b), int(c), float(d)) for a, b, c, d in re.findall(r"^N (\d+) size (\d+) O (\d+) E ([\d.]+)", txt, re.M)]
assert [r[0] for r in rows] == list(range(41, 49)), rows
O = sum(r[2] for r in rows); E = sum(r[3] for r in rows)
lo, hi = interval_from_cdf(lambda k: pois_cdf(k, E))
T1 = lo <= O <= hi
print(f"\nT1 pooled n=41..48: O={O} E={E:.3f} 95% interval [{lo},{hi}] O/E={O/E if E else float('nan'):.3f} -> {'PASS' if T1 else 'FAIL'}")
print("\nT2 per period (Bonferroni floor 0.01/8 = 0.00125):")
T2 = True
for n, size, o, e in rows:
    p = pois_ge(o, e)
    flag = p < 0.01 / 8
    T2 &= not flag
    print(f"  n={n:2d} |D|={size:8d} O={o:3d} E={e:9.4f} P(X>=O)={p:.4f}{'  ANOMALOUS' if flag else ''}")
print(f"T2 -> {'PASS' if T2 else 'FAIL'}")
ps = [1 - math.exp(-e) for _, _, _, e in rows]
dist = [1.0]
for p in ps:
    new = [0.0] * (len(dist) + 1)
    for i, q in enumerate(dist):
        new[i] += q * (1 - p)
        new[i + 1] += q * p
    dist = new
cum = []
s = 0.0
for q in dist:
    s += q; cum.append(s)
lo3, hi3 = interval_from_cdf(lambda k: cum[min(k, len(cum) - 1)])
M = sum(1 for _, _, o, _ in rows if o >= 1)
T3 = lo3 <= M <= hi3
print(f"\nT3 periods with >=1 triangular: M={M}, expected {sum(ps):.3f}, 95% interval [{lo3},{hi3}] -> {'PASS' if T3 else 'FAIL'}")
npass = sum([T1, T2, T3])
print(f"\nRESULT L4153: {npass} of 3 pass" + ("" if (G0 and G1) else " (VOID: a gate failed)"))
