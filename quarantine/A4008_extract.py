"""A4008 extractor v2: DCF-specific claim types (positions in constants, digit sums, reciprocals, digital slots, nth prime)."""
import json, re, sys, collections
D = sys.argv[1]
N = r'(\d{1,3}(?:,\d{3})+|\d+)'
C = r'(pi|π|phi|φ|e|euler\'?s? number|√2|√3|√5|sqrt ?2|sqrt ?3|sqrt ?5|root 2|root 5)'
PAT = {
 'firstocc': re.compile(r'(?i)(?:first|1st)\s+(?:occurrence|appearance|instance)\s+of\s+(?:the\s+(?:number|string|sequence)\s+)?["\'“]?' + N + r'["\'”]?\s+in\s+(?:the\s+digits\s+of\s+)?' + C + r'\b[^.\n|]{0,25}?\b(?:at|from|on|in)\s+(?:the\s+)?(?:decimal\s+)?position\s+' + N),
 'firstocc2': re.compile(r'(?i)["\'“]?' + N + r'["\'”]?\s+(?:first\s+)?(?:occurs|appears|is found|shows up)\s+(?:first\s+)?in\s+' + C + r'\b\s+(?:first\s+)?(?:at|from|starting at)\s+(?:the\s+)?position\s+' + N),
 'firstocc3': re.compile(r'(?i)(?:first|1st)\s+(?:occurrence|appearance)\s+of\s+' + N + r'\s+in\s+' + C + r'\b\s+at\s+position\s+' + N),
 'digsum': re.compile(r'(?i)(?:the\s+)?first\s+' + N + r'\s+(?:decimal\s+)?digits\s+of\s+' + C + r'\b\s+(?:sum|add)\s+(?:up\s+)?to\s+' + N),
 'recsum': re.compile(r'(?i)(?:the\s+)?reciprocal\s+of\s+' + N + r'\s+sums\s+to\s+' + N),
 'slots': re.compile(r'(?i)\b' + N + r'\s+(?:itself\s+)?has\s+' + N + r'\s+digital\s+slots'),
 'nth': re.compile(r'(?i)\b' + N + r'\s+is\s+the\s+' + N + r'(?:st|nd|rd|th)\s+(prime|composite|triangular|fibonacci|square|hexagonal|star|centered hexagonal|pentagonal)\b'),
 'recip': re.compile(r'1\s*/\s*(\d{1,5})\s*=\s*0?\.(\d{8,})\s*(?:\xa0|\s|\|)*\(repeats every (\d+) digits?\)'),
 'fivepos': re.compile(r'1\s*/\s*(\d{1,5})\s*=\s*0?\.(\d{4,})[^|]{0,6}?(?:\xa0|\s|\|)*(?:\(repeats every (\d+) digits?\))?(?:\xa0|\s|\|)*(?:the|there)?\s*(\d)s?\s+occurs?\s+at\s+positions?\s+([\d][\d,\s]*(?:and\s+\d+)?)', re.I),
}
def cl(s): return int(s.replace(',', ''))
def cnorm(c):
    c = c.lower()
    if c in ('π', 'pi'): return 'pi'
    if c in ('φ', 'phi'): return 'phi'
    if c.startswith('e'): return 'e'
    return 'sqrt' + re.sub(r'\D', '', c)
rows = collections.OrderedDict()
for who in ('human', 'assistant'):
    for r in json.load(open(f'{D}/{who}.json')):
        t = r['text'].replace('\xa0', ' ')
        for k, rx in PAT.items():
            for m in rx.finditer(t):
                g = m.groups()
                if k.startswith('firstocc'):
                    key = ('firstocc', cnorm(g[1]), cl(g[0]), cl(g[2]))
                elif k == 'digsum': key = (k, cnorm(g[1]), cl(g[0]), cl(g[2]))
                elif k in ('recsum', 'slots'): key = (k, cl(g[0]), cl(g[1]))
                elif k == 'nth': key = (k, cl(g[0]), cl(g[1]), g[2].lower())
                elif k == 'recip': key = (k, int(g[0]), g[1][:60], int(g[2]))
                elif k == 'fivepos':
                    pos = tuple(int(x) for x in re.findall(r'\d+', g[4]))
                    key = (k, int(g[0]), int(g[3]), pos)
                kk = (who,) + key
                if kk not in rows: rows[kk] = {'who': who, 'key': list(key), 'conv': r['conv'], 'n': 0, 'ctx': t[max(0, m.start() - 60):m.end() + 60].replace('\n', ' | ')}
                rows[kk]['n'] += 1
json.dump(list(rows.values()), open(f'{D}/claims2.json', 'w'))
print(collections.Counter((v['who'], v['key'][0]) for v in rows.values()))
