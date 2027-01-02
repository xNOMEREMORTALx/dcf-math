#!/usr/bin/env python3
"""L4385 harness. Gary NOMEREMORTAL Mason. python3 -I tools/dcf_first_den_L4385.py OUT.json"""
import json, math, sys
F="108 121 137 153 197 216 298 324 432 541 666 703".split()
M="801 121 731 351 791 612 892 423 234 145 666 307".split()
def order10(n):
    r=10%n;k=1
    while r!=1: r=r*10%n;k+=1
    return k
def rep(n):
    L=order10(n);r=1;o=[]
    for _ in range(L): r*=10;o.append(r//n);r%=n
    return ''.join(map(str,o))
first={}
for n in range(3,1001):
    if math.gcd(n,10)!=1: continue
    r=rep(n);w=r+r[:2]
    for i in range(len(r)):
        s=w[i:i+3]
        if s not in first: first[s]=n
json.dump({"first":first,"F":F,"M":M},open(sys.argv[1],"w"),sort_keys=True)
print("strings with a first denominator:",len(first))
