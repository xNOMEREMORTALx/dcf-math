# DCF development (not graded). Gary NOMEREMORTAL Mason. Leads from the 233/1072/5665 note.
import mpmath, sympy, random, math
def order10(n):
    r=10%n;k=1
    while r!=1: r=r*10%n;k+=1
    return k
def rep(n):
    L=order10(n);r=1;o=[]
    for _ in range(L): r*=10;o.append(r//n);r%=n
    return ''.join(map(str,o))
print("== A. Fibonacci primes: period, full-reptend, digit sum vs 9L/2")
for p in (13,89,233,1597,28657):
    r=rep(p);L=len(r);s=sum(map(int,r))
    print(p,"period",L,"full" if L==p-1 else "not full","sum",s,"9L/2",9*L//2 if L%2==0 else "odd")
print("== B. reciprocals n<=5000 (coprime to 10) containing both 1072 and 2701")
both=[];c1=0;c2=0
for n in range(3,5001):
    if math.gcd(n,10)!=1: continue
    r=rep(n);w=r+r[:3]
    a="1072" in w;b="2701" in w;c1+=a;c2+=b
    if a and b: both.append(n)
print("with 1072:",c1,"with 2701:",c2,"both:",both[:20],"count",len(both))
print("== C. first palindrome-containing-5 in constants (10000 digits)")
mpmath.mp.dps=10100
pal=lambda s:s==s[::-1]
for name,v in (("pi",mpmath.pi),("e",mpmath.e),("phi",(1+mpmath.sqrt(5))/2),("sqrt2",mpmath.sqrt(2)),("sqrt3",mpmath.sqrt(3)),("ln2",mpmath.log(2))):
    d=mpmath.nstr(v,10050,strip_zeros=False).split('.')[1]
    f=next(i+1 for i in range(10000) if pal(d[i:i+4]) and '5' in d[i:i+4])
    print(name,"first 4-palindrome with a 5 at",f,d[f-1:f+3])
random.seed(7);fs=[]
for _ in range(5000):
    s=''.join(random.choice('0123456789') for _ in range(3000))
    fs.append(next((i+1 for i in range(2996) if pal(s[i:i+4]) and '5' in s[i:i+4]),9999))
fs.sort();print("null: median %d, 10th pct %d, 90th pct %d"%(fs[2500],fs[500],fs[4500]))
print("== D. position 67 / digit patterns in 1/89, 1/109")
for p in (89,109):
    r=rep(p);print(p,"period",len(r),"digit 67 (cyclic):",r[66%len(r)],"1072 present:", "1072" in r+r[:3])
