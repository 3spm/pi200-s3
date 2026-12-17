// Yoneda composition, right factor in the stable range.
// Reuse the word enumeration, elementary Adem reductions and bit vectors.
#define main resolver_main
#include "compact.cpp"
#include <iostream>
#include <set>
#include <sys/resource.h>
#undef main
#include <fstream>
#include <deque>
#include <map>
using namespace std;
struct Entry{
 int t,j; V dx;
};
using Resolution=vector<vector<Entry>>;
Resolution stable;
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
int Pmax,dimU,maxShift;set<int>want;
vector<vector<Lift>> liftings;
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
void stable_resolution(int R,int dep,string prepfile){
 // Use ordinary Gaussian elimination on the full free modules in a small range.
 liftings.resize(dep+1);stable.resize(dep+1);
 vector<vector<Bits>> kernel(R+dep+2);
 stable[0].push_back({0,0,{}});
 ofstream stats(prepfile+".dims");
 stats<<0<<" "<<0<<" 1\n";
 for(int t=0;t<=R+1;t++){
   auto &B=base[0][t];B.block(0,start[t],start[t+1]);
   if(t)for(int j=0;j<(int)B.raw.size();j++){Bits v;v.alloc(B);v.flip(j);v.compact();kernel[t].push_back(std::move(v));}
 }
 for(int s=1;s<=dep;s++){
  liftings[s].resize(R+dep+2);
  vector<vector<Bits>> next(R+dep+2);
  for(int t=s;t<=R+s+1;t++){
    auto &B=base[s][t],&C=base[s-1][t];
    if(t==R+s+1){
      assert(C.raw.empty());
      for(int g=0;g<stable[s-1].size();g++){
        int d=t-stable[s-1][g].t;
        C.block(g,start[d],start[d+1]);
      }
    }
    auto &G=stable[s];auto &L=liftings[s][t];L.init(C.raw.size());
    for(int g=0;g<(int)G.size();g++){
       int d=t-G[g].t;
       assert(d>0&&d<=R+1);B.block(g,start[d],start[d+1]);
    }
    int index=0;
    for(U term:B.raw){
       const auto &e=G[gen(term)];
       Pair pr;pr.p.alloc(B);pr.p.flip(index++);pr.q=getbits(s-1,e.t,e.dx);
       opword(pr.q,wd(term),s-1,e.t);
       L.reduce(pr);
       if(pr.q.end)L.put(std::move(pr));
       else{pr.p.compact();next[t].push_back(std::move(pr.p));}
    }
    int before=G.size(),nv=0;
    if(t<=R+s){
      for(auto &v:kernel[t]){
       if(L.position[v.lead()]>=0)continue;
       V dx=selected_terms(v,C);
       for(auto x:dx)assert(wd(x)>0);
       B.block(G.size(),0,1);
       G.push_back({t,nv++,std::move(dx)});
       Pair pr;pr.q=std::move(v);pr.p.alloc(B);pr.p.flip(B.raw.size()-1);
       L.put(std::move(pr));
      }
      assert(L.piv.size()==kernel[t].size());
      stats<<s<<" "<<t-s<<" "<<G.size()-before<<"\n";
    }
    assert(B.raw.size()==next[t].size()+L.piv.size());
  }
  kernel=std::move(next);
  fprintf(stderr,"stable s=%d gens=%zu sec=%.2f\n",s,stable[s].size(),stamp());
 }
}
Resolution readU(string path,int depth,int cutoff,int firstStage){
 Resolution ans(depth+1);
 if(firstStage==0)ans[0].push_back({3,0,{}});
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
        assert(d>=0&&d<=204);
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
// Outputs all nonzero products (a,s,i)*(b,j,k) in target basis coordinate l.
// Zeroes outside the recorded coverage are never used. Filtration j=0 is trivial.
// The lift of x evaluates the generator at index ix to the unit, and extends by
// solving the chain equation on each higher generator of the source resolution.
// Tabulate all products Sq^u Sq^v with |u|+|v| <= R+1.
// A row is addressed by (u, |v|, v-start[|v|]) and is stored in reverse
// admissible-word order for direct use in a graded block of a free module.
struct WordTable {
 U pos;
 int length;
};
vector<vector<WordTable>> wtab;
vector<L> wbits;
void maketable(int R) {
 wtab.resize(start[R+2]);
 size_t needed=0;
 for(int a=1;a<=R+1;a++)
  for(int d=0;d<=R+1-a;d++)
   needed+=size_t(start[a+1]-start[a])*(start[d+1]-start[d])*((start[a+d+1]-start[a+d]+63)/64);
 wbits.reserve(needed);
 for(U a=1;a<start[R+2];a++){
  auto &ul=W[a];int da=ul.d;
  wtab[a].resize(R+2-da);
  for(int d=0;d<=R+1-da;d++){
   int n=d+da;int m=(start[n+1]-start[n]+63)/64;
   wtab[a][d]={U(wbits.size()),m};
   for(U v=start[d];v<start[d+1];v++){
     int at=wbits.size();
     wbits.resize(at+m);
     auto buildOne=[&](U z){
       assert(W[z].d==W[ul.tail].d+d);
       auto c=pool.data()+table[ul.a][z];
       while(*c!=STOP){
         U bit=start[n+1]-start[n]-1-*c++;
         wbits[at+bit/64]^=L(1)<<(bit&63);
       }
     };
     if(!ul.tail){buildOne(v);}
     else{
       auto prev=wtab[ul.tail][d];int k=W[ul.tail].d+d;
       for(int j=0;j<prev.length;j++){
         L bits=wbits[prev.pos+prev.length*(v-start[d])+j];
         while(bits){
          U b=64*j+__builtin_ctzll(bits);bits&=bits-1;
          buildOne(start[k+1]-b-1);
         }
       }
     }
   }
  }
 }
 fprintf(stderr,"product table %zu words %.3f\n",wbits.size(),stamp());
}
inline void accumulate(Bits& target,U w,U v,const Basis &B){
  int d=W[wd(v)].d;
  auto r=wtab[w][d];int m=r.length;
  U off=B.limit[gen(v)]+1-start[d+W[w].d+1];
  const L* __restrict__ p=&wbits[r.pos+r.length*(wd(v)-start[d])];
  L * __restrict__ q=target.a.data()+(off>>6);
  int shift=off&63;
  if(shift){
   L rem=0;
   for(int k=0;k<m;k++){
    L a=p[k];q[k]^=(a<<shift)^rem;
    rem=a>>(64-shift);
   }
   q[m]^=rem; // One extra word of padding is reserved by the caller.
  }else{
   for(int k=0;k<m;k++)q[k]^=p[k];
  }
}

void calc(const Resolution& X,bool ust,int from,int to,int mindeg,int maxdeg,string out){
 ofstream vals(out+".prod");
 ofstream coverage(out+".cov");
 int dep=liftings.size()-1;
 for(int u=0;u<X.size();u++){
  int z=0;
  for(int ix=0;ix<X[u].size();ix++){
    auto &x=X[u][ix];int stem=x.t-u;
    if(stem<mindeg||stem>maxdeg||!want.count(stem)||u>=to||u+dep<from)continue;
    vector<V> cur(X[u].size());
    cur[ix].push_back(op(0,0));
    for(int j=1;j<=dep&&u+j<=to&&u+j<X.size();j++){
      auto &G=X[u+j];
      int cap=min(Pmax,(ust?dimU:Pmax)-stem);
      if(ust)cap=min(cap,x.t-j);
      if(cap<0)break;
      vector<V> next(G.size());
      if(u+j>=from)coverage<<stem<<" "<<u<<" "<<x.j<<" "<<j<<" "<<cap<<"\n";
      for(int i=0;i<G.size();i++){
        auto &g=G[i];
        int t=g.t-x.t,r=t-j;
        if(r<0)continue;
        if(r>cap)break;
        Pair pr;
        const auto &C=base[j-1][t];
        const auto& pre=X[u+j-1];
        bool any=false;
        for(auto it=g.dx.rbegin();it!=g.dx.rend();it++){
          int q=gen(*it);
          if(pre[q].t<x.t+j-1)break;
          if(cur[q].empty())continue;
          if(!any){
           pr.q.alloc(C);pr.q.a.push_back(0);any=true;
          }
          for(auto v:cur[q])accumulate(pr.q,wd(*it),v,C);
        }
        if(!any)continue;
        pr.q.end=pr.q.a.size();
        pr.q.trim();
        if(!pr.q.end)continue;
        auto &B=base[j][t];
        pr.p.alloc(B);
        liftings[j][t].reduce(pr);
        assert(!pr.q.end);
        for(int h=(int)stable[j].size()-1;h>=0&&stable[j][h].t>=t;h--){
           if(stable[j][h].t>t)continue;
           int bit=B.idx(op(h,0));
           if(u+j>=from&&bit<pr.p.end*64&&(pr.p.a[bit/64]>>(bit&63)&1)){
             vals<<stem<<" "<<u<<" "<<x.j<<" "<<r<<" "<<j<<" "<<stable[j][h].j<<" "<<g.j<<"\n";
           }
        }
        next[i]=selected_terms(pr.p,B);
      }
      cur=std::move(next);
    }
    z++;
  }
  vals.flush();coverage.flush();
  fprintf(stderr,"products s=%d generators=%d sec=%.3f\n",u,z,stamp());
 }
}
int main(int argc,char**argv){
 assert(argc==9||argc==10);
 string file=argv[1],out=argv[2];Pmax=atoi(argv[3]);int dep=atoi(argv[4]);
 int limit=atoi(argv[5]),lo=atoi(argv[6]),hi=atoi(argv[7]);dimU=atoi(argv[8]);
 assert(3<=Pmax&&Pmax<=100&&dep<=100&&limit<=110);
 int q;while(cin>>q)want.insert(q);prep(Pmax+1);
 stable_resolution(Pmax,dep,out);
 maketable(Pmax); for(auto &row:table)V{}.swap(row);
 vector<uint16_t>{}.swap(pool); 
 if(file=="stable")calc(stable,false,1,dep,0,Pmax,out);
 else {
   auto X=readU(file,limit,dimU,argc==9?0:atoi(argv[9]));
   calc(X,true,lo,limit,hi,dimU,out);
 }
 struct rusage rr;getrusage(RUSAGE_SELF,&rr);cerr<<"peak byte "<<rr.ru_maxrss<<endl;return 0;
}
