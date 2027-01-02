#!/usr/bin/env python3
"""DCF record tally from rounds_out/*_grade_output*.txt  (lead R1/R2).
Gary NOMEREMORTAL Mason. Usage: python3 -I tools/dcf_tally.py DIR [DIR...] [--from L4205] [--to L4337]
Reads the last 'TOTAL a of b', 'SCORE a of b' or 'RESULT Lnnnn: a of b pass' line of each file.
Files named *_a.txt (amendments) are listed but not counted. Ranged files (L4037_L4049) are counted once."""
import re, sys, os
pat=[re.compile(r'^\s*(?:TOTAL|SCORE)\s+(\d+)\s+of\s+(\d+)',re.M), re.compile(r'RESULT\s+L\d+:\s+(\d+)\s+of\s+(\d+)\s+pass')]
def score(text):
    best=None
    for p in pat:
        for m in p.finditer(text): best=(int(m.group(1)),int(m.group(2)))
    return best
def main(a):
    lo,hi,dirs=0,10**9,[]
    i=0
    while i<len(a):
        if a[i]=='--from': lo=int(a[i+1].lstrip('L')); i+=2
        elif a[i]=='--to': hi=int(a[i+1].lstrip('L')); i+=2
        else: dirs.append(a[i]); i+=1
    rows=[];seen=set()
    for d in dirs:
        for f in sorted(os.listdir(d)):
            m=re.match(r'^(L\d+)(?:_(L\d+))?(?:_[A-Za-z])?_grade_output(_a)?\.txt$',f)
            if not m: continue
            n=int(m.group(1)[1:])
            if not lo<=n<=hi: continue
            s=score(open(os.path.join(d,f),errors='replace').read())
            amend=bool(m.group(3))
            rows.append((n,f,s,amend,d))
    P=T=0
    for n,f,s,am,d in sorted(rows):
        tag='AMEND (not counted)' if am else ('NO SCORE LINE' if s is None else '')
        key=(f.split('_grade')[0])
        cnt = s is not None and not am and key not in seen
        if cnt: seen.add(key); P+=s[0]; T+=s[1]
        print("%-34s %-8s %s"%(f,("%d/%d"%s) if s else "-",tag))
    print("TOTAL counted: %d of %d over %d files"%(P,T,len(seen)))
if __name__=="__main__": main(sys.argv[1:])
