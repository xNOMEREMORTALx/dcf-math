"""dev: the SL(2,Z) order-3 element acts freely on torus pairs, giving f(n) = 3 t(n); t(n) = chord types."""
from math import gcd
import importlib.util
spec=importlib.util.spec_from_file_location('F','/home/claude/dcf-math/rounds/dcf_tonnetz_formula_L4165.py')
F=importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
def torus(n,a,b):
    c=(a+b)%n; S=[a%n,(-a)%n,b%n,(-b)%n,c,(-c)%n]
    return gcd(gcd(a,b),n)==1 and 0 not in S and len(set(S))==6
fixed=[]; ok=0; chk=[]
for n in range(7,61):
    P=[(a,b) for a in range(1,n) for b in range(1,n) if torus(n,a,b)]
    # order-3 element g: (a,b) -> (b, -(a+b)); check it is a free action on ordered pairs
    for (a,b) in P:
        g=(b%n,(-(a+b))%n); g2=(g[1]%n,(-(g[0]+g[1]))%n)
        if g==(a,b) or g2==(a,b): fixed.append((n,a,b))
        if (g[0],g[1])!=(a,b) and not torus(n,*g): chk.append((n,a,b))
    # chord types = orbits of the 6-element group (3-cycle x swap) on ordered pairs == unordered gap triples
    T={tuple(sorted((a%n,b%n,(n-(a+b)%n)%n))) for (a,b) in P}
    f=len([1 for a in range(1,n) for b in range(a,n) if torus(n,a,b)])
    assert f==F.f_closed_all(n)
    ok += (f==3*len(T))
print("n=7..54 ordered-pair fixed points of the order-3 element:",fixed if fixed else "none")
print("g never leaves the torus set:", "ok" if not chk else chk[:3])
print("f(n) = 3*t(n) holds for", ok, "of", 61-7, "values of n")
print("t(n) = (J2(n) - c(n) phi(n))/6 :", [(n,(F.J2(n)-(6 if n%2 else (12 if n%4==2 else 9))*F.phi(n))//6) for n in (12,19,31,53)])
# verify against the blind L4165 output (f values there were graded)
bad=[]
for l in open('/home/claude/dcf-math/rounds_out/L4165_tool_output.txt'):
    if l.startswith('#'): continue
    n,f,pr,cz,d=map(int,l.split())
    if f % 3: bad.append(n)
print("blind range 126..400: every f(n) divisible by 3:", "yes" if not bad else bad[:5])
