"""dcf_grade_L4169.py - grader for L4169. Reads only the raw harness output."""
import sys
def fac(n):
    f,p=set(),2
    while p*p<=n:
        while n%p==0: f.add(p); n//=p
        p+=1
    if n>1: f.add(n)
    return f
def psi(n):
    r=n
    for p in fac(n): r=r//p*(p+1)
    return r
def phi(n):
    r=n
    for p in fac(n): r-=r//p
    return r
def J2(n):
    r=n*n
    for p in fac(n): r=r//(p*p)*(p*p-1)
    return r
def c(n): return 6 if n%2 else (12 if n%4==2 else 9)
def f(n): return (J2(n)-c(n)*phi(n))//2
rows={}
for l in open(sys.argv[1]):
    if l.startswith('#'): continue
    n,p1,t,nt,od=map(int,l.split()); rows[n]=(p1,t,nt,od)
rng=range(401,1201)
assert all(n in rows for n in rng), 'quality gate: missing n'
v1=[n for n in rng if rows[n][1]!=psi(n)-c(n)]
v2=[n for n in rng if rows[n][2]!=c(n)]
v3=[n for n in rng if rows[n][3]!=phi(n)*(psi(n)-c(n)) or rows[n][3]!=2*f(n)]
v4=[n for n in rng if f(n)%3]
for k,(name,v) in enumerate([('M1 shapes = psi(n) - c(n)',v1),('M2 forbidden points = c(n)',v2),
                             ('M3 ordered pairs = phi*(psi-c) = 2f',v3),('M4 3 | f(n)',v4)],1):
    print(f"{name}: violations={len(v)} {v[:8]} -> {'PASS' if not v else 'FAIL'}")
print('TOTAL', sum(not v for v in (v1,v2,v3,v4)), 'of 4')
