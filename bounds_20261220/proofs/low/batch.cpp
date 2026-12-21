int eager=0;
#include <set>
struct inconsistency{};
struct memory_limit{};
unsigned capblocks=45;
// A normalization by chain homotopy for banded triple coherence equations.
#define main classic_sec_main
// Stable secondary lifting equations on a band of a minimal resolution.
// Bits in one Steenrod degree use the Milnor ordering exported by write.py.
// For each restriction only the forced affine conditions on constants survive.
#include <vector>
#include <map>
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <chrono>
#include <string>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using L=uint64_t;
using I=uint32_t;
using V=vector<I>;
#define FOREACH(a,b) for(L a=(b);a;a&=(a)-1)
inline int ctz(L x){assert(x);return __builtin_ctzll(x);}
int msb(L x){assert(x);return 63-__builtin_clzll(x);}
auto start=chrono::steady_clock::now();
double elapsed(){return chrono::duration<double>(chrono::steady_clock::now()-start).count();}
long rss(){
 rusage v;getrusage(RUSAGE_SELF,&v);
#ifdef __APPLE__
 return v.ru_maxrss>>20;
#else
 return v.ru_maxrss>>10;
#endif
}
const int MAXM=36,YC=21;
struct Prod{
 L lo=0,hi=0;
 vector<pair<int,L>> Y;
};
struct PairOp{
 L lo=0;
 array<L,YC> terms{};
 void add(const Prod& p){
  terms[0]^=(lo&p.lo)^p.hi;
  lo^=p.lo;
  for(auto &y:p.Y)terms[y.first]^=y.second;
 }
};
int M,Y;
I offset[MAXM+2],dim[MAXM+2],yd[YC];
vector<array<L,YC>> correction;
vector<vector<Prod>> pd;
void algebra(const string& file){
 ifstream t(file);assert(t);t>>M>>Y;Y++;
 assert(M<=MAXM&&M>3&&Y<=YC);
 for(int d=0;d<=M;d++){t>>dim[d];offset[d+1]=offset[d]+dim[d];assert(dim[d]&&dim[d]<=64);}
 for(int i=1;i<Y;i++)t>>yd[i];
 pd.resize(offset[M+1]);correction.resize(pd.size());
 for(int d=0;d<=M;d++)for(I x=offset[d];x<offset[d+1];x++){
  for(int u=0;u<Y;u++)t>>correction[x][u];
  pd[x].resize(offset[M+1-d]);
  for(auto &p:pd[x]){
    int n;t>>p.lo>>p.hi>>n;assert(t&&n<Y);
    while(n--){int j;L v;t>>j>>v;assert(j+1<Y);p.Y.emplace_back(j+1,v);}
  }
 }
 assert(t);
}
struct Gen{
 int n,s,i;
 vector<pair<int,L>> dx,inv;
 vector<pair<int,PairOp>> sec;
 map<int,L> rhs;
 I ptr[MAXM+1]{};
};
vector<Gen> G;
const int LIM=270;
vector<int> loc[125][LIM];
int low,high,leftN,rightN;
void load(const string& file){
 ifstream in(file);int n;in>>low>>high>>leftN>>rightN>>n;
 assert(in&&high<125&&rightN<LIM-2);G.resize(n);
 for(int i=0;i<n;i++){
  auto &x=G[i];int m;in>>x.n>>x.s>>x.i>>m;
  auto &t=loc[x.s][x.n];assert(t.size()==x.i);t.push_back(i);
  while(m--){
    int j;L a;in>>j>>a;assert(in&&j>=0&&j<i);
    int d=x.n-G[j].n+1;
    assert(G[j].s==x.s-1&&d>=1&&d<=M&&a<(L(1)<<dim[d]));
    x.dx.emplace_back(j,a);G[j].inv.emplace_back(i,a);
  }
 }
}
void products(){
 for(int i=0;i<G.size();i++){
  auto &x=G[i];map<int,PairOp> rel;
  for(auto [p,y]:x.dx){
   auto &b=G[p];
   int d=x.n+1-b.n;
   for(auto [q,z]:b.dx){
    int e=b.n+1-G[q].n;if(d+e>M)continue;
    auto &r=rel[q];
    FOREACH(v,y){
      const auto &tab=pd[offset[d]+ctz(v)];
      FOREACH(w,z)r.add(tab[offset[e]+ctz(w)]);
    }
   }
   for(auto &[q,z]:b.sec){
    int e=b.n+2-G[q].n;if(d+e>M)continue;
    L a=0;
    for(int u=0;u<Y;u++)if(z.terms[u]){
     L mask=0;
     FOREACH(v,y)mask^=correction[offset[d]+ctz(v)][u];
     assert(e>=yd[u]);
     int dv=d+yd[u]-1,dw=e-yd[u];
     FOREACH(v,mask){
       const auto &tab=pd[offset[dv]+ctz(v)];
       FOREACH(w,z.terms[u])a^=tab[offset[dw]+ctz(w)].lo;
     }
    }
    if(a)x.rhs[q]^=a;
   }
  }
  for(auto &[j,k]:rel){assert(!k.lo);x.sec.emplace_back(j,k);}
 }
}
struct Work{
 vector<L> data,b1,b2,b3,b4;
 void init(int n){
  data.resize((n+63)>>6);b1.resize((data.size()+63)>>6);
  b2.resize((b1.size()+63)>>6);b3.resize((b2.size()+63)>>6);
  b4.resize((b3.size()+63)>>6);assert(b4.size()==1);
 }
 inline void bit(I v){
  L *p=&data[v>>6];L h=*p;*p^=L(1)<<(v&63);
  if(h&&*p)return;v>>=6;
  p=&b1[v>>6];h=*p;*p^=L(1)<<(v&63);if(h&&*p)return;v>>=6;
  p=&b2[v>>6];h=*p;*p^=L(1)<<(v&63);if(h&&*p)return;v>>=6;
  p=&b3[v>>6];h=*p;*p^=L(1)<<(v&63);if(h&&*p)return;v>>=6;
  b4[0]^=L(1)<<(v&63);
 }
 I top()const{
  I i=msb(b4[0]);i=64*i+msb(b3[i]);i=64*i+msb(b2[i]);i=64*i+msb(b1[i]);return 64*i+msb(data[i]);
 }
 template<typename F>void clear(F emit){
  FOREACH(x,b4[0]){
   I i=ctz(x);
   FOREACH(y,b3[i]){
    I j=64*i+ctz(y);
    FOREACH(z,b2[j]){
     I k=64*j+ctz(z);
     FOREACH(w,b1[k]){
      I l=64*k+ctz(w);
      FOREACH(h,data[l])emit(64*l+ctz(h));
      data[l]=0;
     }
     b1[k]=0;
    }
    b2[j]=0;
   }
   b3[i]=0;
  }
  b4[0]=0;
 }
};
struct Matrix{
 Work W;
 vector<I> piv;
 // Position within pool given by a single 32-bit word. Fixed-size blocks.
 static constexpr I SHIFT=20,BLOCK=1u<<SHIFT, MASK=BLOCK-1;
 vector<I*> pool;
 I end=0,atomic=0;
 L nz=0,rank=0,eq=0,target=0,nonzero=0,reductions=0;
 I record_from=UINT32_MAX; V* record=nullptr; V temp;
 const I* get(I i){return &pool[i>>SHIFT][i&MASK];}
 void init(I n,I atoms){piv.resize(n);W.init(n);atomic=atoms;}
 void feed(const V& row,bool rhs){
  if(!rhs&&row.empty())return;
  ++eq;for(I a:row)W.bit(a);if(rhs)W.bit(0);
  temp.clear();
  while(W.b4[0]){
   I i=W.top();
   if(!i && temp.empty())throw inconsistency{};
   if(!i||!piv[i]){
    if(!eager || (eager==2 && i>atomic)){
     W.clear([&](I k){temp.push_back(k);});break;
    }
    temp.push_back(i);W.bit(i);continue;
   }
   if(piv[i]>=record_from) record->push_back(i);
   auto p=get(piv[i]);I k=*p++;
   reductions++;
   for(I j=0;j<k;j++)W.bit(p[j]);
  }
  if(temp.empty())return;
  if(temp.front()>temp.back())reverse(temp.begin(),temp.end());
  I n=temp.size(),i=temp.back();assert(!piv[i]&&n+1<BLOCK);
  if(!end||(end&MASK)+n+1>=BLOCK){
    I cap=pool.size();assert(cap<(1u<<(32-SHIFT))-1);end=(cap<<SHIFT)+1;
    if(pool.size()>=capblocks)throw memory_limit{};pool.push_back(new I[BLOCK]);
  }
  piv[i]=end;auto r=pool.back()+(end&MASK);*r++=n;
  copy(temp.begin(),temp.end(),r);nz+=n;rank++;
  end+=n+1;
  if(i<=atomic){target++;nonzero+=!temp.front();}
 }

};
struct Unknown{int a,z;};
vector<Unknown> info(1);
I label(){
 I count=1;
 for(int d=0;d<M-1;d++){
  for(int i=0;i<G.size();i++){
   auto &x=G[i];
   int j=x.n+1-d;if(x.s<low+2||j<leftN||j>rightN)continue;
   x.ptr[d]=count;
   for(auto z:loc[x.s-2][j]){
     assert(G[z].i*dim[d]+x.ptr[d]==count);
     if(!d)info.push_back({i,z});
     count+=dim[d];
   }
  }
 }
 return count;
}
void save(Matrix& A,string name){
 ofstream f(name);assert(f);f<<"[\n";
 bool first=true;
 for(I i=1;i<info.size();i++)if(A.piv[i]){
  if(!first)f<<",\n";first=false;
  auto p=A.get(A.piv[i]);int k=*p++;
  f<<"[";
  for(int j=0;j<k;j++){
   if(j)f<<",";
   if(!p[j]){f<<"null";continue;}
   auto a=info[p[j]];
   auto print=[&](const Gen &g){f<<"["<<g.n<<","<<g.s<<","<<g.i<<"]";};
   f<<"[";print(G[a.a]);f<<",";print(G[a.z]);f<<"]";
  }
  f<<"]";
 }
 f<<"\n]\n";
}
inline L matvec(L v,I a,I b,bool rev){
 L z=0;
 if(rev){auto &p=pd[b];FOREACH(c,v)z^=p[a+ctz(c)].lo;}
 else{FOREACH(c,v)z^=pd[a+ctz(c)][b].lo;}
 return z;
}
void equations(string name){
 I n=label();
 Matrix A;A.init(n,info.size()-1);
 cerr<<"variables "<<n-1<<" low "<<info.size()-1<<" sec "<<elapsed()<<" peak "<<rss()<<"\n";
 vector<V> rows(64);
 for(int d=1;d<M;d++){
  for(auto &x:G){
   if(x.s<low+3||x.n>=rightN)continue;
   int zn=x.n+2-d;
   if(zn<leftN||zn==leftN&&leftN>0)continue;
   for(auto zi:loc[x.s-3][zn]){
    auto &z=G[zi];
    for(int r=0;r<dim[d];r++)rows[r].clear();
    for(auto [pi,y]:x.dx){
      auto &p=G[pi];int e=p.n+1-z.n;if(e<0)continue;
      assert(e<d&&p.ptr[e]);
      I u=p.ptr[e]+z.i*dim[e];
      for(I j=0;j<dim[e];j++){
       L col=matvec(y,offset[d-e],offset[e]+j,false);
       FOREACH(a,col)rows[ctz(a)].push_back(u+j);
      }
    }
    for(auto [pi,y]:z.inv){
      auto &p=G[pi];int e=x.n+1-p.n;if(e<0)continue;
      assert(e<d&&x.ptr[e]);
      I u=x.ptr[e]+p.i*dim[e];
      for(I j=0;j<dim[e];j++){
       L col=matvec(y,offset[d-e],offset[e]+j,true);
       FOREACH(a,col)rows[ctz(a)].push_back(u+j);
      }
    }
    auto it=x.rhs.find(zi);L rhs=it==x.rhs.end()?0:it->second;
    assert((rhs>>dim[d])==0);
    for(I k=0;k<dim[d];k++)A.feed(rows[k],rhs>>k&1);
   }
  }
  cerr<<"d "<<d<<" eq "<<A.eq<<" piv "<<A.rank<<" entries "<<A.nz<<" targets "<<A.target<<" total affine "<<A.nonzero<<" adds "<<A.reductions<<" time "<<elapsed()<<" peak "<<rss()<<"\n";
  if(!(d%5)||d==M-1)save(A,name);
 }
}
int main(int argc,char**argv){
 assert(argc==4);
 algebra(argv[1]);load(argv[2]);products();equations(argv[3]);return 0;
}

