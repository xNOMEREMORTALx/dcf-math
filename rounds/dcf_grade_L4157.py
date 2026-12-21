#!/usr/bin/env python3
# DCF L4157 grader (separate from the tool). Reads L4157_tool_output.txt. Gary NOMEREMORTAL Mason. MIT.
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

txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4157_tool_output.txt').read()
g24 = re.search(r"GATE n=24 \|D\|=(\d+) tri=\[([^\]]*)\]", txt)
g16 = re.search(r"GATE n=16 \|D\|=\d+ smallest_tri=(\d+)", txt)
gE = re.search(r"GATE v1_E_41_48=([\d.]+) v2_E_25_48=([\d.]+)", txt)
tri24 = [int(x) for x in g24.group(2).split(',')]
e1g, e2g = float(gE.group(1)), float(gE.group(2))
G0 = (int(g24.group(1)) == 1756 and tri24 == [2701, 37401, 862641] and int(g16.group(1)) == 153
      and abs(e1g - 5.948) <= 0.002 and abs(e2g - 16.48) <= 0.01)
g1 = re.search(r"BRUTE kmax \d+ limit \d+ match (True|False)", txt)
G1 = g1 is not None and g1.group(1) == 'True'
print(f"G0 gate: |D24|={g24.group(1)} tri24={tri24} smallest16={g16.group(1)} v1E41-48={e1g} v2E25-48={e2g} -> {'PASS' if G0 else 'FAIL (round void)'}")
print(f"G1 gate: brute force vs divisor enumeration -> {'PASS' if G1 else 'FAIL (round void)'}")
rows = [(int(a), int(b), int(c), float(d), float(e)) for a, b, c, d, e in
        re.findall(r"^N (\d+) size (\d+) O (\d+) E1 ([\d.]+) E2 ([\d.]+)", txt, re.M)]
assert [x[0] for x in rows] == list(range(49, 57)), rows
O = sum(x[2] for x in rows); E1 = sum(x[3] for x in rows); E2 = sum(x[4] for x in rows)
lo, hi = interval_from_cdf(lambda k: pois_cdf(k, E2))
P1 = lo <= O <= hi
print(f"\nP1 pooled n=49..56 under v2: O={O} E2={E2:.3f} 95% interval [{lo},{hi}] -> {'PASS' if P1 else 'FAIL'}")
print("\nP2 per period under v2 (Bonferroni floor 0.00125):")
P2 = True
for n, size, o, e1, e2 in rows:
    p = pois_ge(o, e2)
    flag = p < 0.01 / 8
    P2 &= not flag
    print(f"  n={n:2d} |D|={size:8d} O={o:3d} E1={e1:9.4f} E2={e2:9.4f} P(X>=O|E2)={p:.4f}{'  ANOMALOUS' if flag else ''}")
print(f"P2 -> {'PASS' if P2 else 'FAIL'}")
if O == 0:
    P3 = False
    print("\nP3 v2 beats v1: O = 0 -> FAIL (as pre-registered)")
else:
    a, b = abs(math.log(O / E2)), abs(math.log(O / E1))
    P3 = a < b
    print(f"\nP3 v2 beats v1: |ln(O/E2)|={a:.4f} vs |ln(O/E1)|={b:.4f} (O/E2={O/E2:.3f}, O/E1={O/E1:.3f}) -> {'PASS' if P3 else 'FAIL'}")
ps = [1 - math.exp(-x[4]) for x in rows]
dist = [1.0]
for p in ps:
    new = [0.0] * (len(dist) + 1)
    for i, q in enumerate(dist):
        new[i] += q * (1 - p); new[i + 1] += q * p
    dist = new
cum = []; s = 0.0
for q in dist:
    s += q; cum.append(s)
lo4, hi4 = interval_from_cdf(lambda k: cum[min(k, len(cum) - 1)])
M = sum(1 for x in rows if x[2] >= 1)
P4 = lo4 <= M <= hi4
print(f"\nP4 periods with >=1 triangular: M={M}, expected {sum(ps):.3f}, 95% interval [{lo4},{hi4}] -> {'PASS' if P4 else 'FAIL'}")
seen = re.search(r"SEEN n=2..48 O=(\d+) E1=([\d.]+) E2=([\d.]+)", txt)
Os, E1s, E2s = int(seen.group(1)) + O, float(seen.group(2)) + E1, float(seen.group(3)) + E2
print(f"\nDescriptive (not graded) n=2..56: O={Os} E1={E1s:.2f} (O/E1 {Os/E1s:.3f}) E2={E2s:.2f} (O/E2 {Os/E2s:.3f})")
npass = sum([P1, P2, P3, P4])
print(f"\nRESULT L4157: {npass} of 4 pass" + ("" if (G0 and G1) else " (VOID: a gate failed)"))
