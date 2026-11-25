#!/usr/bin/env python3
# DCF L4001 grader (separate from the tool). Reads L4001_tool_output.txt. Gary NOMEREMORTAL Mason. MIT.
import re, sys, math

def pois_cdf(k, lam):  # P(X <= k)
    s, t = 0.0, math.exp(-lam)
    for i in range(k + 1):
        if i > 0:
            t *= lam / i
        s += t
    return s

def pois_ge(k, lam):
    return 1.0 if k <= 0 else 1.0 - pois_cdf(k - 1, lam)

def pois_interval(lam, a=0.05):
    lo = 0
    while pois_cdf(lo, lam) < a / 2:
        lo += 1
    hi = lo
    while pois_cdf(hi, lam) < 1 - a / 2:
        hi += 1
    return lo, hi

txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4001_tool_output.txt').read()
g24 = re.search(r"GATE n=24 \|D\|=(\d+) tri=\[([^\]]*)\] E=([\d.]+)", txt)
g16 = re.search(r"GATE n=16 \|D\|=\d+ smallest_tri=(\d+)", txt)
tri24 = [int(x) for x in g24.group(2).split(',')]
G0 = int(g24.group(1)) == 1756 and tri24 == [2701, 37401, 862641] and int(g16.group(1)) == 153
print(f"G0 gate: |D24|={g24.group(1)} tri24={tri24} smallest16={g16.group(1)} -> {'PASS' if G0 else 'FAIL (round void)'}")
E24 = float(g24.group(3))
print(f"descriptive: period 24 O=3 E={E24:.4f} P(X>=3)={pois_ge(3, E24):.4f}")

rows = [(int(a), int(b), int(c), float(d)) for a, b, c, d in re.findall(r"^N (\d+) size (\d+) O (\d+) E ([\d.]+)", txt, re.M)]
assert [r[0] for r in rows] == list(range(25, 41))
O = sum(r[2] for r in rows); E = sum(r[3] for r in rows)
lo, hi = pois_interval(E)
T1 = lo <= O <= hi
print(f"\nT1 pooled n=25..40: O={O} E={E:.3f} 95% interval [{lo},{hi}] ratio O/E={O/E:.3f} -> {'PASS' if T1 else 'FAIL'}")
print("\nT2 per period (Bonferroni floor 0.01/16 = 0.000625):")
T2 = True
for n, size, o, e in rows:
    p = pois_ge(o, e)
    flag = p < 0.01 / 16
    T2 &= not flag
    print(f"  n={n:2d} |D|={size:7d} O={o:3d} E={e:8.3f} P(X>=O)={p:.4f}{'  ANOMALOUS' if flag else ''}")
print(f"T2 -> {'PASS' if T2 else 'FAIL'}")
have = {n: o for n, _, o, _ in rows}
T3 = all(have[n] >= 1 for n in (30, 36, 40))
print(f"\nT3 existence n=30,36,40: O = {have[30]}, {have[36]}, {have[40]} -> {'PASS' if T3 else 'FAIL'}")
npass = sum([T1, T2, T3])
print(f"\nRESULT L4001: {npass} of 3 pass" + ("" if G0 else " (VOID: gate failed)"))
