"""A4008 gematria pass: standard Hebrew (mispar hechrechi; also mispar gadol) and Greek isopsephy."""
import json, sys, unicodedata, collections, re
D = sys.argv[1]
HEB = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
FIN = {'ך': (20, 500), 'ם': (40, 600), 'ן': (50, 700), 'ף': (80, 800), 'ץ': (90, 900)}
GRK = dict(zip('αβγδεϛζηθικλμνξοπϙρστυφχψωϡ', [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900]))
GRK.update({'ς': 200, 'ϲ': 200, 'ϝ': 6, 'ϟ': 90, 'ϰ': 20, 'ϱ': 100, 'ϐ': 2, 'ϑ': 9, 'ϕ': 500, 'ϖ': 80})
def val(w):
    std = gad = 0; script = None; unk = []
    for ch in unicodedata.normalize('NFD', w.lower()):
        if unicodedata.category(ch) == 'Mn': continue
        if ch in HEB: std += HEB[ch]; gad += HEB[ch]; script = 'heb'
        elif ch in FIN: std += FIN[ch][0]; gad += FIN[ch][1]; script = 'heb'
        elif ch in GRK: std += GRK[ch]; gad += GRK[ch]; script = 'grk'
        elif ch.isalpha(): unk.append(ch)
    return script, std, gad, unk
C = json.load(open(f'{D}/gematria_claims.json'))
T = collections.Counter()
for c in C:
    s, a, g, u = val(c['word'])
    c['script'], c['std'], c['gadol'] = s, a, g
    c['ok'] = 'std' if c['claimed'] == a else 'gadol' if (s == 'heb' and c['claimed'] == g and g != a) else ('x10' if c['claimed'] == 10 * a else False)
    T[(c['who'], s, 'true' if c['ok'] else 'false')] += 1
json.dump(C, open(f'{D}/gematria_verified.json', 'w'), ensure_ascii=False)
for k, v in sorted(T.items(), key=str): print(k, v)
