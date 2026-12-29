#!/usr/bin/env python3
# DCF L4309 grader (separate from the harness). Reads L4309_tool_output.txt. Gary NOMEREMORTAL Mason. MIT.
import re, sys

def parse(txt):
    rows = {}
    for line in txt.splitlines():
        m = re.match(r"(GATE0 A6|GATE1 TONNETZ|GATE2 A6|TEST A6) n=(\d+) (.*)$", line)
        if not m:
            continue
        d = dict(kv.split('=', 1) for kv in re.findall(r"\w+=\[[^\]]*\]|\w+=\S+", m.group(3)))
        rows[(m.group(1), int(m.group(2)))] = d
    return rows

if __name__ == "__main__":
    txt = open(sys.argv[1] if len(sys.argv) > 1 else 'L4309_tool_output.txt').read()
    assert 'END' in txt, 'harness output incomplete'
    R = parse(txt)
    g0 = R[('GATE0 A6', 12)]
    G0 = (g0['closed'] == 'True' and g0['chi'] == '0' and g0['orientable'] == 'True' and g0['shift'] == 'glide'
          and g0['aut'] == '144' and g0['order_n_translations'] == '0' and g0['nonface3'] == '0')
    g1 = R[('GATE1 TONNETZ', 12)]
    G1 = (g1['closed'] == 'True' and g1['orientable'] == 'True' and g1['shift'] == 'translation'
          and g1['aut'] == '24' and int(g1['order_n_translations']) > 0)
    G2 = all(R[('GATE2 A6', n)]['closed'] == 'True' and R[('GATE2 A6', n)]['chi'] == '0'
             and R[('GATE2 A6', n)]['orientable'] == 'False' for n in (10, 14))
    for name, g in (('G0', G0), ('G1', G1), ('G2', G2)):
        print(f"{name} -> {'PASS' if g else 'FAIL (round void)'}")
    T = {n: R[('TEST A6', n)] for n in (16, 20, 24, 28, 32, 36, 40)}
    assert len(T) == 7
    for n, d in T.items():
        print(f"  n={n}: " + " ".join(f"{k}={v}" for k, v in d.items()))
    P1 = all(d['closed'] == 'True' and d['chi'] == '0' and d['orientable'] == 'True' and d['deg'] == '[6]' for d in T.values())
    P2 = all(d.get('shift') == 'glide' for d in T.values())
    P3 = all(d.get('order_n_translations') == '0' for d in T.values())
    P4 = all(d['nonface3'] == '0' for d in T.values())
    P5 = all(d.get('aut') == str(4 * n) for n, d in T.items())
    for name, p, fails in (('P1 orientable torus, degree 6', P1, [n for n, d in T.items() if not (d['closed'] == 'True' and d['orientable'] == 'True' and d['chi'] == '0')]),
                           ('P2 shift is a glide', P2, [n for n, d in T.items() if d.get('shift') != 'glide']),
                           ('P3 no order-n translation', P3, [n for n, d in T.items() if d.get('order_n_translations') != '0']),
                           ('P4 no non-face 3-cycle', P4, [n for n, d in T.items() if d['nonface3'] != '0']),
                           ('P5 |Aut| = 4n', P5, [n for n, d in T.items() if d.get('aut') != str(4 * n)])):
        print(f"{name}: {'PASS' if p else 'FAIL at n=' + str(fails)}")
    k = sum([P1, P2, P3, P4, P5])
    print(f"\nRESULT L4309: {k} of 5 pass" + ("" if (G0 and G1 and G2) else " (VOID: a gate failed)"))
