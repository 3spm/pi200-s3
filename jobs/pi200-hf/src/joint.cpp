#include <cstring>
#include <climits>
#include <cmath>
#include <functional>
// A degree-by-degree minimal free resolution in unstable modules at 2.
// Terms are ordered by generator (recent first) then increasing Adem word.
// Each earlier pivot has a monomial prefix propagated for free when the
// leading words on both sides remain admissible. Otherwise reduce afresh.
#include <algorithm>
#include <string>
#include <array>
#include <vector>
#include <thread>
#include <atomic>
#include <chrono>
#ifdef __APPLE__
#include <dispatch/dispatch.h>
#endif
using Clock=std::chrono::steady_clock;
auto began=Clock::now();double stamp(){return std::chrono::duration<double>(Clock::now()-began).count();}
int threads=5;
template<class Fn> void run(int n,int chunk,const Fn &f){
 if(n<=chunk || threads==1){for(int k=0;k<n;k++)f(k);return;}
 std::atomic<int> cursor(0);
 auto calc=[&](){
   int j;
   while((j=cursor.fetch_add(chunk,std::memory_order_relaxed))<n)
    for(int i=j;i<n&&i<j+chunk;i++)f(i);
 };
#ifdef __APPLE__
 dispatch_apply_f(threads,DISPATCH_APPLY_AUTO,&calc,[](void* p,size_t){(*static_cast<decltype(calc)*>(p))();});
#else
 std::vector<std::thread> workers;
 for(int i=1;i<threads;i++)workers.emplace_back(calc);
 calc();for(auto &x:workers)x.join();
#endif
}
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <unordered_map>
#include <vector>
#include <utility>
#include <sys/resource.h>
using namespace std;
using U=uint32_t;
using V=vector<U>;
const int LIM=320;
const int MAXWORD=210;
const U MASK=(1u<<20)-1;
struct Word {int d,a,e;U tail;};
vector<Word> W;
U start[LIM+2],offsets[LIM+1][LIM+1];
int top,depth,n;
inline U op(int g,U w){return (U(g)<<20)|(w^MASK);}
inline int gen(U x){return x>>20;}
inline U wd(U x){return (x^MASK)&MASK;}
inline U cat(int a,U w){
 if(!a)return w;
 assert(a>=2*W[w].a);
 U id=offsets[a+W[w].d][a]+w-start[W[w].d];
 assert(id<W.size() && W[id].a==a && W[id].tail==w);
 return id;
}
void init(){
 W.push_back({0,0,0,0});
 for(int d=1;d<=top;d++){
  start[d]=W.size();if(d>MAXWORD)continue;
  for(int a=(d+1)/2;a<=d;a++){
   offsets[d][a]=W.size();
   for(U w=start[d-a];w<start[d-a+1]&&2*W[w].a<=a;w++)
    W.push_back({d,a,2*a-d,w});
  }
 }
 start[top+1]=W.size();
 assert(W.size()<=MASK);
 for(int d=0;d<=top;d++)assert(start[d+1]-start[d]<65535);
}
void parity(V &v){
 sort(v.begin(),v.end());
 int j=0;
 for(U x:v){if(j&&v[j-1]==x)--j;else v[j++]=x;}
 v.resize(j);
}
void add(V& x,const V& y,V&tmp){
 tmp.clear();tmp.resize(x.size()+y.size());
 tmp.resize(set_symmetric_difference(x.begin(),x.end(),y.begin(),y.end(),tmp.begin())-tmp.begin());
 x.swap(tmp);
}
vector<U> table[LIM+1];
static constexpr uint16_t STOP=65535;
vector<uint16_t> pool{STOP};
U upper[LIM+1][LIM+1];
uint64_t work=0,terms=0,critical=0,reductions=0;
U product(int a,U w){
 U &r=table[a][w];if(r!=~0u)return r;
 V out;int b=W[w].a;
 auto insert=[&](int j,U v){
    U z=product(j,v);
    while(pool[z]!=STOP)out.push_back(start[j+W[v].d]+pool[z++]);
 };
 if(a>=2*b)out.push_back(cat(a,w));
 else for(int j=max(0,a+b-top/2);j<=a/2;j++){
  if((a-2*j)&~(b-j-1))continue;
  U tail=W[w].tail;
  int c=a+b-j;
  if(!j)insert(c,tail);
  else{
    U z=product(j,tail);
    while(pool[z]!=STOP){U v=start[j+W[tail].d]+pool[z++];insert(c,v);}
  }
 }
 parity(out);
 if(out.empty())return r=0;
 assert(pool.size()+out.size()+1<~0u);
 r=pool.size();
 U base=start[a+W[w].d];
 for(U id:out){assert(id-base<STOP);pool.push_back(id-base);}
 pool.push_back(STOP);
 return r;
}
void build(){
 for(int a=1;a<=top/2;a++)table[a].assign(start[min(MAXWORD,top)-a+1],~0u);
 for(int d=0;d<=top;d++){
  U i=start[d];
  for(int t=0;t<=top;t++){
   while(i<start[d+1]&&2*W[i].a<=t)i++;
   upper[t][d]=i;
  }
 }
 for(int a=1;a<=top/2;a++)
   for(U i=0;i<table[a].size();i++)
      if(2*W[i].a<=top-a)product(a,i);
 fprintf(stderr,"pool %zu sec %.3f\n",pool.size(),stamp());
}
using L=uint64_t;
struct Rec{U id=0,im=0;};
struct Gen{
 int d;
 vector<vector<Rec>> rows;
 Gen(int k):d(k),rows(top-k+1){}
};
vector<Gen> gens[117];
struct Basis{
 vector<U> limit,raw;
 inline int idx(U x)const{return limit[gen(x)]-wd(x);}
 void block(int g,U from,U to){
  assert(g==(int)limit.size());
  limit.push_back(raw.size()+to-1);
  for(U w=to;w>from;w--)raw.push_back(op(g,w-1));
 }
};
Basis base[117][LIM+2];
inline Rec &lookup(int s,U x){
 U w=wd(x);int k=W[w].d;
 auto &a=gens[s][gen(x)].rows[k];assert((w-start[k])<a.size());
 return a[w-start[k]];
}
struct Bits{
 vector<L> a;
 int end=0;
 void alloc(const Basis &b){a.assign((b.raw.size()+63)/64,0);end=0;}
 inline void flip(int i){a[i/64]^=L(1)<<(i&63);end=max(end,i/64+1);}
 inline void trim(){while(end>0&&!a[end-1])--end;}
 inline int lead()const{return end?(end*64-1-__builtin_clzll(a[end-1])):-1;}
 inline void plus(const Bits &y){
  int m=y.end;
  L* __restrict__ u=a.data();const L* __restrict__ v=y.a.data();
  for(int j=0;j<m;j++)u[j]^=v[j];
  trim();
 }
 void compact(){a.resize(end);a.shrink_to_fit();}
};
struct Pair{int t=0;Bits p,q;};
vector<Pair> pairs(1);
inline void act(Bits& v,int a,int s,int t){
 auto &b=base[s][t];auto &c=base[s][t+a];Bits y;y.alloc(c);
 for(int i=0;i<v.end;i++){
  L m=v.a[i];
  while(m){
   U x=b.raw[i*64+__builtin_ctzll(m)];m&=m-1;
   auto w=wd(x);int g=gen(x);
   assert(w<table[a].size()&&table[a][w]!=~0u);
   auto *z=pool.data()+table[a][w];
   U origin=start[a+W[w].d],maxid=upper[t+a][a+W[w].d]-origin,lim=c.limit[g]-origin;
   while(*z<maxid)y.flip(lim-*z++);
  }
 }
 y.trim();v=std::move(y);
}
U keep(Pair v){
 terms+=v.p.end+v.q.end;
 v.p.compact();v.q.compact();
 pairs.push_back(std::move(v));
 return pairs.size()-1;
}
Pair expand(int s,int t,U lead,U id){
 const auto &a=pairs[id];
 Pair ans=a;
 U w=wd(lead);
 int js[12],l=0;
 while(t>a.t){
  assert(w);js[l++]=W[w].a;t-=W[w].a;w=W[w].tail;
 }
 assert(t==a.t && op(gen(lead),w)==base[s][t].raw[a.p.lead()]);
 while(l){
  int j=js[--l];
  act(ans.p,j,s,t);if(ans.q.end)act(ans.q,j,s-1,t);
  t+=j;
 }
 assert(base[s][t].raw[ans.p.lead()]==lead);
 return ans;
}
struct Pv{int lead=-1,mat=0;};

