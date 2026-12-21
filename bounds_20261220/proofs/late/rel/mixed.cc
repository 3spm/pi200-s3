#define DIRECT_COVER
#include "../dtest/bits.cc"
#undef DIRECT_COVER
namespace bar {
constexpr W rmask=(W(1)<<50)-1;
struct GenB {int t;V dx;};
vector<GenB> B[10];
using Pre=map<int,V>;
int degree(W x){int d=0;while(x){d+=x&255;x>>=8;}return d;}
void readB(const char*file,int hi){
 FILE *fp=fopen(file,"rb");assert(fp);int a[4];
 while(fread(a,4,4,fp)==4){
  int s=a[0],t=a[1];V v(a[3]);assert(fread(v.data(),8,v.size(),fp)==v.size());
  if(t>hi||s>7)continue;
  assert(a[2]==B[s].size());
  B[s].push_back({t,std::move(v)});
 }
 fclose(fp);
}
void append(Pre&out,int s,int t,const V&x,const V&prefix){
 for(int j=0;j<x.size();){
  int g=x[j]>>50;int m=B[s-1].at(g).t,d=t-m;
  V terms;
  for(;j<x.size()&&int(x[j]>>50)==g;j++){
   W w=x[j]&rmask;assert(degree(w)==d);terms.push_back(w);
  }
  if(m<30+16*(s-2)||d<16)continue;
  auto&target=out[g];
  for(W p:prefix){
   V a=norm(p,d,terms,false);
   target.insert(target.end(),a.begin(),a.end());
   if(cache.size()>50000||it>600000)clear();
   if(rr>260000){for(auto&q:rightMemo)q.clear();rr=0;}
  }
 }
}
V trans1(int g){
 V ans;
 for(W u:B[1].at(g).dx){
  W a=u&rmask;auto&base=B[0].at(u>>50);V one=base.dx;
  assert(one.size()==1&&degree(a)+base.t==B[1][g].t);
  int x[8],n=0;for(;a;a>>=8)x[n++]=a&255;
  while(n&&one.size()){
   V y;int r=x[--n];
   for(W b:one){
    for(W w:normal(r|(b<<8)))if((len(w)==4&&(last(w)==2||last(w)==3))||(len(w)==3&&last(w)>=4))y.push_back(w);
    if(cache.size()>50000||it>600000)clear();
   }
   one=par(std::move(y));
  }
  ans.insert(ans.end(),one.begin(),one.end());
 }
 ans=par(std::move(ans));
 for(W w:ans)assert(len(w)==4&&last(w)>=2&&last(w)<=3);
 return ans;
}
V compute(int s,int t,const V&x){
 Pre pre;
 append(pre,s,t,x,{1});
 for(int h=s-1;h>=2;h--){
  Pre next;
  long tot=0;
  for(auto&[g,y]:pre){
   y=par(std::move(y));
   if(y.empty())continue;
   tot+=y.size();auto&u=B[h][g];
   append(next,h,u.t,u.dx,y);
  }
  cerr<<"prefixs "<<h<<" "<<pre.size()<<" "<<tot<<" cpu "<<sec()<<" peak "<<mem()<<endl;
  pre.swap(next);
 }
 V ans;
 for(auto&[g,y]:pre){
  y=par(std::move(y));if(y.empty())continue;
  auto z=trans1(g);
  for(W p:y){
   auto a=norm(p,B[1][g].t,z,true);
   ans.insert(ans.end(),a.begin(),a.end());control();
  }
 }
 ans=par(std::move(ans));
 V d;
 for(W w:ans){auto a=diff(w,s-1);d.insert(d.end(),a.begin(),a.end());control();}
 d=par(std::move(d));
 cerr<<"result "<<s<<" "<<t<<" "<<ans.size()<<" check "<<d.size()<<" cpu "<<sec()<<" peak "<<mem()<<endl;
 assert(!d.size());
 return ans;
}
void go(const char*src,const char*raw,int s,int t){
 readB(src,t);k=4;low=2;high=3;first=30;capmem=740;captime=1500;
 lim=t-16*max(0,s-3);prepare();
 FILE*fp=fopen(raw,"rb");assert(fp);int a[4];
 vector<V> output;int nz=0;
 while(fread(a,4,4,fp)==4){
  V v(a[3]);assert(fread(v.data(),8,v.size(),fp)==v.size());
  if(a[0]!=s||a[1]!=t)continue;assert(a[2]==output.size());
  auto q=compute(s,t,v);if(!q.empty())nz++;output.push_back(std::move(q));
 }
 fclose(fp);
 int gain=0;
 if(nz){
  Run job;job.run(t,s-1);
  for(auto&x:output){
    V y;
    for(W q:x)xo(y,job.incoming.row(q));
    if(job.I.add(y))gain++;
  }
 }
 cout<<"rank "<<s<<" "<<t<<" "<<output.size()<<" cycles "<<nz<<" rank "<<gain<<" cpu "<<sec()<<" mem "<<mem()<<endl;
}
}
int main(int argc,char**argv){bar::go(argv[1],argv[2],atoi(argv[3]),atoi(argv[4]));}
