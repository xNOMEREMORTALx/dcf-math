/* dcf_p1_L4169.c - Tonnetz tori as points of the projective line P^1(Z/n).
   Gary NOMEREMORTAL Mason, DCF. MIT.
   A torus pair (a,b) determines the sublattice {(x,y): ax+by = 0 mod n}, which depends only on the
   point (a:b) of P^1(Z/n). This harness enumerates those points by orbit marking (no formula used):
   it scans primitive pairs (a,b) in [0,n)^2, and on meeting an unmarked pair marks its whole unit orbit,
   counting one point. TORUS test = the L4157/L4161 six-residue criterion.
   Output per n: n  P1_points  torus_points  nontorus_points  ordered_torus_pairs
   Usage: ./p1 LO HI */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int gcdi(int x,int y){while(y){int t=x%y;x=y;y=t;}return x;}
int main(int argc,char**argv){
  int lo=atoi(argv[1]),hi=atoi(argv[2]);
  printf("# dcf_p1_L4169 raw output. columns: n P1_points torus_points nontorus_points ordered_torus_pairs\n");
  for(int n=lo;n<=hi;n++){
    unsigned char *mark=calloc((size_t)n*n,1);
    int *u=malloc(sizeof(int)*n); int nu=0;
    for(int x=1;x<n;x++) if(gcdi(x,n)==1) u[nu++]=x;
    long long pts=0,tor=0,ord=0;
    for(int a=0;a<n;a++) for(int b=0;b<n;b++){
      if(mark[(size_t)a*n+b]) continue;
      if(gcdi(gcdi(a,b),n)!=1) continue;
      /* mark the unit orbit */
      for(int i=0;i<nu;i++) mark[(size_t)((long long)a*u[i]%n)*n + (int)((long long)b*u[i]%n)]=1;
      pts++;
      int c=(a+b)%n, S[6]={a,(n-a)%n,b,(n-b)%n,c,(n-c)%n}, ok=1;
      for(int i=0;i<6&&ok;i++){ if(S[i]==0) ok=0; for(int j=i+1;j<6;j++) if(S[i]==S[j]) ok=0; }
      if(ok){ tor++; ord+=nu; }
    }
    printf("%d %lld %lld %lld %lld\n",n,pts,tor,pts-tor,ord); fflush(stdout);
    free(mark); free(u);
  }
  printf("# END\n"); return 0; }
