// Minimize the diagonal tensor product of Lin's sphere resolution with H*(S/2).
// We quotient by the freely generated acyclic summands (b, db) with b a
// bottom generator and db having a new unit leading on a top generator.
#define main secmain
#include "../secondary/sec.cpp"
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
int stop,depth;
inline int decimal(char*&p){
 int a=0;assert(*p>='0'&&*p<='9');
 do{a=a*10+*p-'0';++p;}while(*p>='0'&&*p<='9');return a;
}
void config(const string& fi,const char* file){
 ifstream in(fi);csv=fopen(file,"rb");assert(in&&csv);int last=0;
 Raw x;
 while(in>>x.s>>x.t>>x.k>>x.start>>x.len){
  assert(x.t>=last);last=x.t;
  if(x.s>depth+1 || x.t-x.s>stop)continue;
  assert(x.k==raw[x.s].size());
  for(int j=0;j<2;j++){
   int id=C.size();(j?x.u:x.b)=id;
   ids[x.s].push_back(id);
   C.push_back({x.s,x.t+j,x.k,j});
  }
  raw[x.s].push_back(x);
 }
 assert(last>=stop+depth+1);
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
 static vector<char> buf;
 buf.resize(v.len+1);
 assert(!fseek(csv,v.start,SEEK_SET)&&fread(buf.data(),1,v.len,csv)==v.len);
 char*p=buf.data();assert(*p=='"');
 do{
   ++p;L x=decimal(p);
   for(int i=8;*p==',';i+=8){++p;assert(i<64);x|=L(decimal(p))<<i;}
   assert(*p++==':');int j=decimal(p);auto &w=raw[v.s-1][j];
   int d=v.t-w.t;assert(d>=1);
   if(d<=M){
    L r=code(x,d);
    project(b.d,w.b,r,d);project(u.d,w.u,r,d);nterms++;
   }
   if((x&255)&&d-1<=M)project(b.d,w.u,code(x-1,d-1),d-1);
 }while(*p=='+');
 assert(*p=='"');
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
 // A top source has total degree one greater than its bottom source.
 // Its degree-one coefficients can land on a pivot just removed above.
 for(int k=l;k<h;k++){
  auto& u=C[r[k].u];Row q;q.swap(u.d);
  for(auto [j,w]:q)project(u.d,j,w,u.t-C[j].t);
 }
}
void compute(){
 for(int s=1;s<=depth+1;s++){
  auto&r=raw[s];int l=0;
  while(l<r.size()){
   int h=l+1;while(h<r.size()&&r[h].t==r[l].t)h++;
   cancel(r,l,h);l=h;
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
 algebra(argv[1]);stop=atoi(argv[4]);depth=atoi(argv[5]);config(argv[2],argv[3]);compute();write(argv[6]);return 0;
}
