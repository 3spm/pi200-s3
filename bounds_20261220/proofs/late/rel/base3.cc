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
constexpr W mask=(W(1)<<50)-1;
int id(W x){return x>>50;}
W term(int i,W x){assert(i>=0&&i<16384&&x<=mask);return x|(W(i)<<50);}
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
int captime=7200,capmem=800;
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
 if(cache.size()>180000||it>2000000)clear();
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
 using S=unsigned short;
 vector<S> pool;vector<unsigned> start;
 V entries;
 const V*keys=nullptr;
 unordered_map<W,unsigned> idx;
 void freeze(const Lin&L,const V&labels){
  keys=&labels;
  for(int i=0;i<labels.size();i++)idx.emplace(labels[i],i);
  V x;for(auto&[a,v]:L.piv)x.insert(x.end(),v.p.begin(),v.p.end());
  sort(x.begin(),x.end());x.erase(unique(x.begin(),x.end()),x.end());x.shrink_to_fit();entries.swap(x);
  assert(entries.size()<32768&&labels.size()<32768);
  for(W w:labels){
   auto i=L.piv.find(w);
   if(i==L.piv.end()){start.push_back(~0u);continue;}
   auto &z=i->second;assert(z.q.back()==w);
   start.push_back(pool.size());pool.push_back(z.q.size()-1);pool.push_back(z.p.size());
   for(int j=0;j+1<z.q.size();j++)pool.push_back(idx.at(z.q[j]));
   for(W a:z.p)pool.push_back(lower_bound(entries.begin(),entries.end(),a)-entries.begin());
  }
  pool.shrink_to_fit();start.shrink_to_fit();
 }
 V reduce(const V&x,V*p=nullptr)const{
  if(x.empty())return {};
  W y[512],z[512];int hi=(keys->size()+63)/64,hz=(entries.size()+63)/64;
  fill_n(y,hi,0);if(p)fill_n(z,hz,0);
  for(W v:x){unsigned q=idx.at(v);y[q>>6]^=W(1)<<(q&63);}
  V out;
  for(int i=hi-1;i>=0;i--)while(y[i]){
   unsigned q=63-__builtin_clzll(y[i]);y[i]^=W(1)<<q;
   unsigned a=64*i+q,r=start[a];
   if(r==~0u){out.push_back(keys->at(a));continue;}
   unsigned h=pool[r],b=pool[r+1];r+=2;
   while(h--){int t=pool[r++];y[t>>6]^=W(1)<<(t&63);}
   if(p)while(b--){int t=pool[r++];z[t>>6]^=W(1)<<(t&63);}
  }
  if(p)for(int i=0;i<hz;i++)for(W w=z[i];w;w&=w-1)p->push_back(entries[i*64+__builtin_ctzll(w)]);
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
  for(int a=1;a<8;a*=2)if(t>=a+start){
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
