import mpmath, time
mpmath.mp.dps = 12000
def digs(x,n=10000): return mpmath.nstr(x,n+50,strip_zeros=False).split('.')[1][:n]
P=digs(mpmath.pi); PH=digs(mpmath.phi); E=digs(mpmath.e); S3=digs(mpmath.sqrt(3)); S17=digs(mpmath.sqrt(17))
pos=lambda d,s:d.find(s)+1
ds=lambda d,a,b: sum(int(c) for c in d[a-1:b])
out=[]
def r(k,v): out.append((k,v)); print(k,'=>',v)
r('pi 401 first',pos(P,'401')); r('pi 2701 first',pos(P,'2701')); r('pi 197 first',pos(P,'197'))
r('pi 1234 first (10000 digits)',pos(P,'1234')); r('pi 9697 in 10000',pos(P,'9697'))
r('pi 31 first',pos(P,'31')); r('phi 31 first',pos(PH,'31')); r('phi 401 first',pos(PH,'401'))
r('pi sum 1..17',ds(P,1,17)); r('pi sum 1..611',ds(P,1,611)); r('pi sum 612..628',ds(P,612,628))
r('pi sum 1..52',ds(P,1,52)); r('pi sum 1..144',ds(P,1,144)); r('pi sum 145..209',ds(P,145,209)); r('pi sum 210..246',ds(P,210,246))
r('pi sum 1..165',ds(P,1,165)); r('pi sum 1..2701',ds(P,1,2701))
r('pi digits at 474,1170,1202,2701',[P[i-1] for i in (474,1170,1202,2701)])
r('pi sum 1170..1202',ds(P,1170,1202))
r('stride19 19..1197',sum(int(P[i-1]) for i in range(19,1198,19)))
r('stride20 18..1198',sum(int(P[i-1]) for i in range(18,1199,20)))
r('stride21 2..1199',sum(int(P[i-1]) for i in range(2,1200,21)))
fives=[i+1 for i,c in enumerate(P) if c=='5'][:6]; r('pi first six 5 positions',fives)
r('pi digits strictly between 5#1 and 5#6 excl 5s', sum(int(c) for c in P[fives[0]:fives[5]-1] if c!='5'))
r('pi sum positions 1..(5#6) minus fives', sum(int(c) for c in P[:fives[5]] if c!='5'))
r('pi 65 occurrences',[i+1 for i in range(200+20) if P[i:i+2]=='65'][:4])
r('phi digit 297',PH[296]); r('e 1231,1234',(pos(E,'1231'),pos(E,'1234'))); r('sqrt3 1234',pos(S3,'1234')); r('sqrt17 1231',pos(S17,'1231'))
r('1/7*3.14159265', mpmath.nstr(mpmath.mpf(142857)/10**6*mpmath.mpf('3.14159265'),20))
r('(1/7)*pi', mpmath.nstr(mpmath.pi/7,20))
