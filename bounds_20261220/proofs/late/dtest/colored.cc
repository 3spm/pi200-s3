// Evaluate relative bar in a single homology degree by prefix triangularity.
#define BAR_INCLUDED
#include "barbits.cc"
#undef BAR_INCLUDED
namespace coeff{
using namespace bar;
long nc=0;
V mnorm(W p,int t,V x,int mod);
unordered_map<W,V> mr[32],mp[2];
const V& mright(W p,int a){
 assert(p>1&&id(p)==0);
 auto &H=mr[a];auto i=H.find(p);if(i!=H.end())return i->second;
 auto r=rep[0].at(tail(p));W u=p>>r.bits;
 V v=product_action((W(1)<<28)|(W(tail(p))<<8)|a,r.t+a,r.w,a,false);
 return H.emplace(p,mnorm(u,r.t+a,std::move(v),0)).first->second;
}
V mnorm(W p,int t,V x,int mod){
 V ans;nc++;if(x.empty())return ans;
 int start=mod?first:(1<<k);
 if(t<start)return {};
 int T=t-start;
 vector<map<W,V>> events(1+T);
 events[0].emplace(p,std::move(x));
 for(int j=0;j<=T;j++)for(auto& [label,v]:events[j]){
  if(!v.size())continue;
  int coeff=id(label);W pref=label&mask;
  V h;V w=(mod?N:A)[t-j].expr.reduce(std::move(v),&h);
  for(W q:w)if(q)ans.push_back(term(coeff,rep[mod][ids[mod].at(q)].append(pref)));
  int l=0;
  while(l<h.size()){
   int a=id(h[l]);
   if(j+a>T)break;
   int m=l;V y;
   while(m<h.size()&&id(h[m])==a)y.push_back(h[m++]&mask);
   if(pref==1){
    if(!coeff)xo(events[j+a][term(a,1)],y);
   }else{
    for(W b:mright(pref,a)){
     if(id(b)&&coeff)continue;
     xo(events[j+a][term(id(b)+coeff,b&mask)],y);
    }
   }
   l=m;
  }
 }
 return par(std::move(ans));
}
const V& mmerge(W p,int a,int b,int mod){
 assert(a<2048&&b<2048&&p<(W(1)<<42));
 W key=(p<<22)|(W(a)<<11)|b;auto& H=mp[mod];
 auto r=H.find(key);if(r!=H.end())return r->second;
 auto &x=rep[0][a],&y=rep[mod][b];
 V out=mnorm(p,x.t+y.t,product_action((W(mod)<<22)|(W(a)<<11)|b,x.t+y.t-mod*first,x.w,y.w,mod),mod);
 if(cache.size()>51000||it>640000)clear();
 return H.emplace(key,std::move(out)).first->second;
}
V mdiff(W z,int s){
 V out;W suffix=0;int d=0;
 int b=tail(z);z>>=rep[1][b].bits;
 for(int i=s-1;i>=0;i--){
  int a=tail(z);z>>=rep[0][a].bits;
  for(W h:mmerge(z,a,b,i==s-1))out.push_back(term(id(h),((h&mask)<<d)|suffix));
  auto& v=rep[i==s-1][b];suffix|=v.enc<<d;d+=v.bits;b=a;
 }
 assert(z==1);return par(std::move(out));
}
V extract(const V& v,int action,int tag=0){
 V ans;
 for(W y:v)if(id(y)==action)ans.push_back(term(tag,y&mask));
 return ans;
}
void check_square(const V &x,int s){
 V z;
 for(W y:x){
  V sub=mdiff(y&mask,s-1);
  if(id(y))sub=extract(sub,0,id(y));
  xo(z,sub);
 }
 assert(z.empty());
}

int step=1;
V bitsdiff(W x,int s){
 int c=id(x);
 if(c){
  V y=bar::diff(x&mask,s);
  for(auto& u:y)u=term(c,u);
  return y;
 }
 V a=mdiff(x,s);
 V z=extract(a,0),w=extract(a,step,1);
 z.insert(z.end(),w.begin(),w.end());
 return z;
}
void flush(){
 if(mp[0].size()+mp[1].size()>180000){mp[0].clear();mp[1].clear();}
 if(nc>480000){for(auto& x:mr)x.clear();nc=0;}
}
}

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
  auto col=id(z); W p,w;int t=separate(z&mask,r,p,w);
  auto& u=pure(t);
  if(!u.d[r].piv.count(w))return memo.emplace(z,V{z}).first->second;
  V lift,rem=u.d[r].reduce(V{w},&lift),ans;
  for(W y:rem)ans.push_back(term(col,join(p,y)));
  sort(ans.begin(),ans.end());
  V extra;
  for(W y:lift){
   V out=coeff::bitsdiff(term(col,join(p,y)),l+r+1);
   for(W term:out){
    W b,c;int tt=separate(term&mask,r,b,c);
    if(b==p&&col==id(term))continue;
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
 V map(W p,const V& v,int col){
  V terms,x;
  for(W z:v)xo(terms,coeff::bitsdiff(term(col,join(p,z)),l+r+1));
  for(W y:terms)xo(x,row(y));
  control();coeff::flush();return x;
 }
};
struct Run{
 int t,s;
 Transfer incoming,outgoing;
 Ranks I,O;int color=1;long hits=0;
 long size=0,candidates=0,visited=0;
 void visit(int n,int m,W p){
  if(n){
   int bound=m-first-((n-1)<<k);
   for(auto &r:rep[0]){
    if(r.t>bound)break;
    visit(n-1,m-r.t,r.append(p));
   }
   return;
  }
  auto &u=pure(m);visited++;
  for(const V& x:u.h[1]){
   size++;

   V out=outgoing.map(p,x,color);
   if(!color){
    auto u=coeff::extract(out,0);
    I.add(u);
    if(out.size()!=u.size())hits++;
   }
   O.add(out);
  }
  if((visited&32767)==0)cerr<<"tick "<<s<<" "<<visited<<" "<<I.piv.size()<<" "<<O.piv.size()<<" "<<sec()<<" "<<mem()<<endl;
  if((visited&511)==0&&(sec()>captime||mem()>capmem))clear();
 }
 void run(int t0,int s0){
  t=t0;s=s0;assert(s>=1);
  incoming.l=outgoing.l=s-1;
  incoming.r=1;outgoing.r=0;

  visit(s-1,t-coeff::step,1);
  int r1=O.piv.size();
  color=0;
  visit(s-1,t,1);
  int r2=I.piv.size();
  int h=O.piv.size()-r1-r2;
  assert(h>=0);
  cout<<s<<" "<<t<<" "<<coeff::step<<" "<<r1<<" "<<r2<<" "<<O.piv.size()<<" "<<h<<endl;
  cerr<<"hbar "<<s<<" "<<t<<" hits "<<hits<<" cpu "<<sec()<<" mem "<<mem()<<endl;
  clear();
 }
};
}
int main(int argc,char**argv){
 using namespace bar;
 if(argc<6)return 1;
 k=4;coeff::step=atoi(argv[1]);low=atoi(argv[2]);high=atoi(argv[3]);first=low*((1<<k)-1);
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