#undef main
#include <cstdlib>
#include <tuple>
struct Fast{
 int mode=0,order=0,flow=0;
 // Positive-degree entries may be set to zero along independent coordinates
 // of the image of K(x) -> boundary(K(x)).  Process the generators x in
 // increasing filtration. All precomposition terms K(boundary x) are then
 // known, and all unit entries are unchanged in a minimal chain complex.
 vector<unsigned char> skip;
 int vars=1,atoms=0;
 int banned=0;
 Matrix A;
 vector<V> rows;
 Fast():rows(64){}
 vector<int> ordering;
 void labels(){
  ordering.resize(G.size());iota(ordering.begin(),ordering.end(),0);
  auto key=[&](int idx){
   auto&x=G[idx];
   return make_tuple(order&4?x.n:x.s,order&4?x.s:x.n,x.i);
  };
  sort(ordering.begin(),ordering.end(),[&](int a,int b){return key(a)<key(b);});
  auto add=[&](int i,int d){
   auto &x=G[i];int j=x.n+1-d;
   if(x.s<low+2||j<leftN||j>rightN)return;
   x.ptr[d]=vars;
   for(auto z:loc[x.s-2][j]){
     assert(G[z].i*dim[d]+x.ptr[d]==vars);
     if(!d)info.push_back({i,z});
     vars+=dim[d];
   }
  };
  for(int i=0;i<G.size();i++)add(i,0);
  atoms=vars-1;
  vector<int> ds;
  for(int d=1;d<M-1;d++)ds.push_back(d);
  if(order&1)reverse(ds.begin(),ds.end());
  if(order&2)for(int d:ds)for(int i:ordering)add(i,d);
  else for(int i:ordering)for(int d:ds)add(i,d);
  skip.resize(vars);
  if(mode&3)for(int s=low+2;s<=high;s++)for(int n=leftN;n<=rightN;n++)
   if(!loc[s][n].empty())gauge(s,n);
  cerr<<"variables "<<vars-1<<" gauge "<<banned<<" residual "<<vars-1-banned<<" low "<<atoms<<" time "<<elapsed()<<" peak "<<rss()<<"\n";
  A.init(vars,atoms);
  if(mode&8)for(int s=low+4;s<=high;s++)for(int n=leftN;n<rightN;n++)if(!loc[s][n].empty())mark(s,n);
 }
 void gauge(int s,int n){
  I start[MAXM+2]{};int nw=0;
  for(int d=1;d<M-1;d++){
   if(n+1-d<leftN)break;
   start[d]=nw;
   nw+=dim[d]*loc[s-2][n+1-d].size();
  }
  if(!nw)return;
  vector<V> table(nw);
  vector<bool> taken(nw);
  Work W;W.init(nw);
  const bool rev=mode&1;
  for(int ii=0;ii<M-2;ii++){
   int e=mode&4?M-3-ii:ii;
   if(n-e<leftN)continue;
   for(auto pi:loc[s-1][n-e]){
    auto &p=G[pi];
    for(int j=0;j<dim[e];j++){
     for(auto [zi,y]:p.dx){
      auto &z=G[zi];int d=n+1-z.n;
      if(d>=M-1)continue;
      I u=start[d]+z.i*dim[d];
      auto col=matvec(y,offset[d-e],offset[e]+j,true);
      FOREACH(a,col){I ij=u+ctz(a);W.bit(rev?nw-1-ij:ij);}
     }
     while(W.b4[0]){
      auto a=W.top();
      if(table[a].empty()){
       auto& T=table[a];
       W.clear([&](I b){T.push_back(b);});
       taken[rev?nw-1-a:a]=true;
       break;
      }
      for(auto k:table[a])W.bit(k);
     }
    }
   }
  }
  for(int d=1;d<M-1&&n+1-d>=leftN;d++){
   int k=dim[d]*loc[s-2][n+1-d].size();
   for(int a=0;a<k;a++)if(taken[start[d]+a]){
    for(int i:loc[s][n]){skip[G[i].ptr[d]+a]=1;banned++;}
   }
  }
 }
  // Retain an independent set of endpoint equations using the composition
 // of the obstruction with one more primary arrow. Omitting equations
 // is always safe, even without relying on the cocycle identity for fullness.
 // omit[s,n,d] lists the rows retained for a fixed third target x.
 map<tuple<int,int,int>,vector<L>> omit;
 void mark(int s,int n){
  if(n>=rightN||s<low+4)return;
  const int M2=M+(mode&16?1:0);
  const int minz=leftN+(leftN>0);
  if(n+2<minz)return;
  I start[MAXM+2]{};int nw=0;
  // At a fourth target of degree g, the potential source has stem n+3-g.
  // If an earlier intermediate stem is too small, it may refer to an
  // equation at an excluded boundary. Only use g<=M.
  for(int g=2;g<M2;g++){
   int zn=n+3-g;
   if(zn<minz)break;
   start[g]=nw;
   nw+=dim[g]*loc[s-4][zn].size();
  }
  if(!nw)return;
  vector<V> table(nw);
  Work W;W.init(nw);
  for(int ii=0;ii<M-1;ii++){
   int e=mode&32?ii+1:M-1-ii;
   int pn=n+2-e;if(pn<minz||pn>rightN)continue;
   auto& ll=loc[s-3][pn];
   if(ll.empty())continue;
   auto& mask=omit[{s,n,e}];mask.resize(ll.size());
   for(int pi:ll){
    auto &p=G[pi];
    for(int j=0;j<dim[e];j++){
     for(auto [zi,y]:p.dx){
      auto &z=G[zi];int g=n+3-z.n;
      if(g>=M2||z.n<minz)continue;
      I u=start[g]+z.i*dim[g];
      auto col=matvec(y,offset[g-e],offset[e]+j,true);
      FOREACH(a,col){I ij=u+ctz(a);W.bit(ij);}
     }
     while(W.b4[0]){
      auto a=W.top();
      if(table[a].empty()){
       auto& T=table[a];W.clear([&](I b){T.push_back(b);});
       mask[p.i]|=L(1)<<j;
       break;
      }
      for(auto k:table[a])W.bit(k);
     }
    }
   }
  }
 }

