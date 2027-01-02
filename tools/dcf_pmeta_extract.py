"""dcf_pmeta_extract.py - extract p-values and 95% intervals from both DCF repos (development meta-analysis, 1 Jan 2027). Gary NOMEREMORTAL Mason. MIT."""
import re, os, json, sys
ROOTS = {'math': '/home/claude/dcf-math', 'gene': '/home/claude/xnomeremortalx/dcf-genefinder'}
P = re.compile(r'\bp\s?(=|<|≤|<=)\s?((?:0?\.\d+|\d\.\d+)(?:\s?[e×x]\s?10?\^?[-−]?\d+|e[-−]?\d+)?)')
IV = re.compile(r'95%[^\[\n]{0,25}\[\s*([-−]?\d+(?:\.\d+)?)\s*[,–-]\s*([-−]?\d+(?:\.\d+)?)\s*\]')
out = []
for repo, root in ROOTS.items():
    for d, _, fs in os.walk(root):
        if '/.git' in d: continue
        rel = os.path.relpath(d, root)
        top = rel.split('/')[0]
        if top in ('preregistrations', 'quarantine', 'lean', 'data'): continue
        kind = 'graded' if top in ('rounds', 'rounds_out') else 'dev'
        for f in fs:
            if not f.endswith(('.md', '.txt')): continue
            t = open(os.path.join(d, f), errors='ignore').read()
            seen = set()
            for m in P.finditer(t):
                s = m.group(2).replace('−', '-').replace(' ', '')
                key = ('p', s)
                if key in seen: continue
                seen.add(key)
                out.append({'repo': repo, 'file': f'{rel}/{f}', 'kind': kind, 'type': 'p', 'op': m.group(1), 'raw': s})
            for m in IV.finditer(t):
                a, b = m.group(1).replace('−','-'), m.group(2).replace('−','-')
                key = ('iv', a, b)
                if key in seen: continue
                seen.add(key)
                out.append({'repo': repo, 'file': f'{rel}/{f}', 'kind': kind, 'type': 'iv', 'lo': a, 'hi': b})
json.dump(out, open('extracted.json', 'w'), indent=0)
from collections import Counter
print(Counter((o['kind'], o['type']) for o in out))
