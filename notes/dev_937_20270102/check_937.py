# DCF development (not graded). Gary NOMEREMORTAL Mason. Verifies claims in the Project doc "Water prime 937.txt" (Grok-origin, untrusted).
import mpmath, sympy, math, random
def order10(n):
    r=10%n;k=1
    while r!=1: r=r*10%n;k+=1
    return k
def rep(n):
    L=order10(n);r=1;o=[]
    for _ in range(L): r*=10;o.append(r//n);r%=n
    return ''.join(map(str,o))
def pos(s,sub): 
    w=s+s[:len(sub)-1]; i=w.find(sub); return i+1 if i>=0 else None
print("== 1/127")
r=rep(127);print("block",r,"period",len(r),"sum",sum(map(int,r)),"(9L/2 =",9*len(r)//2,"forced)")
for s in ("937","401","314"): print(" ",s,"first at",pos(r,s))
print("  5-positions",[i+1 for i,c in enumerate(r) if c=='5'],"sum",sum(i+1 for i,c in enumerate(r) if c=='5'))
p=[pos(r,s) for s in ("937","401","314")]
print("  start positions",p,"position-sums",[3*x+3 for x in p],"total",sum(3*x+3 for x in p),"== 189 ?",sum(3*x+3 for x in p)==189)
print("== first reciprocal (n=2..) containing each string, cyclic")
for s in ("937","401","314"):
    f=[n for n in range(2,400) if math.gcd(n,10)==1 and pos(rep(n),s)]
    print(" ",s,"first denominators:",f[:6])
print("== primes")
print(" 127 is prime number #",sympy.primepi(127),"; 127th prime =",sympy.prime(127),"; 496th prime =",sympy.prime(496),"; T(31)=",31*32//2,"T(127)=",127*128//2)
print(" 937 prime?",sympy.isprime(937),"; 937 digital root",937%9 or 9,"; 937 = 6*156+1; 937 is the",sympy.primepi(937),"th prime")
print("== 1/9697")
r=rep(9697);print(" period",len(r),"sum",sum(map(int,r)))
for s in ("937","401","314"):print(" ",s,"first at",pos(r,s))
c=sum(1 for i in range(len(r)) if (r+r[:1])[i:i+2]=="67");print("  '67' count (cyclic)",c,"; expected",len(r)/100)
print("== null: P(sum of three positions=60) for random start positions in 1..42:")
random.seed(1);N=200000;print(" ",sum(1 for _ in range(N) if sum(random.randint(1,42) for _ in range(3))==60)/N)
print("== 1/71")
r=rep(71);print(" ",r,"period",len(r),"sum",sum(map(int,r)),"'112' at",pos(r,"112"),"5s at",[i+1 for i,c in enumerate(r) if c=='5'])
print("== pi, 33 digits between 5s at 1170 and 1202")
mpmath.mp.dps=1400;pi=mpmath.nstr(mpmath.pi,1300,strip_zeros=False).split('.')[1]
print(" digit 1170 =",pi[1169],"digit 1202 =",pi[1201],"sum digits 1170..1202 =",sum(map(int,pi[1169:1202])),"count",len(pi[1169:1202]),"; 401 first at",pi.find("401")+1)
print("== 1/59 66 and 33:",pos(rep(59),"66"),pos(rep(59),"33"))
