// Truncated comparison after two James-Hopf maps and stabilization.
// Use the archived Milnor arithmetic, minimal resolution and linear solver.
#include "matrix.inc"
struct CV{
 int n,s,i; // n = 9 + stable stem, s = 2 + stable filtration
 vector<pair<int,L>> dx;
 I ptr[MAXM+1]{};
};
vector<CV> Q;
vector<int> qloc[123][270];
constexpr int ceilingN=201,ceilingS=25,K=2,N=9;
L masks[MAXM+1][MAXM+1];
L allowed(int d,int u){if(u<0)return 0;return masks[d][min(u,M)];}
void basis(){
 vector<L> ops={0};
 for(int d=1;d<=M;d++){
  vector<L> z;
  for(int i=0;(2<<i)-1<=d;++i){
   int e=d-((2<<i)-1);
   for(int j=offset[e];j<offset[e+1];j++)z.push_back(ops[j]+(L(1)<<(8*i)));
  }
  sort(z.begin(),z.end());z.erase(unique(z.begin(),z.end()),z.end());
  assert(z.size()==dim[d]);
  ops.insert(ops.end(),z.begin(),z.end());
 }
 for(int d=0;d<=M;d++)for(int a=0;a<dim[d];a++){
  int excess=0;
  for(auto x=ops[offset[d]+a];x;x>>=8)excess+=x&255;
  for(int j=excess;j<=M;j++)masks[d][j]|=L(1)<<a;
 }
}
void input(const string&fn){
 ifstream file(fn);int a,b,c,d,r;
 file>>a>>b>>c>>d>>r;vector<int> order(r,-1);
 assert(file&&a==0&&c==0&&d+N>=ceilingN&&b+K>=ceilingS);
 for(int i=0;i<r;i++){
  int n,s,k,m;file>>n>>s>>k>>m;n+=N;s+=K;
  bool skip=n>ceilingN+1||s>ceilingS;
  if(!skip){
   auto& J=qloc[s][n];
   assert(J.size()==k);J.push_back(Q.size());order[i]=Q.size();
   Q.push_back({n,s,k});
  }
  while(m--){
   int j;L w;file>>j>>w;
   if(skip)continue;
   assert(file&&j<i&&order[j]>=0);
   int r=order[j];int e=n+1-Q[r].n;
   assert(Q[r].s==s-1&&e>=1);
   if(e<=M)Q.back().dx.emplace_back(r,w);
  }
 }
}
Matrix B;

vector<pair<int,int>> name(1);
vector<int> ordered;
int units,variables=1;
void labels(){
 for(int i=0;i<Q.size();i++)if(Q[i].n<=ceilingN)ordered.push_back(i);
 auto block=[&](int i,int d){
  auto&x=Q[i];
  if(x.n-d<3)return;
  x.ptr[d]=variables;
  for(auto z:loc[x.s][x.n-d]){
   if(!d)name.emplace_back(i,z);
   variables+=dim[d];
  }
 };
 for(int i:ordered)block(i,0);units=variables-1;
 for(int d=1;d<M;d++)for(int i:ordered)block(i,d);
 B.init(variables,units);
}
vector<V> rowsC(64);
void feed(int i,int d){
 auto &x=Q[i];
 int n=x.n+1-d;
 if(n<4||x.s<K+1)return;
 L test=allowed(d,n-3);
 for(auto zi:loc[x.s-1][n]){
  auto&z=G[zi];FOREACH(a,test)rowsC[ctz(a)].clear();
  for(auto [pi,y]:x.dx){
   auto&p=Q[pi];int e=p.n-z.n;
   if(e<0)continue;
   I u=p.ptr[e]+z.i*dim[e];assert(p.ptr[e]&&e<d);
   FOREACH(v,allowed(e,z.n-2)){
    I k=u+ctz(v);
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),false)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(k);
   }
  }
  for(auto [pi,y]:z.inv){
   auto&p=G[pi];int e=x.n-p.n;if(e<0)continue;
   I u=x.ptr[e]+p.i*dim[e];assert(x.ptr[e]&&e<d);
   FOREACH(v,allowed(e,p.n-2)){
    I k=u+ctz(v);
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),true)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(k);
   }
  }
  FOREACH(a,test)B.feed(rowsC[ctz(a)],false);
 }
}
void dump(string p){
 ofstream out(p);assert(out);
 for(int j=1;j<=units;j++){
  auto [i,k]=name[j];auto&x=Q[i];auto&z=G[k];
  out<<j<<" "<<x.n<<" "<<x.s<<" "<<x.i<<" "<<z.i;
  if(B.piv[j]){
   auto q=B.get(B.piv[j]);int r=*q++;assert(q[r-1]==j);
   for(int a=0;a<r;a++)out<<" "<<q[a];
  }
  out<<"\n";
 }
}


void seed(){
 auto&x=Q[qloc[5][12].at(0)];assert(x.n==12&&x.s==5);
 assert(loc[5][12].size()==1);
 B.feed(V{x.ptr[0]},true);
}
int main(int argc,char**argv){
 assert(argc==5);
 algebra(argv[1]);load(argv[2]);eager=2;
 assert(ceilingN<=rightN&&ceilingS<=high&&16<=M);
 M=16;basis();input(argv[3]);labels();seed();
 for(int i:ordered)for(int j=1;j<=M;j++)feed(i,j);
 dump(argv[4]);
}