 void fill(Gen&x,int d,bool endpoint=false){
   if(x.s<low+3||x.n>rightN-int(!endpoint))return;
   int zn=x.n+2-d;
   if(zn<leftN||(zn==leftN&&leftN>0)||zn>rightN)return;
   auto itmask=omit.find({x.s,x.n,d});
   for(auto zi:loc[x.s-3][zn]){
    auto &z=G[zi];
    for(int r=0;r<dim[d];r++)rows[r].clear();
    for(auto [pi,y]:x.dx){
      auto &p=G[pi];int e=p.n+1-z.n;if(e<0)continue;
      assert(e<d&&p.ptr[e]);
      I u=p.ptr[e]+z.i*dim[e];
      for(I j=0;j<dim[e];j++)if(!skip[u+j]){
       L col=matvec(y,offset[d-e],offset[e]+j,false);
       FOREACH(a,col)rows[ctz(a)].push_back(u+j);
      }
    }
    for(auto [pi,y]:z.inv){
      auto &p=G[pi];int e=x.n+1-p.n;if(e<0)continue;
      assert(e<d&&x.ptr[e]);
      I u=x.ptr[e]+p.i*dim[e];
      for(I j=0;j<dim[e];j++)if(!skip[u+j]){
       L col=matvec(y,offset[d-e],offset[e]+j,true);
       FOREACH(a,col)rows[ctz(a)].push_back(u+j);
      }
    }
    auto it=x.rhs.find(zi);L rhs=it==x.rhs.end()?0:it->second;
    assert((rhs>>dim[d])==0);
    L m=itmask==omit.end()?0:itmask->second[z.i];
    for(I k=0;k<dim[d];k++)if(!(m>>k&1))A.feed(rows[k],rhs>>k&1);
   }
 }
 void log(int d){
  cerr<<"d "<<d<<" eq "<<A.eq<<" piv "<<A.rank<<" entries "<<A.nz<<" targets "<<A.target<<" total affine "<<A.nonzero<<" adds "<<A.reductions<<" time "<<elapsed()<<" peak "<<rss()<<"\n";
 }
 void run(string name){
  labels();
  if(flow&1){
   int stage=-1;
   for(auto i:ordering){
    auto &x=G[i];
    int j=(order&4)?x.n:x.s;
    if(j!=stage){if(stage>=0){log(stage);if(!(order&4))save(A,name);}stage=j;}
    for(int d=1;d<M;d++)fill(x,flow&2?M-d:d);
   }
   log(stage);
  }else{
   for(int j=1;j<M;j++){
    int d=flow&2?M-j:j;
    for(auto i:ordering)fill(G[i],d);
    if(!(j%5))save(A,name);
    log(d);
   }
  }
  save(A,name);
 }
};