FILE *input,*output,*genlog,*binlog;
int offset;
string stem(int j){return "stage"+to_string(j)+".bin";}
template<class T> void save(T v){auto n=fwrite(&v,sizeof(v),1,output);assert(n==1);}
template<class T> T load(){T x;auto n=fread(&x,sizeof(x),1,input);assert(n==1);return x;}
void ensure(bool test){if(!test)abort();}
#include <set>
#include <iostream>
#include <fstream>
struct Entry{
 int t,j; V dx;
};
using Resolution=vector<vector<Entry>>;

 int Pmax,dimU; set<int>want;
void opword(Bits& p,U w,int s,int t){
 if(!w||!p.end)return;
 U a[12];int z=0;
 while(w){a[z++]=W[w].a;w=W[w].tail;}
 while(z){int b=a[--z];if(b>t){p.end=0;return;}act(p,b,s,t);t+=b;}
}
Resolution readU(string path,int depth,int cutoff,int firstStage,int source){
 Resolution ans(depth+1);
 if(firstStage==0)ans[0].push_back({source,0,{}});
 if(firstStage>0){
  ifstream file(path+"/rows0-11.txt");
  assert(file);int u,t,n,k,d,l,z,dash;
  while(file>>u>>t>>n>>k>>d>>l>>z>>dash)if(u==firstStage&&t-u<=cutoff)
   for(int i=0;i<n;i++)ans[u].push_back({t,i,{}});
  assert(!ans[firstStage].empty());
 }
 for(int s=firstStage+1;s<=depth;s++){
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
        assert(d>=0&&d<=MAXWORD);
        U lo=start[d],hi=start[d+1];
        while(lo<hi){U m=(lo+hi)/2;if(2*W[m].a<=t)lo=m+1;else hi=m;}
        starts.push_back(count0);B.limit.push_back(count0+lo-1);count0+=lo-start[d];
      }
   }
   Bits x;x.end=k[3];x.a.resize(x.end);assert(fread(x.a.data(),8,x.end,f)==x.end);
   assert(x.lead()<(int)count0&&x.a.back()!=0);
   V dx;
   // Retain all terms that could contribute in this range of the right factor.
   int ji=0;
   for(int k=0;k<x.end;k++){L v0=x.a[k];while(v0){
    int offset=64*k+__builtin_ctzll(v0);v0&=v0-1;
    while(ji+1<starts.size()&&starts[ji+1]<=offset)ji++;
    auto v=op(ji,B.limit[ji]-offset);
    int d=W[wd(v)].d;
    assert(d>0&&d+ans[s-1][gen(v)].t==t);
    if(d<=Pmax+1&&ans[s-1][gen(v)].t>=*want.begin()+s-1)dx.push_back(v);}
   }
   ans[s].push_back({t,count++,std::move(dx)});
  }
  fclose(f);
 }
 return ans;
}
struct Instance {
 Resolution X;int source;string filename;
 int shift=0,delta=0,component=0;
 vector<Bits> prevlift,lift;
 FILE*prod; string code;
 void save_lifts(int s){
    auto dest=code+to_string(s)+".op";
    ofstream fp(dest+".part",ios::binary);assert(fp);
    auto& G=X[s+shift];
    for(int i=0;i<G.size();i++){
        auto&g=G[i];int t=g.t-shift-delta;auto& r=lift[i];
        V terms;
        if(t>=n&&t-s<=offset){
            auto& raw=base[s][t].raw;
            for(int j=0;j<r.end;j++){
                L x=r.a[j];while(x){terms.push_back(raw.at(64*j+__builtin_ctzll(x)));x&=x-1;}
            }
        }
        U rec[4]={U(g.t),U(g.j),U(i),U(terms.size())};
        fp.write((char*)rec,16);if(terms.size())fp.write((char*)terms.data(),terms.size()*4);
    }
    fp.close();assert(fp);ensure(rename((dest+".part").c_str(),dest.c_str())==0);
 }
 void resume_lifts(int s){
    if(!s||!prevlift.empty())return;
    prevlift.resize(X[s+shift-1].size());
    ifstream fp(code+to_string(s-1)+".op",ios::binary);assert(fp);
    for(int i=0;i<prevlift.size();i++){
        auto&g=X[s+shift-1][i];int t=g.t-shift-delta;
        U rec[4];fp.read((char*)rec,16);assert(fp&&rec[0]==g.t&&rec[1]==g.j&&rec[2]==i);
        if(rec[3]){
            auto &b=base[s-1][t];auto &r=prevlift[i];r.alloc(b);
            for(int j=0;j<rec[3];j++){U x;fp.read((char*)&x,4);assert(fp);int u=b.idx(x);assert(b.raw.at(u)==x);r.flip(u);}
            r.compact();
        }
    }
    assert(fp.peek()==EOF);
 }

