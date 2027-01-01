#!/usr/bin/env python3
"""L4329 grader. Usage: python3 dcf_grade_L4329.py DEV_OUTPUT BLIND_OUTPUT"""
import sys, re
dev, bl = open(sys.argv[1]).read(), open(sys.argv[2]).read()
g0 = 'PAIRS 450' in dev and re.findall(r'HIT swap (\d+) (\d+)', dev) == [('1369', '1396')]
g1 = 'PAIRS 3600' in bl and 'CONTROL PAIRS 3600' in bl and bl.rstrip().endswith('END')
H = len(re.findall(r'HIT swap', bl)); C = len(re.findall(r'HIT control', bl))
print('G0', 'pass' if g0 else 'FAIL'); print('G1', 'pass' if g1 else 'FAIL')
if not (g0 and g1): print('ROUND VOID'); sys.exit()
print(f'H = {H}, C = {C}')
print('P1', 'PASS' if H <= 24 else 'FAIL', f'(H = {H} <= 24)')
print('P2', 'PASS' if H <= max(3*C, 5) else 'FAIL', f'(H = {H} <= max(3*{C}, 5))')
