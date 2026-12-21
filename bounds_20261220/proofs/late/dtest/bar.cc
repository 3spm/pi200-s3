// Normalized relative bar over A(k-1), including right coefficient transfer.
// All Steenrod actions and chain equations use actual representatives.
#define main old_main
#include "../fifth.cc"
#undef main
#include <map>
#include <ctime>
#include <sys/resource.h>
namespace bar {
int k=4;
int lim=211, low=2, high=255, first=30, depth=8;
constexpr W mask=(W(1)<<56)-1;
int id(W x){return x>>56;}
W term(int i,W x){assert(i>=0&&i<256&&x<=mask);return x|(W(i)<<56);}
void xo(V& x,const V& y){
 V out;out.reserve(x.size()+y.size());
 set_symmetric_difference(x.begin(),x.end(),y.begin(),y.end(),back_inserter(out));
 x.swap(out);
}
struct Pair{V p,q;};
struct Lin{
 unordered_map<W,Pair> piv;
 bool add(V q,V &p){
  while(!q.empty()){
   W b=q.back();auto i=piv.find(b);
   if(i==piv.end()){
    p.shrink_to_fit();q.shrink_to_fit();
    piv.emplace(b,Pair{std::move(p),std::move(q)});return true;
   }
   xo(q,i->second.q);xo(p,i->second.p);
  }
  return false;
 }
 V reduce(V x,V *p=nullptr)const{
  V out;
  while(!x.empty()){
   auto i=piv.find(x.back());
   if(i==piv.end()){out.push_back(x.back());x.pop_back();continue;}
   if(p)xo(*p,i->second.p);
   xo(x,i->second.q);
  }
  reverse(out.begin(),out.end());return out;
 }
};
double sec(){return double(clock())/CLOCKS_PER_SEC;}
long mem(){rusage u{};getrusage(RUSAGE_SELF,&u);return u.ru_maxrss/1024/1024;}
int captime=140,capmem=92;
void clear(){
 cache.clear();it=0;
 if(sec()>captime||mem()>capmem){cerr<<"stop "<<sec()<<" "<<mem()<<endl;exit(4);}
}
V action(int a,const V& input,bool mod){
 V out;
 for(W x:input){
  W w=x&mask;
  for(W y:normal(a|(w<<8))){
   if(mod){
    if(len(y)>k||last(y)==1||last(y)>high)continue;
    assert(len(y)==k&&last(y)>=low);
   }
   out.push_back(term(id(x),y));
  }
 }
 return par(std::move(out));
}
V act(W op,V x,bool mod){
 int ptr=0,a[8];
 while(op){a[ptr++]=op&255;op>>=8;}
 while(ptr&&x.size())x=action(a[--ptr],x,mod);
 return x;
}
using Profile=vector<int>;
Profile mono(initializer_list<int> ds){
 Profile x(220);x[0]=1;
 for(int d:ds)for(int i=d;i<x.size();i++)x[i]+=x[i-d];
 return x;
}

struct Slice{
 V pool;vector<unsigned> start;
 const V* keys=nullptr;
 void freeze(const Lin &L,const V& labels){
  keys=&labels;
  for(W label:labels){
   auto x=L.piv.find(label);
   if(x==L.piv.end()){start.push_back(~0u);continue;}
   auto &z=x->second;
   assert(!z.p.empty()&&z.q.back()==label);
   start.push_back(pool.size());
   pool.push_back((W(z.p.size())<<32)|(z.q.size()-1));
   pool.insert(pool.end(),z.q.begin(),z.q.end()-1);
   pool.insert(pool.end(),z.p.begin(),z.p.end());
  }
  pool.shrink_to_fit();start.shrink_to_fit();
 }
 V reduce(V x,V *p=nullptr)const{
  V out;
  while(!x.empty()){
   auto j=lower_bound(keys->begin(),keys->end(),x.back());
   assert(j!=keys->end()&&*j==x.back());
   W op=x.back();x.pop_back();
   unsigned r=start[j-keys->begin()];
   if(r==~0u){out.push_back(op);continue;}
   int q=unsigned(pool[r]),u=int(pool[r]>>32);r++;
   if(q)xo(x,V(pool.begin()+r,pool.begin()+r+q));
   if(p)xo(*p,V(pool.begin()+r+q,pool.begin()+r+q+u));
  }
  reverse(out.begin(),out.end());return out;
 }
};
struct Quot{
 V all,reps;Slice expr;
 void prepare(int t,int start,bool mod,int pred){
  if(mod)all=cells(t,k,low,high);
  else if(!t)all={0};
  else for(int d=1;d<8;d++){
   auto v=cells(t,d,1,255);all.insert(all.end(),v.begin(),v.end());
  }
  sort(all.begin(),all.end());all.shrink_to_fit();Lin table;
  for(int a=1;a<(1<<k);a*=2)if(t>=a+start){
   for(W w:(this-a)->all){
    V q=action(a,{w},mod), p={term(a,w)};
    table.add(std::move(q),p);
    if(table.piv.size()+pred==all.size())break;
   }
   if(table.piv.size()+pred==all.size())break;
  }
  for(W w:all)if(!table.piv.count(w))reps.push_back(w);
  assert((int)reps.size()==pred);expr.freeze(table,all);
 }
};
Quot A[220],N[220];
struct Rep{
 int t;W w;int bits;W enc;
 Rep(int t,W w,int i):t(t),w(w){
  int j=31-__builtin_clz(i+1);
  bits=2*j+1;enc=((W(i+1-(1<<j))<<1)|1)<<j;assert(bits<=1+t/4);
 }
 W append(W u)const{assert((u>>(64-bits))==0);return(u<<bits)|enc;}
};
int tail(W y){assert(y>1);int j=__builtin_ctzll(y);return (1<<j)-1+int((y>>(j+1)) & ((1u<<j)-1));}
int bits(W y){assert(y);return 63-__builtin_clzll(y);}
vector<Rep> rep[2];
unordered_map<W,int> ids[2];
int top;
void prepare(){
 Profile Q=k==4?mono({16,24,28,30,31,63,127}):mono({32,48,56,60,62,63,127});
 Profile M=k==4?(high==3?mono({16,24,28}):mono({16,24,28,30})):(high==3?mono({32,48,56,60}):mono({32,48,56,60,62}));
 for(int mod=0;mod<2;mod++){
  int start=mod?first:0;
  for(int t=start;t<=start+lim-first;t++){
   auto& z=(mod?N:A)[t];z.prepare(t,start,mod,mod?M[t-first]:Q[t]);
   for(W q:z.reps)if(mod||q){
    int r=rep[mod].size();ids[mod][q]=r;rep[mod].emplace_back(t,q,r);
   }
   clear();
  }
  cerr<<"table "<<mod<<" t "<<lim<<" reps "<<rep[mod].size()<<" time "<<sec()<<" mem "<<mem()<<endl;
 }
 top=k==4?72:201;
}
long calls=0,rr=0,hits=0,terms=0,ctr=0;
unordered_map<W,V> rightMemo[32]; // prefix, positive generator in B
V norm(W p,int t,V x,bool mod);
unordered_map<W,V> smallAction;
V product_action(W key,int t,W a,W b,bool mod) {
 if(t>105)return act(a,{b},mod);
 auto hit=smallAction.find(key);if(hit!=smallAction.end())return hit->second;
 V y=act(a,{b},mod);
 smallAction.emplace(key,y);
 return y;
}

const V& right(W p,int a){
 assert(p>1);
 auto& H=rightMemo[a];auto i=H.find(p);if(i!=H.end()){hits++;return i->second;}
 rr++;
 auto r=rep[0].at(tail(p));W u=p>>r.bits;
 V v=product_action((W(1)<<28)|(W(tail(p))<<8)|a,r.t+a,r.w,a,false);
 V y=norm(u,r.t+a,std::move(v),false);
 return H.emplace(p,std::move(y)).first->second;
}
// Transfer coefficients right-to-left. Positive B coefficients landing
// on the initial augmentation are zero. Drop units on A/B slots.
V norm(W p,int t,V x,bool mod){
 calls++;V ans;if(x.empty())return ans;
 if(p==1){
  auto &z=(mod?N:A)[t];if(z.reps.empty())return ans;
  V w=z.expr.reduce(std::move(x));
  for(W q:w)if(q)ans.push_back(rep[mod][ids[mod].at(q)].append(1));
  sort(ans.begin(),ans.end());return ans;
 }
 int start=mod?first:(1<<k);
 if(t<start)return {};
 int T=t-start;
 vector<map<W,V>> events(1+T);
 events[0].emplace(p,std::move(x));
 for(int j=0;j<=T;j++)for(auto& [pref,x]:events[j]){
  if(!x.size())continue;ctr++;
  V h;V w=(mod?N:A)[t-j].expr.reduce(std::move(x),&h);
  for(W q:w)if(q)ans.push_back(rep[mod][ids[mod].at(q)].append(pref));
  int l=0;
  while(l<h.size()){
   int a=id(h[l]);
   if(j+a>T)break;
   int m=l;V y;
   while(m<h.size()&&id(h[m])==a)y.push_back(h[m++]&mask);
   for(W b:right(pref,a))xo(events[j+a][b],y);
   l=m;
  }
 }
 return par(std::move(ans));
}
unordered_map<W,V> product[2];
const V& merge(W p,int a,int b,int mod){
 assert(a<2048&&b<2048&&p<(W(1)<<42));
 W key=(p<<22)|(W(a)<<11)|b;auto& H=product[mod];
 auto r=H.find(key);if(r!=H.end())return r->second;
 auto &x=rep[0][a],&y=rep[mod][b];
 V out=norm(p,x.t+y.t,product_action((W(mod)<<22)|(W(a)<<11)|b,x.t+y.t-mod*first,x.w,y.w,mod),mod);
 if(cache.size()>76000||it>480000)clear();
 terms+=out.size();
 return H.emplace(key,std::move(out)).first->second;
}
V diff(W z,int s){
 V out;W suffix=0;int d=0;
 int b=tail(z);z>>=rep[1][b].bits;
 for(int i=s-1;i>=0;i--){
  int a=tail(z);z>>=rep[0][a].bits;
  for(W h:merge(z,a,b,i==s-1))out.push_back((h<<d)|suffix);
  auto& v=rep[i==s-1][b];suffix|=v.enc<<d;d+=v.bits;b=a;
 }
 assert(z==1);return par(std::move(out));
}
void collect(int t,int s,W z,V& output){
 if(!s){
  for(W w:N[t].reps)output.push_back(rep[1][ids[1].at(w)].append(z));
  return;
 }
 int bound=t-first-((s-1)<<k);
 for(auto&r:rep[0]){
  if(r.t>bound)break;
  collect(t-r.t,s-1,r.append(z),output);
 }
}
struct Ranks{
 unordered_map<W,V> piv;
 long count=0;
 bool add(V x){
  while(x.size()){
   W k=x.back();auto i=piv.find(k);
   if(i==piv.end()){
    count+=x.size();
    x.shrink_to_fit();piv.emplace(k,std::move(x));return true;
   }
   xo(x,i->second);
  }
  return false;
 }
};
int test=1;
long prevt=0;
int prevs=0;
void scan(int t,int f,int l){
 int oldrank=0;int oldsize=0;
 for(int s=max(0,f);s<=l+1;s++){
  V basis;collect(t,s,1,basis);Ranks R;long expanded=0;long len=0;
  for(int j=0;j<basis.size();j++){
   W key=basis[j];
   V y=diff(key,s);
   expanded+=y.size();
   if(test&&s>=2&&(test>1||j%100==0)){
    V check;
    for(W w:y)xo(check,diff(w,s-1));
    assert(check.empty());
   }
   R.add(std::move(y));
   if((j&4095)==0){
    clear();
    if(product[0].size()+product[1].size()>85000||terms>250000)product[0].clear(),product[1].clear(),terms=0;
   }
  }
  int rank=R.piv.size(),h=oldsize-oldrank-rank;
  if(s>f){assert(h>=0);cout<<s-1<<" "<<t<<" "<<t+1-2*k-(s-1)<<" "<<oldsize<<" "<<oldrank<<" "<<rank<<" "<<h<<endl;}
  oldrank=rank;oldsize=basis.size();
  cerr<<"bar "<<s<<" "<<t<<" size "<<basis.size()<<" rank "<<rank<<" fill "<<expanded<<" "<<R.count<<" calls "<<calls<<" transfer "<<rr<<" "<<hits<<" "<<ctr<<" cpu "<<sec()<<" rss "<<mem()<<endl;
  clear();
 }
}
}
#ifndef BAR_INCLUDED
int main(int argc,char**argv){
 using namespace bar;
 if(argc<8)return 1;
 k=atoi(argv[1]);low=atoi(argv[2]);high=atoi(argv[3]);
 first=low*((1<<k)-1);test=atoi(argv[4]);
 int f=atoi(argv[5]);int l=atoi(argv[6]);lim=atoi(argv[7]);
 assert((k==4||k==5)&&lim<220&&l<=11);
 prepare();
 for(int i=7;i<argc;i++){
  int t=atoi(argv[i]);assert(t<=lim);scan(t,f,l);
 }
}

#endif
