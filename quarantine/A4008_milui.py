"""A4008-Q2: milui (spelled-out letter) audit. Gary NOMEREMORTAL Mason. Deterministic; no data files read.
Checks the 2024-25 chat-export milui claims against fixed spelling tables, and tests the
'iterated Milui Aleph expansion gives Fibonacci letter counts' claim for every spelling variant."""
import itertools, sympy
V = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
V.update({'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90})
BASE = {'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}
FIXED = {'א':'אלף','ב':'בית','ג':'גימל','ד':'דלת','ז':'זין','ח':'חית','ט':'טית','י':'יוד','כ':'כף',
         'ל':'למד','מ':'מם','נ':'נון','ס':'סמך','ע':'עין','ק':'קוף','ר':'ריש','ש':'שין'}
VAR = {'ה':['הא','הי','הה'],'ו':['ואו','ויו','וו'],'פ':['פא','פה','פי'],'צ':['צדי','צדיק'],'ת':['תאו','תו','תיו']}
ALEPH = {'ה':'הא','ו':'ואו','פ':'פא','צ':'צדי','ת':'תאו'}
def g(s): return sum(V.get(c,0) for c in s)
def spell(c, t): return t[BASE.get(c,c)]
def table(choice): t=dict(FIXED); t.update(choice); return t
def milui(word, t): return sum(g(spell(c,t)) for c in word if c in V)
def milui2(word, t): return sum(milui(spell(c,t),t) for c in word if c in V)

def counts(start, t, steps):
    """letter counts of the iterated expansion, tracked as a letter-count vector"""
    vec = {BASE.get(start,start):1}; out=[1]
    for _ in range(steps):
        nv={}
        for c,k in vec.items():
            for d in spell(c,t): d=BASE.get(d,d); nv[d]=nv.get(d,0)+k
        vec=nv; out.append(sum(vec.values()))
    return out
F=[0,1]
while len(F)<80: F.append(F[-1]+F[-2])
EVEN=[F[2*k] for k in range(1,30)]; ODD=[F[2*k+1] for k in range(1,30)]

if __name__=='__main__':
    print('== 1. iterated expansion letter counts (claim: Aleph/Lamed -> 1,3,8,21,55,...; Peh/Heh -> 2,5,13,34,89,...)')
    ta=table(ALEPH)
    for L in 'אלפה':
        print(L, counts(L,ta,12))
    print('even-index Fibonacci:', EVEN[:13]); print('odd-index  Fibonacci:', [1]+ODD[:12])
    print('== 2. which spelling variants reproduce the claimed sequences for all four letters (steps 0..15)?')
    keys=sorted(VAR); hits=[]
    for combo in itertools.product(*[VAR[k] for k in keys]):
        t=table(dict(zip(keys,combo)))
        ok = counts('א',t,15)==[1]+EVEN[1:16] and counts('ל',t,15)==EVEN[:16] and \
             counts('פ',t,15)[1:]==[2]+ODD[1:15] and counts('ה',t,15)[1:]==[2]+ODD[1:15]
        if ok: hits.append(combo)
    print(len(hits),'of',3*3*3*2*3,'variant tables match; matching:',hits)
    # proof sketch: letters reachable from aleph under Milui Aleph
    vec=set('א'); 
    for _ in range(10): vec |= {BASE.get(d,d) for c in vec for d in spell(c,ta)}
    print('letters reachable from aleph:', ''.join(sorted(vec)))
    # substitution matrix char poly restricted to reachable letters
    R=sorted(vec); M=sympy.zeros(len(R))
    for i,c in enumerate(R):
        for d in spell(c,ta): M[R.index(BASE.get(d,d)),i]+=1
    x=sympy.symbols('x'); print('char poly:', sympy.factor(M.charpoly(x).as_expr()))
    print('== 3. value claims')
    t_fig = table({'ה':'הי','ו':'ואו','פ':'פי','צ':'צדי','ת':'תאו'})
    w='ואת הארץ'
    print('ואת הארץ standard', g(w), '| second-level milui (the 2024 table spellings)', milui2(w,t_fig),
          '| per letter', [milui(spell(c,t_fig),t_fig) for c in w if c in V])
    for combo in itertools.product(*[VAR[k] for k in keys]):
        t=table(dict(zip(keys,combo)))
        if milui2(w,t)==2701: print('  2701 also with', combo)
    std=table({'ה':'הא','ו':'ואו','פ':'פא','צ':'צדי','ת':'תו'})
    sef={'כתר':1096,'חכמה':604,'בינה':544,'חסד':972,'גבורה':1024,'תפארת':1514,'נצח':628,'הוד':453,'יסוד':587,'מלכות':673}
    for k,v in sef.items(): print('%-6s claimed %5d  computed %5d  %s'%(k,v,milui(k,std),'OK' if milui(k,std)==v else 'WRONG'))
    print('זהב milui', milui('זהב',std), '(claimed 485); second layer', milui2('זהב',std))
    print('אלף', g('אלף'), '(claimed 111); מגדל בבל', g('מגדל בבל'), '(claimed 111); אל', g('אל'))
    print('pillars: חכמה+חסד+נצח', g('חכמה')+g('חסד')+g('נצח'), 'vs ארץ', g('ארץ'), 'milui ארץ', milui('ארץ',std),
          '| בינה+גבורה+הוד', g('בינה')+g('גבורה')+g('הוד'), 'vs פרץ', g('פרץ'))
    GV=dict(zip('αβγδεζηθικλμνξοπρστυφχψω',[1,2,3,4,5,7,8,9,10,20,30,40,50,60,70,80,100,200,300,400,500,600,700,800])); GV['ς']=200
    names={'χ':'χι','ρ':'ρω','υ':'υψιλον','σ':'σιγμα','ο':'ομικρον','ς':'σιγμα'}
    gg=lambda s: sum(GV[c] for c in s)
    claimed={'χ':608,'ρ':700,'υ':1040,'σ':311,'ο':330}
    for c in 'χρυσο': print('Greek', names[c], 'computed', gg(names[c]), 'claimed', claimed[c])
    print('χρυσος milui: ς spelled σιγμα', sum(gg(names[c]) for c in 'χρυσος'), '| ς kept as 200', sum(gg(names[c]) for c in 'χρυσο')+200, '(claimed 3189)')
    print('χρυσος standard', gg('χρυσος'), '(claimed 1570)')
