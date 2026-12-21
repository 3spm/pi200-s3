#include "base3.cc"
struct Gen{int t;V dx,extra;};
using GP=vector<Gen>;
struct Model{
 FILE*out=nullptr,*src=nullptr;
 int ar,lo,hi,start;
 Quot A[220],N[220];
 GP f[12];Lin P[12][220];
 long ncall=0,nsum=0;bool verify=true;
 Model(int i,int l,int h):ar(i),lo(l),hi(h),start(l*((1<<i)-1)){};
 void activate(){k=ar;low=lo;high=hi;}
 void setup(){
  activate();
  Profile Q=mono({8,12,14,15,31,63,127});
  Profile M=mono({8,12,14});if(ar==4)for(int j=219;j>=15;j--)M[j]+=M[j-15];
  for(int i=0;i<=lim-start;i++){
   A[i].prepare(i,0,false,Q[i]);N[i+start].prepare(i+start,start,true,M[i]);
   clear();
  }
  cerr<<"setup "<<ar<<" "<<lo<<" "<<hi<<" "<<sec()<<" "<<mem()<<endl;
 }
 struct PV{
  vector<unsigned> sp;vector<W> bits;
  void append(vector<W>&res)const{
   if(bits.empty())for(unsigned i:sp)res[i>>6]^=W(1)<<(i&63);
   else for(int j=0;j<bits.size();j++)res[j]^=bits[j];
  }
 };
 struct Bucket{
  long bytes=0;
  int size=0;
  vector<int> offset;
  unordered_map<W,PV> cache;
  vector<W> scratch;
 };
 Bucket buckets[12][220];
 long smemo=0,queries=0,hits=0,termsall=0,termsl=0;
 void clearbucket(int s,int t){
  if(t<0)return;
  auto&b=buckets[s][t];smemo-=b.bytes;b=Bucket();
 }
 void prune(int now){
  if(now>=24)for(int q=0;q<12;q++){
   clearbucket(q,now-24);P[q][now-24]=Lin();
  }
  for(int t=now-23;t<=now&&smemo>(180<<20);t++)
   if(t>=0)for(int q=0;q<12;q++)clearbucket(q,t);
 }
 V dx(int s,const V&v,int t=-1){
  if(t<0){
   V z;for(W x:v){auto a=act(x&mask,f[s].at(id(x)).dx,!s);z.insert(z.end(),a.begin(),a.end());termsall+=a.size();}
   return par(std::move(z));
  }
  if(v.empty())return {};
  auto&b=buckets[s][t];
  if(b.offset.empty()){
   if(!s){b.offset.push_back(0);b.size=N[t].all.size();}
   else for(auto&g:f[s-1]){
    if(g.t>t)break;b.offset.push_back(b.size);b.size+=A[t-g.t].all.size();
   }
   b.scratch.resize((b.size+63)/64);
  }
  auto&Y=b.scratch;
  for(W x:v){
   queries++;
   auto it=b.cache.find(x);
   if(it==b.cache.end()){
    auto&d=f[s][id(x)].dx;
    auto y=act(x&mask,d,!s);
    termsall+=y.size();termsl+=y.size();
    bool dense=4*y.size()>8*Y.size();
    auto [j,fresh]=b.cache.emplace(x,PV());auto&o=j->second;
    if(dense)o.bits.resize(Y.size());else o.sp.reserve(y.size());
    for(W u:y){
     int g=id(u);
     auto&Z=s?A[t-f[s-1][g].t]:N[t];
     int r=b.offset[g]+Z.expr.idx.at(u&mask);
     if(dense)o.bits[r>>6]^=W(1)<<(r&63);else o.sp.push_back(r);
    }
    long n=80+o.bits.size()*8+o.sp.size()*4;b.bytes+=n;smemo+=n;
    it=j;
   }else hits++;
   it->second.append(Y);
  }
  V out;int g=0;
  for(int i=0;i<Y.size();i++){
   for(W x=Y[i];x;x&=x-1){
    int r=64*i+__builtin_ctzll(x);
    while(g+1<b.offset.size()&&b.offset[g+1]<=r)g++;
    auto&Z=s?A[t-f[s-1][g].t]:N[t];
    out.push_back(term(g,Z.all[r-b.offset[g]]));
   }
   Y[i]=0;
  }
  return out;
 }
 V proj(int s,int t,const V&x,V *spec=nullptr){
  if(x.empty())return {};
  if(!s)return N[t].expr.reduce(x,spec);
  V out;
  for(int j=0;j<x.size();){
   int g=id(x[j]),u=t-f[s-1].at(g).t;V z;
   for(;j<x.size()&&id(x[j])==g;j++)z.push_back(x[j]&mask);
   auto q=A[u].expr.reduce(std::move(z),spec);
   for(W w:q)out.push_back(term(g,w));
  }
  return out;
 }