 void start(int s){
 prevlift=std::move(lift);
 lift.clear();lift.resize(X[shift+s].size());
}
void calculate(int s,int t,const vector<Pv>& piv){
 auto &B=base[s][t];auto &G=X[s+shift];
 for(int i=0;i<G.size();i++){
  auto &g=G[i];
  if(g.t!=t+shift+delta)continue;
  Bits image;image.alloc(B);
  if(!s){
   if(t!=n||g.j!=component)continue;
   assert(B.raw.size()==1);image.flip(0);
  } else {
   Bits q;q.alloc(base[s-1][t]);
   for(U a:g.dx){
    int h=gen(a);
    auto &r=prevlift.at(h);if(!r.end)continue;
    int u=X[s-1+shift][h].t-shift-delta;
    assert(u+W[wd(a)].d==t);
    Bits y=r;opword(y,wd(a),s-1,u);
    q.end=max(q.end,y.end);q.plus(y);
   }
   while(q.end){
    int y=q.lead();int ix=piv.at(y).lead;
    if(ix<0){cerr<<"not a cycle t="<<t<<" s="<<s<<" col="<<i<<" y="<<y<<endl;abort();}
    U x=B.raw.at(ix);
    auto z=expand(s,t,x,lookup(s,x).id);
    assert(z.q.lead()==y);
    q.plus(z.q);image.end=max(image.end,z.p.end);image.plus(z.p);
   }
  }
  int j=0;
  for(int k=0;k<gens[s].size();k++)if(gens[s][k].d==t){
   int b=B.idx(op(k,0));assert(B.raw[b]==op(k,0));
   if((image.a.at(b/64)>>(b&63))&1)fprintf(prod,"%d %d %d %d\n",t-s,s,j,g.j);
   j++;
  }
  image.compact();lift[i]=std::move(image);
 }
 fflush(prod);
}
};
vector<Instance> probes;
void initialize_products(){
 int src,delta,shift,component;string path,name;
 while(cin>>name>>src>>delta>>shift>>component>>path){
  probes.emplace_back();auto &p=probes.back();
  p.delta=delta;p.shift=shift;p.component=component;
  p.code=name; p.prod=fopen((name+"-units.txt").c_str(),"w");assert(p.prod);
  want.clear();want.insert(n+delta);Pmax=210;
  p.filename=path;p.source=src;
 }
}
void initialize_stage(int s){for(auto &p:probes){
  want.clear();want.insert(n+p.delta);Pmax=210;
  if(p.source>=61&&s==5){
   for(int i=0;i<=120;i++){
    if(ifstream(p.filename+"/stage5.bin").good())break;
    assert(i!=120);
    this_thread::sleep_for(chrono::seconds(1));
   }
  }
  p.X=readU(p.filename,p.shift+s,204,0,p.source);
  p.start(s);
}}
void lift_column(int s,int t,const vector<Pv>& piv){for(auto &p:probes)p.calculate(s,t,piv);}


