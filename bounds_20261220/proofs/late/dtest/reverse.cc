// Evaluate relative bar in a single homology degree by prefix triangularity.
#define BAR_INCLUDED
#include "barbits.cc"
#undef BAR_INCLUDED
namespace bar {
W join(W prefix,W suffix){
 int n=bits(suffix);
 assert(prefix && (prefix>>(63-n))<2);
 return (prefix<<n)|(suffix^W(1)<<n);
}
int strip(W &z,int mod){
 auto &r=rep[mod][tail(z)];
 z>>=r.bits;
 return r.t;
}
int separate(W z,int r,W &p,W &v){
 p=z;
 int t=strip(p,1);
 for(int i=0;i<r;i++)t+=strip(p,0);
 int n=bits(z)-bits(p);v=(z&((W(1)<<n)-1))|(W(1)<<n);
 return t;
}
void control(){
 if(cache.size()>51000||it>640000)clear();
 if(product[0].size()+product[1].size()>155000||terms>460000){
  product[0].clear();product[1].clear();terms=0;
 }
 if(rr>320000){
  for(auto &u:rightMemo)u.clear();
  rr=0;
 }
}
struct Suffix{
 Lin d[2]; // differential in the pure suffix, with sections
 V nonpiv;
 vector<V> h[3];
 bool done=false;
};
Suffix small[220];
Suffix& pure(int t){
 auto& u=small[t];if(u.done)return u;
 u.done=true;
 V a,b;
 collect(t,0,1,a);collect(t,1,1,b);
 for(W x:b){V p={x};u.d[0].add(diff(x,1),p);control();}
 for(W x:a)if(!u.d[0].piv.count(x))u.h[0].push_back({x});
 for(auto& r:rep[0]){
  if(t-r.t<first)break;
  auto& w=pure(t-r.t);
  for(W y:w.nonpiv){
   W x=join(r.append(1),y);
   V p={x};V q=diff(x,2);
   if(!u.d[1].add(std::move(q),p))u.h[2].push_back(std::move(p));
   control();
  }
 }
 // Remove each pivot of d2 in V1. Among the remaining words, the
 // kernel of d1 means precisely corrected representatives for H1.
 Lin d;
 for(W x:b)if(!u.d[1].piv.count(x)){
  u.nonpiv.push_back(x);
  V p={x};
  if(!d.add(diff(x,1),p))u.h[1].push_back(std::move(p));
 }
 assert(d.piv.size()==u.d[0].piv.size());
 assert(u.d[1].piv.size()+u.h[1].size()+u.d[0].piv.size()==b.size());
 return u;
}
struct Transfer{
 int l=0,r=0;
 unsigned long long reductions=0,weighted=0;
 unordered_map<W,V> memo;
 // Project rows in C_{l+r} modulo the actual columns lifting the
 // ordinary pure-suffix pivots. Keep all nonpivot rows, including
 // complementary rows where d1 detects a noncycle.
 const V& row(W z){
  auto i=memo.find(z);if(i!=memo.end())return i->second;
  ++reductions;
  W p,w;int t=separate(z,r,p,w);
  auto& u=pure(t);
  if(!u.d[r].piv.count(w))return memo.emplace(z,V{z}).first->second;
  V lift,rem=u.d[r].reduce(V{w},&lift),ans;
  for(W y:rem)ans.push_back(join(p,y));
  sort(ans.begin(),ans.end());
  V extra;
  for(W y:lift){
   V out=diff(join(p,y),l+r+1);
   for(W term:out){
    W b,c;int tt=separate(term,r,b,c);
    if(b==p)continue;
    assert(tt<=t);
    extra.push_back(term);
   }
  }
  extra=par(std::move(extra));
  for(W y:extra)xo(ans,row(y));
  weighted+=ans.size();
  ans.shrink_to_fit();
  return memo.emplace(z,std::move(ans)).first->second;
 }
 V map(W p,const V& v){
  V terms,x;
  for(W z:v)xo(terms,diff(join(p,z),l+r+1));
  for(W y:terms)xo(x,row(y));
  control();return x;
 }
};
struct Run{
 int t,s;
 Transfer incoming,outgoing;
 Ranks I,O;
 long size=0,candidates=0,visited=0;
 void visit(int n,int m,W p){
  if(n){
   int bound=m-first-((n-1)<<k);
   for(auto it=rep[0].rbegin();it!=rep[0].rend();++it){
    auto &r=*it; if(r.t>bound)continue;
    visit(n-1,m-r.t,r.append(p));
   }
   return;
  }
  auto &u=pure(m);visited++;
  for(const V& x:u.h[1]){
   size++;
   O.add(outgoing.map(p,x));
  }
  for(const V& x:u.h[2]){
   candidates++;
   I.add(incoming.map(p,x));
  }
  if((visited&32767)==0)cerr<<"tick "<<s<<" "<<visited<<" "<<I.piv.size()<<" "<<O.piv.size()<<" "<<sec()<<" "<<mem()<<endl;
  if((visited&511)==0&&(sec()>captime||mem()>capmem))clear();
 }
 void run(int t0,int s0){
  t=t0;s=s0;assert(s>=1);
  incoming.l=outgoing.l=s-1;
  incoming.r=1;outgoing.r=0;
  visit(s-1,t,1);
  int h=int(size)-int(I.piv.size())-int(O.piv.size());assert(h>=0);
  cout<<s<<" "<<t<<" "<<t+1-2*k-s<<" "<<size<<" "<<O.piv.size()<<" "<<I.piv.size()<<" "<<h<<endl;
  cerr<<"processed "<<s<<" "<<t<<" prefixes "<<visited<<" in "<<candidates<<" rows "<<incoming.reductions<<" "<<outgoing.reductions<<" calls "<<calls<<" events "<<ctr<<" cpu "<<sec()<<" mem "<<mem()<<endl;
  clear();
 }
};
}
int main(int argc,char**argv){
 using namespace bar;
 if(argc<6)return 1;
 k=atoi(argv[1]);low=atoi(argv[2]);high=atoi(argv[3]);first=low*((1<<k)-1);
 capmem=660;captime=530;
 lim=0;int real=0;
 for(int i=4;i+1<argc;i+=2){
  int t=atoi(argv[i]),s=atoi(argv[i+1]);
  // Largest single output factor in d_s, suffix degree, V_s term.
  lim=max(lim,t-((max(0,s-2))<<k));
  real=max(real,t);
 }
 assert((k==4||k==5)&&real<220&&lim>=first);
 prepare();
 for(int i=4;i+1<argc;i+=2){
  int t=atoi(argv[i]),s=atoi(argv[i+1]);
  Run job;job.run(t,s);
 }
 return 0;
}
