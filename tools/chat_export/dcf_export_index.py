#!/usr/bin/env python3
"""dcf_export_index.py EXPORT.json REPO OUTDIR - index the integers in the human turns and link them by exact relations.
Every relation is recomputed. Includes a size-matched random control for the number of links."""
import sys,json,re,csv,os,collections,glob,random,math
import mpmath,sympy
sys.set_int_max_str_digits(0)
MINCONV=3; HI=10**6
mpmath.mp.dps=102000
K={n:mpmath.nstr(x,100050,strip_zeros=False).split('.')[1][:100000] for n,x in (('pi',mpmath.pi),('phi',(1+mpmath.sqrt(5))/2),('e',mpmath.e))}
rx=re.compile(r'(?<![\w.,/:])(\d{1,3}(?:,\d{3})+|\d{2,7})(?![\w/:]|[.,]\d)')
d=json.load(open(sys.argv[1])); conv=collections.defaultdict(set); first={}; tot=collections.Counter()
for i,c in enumerate(d):
    for m in c['chat_messages']:
        if m['sender']!='human': continue
        for x in rx.findall(m['text']):
            n=int(x.replace(',',''))
            if x[0]=='0' or not 10<=n<HI: continue
            conv[n].add(i); tot[n]+=1; first[n]=min(first.get(n,'9'),m['created_at'][:10])
docs=collections.defaultdict(set)
for f in glob.glob(sys.argv[2]+'/**/*.md',recursive=True):
    for x in set(rx.findall(open(f,errors='ignore').read())): docs[int(x.replace(',',''))].add(os.path.relpath(f,sys.argv[2]))
S=sorted(n for n in conv if len(conv[n])>=MINCONV)
def inv(f,n,hi):
    lo=1
    while lo<hi:
        m=(lo+hi)//2
        if f(m)<n: lo=m+1
        else: hi=m
    return lo if f(lo)==n else None
TRI=lambda k:k*(k+1)//2
STAR=lambda k:6*k*(k-1)+1
CHEX=lambda k:3*k*(k-1)+1
slots=lambda k:sum(9*10**(L-1)*L for L in range(1,len(str(k))))+(k-10**(len(str(k))-1)+1)*len(str(k))
PR=list(sympy.primerange(2,16*HI)); PI={p:i+1 for i,p in enumerate(PR)}
CO=[0]; 
x=4
while len(CO)<=HI//4:
    if x not in PI: CO.append(x)
    x+=1
CI={c:i for i,c in enumerate(CO) if c}
FIB={int(sympy.fibonacci(k)):k for k in range(2,32)}; LUC={int(sympy.lucas(k)):k for k in range(2,32)}
def per(n):
    m=n
    for p in(2,5):
        while m%p==0:m//=p
    return 0 if m==1 else int(sympy.n_order(10,m))
def dsum(n):
    m=n;a=b=0
    while m%2==0:m//=2;a+=1
    while m%5==0:m//=5;b+=1
    q=max(a,b);L=q+(0 if m==1 else per(n)); return sum(map(int,str(10**L//n).zfill(L)))
def props(n):
    o=[]
    for nm,f in(('T',TRI),('S',STAR),('H',CHEX)):
        k=inv(f,n,2000)
        if k: o.append(f'{nm}{k}')
    if n in FIB:o.append(f'F{FIB[n]}')
    if n in LUC:o.append(f'L{LUC[n]}')
    for e,nm in((2,'square'),(3,'cube')):
        r=round(n**(1/e))
        if r**e==n:o.append(f'{nm} of {r}')
    if n in(28,496,8128):o.append('perfect')
    return ' '.join(o)
def links(S):
    St=set(S);E=[]
    for a in S:
        def add(rel,b):
            if b in St and b!=a:E.append((a,rel,b))
        r=int(str(a)[::-1])
        if r>a and a%10:add('mirror',r)
        if a%10 and a+r!=a:add('a + mirror =',a+r)
        add('prime(a) =',PR[a-1]); add('composite(a) =',CO[a] if a<len(CO) else 0)
        add('T(a) =',TRI(a)); add('star(a) =',STAR(a)); add('D(a) =',slots(a))
        if a<5000:
            add('period of 1/a =',per(a)); add('digit sum of 1/a =',dsum(a))
        for c in K:
            p=K[c].find(str(a))+1
            if p:add(f'first position in {c} =',p)
        for c in K:
            add(f'sum of first a digits of {c} =',PRE[c][a] if a<=100000 else 0)
    return E
PRE={}
for c in K:
    t=0;L=[0]
    for ch in K[c]:t+=int(ch);L.append(t)
    PRE[c]=L
E=links(S); od=sys.argv[3]; os.makedirs(od,exist_ok=True)
random.seed(20241017); ctl=[]
for _ in range(30):
    R=set()
    for n in S:
        lo=int(n/1.25)or 10; hi=int(n*1.25)+1
        for _ in range(60):
            z=random.randint(max(10,lo),min(HI-1,hi))
            if z not in R: R.add(z);break
    ctl.append(links(sorted(R)))
import statistics as st
cnt=collections.Counter(r for _,r,_ in E); cc=[collections.Counter(r for _,r,_ in c) for c in ctl]
with open(od+'/link_control.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['relation','links_in_index','control_mean_of_30','control_sd'])
    for r in sorted(cnt,key=lambda r:-cnt[r])+['TOTAL']:
        v=[len(c) for c in ctl] if r=='TOTAL' else [c[r] for c in cc]; w.writerow([r,len(E) if r=='TOTAL' else cnt[r],round(st.mean(v),1),round(st.stdev(v),1)])
deg=collections.Counter()
for a,_,b in E:deg[a]+=1;deg[b]+=1
with open(od+'/number_index.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','conversations','mentions','first_date','factorisation','prime_index','families','D(n)','period_1/n','first_in_pi','first_in_phi','first_in_e','links','repo_md_files'])
    for n in S:
        w.writerow([n,len(conv[n]),tot[n],first[n],'·'.join(f'{p}^{k}' if k>1 else str(p) for p,k in sympy.factorint(n).items()),PI.get(n,''),props(n),slots(n),per(n),*[K[c].find(str(n))+1 or '' for c in K],deg[n],len(docs.get(n,()))])
with open(od+'/number_links.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['a','relation','b']);w.writerows(E)
print('unique ints',len(conv),'indexed',len(S),'links',len(E),'linked nodes',len(deg),'in repo md',sum(1 for n in S if n in docs))
print(open(od+'/link_control.csv').read())
top=sorted([n for n in S if n>=100],key=lambda n:-len(conv[n]))[:60]; print([(n,len(conv[n]),deg[n],len(docs.get(n,()))) for n in top])
print('often in chats, absent from repo:',[(n,len(conv[n]),props(n)) for n in S if n>=100 and n not in docs and len(conv[n])>=9])
