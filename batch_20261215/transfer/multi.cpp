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
#include <array>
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
int cone=1; int Pmax,dimU,maxShift;set<int>want; map<pair<int,int>,vector<int>> picks;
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
ofstream vals,coverage;
struct Query{
 int stem,u,mask,first;
 vector<Bits> cur,next;
 vector<array<int,2>> active;
};
vector<Query> qs;
Resolution X;
int from0,to0;
void start_calc(const Resolution& X,bool ust,int from,int to,int mindeg,int maxdeg,string out){
 vals.open(out+".prod");
 coverage.open(out+".cov");
 int dep=liftings.size()-1;
 for(auto &[key,cols]:picks){
  int stem=key.first,u=key.second;
  int n=stem+cone;
  vector<int> idx,toprow;
  for(int ix=0;ix<X[u].size();ix++){
    auto &x=X[u][ix];
    if(x.t==stem+u)idx.push_back(ix);
    if(x.t==n+u)toprow.push_back(ix);
  }
  for(int mask:cols){
    qs.push_back({stem,u,mask,stem+u});
    auto &q=qs.back();auto &cur=q.cur;cur.resize(X[u].size());
    unsigned int topmask=mask & ((1u<<toprow.size())-1),bot=mask>>toprow.size();
    if(!cone){bot=topmask;topmask=0;}
    assert(bot<(1u<<idx.size()));
    for(int k=0;k<idx.size();k++)if((bot>>k)&1){
        auto &v=cur[idx[k]];v.alloc(base[0][0]);v.flip(0);
    }
    for(int k=0;k<toprow.size();k++)if((topmask>>k)&1){
        auto &v=cur[toprow[k]];
        v.alloc(base[0][cone]);
        U x=start[cone];while(x<start[cone+1]&&W[x].a!=cone)x++;
        assert(x<start[cone+1]);
        v.flip(base[0][cone].idx(op(0,x)));
    }
  }
 }
}
void newstep(int j){
 for(auto &q:qs){
   int stem=q.stem,u=q.u,mask=q.mask;
   if(u+j>to0)continue;
   auto &G=X[u+j];q.next.resize(G.size());q.active.clear();
   int cap=min(Pmax,dimU-stem);cap=min(cap,q.first-j);
   q.active.resize(Pmax+1,{-1,-1});
   if(cap<0)continue;
   if(u+j>=from0)coverage<<stem<<" "<<u<<" "<<mask<<" "<<j<<" "<<cap<<"\n";
   for(int i=0;i<G.size();i++){
     int r=G[i].t-q.first-j;if(r<0)continue;if(r>cap)break;
     if(q.active[r][0]<0)q.active[r][0]=i;
     q.active[r][1]=i+1;
   }
 }
}
void partial(int j,int t){
 int r=t-j,from=from0;if(r<0||r>Pmax)return;
 for(auto &q0:qs){
   int stem=q0.stem,u=q0.u,mask=q0.mask;
   if(u+j>to0||q0.active[r][0]<0)continue;
   auto &G=X[u+j];auto &cur=q0.cur;auto &next=q0.next;
   for(int i=q0.active[r][0];i<q0.active[r][1];i++){
        auto &g=G[i];
        Pair pr;
        bool any=false;
        // Terms ordered by the index of the previous generator.
        for(auto v:g.dx){
          int q=gen(v);
          auto &a=cur[q];
          if(!a.end)continue;
          int b=X[u+j-1][q].t-q0.first;
          assert(b>=j-1&&b+W[wd(v)].d==t);
          Bits y=a;
          opword(y,wd(v),j-1,b);
          if(!y.end)continue;
          if(!any){pr.q=std::move(y);any=true;}
          else{pr.q.end=max(pr.q.end,y.end);pr.q.plus(y);}
        }
        if(!any||!pr.q.end)continue;
        auto &B=base[j][t];
        pr.p.alloc(B);
        liftings[j][t].reduce(pr);
        assert(!pr.q.end);
        for(int h=(int)stable[j].size()-1;h>=0&&stable[j][h].t>=t;h--){
           if(stable[j][h].t>t)continue;
           int bit=B.idx(op(h,0));
           if(u+j>=from&&bit<pr.p.end*64&&(pr.p.a[bit/64]>>(bit&63)&1)){
             vals<<stem<<" "<<u<<" "<<mask<<" "<<r<<" "<<j<<" "<<stable[j][h].j<<" "<<g.j<<"\n";
           }
        }
        pr.p.compact();
        next[i]=std::move(pr.p);
      }
   }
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
   if(t)for(int j=0;j<(int)B.raw.size();j++){if(t<16 && (cone&t)==t && !(t&(t-1)) && W[wd(B.raw[j])].a==t)continue;Bits v;v.alloc(B);v.flip(j);v.compact();kernel[t].push_back(std::move(v));}
 }
 start_calc(X,true,from0,to0,*want.begin(),dimU,prepfile);
 for(int s=1;s<=dep;s++){
  newstep(s);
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
    partial(s,t);L=Lift{};kernel[t].clear();
    if(s==dep)next[t].clear();
    if(s>1&&t>=s+1)base[s-2][t-2]=Basis{};

  }
  for(auto &q:qs)q.cur=std::move(q.next);
  kernel=std::move(next);
     {
     ofstream ss(prepfile+".terms",s==1?ios::out:ios::app);
     for(auto &e:stable[s]){
       ss<<s<<" "<<e.t-s<<" "<<e.j<<" "<<e.dx.size();
       for(auto v:e.dx){
          ss<<" "<<gen(v)<<" ";
          for(U w=wd(v);w;w=W[w].tail)ss<<W[w].a<<",";
       }
       ss<<"\n";
     }
   }
fprintf(stderr,"stable s=%d gens=%zu sec=%.2f\n",s,stable[s].size(),stamp());
 }
}
Resolution readU(string path,int depth,int cutoff,int firstStage){
 Resolution ans(depth+1);
 if(firstStage==0)ans[0].push_back({getenv("BOTTOM")?atoi(getenv("BOTTOM")):3,0,{}});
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
int main(int argc,char**argv){
 assert(argc==9||argc==10);
 string file=argv[1],out=argv[2];Pmax=atoi(argv[3]);int dep=atoi(argv[4]);
 int limit=atoi(argv[5]),lo=atoi(argv[6]),hi=atoi(argv[7]);dimU=atoi(argv[8]);
 assert(3<=Pmax&&Pmax<=100&&dep<=100&&limit<=110);
 if(getenv("CONE"))cone=atoi(getenv("CONE")); threads=1; int q,r,z;while(cin>>q>>r>>z){want.insert(q);picks[{q,r}].push_back(z);}prep(Pmax+1);
 X=readU(file,limit,dimU,argc==9?0:atoi(argv[9]));from0=lo;to0=limit;
 stable_resolution(Pmax,dep,out);
 struct rusage rr;getrusage(RUSAGE_SELF,&rr);cerr<<"peak byte "<<rr.ru_maxrss<<endl;return 0;
}
