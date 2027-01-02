"""dcf_prereg_lint.py - check a pre-registration against standing rules v2 (notes/Standing_methods_rules_v2.md).
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I tools/dcf_prereg_lint.py preregistrations/PREREGISTERED_Lxxxx_*.txt [...]
Advisory only: it flags missing items and never changes a file; it always exits 0. Keyed to the v2 rules (2 Jan 2027); older pre-registrations predate them and use other formats (predictions labelled E1/R1, graders named only in LEDGER.md), so flags on them are expected."""
import sys, re, os
REQ = [('pass rule', r'\bpass(es)?\b|\bPASS\b'),
       ('numeric prediction', r'\b[A-Z]{1,2}\d{1,2}\b|\bprediction'),
       ('seen / development data declared (rule 3, 23)', r'\bSEEN\b|seen\b|development|unseen|blind'),
       ('grader named (rule 14)', r'grad(er|e_L)')]
ADV = [('null expectation stated (rule 20)', r'expect|null mean|chance rate|null interval|base rate|Binomial|Poisson'),
       ('alternative stated (rule 21)', r'alternative|fails? high|if .{0,40}fail|would (show|grow|mean)|excess'),
       ('control type named (rules 18-19)', r'control|shuffl|permut|stratif|matched|null'),
       ('quality gate (rule 14)', r'gate|\bvoid\b'),
       ('seed / determinism (rule 14)', r'seed|default_rng|deterministic|exact'),
       ('determined quantities flagged (rule 26)', r'determined|not graded|theorem')]
def grader_ok(txt, path):
    m = re.search(r'(rounds|tools(_dev)?)/dcf_grade_\w+\.py', txt)
    if not m: return None
    g = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(path))), m.group(0))
    if not os.path.exists(g): return 'missing'
    t = open(g, errors='ignore').read()
    return True if re.search(r'TOTAL|SCORE|RESULT', t) else 'nototal'
bad = 0
for path in sys.argv[1:]:
    txt = open(path, errors='ignore').read(); miss_req = [n for n, p in REQ if not re.search(p, txt, re.I)]
    miss_adv = [n for n, p in ADV if not re.search(p, txt, re.I)]
    g = grader_ok(txt, path)
    print(f'== {os.path.basename(path)}')
    for n in miss_req: print(f'   v2 item missing: {n}')
    for n in miss_adv: print(f'   advisory: no sign of {n}')
    if g == 'missing': print('   advisory: named grader file not found')
    elif g == 'nototal': print('   advisory: grader prints no TOTAL/SCORE line, so tools/dcf_tally.py cannot read it (rule 27)')
    if g is not None and g is True and 'p =' not in open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(path))), re.search(r"(rounds|tools(_dev)?)/dcf_grade_\w+\.py", txt).group(0)), errors='ignore').read() and re.search(r'null|control|shuffl|permut', txt, re.I):
        print('   advisory: grader prints no "p =" line for a statistical round (rule 27)')
    if not miss_req and not miss_adv: print('   OK')
    bad += bool(miss_req)
print(f'{bad} of {len(sys.argv) - 1} files missing at least one core v2 item')
