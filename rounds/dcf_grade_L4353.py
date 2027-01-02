#!/usr/bin/env python3
# DCF L4353 grader (separate from the harness). Gary NOMEREMORTAL Mason. MIT.
import re, sys

def parse(txt):
    R = {}
    for line in txt.splitlines():
        m = re.match(r"(GATE0|GATE1|TEST) n=(\d+) closed=(\w+) chi=(-?\d+) orientable=(\w+) nonface3=(\d+) aut=(\d+) nondihedral=(\d+)$", line)
        if m:
            R[(m.group(1), int(m.group(2)))] = dict(closed=m.group(3) == 'True', chi=int(m.group(4)), ori=m.group(5) == 'True',
                                                   nf=int(m.group(6)), aut=int(m.group(7)), nd=int(m.group(8)))
    return R

if __name__ == "__main__":
    txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4353_tool_output.txt').read()
    assert 'END' in txt, 'harness output incomplete'
    R = parse(txt)
    G0 = all(R[('GATE0', n)]['aut'] == 2 * n and not R[('GATE0', n)]['ori'] for n in (10, 14, 18))
    G1 = R[('GATE1', 16)]['aut'] == 64 and R[('GATE1', 16)]['ori']
    print(f"G0 -> {'PASS' if G0 else 'FAIL (round void)'}\nG1 -> {'PASS' if G1 else 'FAIL (round void)'}")
    NS = (54, 58, 62, 66, 70, 74, 78, 82, 86, 90)
    T = {n: R[('TEST', n)] for n in NS}
    assert len(T) == 10
    for n, d in T.items():
        print(f"  n={n}: {d}")
    P = [('P1 closed, chi 0, non-orientable', all(d['closed'] and d['chi'] == 0 and not d['ori'] for d in T.values())),
         ('P2 |Aut| = 2n', all(d['aut'] == 2 * n for n, d in T.items())),
         ('P3 every automorphism dihedral', all(d['nd'] == 0 for d in T.values())),
         ('P4 no non-face 3-cycle', all(d['nf'] == 0 for d in T.values()))]
    for name, ok in P:
        print(f"{name}: {'PASS' if ok else 'FAIL'}")
    k = sum(ok for _, ok in P)
    print(f"\nRESULT L4353: {k} of 4 pass" + ("" if (G0 and G1) else " (VOID: a gate failed)"))