int solve(int s,int t){
 auto &F=gens[s];auto &B=base[s][t];auto &C=base[s?s-1:0][t];
 vector<U> nulls,jobs;
 int size=0,rank=0;
 vector<Pv> piv(C.raw.size());
 for(int g=0;g<(int)F.size();g++){
  auto &f=F[g];int k=t-f.d;assert(k>0&&k<=MAXWORD);
  U last=start[k];while(last<start[k+1]&&W[last].e<=f.d)++last;
  auto &tab=f.rows[k];tab.resize(last-start[k]);size+=tab.size();B.block(g,start[k],last);
  for(U w=start[k];w<last;w++){
   U x=op(g,w);auto &r=tab[w-start[k]];auto &z=W[w];
   Rec u=lookup(s,op(g,z.tail));assert(u.id);
   r.id=u.id;
   if(!u.im){nulls.push_back(x);continue;}
   if(z.a>=2*W[wd(u.im)].a){
    U v=cat(z.a,wd(u.im));
    if(W[v].e<=gens[s-1][gen(u.im)].d){
     r.im=op(gen(u.im),v);
     auto &e=piv[C.idx(r.im)];assert(e.lead<0);e.lead=B.idx(x);rank++;continue;
    }
   }
   jobs.push_back(x);
  }
 }
 critical+=jobs.size();double tic=stamp();reductions=0;double mult=0,panel=0,pre=0;
 if(jobs.size()<120||B.raw.size()<3000){
 vector<Pair> temp(1);
 sort(jobs.begin(),jobs.end());
 for(U x:jobs){
  Pair v=expand(s,t,x,lookup(s,x).id);v.t=t;
  while(v.q.end){
   int y=v.q.lead();auto &slot=piv[y];int a=v.p.lead();
   if(slot.lead<0){
    slot={a,(int)temp.size()};temp.push_back(std::move(v));rank++;goto done;
   }
   if(!slot.mat){
    slot.mat=temp.size();U l=B.raw[slot.lead];
    temp.push_back(expand(s,t,l,lookup(s,l).id));
    assert(temp.back().q.lead()==y);
   }
   auto &r=temp[slot.mat];
   if(slot.lead>a){swap(r,v);slot.lead=a;v.t=t;}
   assert(r.p.lead()<v.p.lead()&&r.q.lead()==v.q.lead());
   v.q.plus(r.q);v.p.plus(r.p);reductions++;
  }
  {U a=B.raw[v.p.lead()];nulls.push_back(a);lookup(s,a)={keep(std::move(v)),0};}
  done:;
 }
 for(int j=0;j<(int)piv.size();j++)if(piv[j].mat){
  auto &z=piv[j];auto &pr=temp[z.mat];auto &rec=lookup(s,B.raw[z.lead]);U y=C.raw[j];
  if(rec.im!=y||pr.t==t){
   assert(pr.p.lead()==z.lead&&pr.q.lead()==j);
   pr.t=t;rec={keep(std::move(pr)),y};
  }
 }

 } else {
 struct Task{
    Pair pr;
    vector<Task*> stack;
    Task *link=nullptr;
    int a=-1,col=-1;bool orig=false;
    void flush(int lo){
       for(auto r:stack){
         pr.p.plus(r->pr.p);
         L* __restrict__ u=pr.q.a.data();
         const L* __restrict__ v=r->pr.q.a.data();
         for(int j=0;j<lo;j++)u[j]^=v[j];
       }
       stack.clear();
    }
 };
 vector<Task> init(jobs.size());
 vector<Task*> live,empty;
 run(jobs.size(),12,[&](int k){
    auto &r=init[k];U x=jobs[k];r.pr=expand(s,t,x,lookup(s,x).id);
    r.a=r.pr.p.lead();
 });
 for(auto &r:init)live.push_back(&r);
 auto finish=[&](Task &r){
    assert(!r.pr.q.end && r.pr.p.lead()==r.a);
    U a=B.raw[r.a];nulls.push_back(a);r.pr.t=t;
    lookup(s,a)={keep(std::move(r.pr)),0};
 };
 constexpr int STEP=768;
 int high=-1;
 for(auto r:live)high=max(high,r->pr.q.lead());
 vector<Task*> slots(STEP),losers;
 vector<Task> inher(STEP);
 for(int begin=high/STEP*STEP;begin>=0;begin-=STEP){
    int hi=min(begin+STEP,(int)piv.size()),lo=begin/64;
    if(hi<=begin)continue;
    fill(slots.begin(),slots.end(),nullptr);
    int highest=begin-1;
    auto queue=[&](Task *r){
      int y=r->pr.q.lead();
      if(y<begin)return;
      assert(y<hi);
      r->link=slots[y-begin];slots[y-begin]=r;highest=max(highest,y);
    };
    for(auto r:live)queue(r);
    if(highest<begin)continue;
    double s1=stamp();run(highest+1-begin,12,[&](int index){
       int y=begin+index;auto &r=inher[index];r.orig=true;
       r.a=piv[y].lead;if(r.a<0)return;
       auto l=B.raw[r.a];r.pr=expand(s,t,l,lookup(s,l).id);
       assert(r.pr.q.lead()==y);
    });
    pre+=stamp()-s1;s1=stamp();losers.clear();
    for(int y=highest;y>=begin;y--){
       auto label=slots[y-begin];if(!label)continue;
       auto &u=inher[y-begin];Task *win=nullptr;
       if(u.a>=0){u.link=label;label=&u;}else rank++;
       for(auto r=label;r;r=r->link)if(!win||win->a>r->a)win=r;
       win->flush(lo);
       assert(win->pr.p.lead()==win->a && win->pr.q.lead()==y);
       for(auto r=label;r;){
          auto next=r->link;
          if(r!=win){
             assert(r->a>win->a);
             auto &v=r->pr.q;auto &hp=win->pr.q;
             for(int k=lo;k<hp.end;k++)v.a[k]^=hp.a[k];
             while(v.end>lo&&!v.a[v.end-1])--v.end;
             r->stack.push_back(win);reductions++;
             if(v.end>lo)queue(r);else losers.push_back(r);
          }
          r=next;
       }
       piv[y].lead=win->a;
       slots[y-begin]=win;
    }
    // Each losing row must add a set of winners. Code groups of 6 adjacent
// winners by a 6-bit mask, build tables of their sums in cache-sized
// stripes, and apply those tables to all losers. Only the lower q bits
// are pending. The p-part may include zero padding past its leading bit.
panel+=stamp()-s1;s1=stamp();int wcount=0;size_t entries=0;
for(auto r:losers) entries+=r->stack.size();
if(losers.size()<425 || entries<losers.size()*14 || size<12000){
 run(losers.size(),6,[&](int j){Task &r=*losers[j];r.flush(lo);r.pr.q.trim();});
} else {
 constexpr int K=6,N=1<<K,STRIPE=32;
 vector<Task*> wins;
 for(int y=highest;y>=begin;y--){
  auto r=slots[y-begin];
  if(r){r->col=wcount++;wins.push_back(r);}
 }
 // Sorting by p lead allows all groups of winners with low p degree
 // to be skipped for every stripe past their lead.
 sort(wins.begin(),wins.end(),[](Task *x,Task *y){return x->a>y->a;});
 for(int j=0;j<wcount;j++)wins[j]->col=j;
 int groups=(wcount+K-1)/K;
 vector<unsigned char> code(size_t(groups)*losers.size());
 int pmax=0;
 for(int j=0;j<(int)losers.size();j++){
   Task *r=losers[j];
   pmax=max(pmax,r->pr.p.end);
   auto c=code.data()+size_t(groups)*j;
   for(auto z:r->stack){
     int k=z->col;
     assert(wins[k]==z && z->a<r->a);
     c[k/K]|=1u<<(k%K);
   }
   r->stack.clear();
 }
 int pl=(pmax+STRIPE-1)/STRIPE;
 int np=pl+(lo+STRIPE-1)/STRIPE;
 run(np,1,[&](int id){
    using Strip=array<L,STRIPE>;
    bool pp=id<pl;
    int j=STRIPE*(pp?id:id-pl);
    int lim=min(STRIPE,(pp?pmax:lo)-j);
    int gmax=groups;
    if(pp)while(gmax&&wins[(gmax-1)*K]->pr.p.end<=j)--gmax;
    if(!gmax)return;
    static thread_local vector<Strip> sums;
    if((int)sums.size()<gmax*N)sums.resize(gmax*N);
    for(int g=0;g<gmax;g++){
       auto tbl=sums.data()+g*N;
       tbl[0].fill(0);
       for(int h=0;h<K&&g*K+h<wcount;h++){
          int m=1<<h;
          auto &z=wins[g*K+h]->pr;
          const auto &data=pp?z.p.a:z.q.a;
          assert(j+lim<=(int)data.size());
          auto a=data.data()+j;
          for(int b=0;b<m;b++){
           for(int c=0;c<lim;c++)tbl[b+m][c]=tbl[b][c]^a[c];
          }
       }
    }
    auto c=code.data();
    for(auto r:losers){
       if(pp&&r->pr.p.end<=j){c+=groups;continue;}
       auto &data=pp?r->pr.p.a:r->pr.q.a;
       assert(j+lim<=(int)data.size());
       auto a=data.data()+j;
       Strip buf;
       for(int b=0;b<lim;b++)buf[b]=a[b];
       int g=0;
       if(lim==STRIPE){
         for(;g+1<gmax;g+=2){
           auto &u=sums[g*N+c[g]],&v=sums[(g+1)*N+c[g+1]];
           for(int b=0;b<STRIPE;b++)buf[b]^=u[b]^v[b];
         }
       }
       for(;g<gmax;g++){
         auto &u=sums[g*N+c[g]];
         for(int b=0;b<lim;b++)buf[b]^=u[b];
       }
       for(int b=0;b<lim;b++)a[b]=buf[b];
       c+=groups;
    }
 });
 for(auto r:losers)r->pr.q.trim();
}

    mult+=stamp()-s1;int avail=0;
    for(int y=begin;y<=highest;y++){
       auto r=slots[y-begin];if(!r||r==&inher[y-begin])continue;
       auto &pr=r->pr;pr.t=t;
       lookup(s,B.raw[r->a])={keep(std::move(pr)),C.raw[y]};r->a=-1;
    }
    empty.clear();
    for(auto r:live){
       if(r->a<0){empty.push_back(r);continue;}
       if(!r->pr.q.end){finish(*r);r->a=-1;empty.push_back(r);continue;}
       live[avail++]=r;
    }
    live.resize(avail);
    for(auto r:losers)if(r->orig){
       if(!r->pr.q.end){finish(*r);continue;}
       assert(!empty.empty());auto dest=empty.back();empty.pop_back();
       dest->pr=std::move(r->pr);dest->a=r->a;live.push_back(dest);
    }
 }
 for(auto r:live)finish(*r);
 }
 assert(size==rank+(int)nulls.size());
 int added=0,prior=0;
 if(s==0&&t==n){
    B.block(0,0,1);Pair v;v.p.alloc(B);v.p.flip(0);v.t=t;
    F.emplace_back(t);F.back().rows[0].push_back({keep(std::move(v)),0});added=1;
 }
 if(s&&t<=s+offset){
    assert(load<int>()==t);
    prior=load<int>();int num=load<int>();
    for(int k=0;k<num;k++){
       U y=load<U>();int len=load<int>();
       int iy=C.idx(y);
       if(piv[iy].lead>=0){ensure(fseek(input,len*8L,SEEK_CUR)==0);continue;}
       Bits q;q.a.resize(len);q.end=len;
       ensure(fread(q.a.data(),8,len,input)==size_t(len));assert(q.lead()==iy);
       assert(W[wd(y)].d>0&&F.size()<4095);
       fprintf(genlog,"%d %d %zu",s,t,F.size());
       for(int i=0;i<q.end;i++){
          L v=q.a[i];while(v){
            U x=C.raw[64*i+__builtin_ctzll(v)];v&=v-1;
            auto &w=W[wd(x)];
            assert(w.a>0);
            if(!w.tail)fprintf(genlog," %u/%d",gen(x),w.a);
          }
       }
       fprintf(genlog,"\n");
       int head[4]={s,t,int(F.size()),q.end};
       ensure(fwrite(head,4,4,binlog)==4);
       ensure(fwrite(q.a.data(),8,q.end,binlog)==size_t(q.end));
       B.block(F.size(),0,1);piv[iy].lead=B.raw.size()-1;Pair v;v.p.alloc(B);v.p.flip(B.raw.size()-1);v.q=std::move(q);v.t=t;
       F.emplace_back(t);F.back().rows[0].push_back({keep(std::move(v)),y});added++;
    }
    assert(prior==rank+added);
 }
 if(!s)for(U x:nulls)if(W[wd(x)].tail==0){
   auto &r=lookup(0,x);auto v=expand(0,t,x,r.id);v.t=t;r.id=keep(std::move(v));
 }
 if(t<=s+offset)lift_column(s,t,piv);
 vector<U> fresh;
 for(U x:nulls)if(pairs[lookup(s,x).id].t==t)fresh.push_back(x);
 save(t);save(int(nulls.size()));save(int(fresh.size()));
 for(U x:fresh){
   auto &v=pairs[lookup(s,x).id].p;
   save(x);save(v.end);ensure(fwrite(v.a.data(),8,v.end,output)==size_t(v.end));
 }
 for(U x:B.raw){
   if(t+2*W[wd(x)].a>s+offset+1){
     auto &r=lookup(s,x);
     if(pairs[r.id].t==t)pairs[r.id]=Pair{};
   }
 }
 if(t>=135&&t%5==0||t>=s+offset-1)fprintf(stderr,"bench %d %d %.3f %d %zu %zu %llu prep %.3f panel %.3f mult %.3f\n",s,t,stamp()-tic,size,fresh.size(),jobs.size(),reductions,pre,panel,mult);
 printf("%d %d %d %d %d %d %zu %zu\n",s,t,t<=s+offset?added:-1,prior,rank,size,nulls.size(),fresh.size());
 fflush(stdout);fflush(genlog);fflush(binlog);
 return added;
}
int main(int argc,char**argv){
 #ifdef NDEBUG
 #error Compile with assertions enabled
 #endif
 assert(argc==5);n=3;
 offset=atoi(argv[1]);depth=atoi(argv[2]);threads=atoi(argv[3]);int startstage=atoi(argv[4]);
 top=offset+depth+1;assert(offset<=210&&depth<=115&&top<=LIM);
 init();build();initialize_products();
 for(int s=startstage;s<=depth;s++){
   if(s){
     input=fopen(stem(s-1).c_str(),"rb");assert(input);
     ensure(fseek(input,-4,SEEK_END)==0);
     int count=load<int>();
     ensure(fseek(input,-4L-4L*count,SEEK_END)==0);
     for(int g=0;g<count;g++){
       auto d=load<int>();gens[s-1].emplace_back(d);
       for(int t=d;t<=s+offset+1;t++){
         assert(t-d<=MAXWORD);base[s-1][t].block(g,start[t-d],upper[t][t-d]);
       }
     }
     rewind(input);
   }
   initialize_stage(s);for(auto&p:probes)p.resume_lifts(s);
   genlog=fopen(("sq"+to_string(s)+".txt").c_str(),"w");assert(genlog);
   binlog=fopen(("dg"+to_string(s)+".bin").c_str(),"wb");assert(binlog);
   output=fopen((stem(s)+".partial").c_str(),"wb");assert(output);
   for(int t=n;t<=s+offset+1;t++){
      int a=solve(s,t);
      if(t==s+offset||t==s+offset+1||(s>=8&&t>=160&&!(t%10))){
        rusage r;getrusage(RUSAGE_SELF,&r);
        fprintf(stderr,"s=%d t=%d add=%d elapsed=%.2f peakMB=%ld outMB=%ld\n",s,t,a,stamp(),
#ifdef __APPLE__
        r.ru_maxrss/1048576,
#else
        r.ru_maxrss/1024,
#endif
        ftell(output)/1048576);
      }
   }
   for(auto&p:probes)p.save_lifts(s);
   for(auto &g:gens[s])save(g.d);
   save(int(gens[s].size()));
   ensure(fclose(output)==0);ensure(fclose(genlog)==0);ensure(fclose(binlog)==0);
   ensure(rename((stem(s)+".partial").c_str(),stem(s).c_str())==0);
   if(s)fclose(input);
   for(int h=max(0,s-1);h<=s;h++){
      for(int t=n;t<=top;t++)base[h][t]=Basis{};
      gens[h].clear();
   }
   pairs.clear();pairs.resize(1);
 }
 return 0;
}
