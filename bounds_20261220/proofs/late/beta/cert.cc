#include <fstream>
#include <set>
#define PROBE_INCLUDED
#include "probe.cc"
#undef PROBE_INCLUDED
namespace bar {
W encode(int s,int u,W cell){assert(u<64&&s<8);assert((cell&mask)<(W(1)<<44)&&id(cell)<2048);return W(s)<<61|W(u)<<55|W(id(cell))<<44|(cell&mask);}
struct Joint:Check{
 int lower,top,tcap;
 set<int> active[8];
 map<int,vector<V>> coeff[8];
 map<pair<int,int>,map<W,V>> ops[8];
 Lin T;
 long nadd=0,events=0;
 Joint(const char*b,const char*r,int lo,int s,int t):Check(b,r),lower(lo),top(s),tcap(t){}
 void actionCoeffs(int i,int z){
  auto&g=R[i].at(z);int t=g.t;
  for(int j=0;j<g.dx.size();){
   int u=id(g.dx[j]);V x;
   for(;j<g.dx.size()&&id(g.dx[j])==u;j++)x.push_back(g.dx[j]&mask);
   int v=R[i-1][u].t;if(v<lower+i+5)continue;
   auto y=M->A[t-v].expr.reduce(x);if(y.empty())continue;
   auto &L=coeff[i-1][u];if(L.empty())L.resize(R[i].size());
   L[z]=std::move(y);active[i-1].insert(u);
  }
 }
 void setup(){
  for(int j=0;j<R[top].size();j++)if(R[top][j].t==tcap)active[top].insert(j);
  for(int i=top;i>0;i--)for(int j:active[i])actionCoeffs(i,j);
  for(int i=0;i<=top;i++){
   cerr<<"active "<<i<<" "<<active[i].size();
   for(int j:active[i])cerr<<" "<<R[i][j].t;
   cerr<<endl;
  }
 }
 V right(int i,int z,int g,int d,W w){
  auto &store=ops[i][{z,d}];
  auto[y,fresh]=store.try_emplace(w);
  if(fresh){
   auto&L=coeff[i][z];
   for(int h=0;h<L.size();h++)if(!L[h].empty()){
    int gap=R[i+1][h].t-R[i][z].t;
    V val=L[h];
    for(W v=w;v&&val.size();v>>=8){
     val=multiply(gap,val,v&255);gap+=v&255;
    }
    for(W a:val)y->second.push_back(encode(i+1,h,a));
   }
  }
  V x=y->second;for(W&v:x)v|=W(g)<<44;return x;
 }
 V low(int i,int z,int g,int d,W w){
  V a=M->A[d].expr.reduce(V{w}),v;
  for(W q:a){
   auto&L=M->A[d].reps;int r=lower_bound(L.begin(),L.end(),q)-L.begin();
   assert(L.at(r)==q);
   xo(v,M->projectProduct(i+1,R[i][z].t,g,r));
  }
  return filter(i,z,v);
 }
 V filter(int i,int z,const V&v){
  V a;
  for(W w:v){int g=id(w);if(M->f[i][g].t>=lower+i+5)a.push_back(encode(i,z,w));}
  return a;
 }
 void run(){
  setup();
  for(int i=0;i<=top;i++){
   for(int z:active[i]){
    int t=R[i][z].t;
    for(int g=0;g<M->f[i+1].size();g++){
     int m=M->f[i+1][g].t;
     if(m<lower+i+6||m>t||(m==t&&i==top))continue;
     int d=t-m;assert(d<=105);
     for(W w:(i==top?M->A[d].reps:M->A[d].all)){
      V col; nadd++;
      if(i>0)col=low(i,z,g,d,w);
      if(i<top){
       auto q=right(i,z,g,d,w);
       col.insert(col.end(),q.begin(),q.end());
      }
      if(col.empty())continue;
      events+=col.size();V b;T.add(std::move(col),b);
     }
    }
    ops[i].clear();clear();
    cerr<<"processed "<<i<<" "<<t<<" "<<z<<" "<<nadd<<" "<<events<<" "<<T.piv.size()<<" cpu "<<sec()<<" mem "<<mem()<<endl;
   }
  }
  auto&syms=symbols(top+1,tcap);V masks;
  int j=0;
  for(int z:active[top])for(auto&x:syms){
   V p={W(j++)};
   if(!T.add(filter(top,z,x),p)){
    W mask=0;for(W h:p)mask|=W(1)<<h;masks.push_back(mask);
   }
  }
  map<W,W> lambda;
  vector<W> pp;
  for(auto&[p,t]:T.piv)pp.push_back(p);
  sort(pp.begin(),pp.end());
  map<tuple<int,int,int>,map<W,W>> slices;
  for(W p:pp){
   W v=0;
   for(W j:T.piv[p].p)v^=W(1)<<j;
   for(auto k=masks.rbegin();k!=masks.rend();k++){
    int j=63-__builtin_clzll(*k);
    if((v>>j)&1)v^=*k;
   }
   for(W x:T.piv[p].q)if(x!=p){assert(x<p);v^=lambda[x];}
   if(v){
    lambda[p]=v;
    int s=p>>61,u=(p>>55)&63,g=(p>>44)&2047;
    W q=p&((W(1)<<44)-1);
    slices[{s,u,g}][q]=v;
   }
  }
  ofstream out("w"+to_string(top)+".txt");
  for(auto&[cell,L]:slices){
   auto[s,z,g]=cell;
   int d=R[s][z].t-M->f[s][g].t;
   for(W w:M->A[d].all){
    W v=0;
    for(W a:M->A[d].expr.reduce(V{w}))v^=L[a];
    if(v)out<<s<<" "<<z<<" "<<g<<" "<<d<<" "<<w<<" "<<v<<endl;
   }
  }
  out.close();
  cout<<top<<" "<<tcap<<" "<<lower<<" "<<active[top].size()<<" "<<syms.size()<<" "<<masks.size();for(W x:masks)cout<<" "<<x;cout<<endl;
 }
};
}
int main(int argc,char**argv){
 using namespace bar;
 Joint C(argv[1],argv[2],atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
 C.run();
}
