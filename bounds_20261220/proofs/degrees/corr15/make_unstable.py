from pathlib import Path
import os
src=Path(os.environ['OLD'])/'work/src'
root=src/'compact.cpp'
s=root.read_text()
v=(Path(os.environ['OLD'])/'lower_20261215/geometry/prod_low.cpp').read_text()
t='#include <set>\n#include <fstream>\n'+v[v.index('struct Entry'):v.index('struct Lift')]+v[v.index('int Pmax'):v.index('vector<vector<Lift>>')]+v[v.index('void opword'):v.index('Bits getbits')]+v[v.index('Resolution readU'):v.index('void calc')]
t+='''
struct Seed{int s,i,h;vector<Bits> cur,next;};
Resolution X;vector<Seed> seeds;ofstream coef;
void getseeds(){
 int f=atoi(getenv("F")),base=atoi(getenv("START"));
 Pmax=204;want.insert(base);
 X=readU(getenv("DATA"),f,offset-(n-base),0);
 coef.open("u.prod");
 for(int s=max(1,f-depth);s<f;s++){
   for(int i=0;i<X[s].size();i++)if(X[s][i].t==base+s){
     Seed a={s,i,X[s][i].j};
     a.cur.resize(X[s].size());
     a.cur[i].a={1};a.cur[i].end=1;
     seeds.push_back(std::move(a));
   }
 }
 fprintf(stderr,"SEEDS %zu\\n",seeds.size());
}
void unst(int s,int t,const vector<Pv>& piv,int added){
 if(!s||t>s+offset)return;
 auto &B=base[s][t];auto &C=base[s-1][t];
 int b=atoi(getenv("START")),d=n-b;
 for(auto &a:seeds){
    int f=a.s+s;
    if(f>=X.size())continue;
    auto &G=X[f];
    if(t==n)a.next.resize(G.size());
    int j=0;
    for(int i=0;i<G.size();i++){
      auto &g=G[i];
      if(g.t!=t+a.s-d)continue;
      Bits q;q.alloc(C);
      for(auto z:g.dx){
        auto &w=W[wd(z)];
        if(2*w.a>t)continue;
        auto y=a.cur[gen(z)]; if(!y.end)continue;
        int ht=X[f-1][gen(z)].t-a.s+d;
        assert(ht+w.d==t);
        opword(y,wd(z),s-1,ht);
        if(!y.end)continue;
        q.end=max(q.end,y.end);q.plus(y);
      }
      if(!q.end)continue;
      Bits p;p.alloc(B);
      while(q.end){
        int c=q.lead();
        auto &slot=piv[c];
        if(slot.lead<0){fprintf(stderr,"LIFTFAIL %d %d %d %d %d %d\\n",a.s,a.h,s,t,c,i);abort();}
        U x=B.raw[slot.lead];
        auto v=expand(s,t,x,lookup(s,x).id);
        assert(v.q.lead()==c);
        q.plus(v.q);p.end=max(p.end,v.p.end);p.plus(v.p);
      }
      for(int m=0;m<added;m++){
        int h=B.raw.size()-added+m;
        if(p.a[h/64]>>(h%64)&1)
          coef<<b<<" "<<a.s<<" "<<a.h<<" "<<t-s<<" "<<s<<" "<<m<<" "<<g.j<<"\\n";
      }
      p.compact();a.next[i]=std::move(p);
    }
    if(t==s+offset){a.cur=std::move(a.next);coef.flush();}
 }
}
'''
s=s.replace('int solve(int s,int t){',t+'\nint solve(int s,int t){')
s=s.replace('F.emplace_back(t);F.back().rows[0].push_back({keep(std::move(v)),y});added++;','piv[iy].lead=B.raw.size()-1;F.emplace_back(t);F.back().rows[0].push_back({keep(std::move(v)),y});added++;')
s=s.replace('if(!s)for(U x:nulls)', 'unst(s,t,piv,added);if(!s)for(U x:nulls)')
s=s.replace('n=3;', 'n=atoi(getenv("N"));')
s=s.replace('init();build();','init();build();getseeds();')
s=s.replace('int a=solve(s,t);','int a=solve(s,t);{rusage u;getrusage(RUSAGE_SELF,&u);if(u.ru_maxrss>870000000){fprintf(stderr,"RAM LIMIT\\n");return 8;}}')
s=s.replace('if(s)fclose(input);','if(s){fclose(input);remove(stem(s-1).c_str());}')
Path('unst.cpp').write_text(s)
# The filtration-zero comparison realizes suspension by restricting free
# unstable modules along the quotient killing operations of excess > t.
s=s.replace('push_back({3,0,{}})','push_back({atoi(getenv("START")),0,{}})')
s=s.replace('for(int s=max(1,f-depth);s<f;s++)','for(int s=0;s<1;s++)')
Path('susp.cpp').write_text(s)
