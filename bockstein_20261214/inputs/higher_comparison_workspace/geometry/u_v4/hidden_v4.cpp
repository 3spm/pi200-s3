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
 V temp;
 const I* get(I i){return &pool[i>>SHIFT][i&MASK];}
 void init(I n,I atoms){piv.resize(n);W.init(n);atomic=atoms;}
 void feed(const V& row,bool rhs){
  if(!rhs&&row.empty())return;
  ++eq;for(I a:row)W.bit(a);if(rhs)W.bit(0);
  while(W.b4[0]){
   I i=W.top();
   if(!i){cerr<<"inconsistent eq "<<eq<<"\n";abort();}
   if(!piv[i]){
    temp.clear();W.clear([&](I k){temp.push_back(k);});
    I n=temp.size();assert(temp.back()==i&&n+1<BLOCK);
    if(!end||(end&MASK)+n+1>=BLOCK){
      I cap=pool.size();assert(cap<(1u<<(32-SHIFT))-1);end=(cap<<SHIFT)+1;
      pool.push_back(new I[BLOCK]);
    }
    piv[i]=end;auto r=pool.back()+(end&MASK);*r++=n;
    copy(temp.begin(),temp.end(),r);nz+=n;rank++;
    end+=n+1;
    if(i<=atomic){target++;nonzero+=!temp.front();}
    return;
   }
   auto p=get(piv[i]);I k=*p++;
   reductions++;
   for(I j=0;j<k;j++)W.bit(p[j]);
  }
 }
};
struct Unknown{int a,z,op;};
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
     if(d<=4)for(int op=0;op<dim[d];op++)info.push_back({i,z,op});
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
   f<<"[["<<G[a.a].n<<","<<G[a.a].s<<","<<G[a.a].i<<","<<a.op<<"],";print(G[a.z]);f<<"]";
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
void internal(Matrix& A){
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
 }
}
void hypothesis(Matrix&T,int f,L h){
 auto& xs=loc[f][rightN];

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
      for(I j=0;j<dim[e];j++){
       L col=matvec(y,offset[d-e],offset[e]+j,false);
       FOREACH(a,col)rows[ctz(a)].push_back(u+j);
      }
    }
    auto it=a.rhs.find(zi);if(it!=a.rhs.end())rhs^=it->second;
    auto& x=a;
   for(auto [pi,y]:z.inv){
     auto &p=G[pi];int e=x.n+1-p.n;
     assert(e>=1&&e<d&&x.ptr[e]);
     I u=x.ptr[e]+p.i*dim[e];
     for(I j=0;j<dim[e];j++){
      L col=matvec(y,offset[d-e],offset[e]+j,true);
      FOREACH(a,col)rows[ctz(a)].push_back(u+j);
     }
   }
   }
   assert((rhs>>dim[d])==0);
   for(I k=0;k<dim[d];k++)T.feed(rows[k],rhs>>k&1);
  }
 }
}


int main(int argc,char**argv){
 assert(argc==6);
 algebra(argv[1]);load(argv[2]);int cap=atoi(argv[3]);assert(cap<=M&&cap>3);M=cap;
 products();
 Matrix mat;I n=label();mat.init(n,info.size()-1);
 internal(mat);
 cerr<<"interior "<<mat.eq<<" t "<<elapsed()<<" peak "<<rss()<<endl;
 ifstream file(argv[4]);assert(file);int f;L h;
 while(file>>f>>h){assert(f>=low+3&&f<=high&&h&&msb(h)<loc[f][rightN].size());hypothesis(mat,f,h);}
 cerr<<"all "<<mat.eq<<" t "<<elapsed()<<" peak "<<rss()<<endl;
 save(mat,argv[5]);
}
