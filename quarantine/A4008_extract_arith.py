"""A4008 claim extractor: arithmetic identities, primality, reciprocal periods, digit-position claims."""
import json, re, sys, collections
D = sys.argv[1]
OUT = {}
num = r'(\d{1,12}(?:,\d{3})*)'
op = r'\s*[+\-−×x\*÷]\s*'
ident = re.compile(r'(?<![\d.,/^+\-−×*÷=xX(])(?<![+\-−×*÷=/]\s)' + num + r'(?:' + op + num + r')+\s*=\s*' + num + r'(?![\d.,^/%])(?!\s?[+\-−×*÷/^]\s?\d)')
prime = re.compile(r'\b(\d{2,12})\s+is\s+(?:a\s+|the\s+\d+\w*\s+)?(prime|not\s+(?:a\s+)?prime|composite)\b', re.I)
period = re.compile(r'1\s*/\s*(\d{2,6})\b[^.\n]{0,60}?\b(?:period|repetend|cycle|repeating)\b[^.\n]{0,30}?\b(?:of|length|is|=|:)\s*(\d{1,6})\b', re.I)
period2 = re.compile(r'1\s*/\s*(\d{2,6})\s+has\s+(?:a\s+)?(?:period|cycle)\s+(?:of\s+|length\s+)?(\d{1,6})', re.I)
const = r'(π|pi|Pi|PI|\be\b|φ|phi|Phi|√2|√3|√5|sqrt\(?[235]\)?)'
pos1 = re.compile(r'["\'“]?(\d{2,10})["\'”]?\s+(?:first\s+)?(?:appears|occurs|is found|found|starts|begins)\s+(?:first\s+)?(?:at|in)\s+(?:decimal\s+|digit\s+)?position\s+(\d{1,7})\s+(?:of|in)\s+(?:the\s+)?(?:digits\s+of\s+|decimal\s+expansion\s+of\s+)?' + const)
pos2 = re.compile(const + r'[^.\n]{0,40}?["\'“](\d{2,10})["\'”][^.\n]{0,30}?position\s+(\d{1,7})')
fib = re.compile(r'\bF\s*[\(_]?\s*(\d{1,3})\s*\)?\s*=\s*(\d{1,30})\b')
tri = re.compile(r'\bT\s*[\(_]\s*(\d{1,5})\s*\)?\s*=\s*(\d{1,12})\b')
def clean(s): return int(s.replace(',', ''))
rows = []
for who in ('human', 'assistant'):
    for r in json.load(open(f'{D}/{who}.json')):
        t = r['text']
        for m in ident.finditer(t):
            rows.append((who, 'ident', m.group(0), r['conv'], r['date']))
        for m in prime.finditer(t):
            rows.append((who, 'prime', f"{m.group(1)}|{m.group(2).lower()}", r['conv'], r['date']))
        for rx in (period, period2):
            for m in rx.finditer(t):
                rows.append((who, 'period', f"{m.group(1)}|{m.group(2)}", r['conv'], r['date']))
        for m in pos1.finditer(t):
            rows.append((who, 'pos', f"{m.group(3)}|{m.group(1)}|{m.group(2)}", r['conv'], r['date']))
        for m in pos2.finditer(t):
            rows.append((who, 'pos', f"{m.group(1)}|{m.group(2)}|{m.group(3)}", r['conv'], r['date']))
        for m in fib.finditer(t):
            rows.append((who, 'fib', f"{m.group(1)}|{m.group(2)}", r['conv'], r['date']))
        for m in tri.finditer(t):
            rows.append((who, 'tri', f"{m.group(1)}|{m.group(2)}", r['conv'], r['date']))
# dedupe per (who,kind,claim); keep first conv and count
agg = collections.OrderedDict()
for who, k, c, conv, date in rows:
    key = (who, k, re.sub(r'\s+', ' ', c.strip()))
    if key not in agg: agg[key] = {'who': who, 'kind': k, 'claim': key[2], 'conv': conv, 'date': date, 'n': 0}
    agg[key]['n'] += 1
json.dump(list(agg.values()), open(f'{D}/claims.json', 'w'))
print(len(rows), 'raw;', len(agg), 'unique')
print(collections.Counter((v['who'], v['kind']) for v in agg.values()))
