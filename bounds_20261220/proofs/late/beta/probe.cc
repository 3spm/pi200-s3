#define PACK_INCLUDED
#include "b4a2.cc"
#undef PACK_INCLUDED
namespace bar {
struct Check{
 Model*M;
 GP R[12];map<pair<int,int>,vector<V>> S;
 Check(const char*sfile,const char*rfile){
  lim=210;depth=7;M=new Model(3,4,255);M->setup();
  auto read=[](const char*p,GP*dest){
   FILE*f=fopen(p,"rb");assert(f);int z[4];
   while(fread(z,4,4,f)==4){
    auto&m=dest[z[0]];assert(m.size()==z[2]);
    V v(z[3]);assert(fread(v.data(),8,v.size(),f)==v.size());
    m.push_back({z[1],std::move(v),{}});
   }
   fclose(f);
  };
  read(sfile,M->f);read(rfile,R);
 }
 vector<V>&symbols(int s,int t){
  auto [i,fresh]=S.try_emplace({s,t});
  if(!fresh)return i->second;
  auto&symbols=i->second;vector<V>cand;
  assert(s>=2);
  for(int j=s-1;j<=s;j++){
   auto&f=M->f[j];Lin T;
   for(int k=0;k<f.size()&&f[k].t<t;k++){
    int d=t-f[k].t;
    for(int r=0;r<M->A[d].reps.size();r++){
     auto y=M->projectProduct(j,t,k,r);
     V p={term(k,M->A[d].reps[r])};
     if(!T.add(std::move(y),p)&&j==s-1)cand.push_back(std::move(p));
    }
   }
   if(j==s){
    int n=int(cand.size())-int(T.piv.size());assert(n>=0);
    for(auto&x:cand){V p;if(T.add(x,p))symbols.push_back(std::move(x));}
    assert(n==symbols.size());
   }
  }
  return symbols;
 }
 V multiply(int t,const V&v,int a){
  auto&u=M->A[t];auto&w=M->A[t+a];
  Model::Bits y;
  for(W q:v){
   int j=lower_bound(u.reps.begin(),u.reps.end(),q)-u.reps.begin();
   assert(u.reps.at(j)==q);y.plus(M->single(t,j,a));
  }
  V out;for(int i=0;i<4;i++)for(W b=y.a[i];b;b&=b-1)out.push_back(w.reps.at(i*64+__builtin_ctzll(b)));return out;
 }
 void one(int s,int t,int z,int lower){
  auto&g=R[s].at(z);assert(g.t==t);
  int md=t-lower-s-5;
  vector<Lin>L(md+1);
  for(int j=0;j<g.dx.size();){
   int u=id(g.dx[j]);V x;
   for(;j<g.dx.size()&&id(g.dx[j])==u;j++)x.push_back(g.dx[j]&mask);
   int d=t-R[s-1][u].t;
   if(d>md)continue;
   V p;
   auto y=M->A[d].expr.reduce(x);
   if(y.size())cerr<<" coeff "<<u<<" gap "<<d<<" terms "<<y.size()<<endl;
   L[d].add(std::move(y),p);
  }
  long dsum=0;
  for(int d=0;d<=md;d++){
   dsum+=L[d].piv.size();
   for(auto&[j,b]:L[d].piv)for(int a=1;a+d<=md;a*=2){
    auto y=multiply(d,b.q,a);V p;L[d+a].add(std::move(y),p);
   }
  }
  auto proj=[&](const V&v){
   V y;
   for(int j=0;j<v.size();){
    int a=id(v[j]);V x;
    for(;j<v.size()&&id(v[j])==a;j++)x.push_back(v[j]&mask);
    int d=t-M->f[s][a].t;
    if(d>md)continue;
    for(W q:L[d].reduce(x))y.push_back(term(a,q));
   }
   return y;
  };
  Lin T;int old=0;
  for(int j=0;j<M->f[s+1].size();j++){
   int d=t-M->f[s+1][j].t;
   if(d<=0||d>md-1)continue;
   for(int r=0;r<M->A[d].reps.size();r++){
    auto y=proj(M->projectProduct(s+1,t,j,r));V p;T.add(std::move(y),p);old++;
   }
  }
  auto&b=symbols(s+1,t);long base=T.piv.size();V masks;
  for(int j=0;j<b.size();j++){
   V p={W(j)};auto y=proj(b[j]);
   if(!T.add(std::move(y),p)){
    W mask=0;for(W h:p)mask|=W(1)<<h;masks.push_back(mask);
   }
  }
  cout<<s<<" "<<t<<" "<<z<<" "<<lower<<" "<<dsum<<" "<<old<<" "<<base<<" "<<b.size()<<" "<<masks.size();
  for(W m:masks)cout<<" "<<m;cout<<endl;
  cerr<<"done "<<s<<" "<<t<<" cpu "<<sec()<<" mem "<<mem()<<endl;
 }
};
}
#ifndef PROBE_INCLUDED
int main(int argc,char**argv){
 using namespace bar;Check C(argv[1],argv[2]);int l=atoi(argv[3]);
 for(int i=4;i<argc;i+=2){
  int s=atoi(argv[i]),t=atoi(argv[i+1]);
  for(int j=0;j<C.R[s].size();j++)if(C.R[s][j].t==t)C.one(s,t,j,l);
 }
}

#endif