Fast F;

// Reversible block of zero hypotheses on W_f. A checkpoint is the number of
// newly added pivots. Any failed call must be rolled back.
struct Trail{
 Matrix& A; V seq;
 struct Mark {size_t size,blocks; I end;};
 Mark mark(){return {seq.size(),A.pool.size(),A.end};}
 void feed(const V& row,bool rhs,int,int,I){
  L r=A.rank;A.feed(row,rhs);
  if(A.rank!=r)seq.push_back(A.temp.back());
 }
 void revert(Mark m){
  while(seq.size()>m.size){A.piv[seq.back()]=0;seq.pop_back();}
  while(A.pool.size()>m.blocks){delete [] A.pool.back();A.pool.pop_back();}
  A.end=m.end;
  A.W.clear([](I){});
 }
};
// Hypothesis h * W_f = 0. With omitted 201 generators and h * incoming zero,
// sum_i h_i U(x_i,p) for p.n<=200 is an arbitrary vector of variables. Use
// x=loc[f][200][slot] for those unknowns and scale d(x_i,p) and RHS by h.
template<class TTrail>void hypothesis(TTrail&T,int f,L h,int slot){
 auto& xs=loc[f][rightN];
 auto& x=G[xs[slot]];
 vector<V> rows(64);
 for(int d=2;d<M;d++){
  int zn=rightN+2-d;
  if(zn<leftN||zn==leftN&&leftN>0)continue;
  for(auto zi:loc[f-3][zn]){
   auto &z=G[zi];
   for(int r=0;r<dim[d];r++)rows[r].clear();
   L rhs=0;
   FOREACH(t,h){
    auto& a=G[xs[ctz(t)]];
    for(auto [pi,y]:a.dx){
      auto &p=G[pi];int e=p.n+1-z.n;if(e<0)continue;
      assert(e<d&&p.ptr[e]);
      I u=p.ptr[e]+z.i*dim[e];
      for(I j=0;j<dim[e];j++)if(!F.skip[u+j]){
       L col=matvec(y,offset[d-e],offset[e]+j,false);
       FOREACH(a,col)rows[ctz(a)].push_back(u+j);
      }
    }
    auto it=a.rhs.find(zi);if(it!=a.rhs.end())rhs^=it->second;
   }
   for(auto [pi,y]:z.inv){
     auto &p=G[pi];int e=x.n+1-p.n;
     assert(e>=1&&e<d&&x.ptr[e]);
     I u=x.ptr[e]+p.i*dim[e];
     for(I j=0;j<dim[e];j++){
      L col=matvec(y,offset[d-e],offset[e]+j,true);
      FOREACH(a,col)rows[ctz(a)].push_back(u+j);
     }
   }
   assert((rhs>>dim[d])==0);
   for(I k=0;k<dim[d];k++)T.feed(rows[k],rhs>>k&1,slot,zi,k);
  }
 }
}

