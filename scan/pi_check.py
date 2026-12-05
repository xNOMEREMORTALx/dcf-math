import mpmath
mpmath.mp.dps = 20000
def digs(X): return mpmath.nstr(X, 18000, strip_zeros=False).split('.')[1][:17000]
pi=digs(+mpmath.pi); phi=digs((1+mpmath.sqrt(5))/2); s3=digs(mpmath.sqrt(3)); s17=digs(mpmath.sqrt(17))
def pos(d,S): return d.find(S)+1
P=lambda S:pos(pi,S)
claims=[("pi","401",1197),("pi","2701",165),("pi","1234",13807),("pi","197",37),("pi","1170",94),("pi","8240128",1195),
("pi","999999",762),("pi","31",137),("pi","79",13),("pi","23",16),("pi","137",859),("pi","47",119),("pi","101",852),
("pi","1197",2904),("pi","3817",1150),("pi","3829",8643),("pi","73",299),("pi","82",52),("pi","89",11),("pi","1231",None),("pi","2710",None),("pi","9697",None),
("phi","401",1314),("phi","31",137),("phi","79",44),("phi","1231",2729),("phi","137",97),("phi","531531",449),
("sqrt3","1234",203),("sqrt3","1531234",200),("sqrt17","1231",1)]
D={"pi":pi,"phi":phi,"sqrt3":s3,"sqrt17":s17}
for c,S,N in claims:
    p=pos(D[c],S); print(f"{c:7s} {S:9s} claimed {N!s:6s} found {p:6d} {'OK' if p==N else ('--' if N is None else 'MISMATCH')}")
d=lambda i:int(pi[i-1])
print("sum first 17",sum(d(i) for i in range(1,18)))
print("sum first 611",sum(d(i) for i in range(1,612)))
print("sum 612-628",sum(d(i) for i in range(612,629)))
print("stride19 19..1197",sum(d(i) for i in range(19,1198,19)), len(range(19,1198,19)))
print("stride20 18..1198",sum(d(i) for i in range(18,1199,20)))
print("stride21 2..1199",sum(d(i) for i in range(2,1200,21)))
print("digits at 474,1234,2701,1170,1202",[d(i) for i in (474,1234,2701,1170,1202)])
print("sum 1170..1202 incl",sum(d(i) for i in range(1170,1203)))
print("sum to 165",sum(d(i) for i in range(1,166)))
w3="3"+pi; print("leading-3 first 52 sum",sum(int(x) for x in w3[:52]), "5s count", w3[:52].count('5'))
fives=[i for i in range(1,1300) if d(i)==5 and 1150<i<1215]; print("5s near 401:",fives)
ph=lambda i:int(phi[i-1]); print("phi digits 1310,1318,297",ph(1310),ph(1318),ph(297))
# null: gaps between consecutive 5s summing to 127 in first 2000
f5=[i for i in range(1,2001) if d(i)==5]; g=sum(1 for a,b in zip(f5,f5[1:]) if sum(d(i) for i in range(a,b+1))==127); print("5-to-5 inclusive spans summing 127 in 2000 digits:",g)
