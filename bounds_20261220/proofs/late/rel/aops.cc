#define PACK_INCLUDED
#include "pack.cc"
#undef PACK_INCLUDED
namespace bar {
struct Bidegree {Lin table;int base=0;vector<V>symbols;};
struct Incidence {
 Model *M;
 map<pair<int,int>,Bidegree>all;
 Incidence(const char*src,int bound){
  lim=bound;depth=7;M=new Model(3,4,255);M->setup();M->activate();
  FILE *fp=fopen(src,"rb");assert(fp);int a[4];
  while(fread(a,4,4,fp)==4){
   int s=a[0],t=a[1];assert(a[2]==M->f[s].size());
   V x(a[3]);assert(fread(x.data(),8,x.size(),fp)==x.size());
   M->f[s].push_back({t,std::move(x),{}});
  }
  fclose(fp);
 }
 Bidegree& get(int s,int t){
  auto [i,fresh]=all.try_emplace({s,t});
  Bidegree&b=i->second;if(!fresh)return b;
  vector<V> cand;assert(s>=2);
  for(int j=s-1;j<=s;j++){
   auto &f=M->f[j];
   Lin T;int k=0;
   for(;k<f.size()&&f[k].t<t;k++){
    int d=t-f[k].t;
    for(int r=0;r<M->A[d].reps.size();r++){
     V y=M->projectProduct(j,t,k,r),p={term(k,M->A[d].reps[r])};
     if(!T.add(std::move(y),p)&&j==s-1)cand.push_back(std::move(p));
    }
   }
   if(j==s){
    b.base=k;int n=int(cand.size())-int(T.piv.size());assert(n>=0&&n<63);
    for(auto&x:cand){
     V p={term(k,0)};
     if(!T.add(x,p))continue;
     if(t<=202){
      assert(f.at(k).t==t);
      assert(M->proj(j,t,f[k].dx)==x);
     }
     b.symbols.push_back(std::move(x));k++;
    }
    assert(n==b.symbols.size());b.table=std::move(T);
   }
  }
  return b;
 }
 array<V,5> residual(int s,int t,const V&sym){
  V v=M->dx(s-1,sym);array<V,5>res;
  for(int j=0;j<v.size();){
   int g=id(v[j]);V x,u;
   for(;j<v.size()&&id(v[j])==g;j++)x.push_back(v[j]&mask);
   int d=t-M->f[s-2][g].t;
   V q=M->A[d].expr.reduce(std::move(x),&u);
   assert(q.empty());
   for(W w:u)res[id(w)].push_back(term(g,w&mask));
  }
  for(int a=1;a<=4;a*=2)res[a]=M->proj(s-1,t-a,res[a]);
  return res;
 }
 void row(int s,int t){
  assert(s>=3&&s<=7&&t<=210);
  auto&b=get(s,t);vector<array<V,5>> data;
  for(auto&x:b.symbols)data.push_back(residual(s,t,x));
  for(int a=1;a<=4;a*=2){
   auto&c=get(s-1,t-a);V seq;
   for(int k=0;k<data.size();k++){
    V p;auto rem=c.table.reduce(data[k][a],&p);assert(rem.empty());
    W row=0;
    for(W v:p)if(!(v&mask)){
     int j=id(v)-c.base;assert(j>=0&&j<c.symbols.size());row^=W(1)<<j;
    }
    if(t<=202){
     W direct=0;auto&g=M->f[s].at(b.base+k);assert(g.t==t);
     for(W v:g.dx)if((v&mask)==a){
      int j=id(v)-c.base;assert(j>=0&&j<c.symbols.size());
      direct^=W(1)<<j;
     }
     assert(direct==row);
    }
    seq.push_back(row);
   }
   cout<<s<<" "<<t<<" "<<a<<" "<<c.symbols.size()<<" "<<b.symbols.size();
   for(W x:seq)cout<<" "<<x;
   cout<<endl;
  }
  cerr<<"done "<<s<<" "<<t<<" "<<sec()<<" "<<mem()<<endl;
 }
};
}
int main(int argc,char**argv){
 using namespace bar;assert(argc%2==0);
 auto p=new Incidence(argv[1],210);
 for(int i=2;i<argc;i+=2)p->row(atoi(argv[i]),atoi(argv[i+1]));
}
