// Minimize the diagonal tensor product of minimized Moore resolution with H*(Ceta).
// We quotient by the freely generated acyclic summands (b, db) with b a
// bottom generator and db having a new unit leading on a top generator.
#define main secmain
#include "sec.cpp"
#undef main
#include <cstdio>
#include <tuple>
using Row=map<int,L>;
struct Raw{int s,t,k,b=-1,u=-1; long start; int len;};
struct Cell{int s,t,k,c;bool omit=false;Row image,d;int index=-1;};
vector<vector<Raw>> raw(122);
vector<Cell> C;
vector<L> ops;
vector<int> ids[122];
FILE* csv;
int stop,depth,spacing;
inline int decimal(char*&p){
 int a=0;assert(*p>='0'&&*p<='9');
 do{a=a*10+*p-'0';++p;}while(*p>='0'&&*p<='9');return a;
}

vector<vector<pair<int,L>>> base;
vector<pair<int,int>> cellindex;
void config(const string& fi,const char* file){
 ifstream in(fi);assert(in);
 int lo,hi,left,right,tot;in>>lo>>hi>>left>>right>>tot;
 assert(hi>=depth+1&&right>=stop);
 base.resize(tot);
 for(int k=0;k<tot;k++){
  Raw x;int z,m,l;in>>z>>x.s>>l>>m;x.t=z+x.s;x.k=raw[x.s].size();x.start=k;
  for(int j=0;j<m;j++){int r;L w;in>>r>>w;base[k].emplace_back(r,w);}
  cellindex.emplace_back(x.s,x.k);
  if(x.s>depth+1||z>stop)continue;
  for(int j=0;j<2;j++){
   int id=C.size();(j?x.u:x.b)=id;
   ids[x.s].push_back(id);
   C.push_back({x.s,x.t+spacing*j,x.k,j});
  }
  raw[x.s].push_back(x);
 }
 ops.push_back(0);
 for(int d=1;d<=M;d++){
  vector<L> z;
  for(int i=0;(2<<i)-1<=d;++i){
   int e=d-((2<<i)-1);
   for(int j=offset[e];j<offset[e+1];j++)z.push_back(ops[j]+(L(1)<<(8*i)));
  }
  sort(z.begin(),z.end());z.erase(unique(z.begin(),z.end()),z.end());
  assert(z.size()==dim[d]);
  ops.insert(ops.end(),z.begin(),z.end());
 }
}
L code(L x,int d){
 assert(0<=d&&d<=M);
 int i=lower_bound(ops.begin()+offset[d],ops.begin()+offset[d+1],x)-ops.begin();
 assert(i<offset[d+1]&&ops[i]==x);
 return L(1)<<(i-offset[d]);
}
void add(Row&r,int i,L v){
 if(!v)return;auto &a=r[i];a^=v;if(!a)r.erase(i);
}
void plusrow(Row&r,const Row&s){for(auto [i,v]:s)add(r,i,v);}
void project(Row&r,int i,L v,int d){
 auto&c=C[i];
 if(!c.omit){add(r,i,v);return;}
 // either a removed bottom, or a removed top whose projection is recorded
 if(!d){assert(v==1);plusrow(r,c.image);return;}
 for(auto [j,y]:c.image){
   int e=c.t-C[j].t;if(d+e>M)continue;
   L w=0;
   FOREACH(h,v)w^=matvec(y,offset[e],offset[d]+ctz(h),true);
   add(r,j,w);
 }
}
long long nterms=0;
void form(Raw &v){
 auto &b=C[v.b],&u=C[v.u];

 for(auto [index,r]:base[v.start]){
  auto [s,j]=cellindex[index];assert(s==v.s-1);
  auto&w=raw[s][j];int d=v.t-w.t;
  assert(d>=1&&d<=M);
  project(b.d,w.b,r,d);project(u.d,w.u,r,d);nterms++;
  FOREACH(q,r){
   L x=ops[offset[d]+ctz(q)];
   if((x&255)>=spacing)project(b.d,w.u,code(x-spacing,d-spacing),d-spacing);
  }
 }

}
void cancel(vector<Raw> &r,int l,int h){
 vector<int> piv;
 for(int k=l;k<h;k++){
  auto &v=r[k];form(v);auto& b=C[v.b];
  int j=-1;
  for(auto [q,w]:b.d)if(C[q].t==b.t){assert(C[q].c&&!C[q].omit&&w==1);j=q;}
  if(j<0)continue;
  auto &p=C[j];b.omit=true;p.omit=true;b.d.erase(j);p.image=std::move(b.d);
  for(auto y:piv){
   auto&old=C[y].image;
   if(old.erase(j))plusrow(old,p.image);
  }
  piv.push_back(j);
 }
 for(auto y:piv)for(auto [i,a]:C[y].image)assert(!C[i].omit);

}
void compute(){
 for(int s=1;s<=depth+1;s++){
  auto&r=raw[s];int l=0;
  while(l<r.size()){
   int h=l+1;while(h<r.size()&&r[h].t==r[l].t)h++;
   cancel(r,l,h);l=h;
  }
 // Top coefficients can meet a pivot of degree t or t+1. Wait until all bottom cancellations finish.
 for(int k=0;k<r.size();k++){
  auto& u=C[r[k].u];Row q;q.swap(u.d);
  for(auto [j,w]:q)project(u.d,j,w,u.t-C[j].t);
 }
  for(auto i:ids[s-1])C[i].image.clear();
  cerr<<"s "<<s<<" raw "<<r.size()<<" terms "<<nterms<<" time "<<elapsed()<<" peak "<<rss()<<"\n";
 }
}
void write(const string&name){
 vector<int> I;
 for(int i=0;i<C.size();i++)if(!C[i].omit&&C[i].s<=depth&&C[i].t-C[i].s<=stop)I.push_back(i);
 auto key=[](int i){auto&x=C[i];return make_tuple(x.s,x.t,x.c,x.k);};
 sort(I.begin(),I.end(),[&](int a,int b){return key(a)<key(b);});
 ofstream out(name+".res"),meta(name+".ids");assert(out&&meta);
 out<<0<<" "<<depth<<" 0 "<<stop<<" "<<I.size()<<"\n";
 int j=0,last=-1,f=-1,k=0;
 for(int i:I){
  auto&x=C[i];
  if(x.s!=f||x.t!=last)f=x.s,last=x.t,k=0;
  x.index=j++;
  out<<x.t-x.s<<" "<<f<<" "<<k<<" "<<x.d.size();
  meta<<x.t-x.s<<" "<<f<<" "<<k<<" "<<x.c<<" "<<x.k<<"\n";
  for(auto [q,v]:x.d){
   auto&z=C[q];assert(!z.omit&&z.index>=0&&z.s==f-1&&z.t<x.t&&v);
   out<<" "<<z.index<<" "<<v;
  }
  out<<"\n";k++;
 }
}
int main(int argc,char**argv){
 assert(argc==7);
 spacing=atoi(argv[3]);algebra(argv[1]);stop=atoi(argv[4]);depth=atoi(argv[5]);config(argv[2],argv[3]);compute();write(argv[6]);return 0;
}