struct Eq {int slot,zi;I k;};
struct RecordingTrail:Trail {
 V parents;
 vector<V> deps;
 vector<Eq> records;
 vector<Eq> certificate;
 RecordingTrail(Matrix& m):Trail{m}{A.record_from=A.end; A.record=&parents;}
 void feed(const V& row,bool rhs,int slot,int zi,I k){
  parents.clear();
  auto size=seq.size();
  try{Trail::feed(row,rhs,slot,zi,k);}
  catch(inconsistency&){
   // Trace the inconsistent row back through endpoint pivots; every interior
   // row evaluates identically to zero in the unknown but true solution.
   certificate.clear();certificate.push_back({slot,zi,k});
   set<I> use(parents.begin(),parents.end());
   for(size_t j=size;j--;){
    if(!use.erase(seq[j]))continue;
    certificate.push_back(records[j]);
    for(I v:deps[j])if(!use.erase(v))use.insert(v);
   }
   assert(use.empty());
   throw;
  }
  if(size!=seq.size()){
   deps.push_back(parents);
   records.push_back({slot,zi,k});
  }
 }
 void revert(Mark m){
  Trail::revert(m);deps.resize(m.size);records.resize(m.size);
 }
};
// The ordinary equations have no leading U(x,p) with x.n=rightN. Therefore
// each certificate cancels these U(x,p) even before interior elimination.
V contract(Matrix&A,const vector<Eq>&g,int xi){
 auto& x=G[xi];auto& W=A.W;
 for(Eq e:g){
  auto& z=G[e.zi];int d=rightN+2-z.n;
  for(auto [pi,y]:z.inv){
   auto &p=G[pi];int b=rightN+1-p.n;
   assert(b>=1&&b<d&&x.ptr[b]);
   I u=x.ptr[b]+p.i*dim[b];
   for(I j=0;j<dim[b];j++){
    L col=matvec(y,offset[d-b],offset[b]+j,true);
    if((col>>e.k)&1)W.bit(u+j);
   }
  }
 }
 assert(!W.b4[0]);
 for(Eq e:g){
  auto& z=G[e.zi];int d=rightN+2-z.n;
  for(auto [pi,y]:x.dx){
   auto &p=G[pi];int b=p.n+1-z.n;if(b<0)continue;
   assert(b<d&&p.ptr[b]);
   I u=p.ptr[b]+z.i*dim[b];
   for(I j=0;j<dim[b];j++){
    if(F.skip[u+j])continue;L col=matvec(y,offset[d-b],offset[b]+j,false);
    if((col>>e.k)&1)W.bit(u+j);
   }
  }
  auto it=x.rhs.find(e.zi);
  if(it!=x.rhs.end()&&((it->second>>e.k)&1))W.bit(0);
 }
 V result;
 while(W.b4[0]){
  I i=W.top();
  if(!A.piv[i]){W.bit(i);result.push_back(i);continue;}
  auto p=A.get(A.piv[i]);I k=*p++;
  for(I j=0;j<k;j++)W.bit(p[j]);
 }
 return result;
}
using Masks=vector<L>;
bool dot(L a,L b){return __builtin_parityll(a&b);}
bool narrow(Masks&H,L v){
 for(int j=0;j<H.size();j++)if(dot(H[j],v)){
  L h=H[j];H.erase(H.begin()+j);
  for(auto&x:H)if(dot(x,v))x^=h;
  return true;
 }
 return false;
}
// Optional terminal hook for secondary/batch.cpp. Hook points in hook.py.
// The new file is CONDITIONAL on the separately emitted annihilators.
// The original .json and incoming log remain unconditional.
map<int,Masks> hidden_masks;
void hidden_record(int f,Masks H,bool allow_h0){
 // Saturating the generator bound may leave room for incoming columns in
 // the ordinary h0 image. Omit those hypotheses by default.
 if(allow_h0){
  map<int,L> image;
  for(auto xi:loc[f][rightN]){
   auto& x=G[xi];
   for(auto [pi,y]:x.dx)if(G[pi].n==rightN){
    assert(y==1);
    image[pi]^=L(1)<<x.i;
   }
  }
  for(const auto& k:image)narrow(H,k.second);
 }
 hidden_masks[f]=H;
}
void hidden_equations(Matrix& A,int f,L h){
 assert(low+3<=f&&f<=high&&h);
 const auto& xs=loc[f][rightN];
 assert(xs.size()<64&&msb(h)<int(xs.size()));
 vector<V> rows(64);
 for(int d=2;d<M;d++){
  int zn=rightN+2-d;
  if(zn<leftN||(zn==leftN&&leftN>0))continue;
  for(int zi:loc[f-3][zn]){
   auto& z=G[zi];
   for(int r=0;r<dim[d];r++)rows[r].clear();
   L rhs=0;
   FOREACH(t,h){
    auto& x=G[xs[ctz(t)]];
    for(auto [pi,y]:x.dx){
     auto& p=G[pi];int e=p.n+1-z.n;if(e<0)continue;
     assert(e<d&&p.ptr[e]);
     I u=p.ptr[e]+z.i*dim[e];
     // The same gauges as the interior are required on interior entries.
     // Endpoint positives never appeared in the interior. Leave them free.
     for(I j=0;j<dim[e];j++)if(p.n==rightN||!F.skip[u+j]){
      L col=matvec(y,offset[d-e],offset[e]+j,false);
      FOREACH(a,col)rows[ctz(a)].push_back(u+j);
     }
    }
    auto it=x.rhs.find(zi);if(it!=x.rhs.end())rhs^=it->second;
    // Keep the original x labels here, consistently across filtrations.
    for(auto [pi,y]:z.inv){
     auto& p=G[pi];int e=x.n+1-p.n;
     assert(e>=1&&e<d&&x.ptr[e]);
     I u=x.ptr[e]+p.i*dim[e];
     for(I j=0;j<dim[e];j++){
      L col=matvec(y,offset[d-e],offset[e]+j,true);
      FOREACH(a,col)rows[ctz(a)].push_back(u+j);
     }
    }
   }
   assert((rhs>>dim[d])==0);
   for(I k=0;k<dim[d];k++)A.feed(rows[k],rhs>>k&1);
  }
 }
}
void hidden_emit(Matrix& A,string name,const char* override_masks=nullptr){
 // Run after every unconditional certificate has been completed and rolled back.
 A.record_from=UINT32_MAX;A.record=nullptr;
 if(override_masks){
  hidden_masks.clear();ifstream in(override_masks);assert(in);
  int f;L h;
  while(in>>f>>h)if(f>=low+3&&f<=high)hidden_masks[f].push_back(h);
  assert(in.eof());
 }
 ofstream masks(name+".masks");assert(masks);
 for(const auto& k:hidden_masks)for(L h:k.second)masks<<k.first<<" "<<h<<"\n";
 masks.close();
 const string path=name+".xh";
 ofstream out(path);assert(out);
 const L old=A.rank;
 try{
  for(const auto& k:hidden_masks)for(L h:k.second)hidden_equations(A,k.first,h);
 }catch(inconsistency&){
  out<<"inconsistent\n";
  cout<<"conditional endpoint hypotheses inconsistent time "<<elapsed()<<" peak "<<rss()<<endl;
  return;
 }catch(memory_limit&){
  out<<"incomplete\n";
  cerr<<"Conditional endpoint pool limit reached. No hidden claims.\n";
  return;
 }
 // Export a shared affine parametrization of all d2 entries and the endpoint
 // Sq^1 entries. Each output is k,n,s,i,j followed by free labels; 0 means 1.
 auto emit=[&](int k,int n,int s,int i,int j,I idx){
  out<<k<<" "<<n<<" "<<s<<" "<<i<<" "<<j;
  auto &W=A.W;W.bit(idx);
  while(W.b4[0]){
   I u=W.top();
   if(!A.piv[u]){W.bit(u);out<<" "<<u;continue;}
   auto p=A.get(A.piv[u]);I len=*p++;
   for(I b=0;b<len;b++)W.bit(p[b]);
  }
  out<<"\n";
 };
 for(I i=1;i<info.size();i++){
  auto& x=G[info[i].a];auto& z=G[info[i].z];
  emit(0,z.n,z.s,z.i,x.i,i);
 }
 for(int f=low+2;f<=high;f++)for(auto xi:loc[f][rightN]){
  auto& x=G[xi];assert(x.ptr[1]&&dim[1]==1);
  for(auto zi:loc[f-2][rightN]){
   auto& z=G[zi];
   emit(1,z.n,z.s,z.i,x.i,x.ptr[1]+z.i);
  }
 }
 out.close();assert(out);
 cout<<"conditional hidden file "<<path<<" additional rank "<<A.rank-old<<" time "<<elapsed()<<" peak "<<rss()<<endl;
}

