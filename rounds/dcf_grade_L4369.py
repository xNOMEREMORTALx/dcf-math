#!/usr/bin/env python3
"""DCF L4369 grader. Reads the harness output file (argv[1]); applies the pre-registered pass rules."""
import sys
V = {}
for line in open(sys.argv[1]):
    t = line.split()
    if len(t) == 2 and t[1].lstrip('-').isdigit(): V[t[0]] = int(t[1])
def share(z, c): return z / c if c else float('nan')
gates = {"G0 identity (0 violations)": V["ID_VIOLATIONS"] == 0,
         "G1 power (CASES >= 25000)": V["CASES"] >= 25000,
         "G2 power (NM_CASES >= 12000)": V["NM_CASES"] >= 12000,
         "G3 power (SPLIT_NM_CASES >= 2000)": V["SPLIT_NM_CASES"] >= 2000}
for k, v in gates.items(): print("GATE", k, "PASS" if v else "FAIL")
if not all(gates.values()): print("ROUND VOID"); sys.exit(0)
nz = max(V["SPLIT_NM_NULLZERO"], 1)
null = nz / V["NULLTRIALS"]; sp = share(V["SPLIT_NM_ZERO"], V["SPLIT_NM_CASES"])
P = {
 "P1 n does not divide M => T != 0 (NOTM_ZERO == 0)": V["NOTM_ZERO"] == 0,
 "P2 mixed with n|M never occurs (MIXED_NM_CASES == 0)": V["MIXED_NM_CASES"] == 0,
 "P3 complementary, c=2 mod 4, odd n: no vanishing (COMP_C2_ODD_ZERO == 0)": V["COMP_C2_ODD_ZERO"] == 0,
 "P4 complementary, c=0 mod 4: all vanish": V["COMP_C0_ZERO"] == V["COMP_C0_CASES"],
 "P5 n|M overall vanishing share in [0.25,0.29] and below 0.2954 (L4325 value)": 0.25 <= share(V["NM_ZERO"], V["NM_CASES"]) <= 0.29 and share(V["NM_ZERO"], V["NM_CASES"]) < 0.2954,
 "P6 split n|M vanishing share in [0.18,0.2280) (below the L4325 value)": 0.18 <= sp < 0.2280,
 "P7 complementary c=2, 2||n, n|M share in [0.20,0.40]": V["COMP_C2_2PAR_NM_CASES"] > 0 and 0.20 <= share(V["COMP_C2_2PAR_NM_ZERO"], V["COMP_C2_2PAR_NM_CASES"]) <= 0.40,
 "P8 split n|M share >= 5x shuffle share": sp >= 5 * null,
 "P9 (1/ln n law) n|M share * ln(8000) in [2.2, 2.7]": 2.2 <= share(V["NM_ZERO"], V["NM_CASES"]) * 8.987197 <= 2.7,
}
for k, v in P.items(): print("PRED", k, "PASS" if v else "FAIL")
print(f"VALUES nM_share={share(V['NM_ZERO'],V['NM_CASES']):.4f} split_share={sp:.4f} null_share={null:.5f} c2_2par_share={share(V['COMP_C2_2PAR_NM_ZERO'],V['COMP_C2_2PAR_NM_CASES']):.4f}")
print(f"SCORE {sum(P.values())} of {len(P)}")
