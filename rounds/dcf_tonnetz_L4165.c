/* dcf_tonnetz_L4165.c - full geometric construction of the generalised Tonnetz (n; a, b), c = a+b mod n.
   Gary NOMEREMORTAL Mason, DCF. MIT. Definitions as PREREGISTERED_L4157 (TORUS = connected, every degree 6,
   at least one edge, every edge on exactly 2 distinct triangles, chi = 0). Independent re-implementation in C.
   Usage: ./tonnetz LO HI > L4165_tool_output.txt
   Per-n output: n f(n) pairs chi_nonzero crit_disagreements */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 512
static unsigned char adj[MAXN][MAXN];
static int inc[MAXN][MAXN];
static int gcd(int x,int y){while(y){int t=x%y;x=y;y=t;}return x<0?-x:x;}
static int H[8*MAXN]; static int Hn;
static int hins(int key){ /* returns 1 if new */
  unsigned h=(unsigned)key*2654435761u; int m=Hn-1; int i=h&m;
  while(H[i]!=-1){ if(H[i]==key) return 0; i=(i+1)&m; } H[i]=key; return 1; }
int main(int argc,char**argv){
  int lo=atoi(argv[1]),hi=atoi(argv[2]);
  long long Tp=0,Tt=0,Tz=0,Td=0;
  printf("# dcf_tonnetz_L4165 raw output (C). per-n columns: n f(n) pairs chi_nonzero criterion_disagreements\n");
  for(int n=lo;n<=hi;n++){
    long long f=0,pr=0,cz=0,dis=0;
    Hn=1; while(Hn<4*n) Hn<<=1;
    for(int a=1;a<n;a++) for(int b=a;b<n;b++){
      int c=(a+b)%n, g3[3]={a,b,c};
      /* edges */
      int E=0, eu[3*MAXN], ev[3*MAXN];
      for(int x=0;x<n;x++) for(int k=0;k<3;k++){ int gg=g3[k]; if(gg%n==0) continue;
        int y=(x+gg)%n; if(y==x) continue; int u=x<y?x:y, v=x<y?y:x;
        if(!adj[u][v]){ adj[u][v]=1; inc[u][v]=0; eu[E]=u; ev[E]=v; E++; } }
      /* faces: distinct 3-element sets */
      for(int i=0;i<Hn;i++) H[i]=-1;
      int F=0;
      for(int x=0;x<n;x++) for(int s=0;s<2;s++){
        int p=x, q=(x+(s?b:a))%n, r=(x+c)%n;
        if(p==q||q==r||p==r) continue;
        int t; if(p>q){t=p;p=q;q=t;} if(q>r){t=q;q=r;r=t;} if(p>q){t=p;p=q;q=t;}
        if(hins((p*MAXN+q)*MAXN+r)){ F++;
          if(adj[p][q]) inc[p][q]++; if(adj[q][r]) inc[q][r]++; if(adj[p][r]) inc[p][r]++; } }
      /* degrees, edge incidence */
      int deg[MAXN]; memset(deg,0,sizeof(int)*n); int all2=1;
      for(int e=0;e<E;e++){ deg[eu[e]]++; deg[ev[e]]++; if(inc[eu[e]][ev[e]]!=2) all2=0; }
      int all6=1; for(int x=0;x<n;x++) if(deg[x]!=6) all6=0;
      /* connectivity via union-find */
      int par[MAXN]; for(int x=0;x<n;x++) par[x]=x;
      for(int e=0;e<E;e++){ int u=eu[e],v=ev[e]; while(par[u]!=u)u=par[u]=par[par[u]]; while(par[v]!=v)v=par[v]=par[par[v]]; if(u!=v) par[u]=v; }
      int roots=0; for(int x=0;x<n;x++) if(par[x]==x) roots++;
      int chi=n-E+F;
      int torus=(roots==1&&all6&&E>0&&all2&&chi==0);
      int S[6]={a%n,(n-a)%n,b%n,(n-b)%n,c,(n-c)%n}; int crit=(gcd(gcd(a,b),n)==1);
      for(int i=0;i<6&&crit;i++){ if(S[i]==0) crit=0; for(int j=i+1;j<6;j++) if(S[i]==S[j]) crit=0; }
      pr++; f+=torus; cz+=(chi!=0); dis+=(torus!=crit);
      for(int e=0;e<E;e++) adj[eu[e]][ev[e]]=0;
    }
    printf("%d %lld %lld %lld %lld\n",n,f,pr,cz,dis); fflush(stdout);
    Tp+=pr;Tt+=f;Tz+=cz;Td+=dis;
  }
  printf("# TOTALS range=%d..%d pairs=%lld torus=%lld chi_nonzero=%lld share=%.6f disagreements=%lld\n",lo,hi,Tp,Tt,Tz,(double)Tz/Tp,Td);
  return 0; }
