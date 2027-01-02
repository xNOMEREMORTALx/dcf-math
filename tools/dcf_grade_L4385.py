#!/usr/bin/env python3
"""L4385 grader (separate from the harness). python3 -I tools/dcf_grade_L4385.py rounds_out/L4385_tool_output.json"""
import json, random, sys
d=json.load(open(sys.argv[1]));first=d["first"];F=d["F"];M=d["M"];keys=sorted(first)
print("quality gate:",end=" ")
gate=len(keys)==1000 and all(first[k]<=1000 for k in keys) and first["937"]==first["401"]==first["314"]==127
print("PASS" if gate else "FAIL -> ROUND VOID")
if not gate: sys.exit()
def stats(S):
    v=[first[s] for s in S]; return sum(v)/len(v), len(set(v))
random.seed(4385);N=100000
draws=[stats(random.sample(keys,12)) for _ in range(N)]
def plow(obs,idx): return sum(1 for x in draws if x[idx]<=obs[idx])/N
res={}
for name,S in (("F",F),("M",M)):
    o=stats(S);res[name]=(o,plow(o,0),plow(o,1))
    print("%s: mean first=%.2f (p_low %.4f), distinct denominators=%d (p_low %.4f)"%(name,o[0],res[name][1],o[1],res[name][2]))
print("null mean of A %.2f, null mean of B %.2f"%(sum(x[0] for x in draws)/N,sum(x[1] for x in draws)/N))
p1=res["F"][1]<0.05;p2=res["F"][2]<0.05;p3=res["M"][1]>=0.05 and res["M"][2]>=0.05
for n,ok,t in (("P1",p1,"F mean earlier than random"),("P2",p2,"F more clustered than random"),("P3",p3,"control M shows nothing")): print(n,t,"->","PASS" if ok else "FAIL")
print("TOTAL %d of 3"%(p1+p2+p3))
