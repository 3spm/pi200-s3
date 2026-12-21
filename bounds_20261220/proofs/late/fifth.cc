// Primary filtration test for the composite f4 s5 of the fifth layer.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using W=uint64_t;
using V=vector<W>;
const int T=206;
const int cap=800000;
int len(W w){return (64-__builtin_clzll(w)+7)/8;}
int last(W w){return w>>((len(w)-1)*8);}
bool choose(int n,int k){return k>=0&&n>=0&&(n&k)==k;}
unordered_map<W,V> cache;
uint64_t it=0;
V par(V x){
 sort(x.begin(),x.end());
 int j=0;
 for(W y:x)if(j&&x[j-1]==y)--j;else x[j++]=y;
 x.resize(j);
 return x;
}
const V& normal(W x){
 auto hit=cache.find(x);
 if(hit!=cache.end())return hit->second;
 unsigned a=x&255;
 W w=x>>8;
 assert(a>0);
 V ans;
 if(!w||a>=2*(w&255))ans.push_back(x);
 else{
  unsigned b=w&255;
  auto t=w>>8;
  for(int j=0;j<=a/2;j++)if(choose(b-j-1,a-2*j)){
   if(!j){
    auto& y=normal(a+b | t<<8);
    ans.insert(ans.end(),y.begin(),y.end());
   }else{
    auto& rest=normal(j|t<<8);
    for(W u:rest){
     auto& y=normal((a+b-j)|(u<<8));
     ans.insert(ans.end(),y.begin(),y.end());
    }
   }
  }
  ans=par(std::move(ans));
 }
 it+=ans.size();
 if(cache.size()>cap||it>15000000){
  cerr<<"cap "<<cache.size()<<" entries "<<it<<endl;
  exit(3);
 }
 return cache.emplace(x,std::move(ans)).first->second;
}
void words(int t,int k,int m,W post,int end,V& v){
 if(k==1){if(t>=m)v.push_back(t|(post<<8));return;}
 for(int j=m;j*((1<<k)-1)<=t&&j<=end;j++)
   words(t-j,k-1,2*j,j|(post<<8),255,v);
}
V cells(int t,int k,int low,int high){
 V v;
 words(t,k,low,0,high,v);
 return v;
}
struct Basis{
 unordered_map<W,int> idx;
 vector<V> pivots;
 int rank=0,cols=0;
 void add(const V& v){for(W x:v)idx.emplace(x,idx.size());}
 void insert(V a){
  cols++;
  while(!a.empty()){
   W x=a.back();
   int lead=(a.size()-1)*64+63-__builtin_clzll(x);
   assert(x);
   auto &b=pivots.at(lead);
   if(b.empty()){b=std::move(a);rank++;return;}
   for(size_t k=0;k<b.size();k++)a[k]^=b[k];
   while(!a.empty()&&!a.back())a.pop_back();
  }
 }
 void hit(int op,W word,int minlen,int maxlen, bool skipbig){
  auto &z=normal(op | word<<8);
  V a((idx.size()+63)/64);
  for(W y:z){
   if(last(y)==1||len(y)>maxlen||(skipbig&&last(y)>3))continue;
   assert(len(y)>=minlen&&idx.count(y));
   int j=idx.at(y);
   a[j>>6]^=W(1)<<(j&63);
  }
  while(!a.empty()&&!a.back())a.pop_back();
  insert(std::move(a));
 }
 void report(const string &str){
  cout<<str<<" dim "<<idx.size()<<" cols "<<cols<<" rank "<<rank<<" indec "<<idx.size()-rank<<endl;
 }
 void init(){pivots.resize(idx.size());}
};
void run(){
 Basis C5,M5,N4,combined,whole;
 C5.add(cells(T,5,2,3));
 M5.add(cells(T,5,2,255));
 N4.add(cells(T,4,4,255));
 combined.add(cells(T,5,2,255));combined.add(cells(T,4,4,255));
 whole.add(cells(T,5,2,255));whole.add(cells(T,4,2,255));
 for(Basis*b:{&C5,&M5,&N4,&combined,&whole})b->init();
 for(int op=1;op<=T;op*=2){
  for(W x:cells(T-op,5,2,255)){
   if(last(x)<=3) C5.hit(op,x,5,5,true);
   M5.hit(op,x,5,5,false);
   combined.hit(op,x,4,5,false);
   whole.hit(op,x,4,5,false);
  }
  for(W x:cells(T-op,4,2,255)){
   if(last(x)>=4){
    N4.hit(op,x,4,4,false);
    combined.hit(op,x,4,5,false);
   }
   whole.hit(op,x,4,5,false);
  }
  cerr<<"op "<<op<<" cache "<<cache.size()<<" terms "<<it<<endl;
 }
 C5.report("C5");M5.report("M5");N4.report("N4");combined.report("combined");whole.report("whole");
 cout<<"restricted connecting rank "<<combined.rank-M5.rank-N4.rank<<endl;
}
int main(){run();return 0;}
