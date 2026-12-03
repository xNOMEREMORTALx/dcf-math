from fractions import Fraction
def per(n):
    pre=''; seen={}; r=1%n; s=''
    # long division digits
    r=1; digs=[]; pos={}
    while r and r not in pos:
        pos[r]=len(digs); r*=10; digs.append(r//n); r%=n
    if not r: return ''.join(map(str,digs)),''
    i=pos[r]; return ''.join(map(str,digs[:i])),''.join(map(str,digs[i:]))
fib=[0,1]
while len(fib)<200: fib.append(fib[-1]+fib[-2])
w60=[f%10 for f in fib[:60]]; print('wheel60 sum',sum(w60), 'period of F mod 10 =60:', [f%10 for f in fib[60:62]])
dr=lambda x: 9 if x%9==0 and x else x%9
w24=[dr(f) for f in fib[1:25]]; print('wheel24',w24,'sum',sum(w24))
print('every 5th of wheel60 is 5 or 0:',[w60[i] for i in range(0,60,5)])
print('142857x1..12',[142857*k for k in range(1,13)])
print('153 = sum cubes',1+125+27, '153 = T17', 17*18//2)
pre,b=per(153); print('1/153',pre,b,len(b),sum(map(int,b)))
if len(b)==16: print('cols of 2x8', [int(b[i])+int(b[i+8]) for i in range(8)])
pre,b=per(298); print('1/298 pre',pre,'period',len(b),'sum',sum(map(int,b)))
print('sum 298..6328', sum(range(298,6329)))
def D(n): return sum(len(str(k)) for k in range(1,n+1))
print('D(701..703)',D(701),D(702),D(703))
print('T36,T37,T73',36*37//2,37*38//2,73*74//2, '3*666+703',3*666+703)
print('wheel24 halves: left(pos13-24) sum',sum(w24[12:]),'right(1-12)',sum(w24[:12]))
print('1/2701 period',len(per(2701)[1]))
print('primes: 401 idx, 1201 idx')
import sympy as sp
print(sp.primepi(401),sp.primepi(1201),sp.prime(79),sp.prime(197),sp.prime(1197), sp.prime(19))
print('centroid of T73: (2701+... )?  T73 centroid claim 1201: 2701/... ', Fraction(2701*4,9))