 V lift(int s,int t,const V&z){
  if(z.empty())return {};
  vector<map<W,V>> queue(33);
  queue[0][0]=z; V out;
  for(int d=0;d<queue.size();d++)for(auto&it:queue[d]){
   V x=par(std::move(it.second));if(x.empty())continue;
   assert(d<=23);
   W b=it.first;
   ncall++;nsum+=x.size();
   V p;
   auto r=P[s][t-d].reduce(proj(s,t-d,x),&p);assert(r.empty());
   V y=act(b,p,false);out.insert(out.end(),y.begin(),y.end());
   V dif=std::move(x);xo(dif,dx(s,p,t-d));xo(dif,r);
   if(dif.empty())continue;
   array<V,9> a;
   for(int j=0;j<dif.size();){
    int g=id(dif[j]);V x,u;
    for(;j<dif.size()&&id(dif[j])==g;j++)x.push_back(dif[j]&mask);
    auto q=(s?A[t-d-f[s-1].at(g).t]:N[t-d]).expr.reduce(std::move(x),&u);
    assert(q.empty());
    for(W w:u)a[id(w)].push_back(term(g,w&mask));
   }
   for(int i=1;i<=4;i*=2)if(!a[i].empty()){
    auto y=act(b,{W(i)},false);
    for(W w:y){
     auto&target=queue[d+i][w];
     target.insert(target.end(),a[i].begin(),a[i].end());
    }
   }
  }
  return par(std::move(out));
 }
 struct Bits{
  W a[4]={};
  void plus(const Bits&b){for(int i=0;i<4;i++)a[i]^=b.a[i];}
  void flip(int i){assert(i<256);a[i>>6]^=W(1)<<(i&63);}
 };
 vector<vector<Bits>> rightOps[220];
 vector<vector<char>> ready[220];
 const Bits&single(int t,int i,int d){
  assert(d&&t+d<=lim-start);
  if(rightOps[t].empty()){
   rightOps[t].resize(A[t].reps.size());ready[t].resize(A[t].reps.size());
   for(int x=0;x<A[t].reps.size();x++){
    rightOps[t][x].resize(lim-start-t+1);ready[t][x].resize(lim-start-t+1);
   }
  }
  auto&o=rightOps[t][i][d];
  if(!ready[t][i][d]){
   auto&z=A[t+d];
   auto x=z.expr.reduce(act(A[t].reps[i],{W(d)},false));
   for(W v:x){
    int j=lower_bound(z.reps.begin(),z.reps.end(),v)-z.reps.begin();
    assert(j<z.reps.size()&&z.reps[j]==v);o.flip(j);
   }
   ready[t][i][d]=1;
  }
  return o;
 }
 Bits product(int t,int i,W v){
  if(!v){Bits b;b.flip(i);return b;}
  Bits x=single(t,i,v&255);t+=v&255;v>>=8;
  while(v){
   int d=v&255;v>>=8;
   if(!(x.a[0]|x.a[1]|x.a[2]|x.a[3]))return x;
   Bits y;
   for(int j=0;j<4;j++)for(W b=x.a[j];b;b&=b-1)y.plus(single(t,64*j+__builtin_ctzll(b),d));
   x=y;t+=d;
  }
  return x;
 }
 V projectProduct(int s,int t,int g,int r){
  auto&z=f[s][g];
  int d=t-z.t;
  V out;
  for(int j=0;j<z.dx.size();){
   int v=id(z.dx[j]);int u=t-f[s-1][v].t;Bits b;
   for(;j<z.dx.size()&&id(z.dx[j])==v;j++)b.plus(product(d,r,z.dx[j]&mask));
   for(int l=0;l<4;l++)for(W x=b.a[l];x;x&=x-1)out.push_back(term(v,A[u].reps.at(l*64+__builtin_ctzll(x))));
  }
  return out;
 }
 void reload(const char*path,int upto){
  FILE*fp=fopen(path,"rb");assert(fp);int a[4];
  while(fread(a,4,4,fp)==4&&a[1]<=upto){
   int s=a[0],t=a[1];assert(a[2]==f[s].size());
   V y(a[3]);assert(fread(y.data(),sizeof(W),y.size(),fp)==y.size());
   if(out){
    assert(fwrite(a,4,4,out)==4);assert(fwrite(y.data(),sizeof(W),y.size(),out)==y.size());
   }
   f[s].push_back({t,std::move(y),{}});
  }
  fclose(fp);
  for(int t=max(start,upto-22);t<=upto;t++){
   for(int s=0;s<=depth;s++){
    auto&g=f[s];auto&table=P[s][t];
    for(int j=0;j<g.size()&&g[j].t<=t;j++){
     int d=t-g[j].t;
     for(int r=0;r<A[d].reps.size();r++){
      W w=A[d].reps[r];
      V p={term(j,w)};
      auto y=d?(s?projectProduct(s,t,j,r):proj(s,t,dx(s,p))):proj(s,t,g[j].dx);
      table.add(std::move(y),p);
     }
    }
   }
   clear();
  }
  cerr<<"resumed "<<upto<<" elapsed "<<sec()<<" peak "<<mem()<<endl;
 }
 int ranks[12][220]={};
 void step(int t,int maxs){
  activate();
  vector<V> cand;
  for(W v:N[t].reps)cand.push_back({v});
  for(int s=0;s<=maxs;s++){
   if(start+8*s>t)break;
   vector<V> fresh;auto &g=f[s];auto &table=P[s][t];
   int terms=0;
   for(int j=0;j<g.size();j++){
    int d=t-g[j].t;assert(d>0);
    for(int r=0;r<A[d].reps.size();r++){
     W w=A[d].reps[r];
     V p={term(j,w)};
     auto y=s?projectProduct(s,t,j,r):proj(s,t,dx(s,p));
     if(s&&(t<90||terms%503==0))assert(y==proj(s,t,dx(s,p)));terms++;
     if(!table.add(std::move(y),p))fresh.push_back(std::move(p));
    }
   }
   int need=int(cand.size())-int(table.piv.size());
   assert(need>=0);ranks[s][t]=need;
   if(need>0&&t<=lim-8){
    int gen=0;
    for(auto&x:cand){
     V basis={term(g.size(),0)};
     if(!table.add(x,basis))continue;
     V a=x;
     if(s){
      auto d=dx(s-1,a);
      assert(proj(s-1,t,d).empty());
      xo(a,lift(s-1,t,d));
      if(verify){assert(proj(s,t,a)==x);if(t<=105)assert(dx(s-1,a).empty());}
      for(W w:a)assert((w&mask)!=0);
     }
     g.push_back({t,std::move(a),{}});
     if(++gen==need)break;
    }
    assert(gen==need);
   }
   cand.swap(fresh);prune(t);
   if(t<=lim-8&&need&&(out||src)){
    for(int i=g.size()-need;i<g.size();i++){
     auto&v=g[i].dx;
     int a[4]={s,t,i,(int)v.size()};
     if(out){assert(fwrite(a,4,4,out)==4);assert(fwrite(v.data(),sizeof(W),v.size(),out)==v.size());}
     if(src){int z[4];assert(fread(z,4,4,src)==4);for(int j=0;j<4;j++)assert(z[j]==a[j]);V q(v.size());assert(fread(q.data(),sizeof(W),q.size(),src)==q.size());assert(q==v);}
    }
   }
   if(need||t>=lim-8)cout<<ar<<" "<<s<<" "<<t<<" "<<need<<" "<<terms<<" "<<int(cand.size())<<" "<<g.size()<<" "<<ncall<<" "<<nsum<<" "<<hits<<" "<<queries<<" "<<smemo<<" "<<termsall<<" "<<termsl<<" "<<sec()<<" "<<mem()<<endl;
  }
 }
};
}
#ifndef PACK_INCLUDED
int main(int argc,char**argv){
 using namespace bar;
 lim=atoi(argv[1]); depth=atoi(argv[2]);assert(lim<220&&depth<=10);
 int i=atoi(argv[3]);
 auto m=new Model(i,i==4?2:4,i==4?3:255);
 if(argc>4){m->out=fopen(argv[4],"wb");assert(m->out);}
 m->setup();
 int lo=m->start;
 if(argc>6){int resume=atoi(argv[6]);m->reload(argv[5],resume);lo=resume+1;}
 for(int t=lo;t<=lim;t++){
  m->step(t,depth);if(m->out)fflush(m->out);clear();
  if(!(t%10))cerr<<"t "<<t<<" "<<sec()<<" "<<mem()<<endl;
 }
}

#endif
