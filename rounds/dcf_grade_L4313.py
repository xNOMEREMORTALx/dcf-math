#!/usr/bin/env python3
# DCF L4313 grader (separate from the harness). Gary NOMEREMORTAL Mason. MIT.
import re, sys

def parse(txt):
    R = {}
    for line in txt.splitlines():
        m = re.match(r"(GATE0 A6|GATE1 TONNETZ|TEST A6) n=(\d+) aut=(\d+) order_n_translations=(\d+) phi=(\d+) tau_ok=(\w+) types=(.*) law=(.*) match=(\w+)$", line)
        if m:
            R[(m.group(1), int(m.group(2)))] = dict(aut=int(m.group(3)), tr=int(m.group(4)), phi=int(m.group(5)),
                                                   tau=m.group(6) == 'True', match=m.group(9))
    return R

if __name__ == "__main__":
    txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4313_tool_output.txt').read()
    assert 'END' in txt, 'harness output incomplete'
    R = parse(txt)
    G0 = all(R[('GATE0 A6', n)]['match'] == 'True' for n in (16, 24, 32, 40))
    G1 = R[('GATE1 TONNETZ', 12)]['match'] == 'True'
    T = {n: R[('TEST A6', n)] for n in (68, 72, 76, 80, 84, 88)}
    assert len(T) == 6
    G2 = all(d['tau'] for d in T.values())
    for k, g in (('G0', G0), ('G1', G1), ('G2', G2)):
        print(f"{k} -> {'PASS' if g else 'FAIL (round void)'}")
    for n, d in T.items():
        print(f"  n={n}: {d}")
    P1 = all(T[n]['match'] == 'True' for n in (72, 80, 88))
    P2 = all(T[n]['tr'] == 0 for n in (68, 76, 84))
    P3 = all(d['aut'] == 4 * n for n, d in T.items())
    P4 = all(T[n]['tr'] == T[n]['phi'] for n in (72, 80, 88))
    for name, p in (('P1 relabelling law (72, 80, 88)', P1), ('P2 no order-n translation (68, 76, 84)', P2),
                    ('P3 |Aut| = 4n (all six)', P3), ('P4 order-n translations = phi(n) (72, 80, 88)', P4)):
        print(f"{name}: {'PASS' if p else 'FAIL'}")
    k = sum([P1, P2, P3, P4])
    print(f"\nRESULT L4313: {k} of 4 pass" + ("" if (G0 and G1 and G2) else " (VOID: a gate failed)"))
