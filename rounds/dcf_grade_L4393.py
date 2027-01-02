#!/usr/bin/env python3
"""DCF L4393 grader. Reads the harness output file (argv[1]); applies the pre-registered pass rules."""
import sys
V = {}
for line in open(sys.argv[1]):
    t = line.split()
    if len(t) == 2 and t[1].lstrip('-').isdigit(): V[t[0]] = int(t[1])
sh = lambda z, c: z / c if c else float('nan')
gates = {"G1 NM_CASES >= 20000": V["NM_CASES"] >= 20000, "G2 NS_CASES >= 8000": V["NS_CASES"] >= 8000, "G3 SQ_CASES >= 8000": V["SQ_CASES"] >= 8000}
for k, v in gates.items(): print("GATE", k, "PASS" if v else "FAIL")
if not all(gates.values()): print("ROUND VOID"); sys.exit(0)
ns, sq, al, cf = sh(V["NS_ZERO"], V["NS_CASES"]), sh(V["SQ_ZERO"], V["SQ_CASES"]), sh(V["NM_ZERO"], V["NM_CASES"]), sh(V["COMP_CASES"], V["NM_CASES"])
P = {"P1 n does not divide M => T != 0 (NOTM_ZERO == 0)": V["NOTM_ZERO"] == 0,
     "P2 no mixed case with n|M (MIXED_NM_CASES == 0)": V["MIXED_NM_CASES"] == 0,
     "P3 complementary c=2 mod 4, odd n: no vanishing": V["COMP_C2_ODD_ZERO"] == 0,
     "P4 complementary c=0 mod 4: all vanish": V["COMP_C0_ZERO"] == V["COMP_C0_CASES"] and V["COMP_C0_CASES"] > 0,
     "P5 non-square q share in [0.140, 0.175]": 0.140 <= ns <= 0.175,
     "P6 square q share in [0.075, 0.105]": 0.075 <= sq <= 0.105,
     "P7 non-square share exceeds square share": ns > sq,
     "P8 overall n|M share in [0.110, 0.145]": 0.110 <= al <= 0.145,
     "P9 complementary fraction of n|M cases in [0.07, 0.13]": 0.07 <= cf <= 0.13}
for k, v in P.items(): print("PRED", k, "PASS" if v else "FAIL")
print(f"VALUES ns={ns:.4f} sq={sq:.4f} all={al:.4f} comp_fraction={cf:.4f}")
print(f"SCORE {sum(P.values())} of {len(P)}")