int main(int argc,char**argv){
 assert(argc>=8);algebra(argv[1]);load(argv[2]);
 int bound=atoi(argv[4]);assert(4<=bound&&bound<=M);M=bound;
 // Unstable stable-range check for equations included in this program.
 assert(leftN>=M+7&&low>=1);
 if(getenv("EAGER"))eager=atoi(getenv("EAGER"));F.mode=atoi(argv[5]);F.order=atoi(argv[6]);F.flow=atoi(argv[7]);
 if(argc>=9)capblocks=atoi(argv[8]);
 if(argc>=10)high=min(high,atoi(argv[9]));
 while(!G.empty()&&G.back().s>high)G.pop_back();
 for(auto &x:G)while(!x.inv.empty()&&x.inv.back().first>=G.size())x.inv.pop_back();
 products();Matrix &A=F.A;
 try{
 F.run(argv[3]);
 cout<<"primary solved: rows "<<A.eq<<" rank "<<A.rank<<" units "<<A.target<<" time "<<elapsed()<<" peak "<<rss()<<endl;
 if(argc>=11&&atoi(argv[10])==0)return 0;
 RecordingTrail T(A);auto mark=T.mark();
 int total=0;
 for(int f=low+3;f<=high;f++){
  auto& xs=loc[f][rightN];int r=xs.size();
  if(!r)continue;assert(r<64);
  Masks H;
  for(int i=0;i<r;i++)H.push_back(L(1)<<i);
  int extra=0;
  while(H.size()){
   try{
    for(int i=0;i<H.size();i++)hypothesis(T,f,H[i],i);
    T.revert(mark);break;
   }catch(inconsistency&){
    T.revert(mark);
    map<int,vector<Eq>> dual;
    for(Eq e:T.certificate)dual[e.slot].push_back(e);
    Masks known;
    set<I> check;
    for(auto& [slot,g]:dual){
     L mask=0;int free=0;
     for(int i=0;i<r;i++){
      auto reduced=contract(A,g,xs[i]);
      for(I a:reduced){
       if(!a)mask^=L(1)<<i;else free++;
       if(((H[slot]>>i)&1)&&!check.erase(a))check.insert(a);
      }
     }
     cout<<"projection f "<<f<<" h "<<H[slot]<<" mask "<<mask<<" free "<<free<<" terms "<<g.size();
     for(Eq e:g){auto& z=G[e.zi];cout<<" "<<z.n<<","<<z.i<<","<<e.k;}
     cout<<endl;
     if(!free)known.push_back(mask);
    }
    assert(check.size()==1&&*check.begin()==0);
    int before=H.size();
    for(L v:known)if(narrow(H,v))cout<<"image f "<<f<<" mask "<<v<<endl;
    if(H.size()==before){extra=1;break;}
   }
  }
  if(!extra&&argc>=11&&atoi(argv[10])>=2)hidden_record(f,H,atoi(argv[10])==2);
  int lower=r-H.size()+extra;
  cout<<"f "<<f<<" r "<<r<<" lower "<<lower<<" fixed "<<r-H.size()<<" time "<<elapsed()<<" peak "<<rss()<<endl;
  total+=lower;
 }
 cout<<"incoming rank total >= "<<total<<endl;
 if(argc>=11&&atoi(argv[10])>=2)hidden_emit(A,argv[3],argc>=12?argv[11]:nullptr);

 }catch(memory_limit &){
  cerr<<"Stopped before exceeding pool budget. Do not count unfinished steps.\n";return 3;
 }catch(inconsistency &){
  cerr<<"Inconsistent interior constraints.\n";return 4;
 }
 return 0;
}
