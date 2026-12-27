#!/usr/bin/env python3
"""dcf_preflight.py - DCF protocol guard (lead E71). Gary NOMEREMORTAL Mason.

Two rounds were lost to mechanical faults that a hash cannot catch:
  L4273 - harness ran but had no guard for w > L, so it compared truncated windows.
  L4277 - harness was hashed into LEDGER.md in a state where Python could not even load it.
A SHA-256 proves a file did not change. It says nothing about whether the file works.
Run this BEFORE hashing anything into LEDGER.md. Exit 0 = may be hashed; exit 1 = must not be.

  python3 dcf_preflight.py harness.py grader.py PREREGISTERED_Lxxxx.txt
"""
import ast, re, sys, os

def check(path):
    errs, warns = [], []
    if not os.path.exists(path): return ['does not exist'], []
    src = open(path, encoding='utf-8', errors='replace').read()
    if not src.strip(): return ['is empty'], []
    if path.endswith('.py'):
        try:
            tree = ast.parse(src)
        except SyntaxError as e:
            return ['does not parse: line %s: %s' % (e.lineno, e.msg)], []
        fns = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
        if not fns: warns.append('defines no functions')
        if not any(isinstance(n, ast.If) and isinstance(n.test, ast.Compare)
                   and getattr(n.test.left, 'id', '') == '__name__' for n in tree.body):
            warns.append('has no __main__ block, so it cannot be run as a script')
        # the L4273 lesson: a sliced window must be guarded against running off its sequence
        if re.search(r'\[\s*\w+\s*:\s*\w+\s*\+\s*w\s*\]', src) and not re.search(r'w\s*>\s*L|len\(.*\)\s*[<!]=?\s*w|w\s*<=\s*L', src):
            errs.append('slices a window [i:i+w] but never guards w against the sequence length '
                        '(the L4273 defect). Add an explicit guard or assert.')
        # the L4289/L4293 lesson (E84): a Spearman over few samples is a mirage. L4289 gave +0.964 and
        # L4293 gave +0.000 for quantities that later moved to +0.650 and +0.517 on larger sets.
        if re.search(r'spear|rho|correl', src, re.I) and not re.search(r'len\(rows\)\s*>=\s*(1[0-9]|[2-9][0-9])|n\s*>=\s*(1[0-9]|[2-9][0-9])', src):
            errs.append('computes a correlation but asserts no sample-size floor of 10 or more '
                        '(the E84 lesson from L4289/L4293). Add a quality gate.')
        if 'def ' in src and 'assert' not in src:
            warns.append('contains no assert; domain conditions are easier to trust when asserted')
    else:
        low = src.lower()
        for want, why in [('predict', 'no numeric predictions found'),
                          ('pass iff', 'no explicit pass rule found'),
                          ('development', 'does not declare what development data was already seen')]:
            if want not in low: errs.append('pre-registration %s' % why)
        if not re.search(r'\d+\s*%', src): warns.append('states no probability for any prediction')
        if re.search(r'spearman|correlat', low) and not re.search(r'void|quality gate', low):
            errs.append('pre-registration rests on a correlation but states no quality gate voiding '
                        'the round below a usable sample size (the E84 lesson)')
    return errs, warns

def main(paths):
    bad = False
    for p in paths:
        errs, warns = check(p)
        name = os.path.basename(p)
        for e in errs: print('FAIL  %s: %s' % (name, e)); bad = True
        for w in warns: print('warn  %s: %s' % (name, w))
        if not errs: print('ok    %s' % name)
    print('\n%s' % ('REFUSED - do not hash these into LEDGER.md' if bad else
                    'CLEARED - safe to hash and commit'))
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
