#!/usr/bin/env python3
# DCF L4317 grader (separate from the harness). Gary NOMEREMORTAL Mason. MIT.
import re, sys
txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4317_tool_output.txt').read()
assert 'END' in txt, 'harness output incomplete'
def g(pat):
    m = re.search(pat, txt); assert m, pat; return [int(v) for v in m.groups()]
(cases,) = g(r"CASES (\d+)"); (idv,) = g(r"ID_VIOLATIONS (\d+)"); (pnc,) = g(r"PRIME_NONCOMPLEMENTARY (\d+)")
mixed, mixed0 = g(r"MIXED (\d+) ZERO (\d+)"); split, split0, nz, nt = g(r"SPLIT (\d+) ZERO (\d+) NULLZERO (\d+) NULLTRIALS (\d+)")
G0 = idv == 0 and cases >= 15000; G1 = mixed >= 500
print(f"G0 identity: violations {idv}, cases {cases} -> {'PASS' if G0 else 'FAIL (round void)'}")
print(f"G1 power: mixed cases {mixed} -> {'PASS' if G1 else 'FAIL (round void)'}")
if not (G0 and G1): print('ROUND VOID'); sys.exit(0)
share = split0 / split; null = max(nz, 1) / nt; ratio = share / null
P = {'P1': mixed0 == 0, 'P2': 0.15 <= share <= 0.30, 'P3': ratio >= 5, 'P4': pnc == 0}
print(f"P1 mixed vanishing {mixed0} of {mixed} (need 0): {'PASS' if P['P1'] else 'FAIL'}")
print(f"P2 split vanishing share {share:.4f} ({split0}/{split}) in [0.15,0.30]: {'PASS' if P['P2'] else 'FAIL'}")
print(f"P3 split share / shuffle share = {ratio:.1f} (need >= 5; shuffle {null:.5f}): {'PASS' if P['P3'] else 'FAIL'}")
print(f"P4 prime non-complementary {pnc} (need 0): {'PASS' if P['P4'] else 'FAIL'}")
print(f"SCORE {sum(P.values())} of 4")
