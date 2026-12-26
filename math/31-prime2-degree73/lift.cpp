// A lift from the shifted and looped resolution of S^r to that of S^m.
// The internal degrees on the source are reduced by delta.
// m, r, final absolute stem, last filtration, delta, filtration shift, initial mask.
#define main resolver_main
#include "compact.cpp"
#include <iostream>
#include <sys/resource.h>
#undef main
using namespace std;
struct Entry{
 int t,j; V dx;
};
using Resolution=vector<vector<Entry>>;
struct Lift {
 vector<Pair> piv;
 vector<int> position;
 void init(int c) {position.assign(c,-1);}
 int put(Pair pr) {
   int y=pr.q.lead();assert(y>=0&&position[y]==-1);
   position[y]=piv.size();pr.q.compact();pr.p.compact();
   piv.push_back(std::move(pr));
   return y;
 }
 void reduce(Pair &pr) const {
   while(pr.q.end){
    int y=pr.q.lead();
    int i=position.at(y);
    if(i<0)return;
    const auto &r=piv[i];
    assert(r.q.lead()==y&&r.p.end<=pr.p.a.size());
    pr.p.end=max(pr.p.end,r.p.end);
    pr.p.plus(r.p);pr.q.plus(r.q);
   }
 }
};
void prep(int R){
 top=2*(R+1);top=max(top,204);
 init();
 for(int a=1;a<=R+1;a++)table[a].assign(start[R+2-a],~0u);
 for(int d=0;d<=R+1;d++)for(int t=0;t<LIM;t++)upper[t][d]=start[d+1];
 for(int a=1;a<=R+1;a++)for(int i=0;i<(int)table[a].size();i++)product(a,i);
}
void opword(Bits& p,U w,int s,int t){
 if(!w||!p.end)return;
 U a[12];int z=0;
 while(w){a[z++]=W[w].a;w=W[w].tail;}
 while(z){int b=a[--z];act(p,b,s,t);t+=b;}
}
Bits getbits(int s,int t,const V& dx){
 auto &B=base[s][t];Bits p;p.alloc(B);
 for(auto v:dx){
   int i=B.idx(v);assert(B.raw[i]==v);p.flip(i);
 }
 return p;
}
V selected_terms(const Bits &x,const Basis &B){
 V r;
 for(int j=0;j<x.end;j++){
  L c=x.a[j];while(c){int i=64*j+__builtin_ctzll(c);c&=c-1;r.push_back(B.raw.at(i));}
 }
 return r;
}
Resolution readU(string path,int depth,int cutoff){
 Resolution ans(depth+1);
 ans[0].push_back({n,0,{}});
 for(int s=1;s<=depth;s++){
  string fn=path+"/dg"+to_string(s)+".bin";
  FILE *f=fopen(fn.c_str(),"rb");assert(f);
  int k[4];Basis B;U count0=0;vector<U> starts;int last=-1,count=0;
  while(fread(k,sizeof(k),1,f)){
   int t=k[1];if(t-s>cutoff)break;
   assert(k[0]==s&&k[2]==ans[s].size()&&k[3]>0);
   if(t!=last){
      assert(t>last);last=t;count=0;
      B=Basis{};count0=0;starts.clear();
      for(int g=0;g<ans[s-1].size()&&ans[s-1][g].t<=t;g++){
        int d=t-ans[s-1][g].t;
        assert(d>=0&&d<=204);
        U lo=start[d],hi=start[d+1];
        while(lo<hi){U m=(lo+hi)/2;if(2*W[m].a<=t)lo=m+1;else hi=m;}
        starts.push_back(count0);B.limit.push_back(count0+lo-1);count0+=lo-start[d];
      }
   }
   Bits x;x.end=k[3];x.a.resize(x.end);assert(fread(x.a.data(),8,x.end,f)==x.end);
   assert(x.lead()<(int)count0&&x.a.back()!=0);
   V dx;
   int ji=0;
   for(int k=0;k<x.end;k++){L v0=x.a[k];while(v0){
    int offset=64*k+__builtin_ctzll(v0);v0&=v0-1;
    while(ji+1<starts.size()&&starts[ji+1]<=offset)ji++;
    auto v=op(ji,B.limit[ji]-offset);
    int d=W[wd(v)].d;
    assert(d>0&&d+ans[s-1][gen(v)].t==t);
    dx.push_back(v);}
   }
   ans[s].push_back({t,count++,std::move(dx)});
  }
  fclose(f);
 }
 return ans;
}
int main(int argc,char**argv){
 assert(argc==8);
 threads=1;int m=atoi(argv[1]),r=atoi(argv[2]),lim=atoi(argv[3]),fil=atoi(argv[4]);
 int delta=atoi(argv[5]),shift=atoi(argv[6]);unsigned mask=strtoul(argv[7],nullptr,10);
 prep(lim+2);
 for(int d=0;d<=lim+1;d++){
  U i=start[d];
  for(int t=0;t<LIM;t++){
   while(i<start[d+1]&&2*W[i].a<=t)i++;
   upper[t][d]=i;
  }
 }
 n=m;
 auto X=readU("s"+to_string(m),fil,lim);
 n=r;
 auto Y=readU("s"+to_string(r),fil+shift,lim+delta-shift);
 Y.erase(Y.begin(),Y.begin()+shift);
 vector<Bits> prev;
 for(int s=0;s<=fil;s++){
   vector<Bits> next(Y[s].size());
   int lo=0;
   while(lo<Y[s].size()&&Y[s][lo].t<m+s+delta)lo++;
   for(int t=m+s;t<=lim+s+1;t++){
      auto &B=base[s][t];
      for(int g=0;g<X[s].size()&&X[s][g].t<=t;g++){
         int d=t-X[s][g].t;B.block(g,start[d],upper[t][d]);
      }
      if(!s){
         if(t==m)for(auto h=lo;h<Y[0].size()&&Y[0][h].t==m+delta;h++)
             if((mask>>Y[0][h].j)&1){next[h].alloc(B);next[h].flip(0);}
         continue;
      }
      int hi=lo;
      while(hi<Y[s].size()&&Y[s][hi].t==t+delta)hi++;
      if(lo==hi)continue;
      auto &C=base[s-1][t];Lift L;L.init(C.raw.size());
      int ix=0;
      for(U v:B.raw){
         auto &q=X[s][gen(v)];Pair pr;pr.p.alloc(B);pr.p.flip(ix++);
         pr.q=getbits(s-1,q.t,q.dx);opword(pr.q,wd(v),s-1,q.t);
         L.reduce(pr);if(pr.q.end)L.put(std::move(pr));
      }
      for(;lo<hi;lo++){
         auto &q=Y[s][lo];
         Pair pr;pr.p.alloc(B);pr.q.alloc(C);
         for(U v:q.dx){
            auto k=gen(v);Bits x=prev[k];if(!x.end)continue;
            int from=Y[s-1][k].t-delta;
            opword(x,wd(v),s-1,from);
            pr.q.end=max(pr.q.end,x.end);pr.q.plus(x);
         }
         L.reduce(pr);
         if(pr.q.end){cerr<<"error "<<s<<" "<<t<<" "<<pr.q.lead()<<endl;return 4;}
         for(U v:selected_terms(pr.p,B)){
            auto &a=X[s][gen(v)];
            if(!wd(v))cout<<t-s<<" "<<s<<" "<<a.j<<" "<<q.j<<"\n";
         }
         pr.p.compact();next[lo]=std::move(pr.p);
      }
   }
   assert(!s||lo==Y[s].size());
   if(s)for(int t=0;t<LIM;t++)base[s-1][t]=Basis{};
   prev=std::move(next);
 }
}
