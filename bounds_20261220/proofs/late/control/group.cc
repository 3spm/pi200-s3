#define main another
#include "strip.cc"
#undef main
#define main fifanother
#include "../fifth.cc"
#undef main
using C=unsigned short;
constexpr int Nmax=216, capW=40;
int N;
int csolo=0;
vector<W> wrd[Nmax]; unordered_map<W,int> ids;
int dimn[Nmax],Ddim[Nmax];
struct SM{
 vector<int> row;
 vector<C> idx;
 int size()const{return idx.size();}
 void init(int n){row.clear();row.reserve(n+1);row.push_back(0);idx.clear();}
 void end(){row.push_back(idx.size());}
 void add(int i,W*a)const{for(int j=row[i];j<row[i+1];j++){int k=idx[j];a[k>>6]^=W(1)<<(k&63);}}
 void compose(int i,const SM&y,W*a)const{for(int j=row[i];j<row[i+1];j++)y.add(idx[j],a);}
 void extract(W*a,int n){for(int i=0;i<n;i++){for(W x=a[i];x;x&=x-1)idx.push_back(C(i*64+low(x)));a[i]=0;}end();}
};
SM Sq[Nmax][Nmax],anti[Nmax][Nmax];
inline int nblk(int p){return (dimn[p]+63)/64;}
void setup(){
 for(int c=28;c<=N;c++){
   wrd[c]=cells(c,4,2,3);Ddim[c]=wrd[c].size();
   auto q=cells(c,3,4,255);wrd[c].insert(wrd[c].end(),q.begin(),q.end());dimn[c]=wrd[c].size();assert(nblk(c)<=capW);
   for(int i=0;i<dimn[c];i++)ids[wrd[c][i]]=i;
 }
 char fc[100];snprintf(fc,sizeof(fc),"anti%d.bin",N);
 if(auto fp=fopen(fc,"rb")){
  for(int c=N;c>=28;c--)for(int p=c;p<=N;p++){
   auto&a=anti[c][p];a.row.resize(dimn[c]+1);assert(fread(a.row.data(),4,a.row.size(),fp)==a.row.size());
   a.idx.resize(a.row.back());assert(fread(a.idx.data(),2,a.idx.size(),fp)==a.idx.size());
  }
  assert(fgetc(fp)==EOF);fclose(fp);return;
 }
 W acc[capW]={};long total=0,cols=0;
 for(int d=1;d<=N-28;d++){
  for(int c=28;c<=N-d;c++){
   int p=c+d;auto&m=Sq[c][p];m.init(dimn[c]);
   for(int i=0;i<dimn[c];i++){
    if(!(d&(d-1))){
     if(cache.size()>200000||it>3000000){cache.clear();it=0;}
     auto &z=normal(d|wrd[c][i]<<8);
     for(U u:z){
      if(last(u)==1||len(u)>4||(len(u)==4&&last(u)>3))continue;
      assert(len(u)>3||last(u)>3);
      m.idx.push_back(ids.at(u));
     }
     m.end();
    }else{
     int x=d&-d;
     for(int j=1;j<=x/2;j++)if(choose(d-x-j-1,x-2*j))Sq[c][c+j].compose(i,Sq[c+j][p],acc);
     Sq[c][p-x].compose(i,Sq[p-x][p],acc);
     m.extract(acc,nblk(p));
    }
   }
   m.idx.shrink_to_fit();cols+=dimn[c];total+=m.idx.size();
  }
  if(!(d%32)||d==N-28)cerr<<"Sq d "<<d<<" cols "<<cols<<" terms "<<total<<" elapsed "<<elapsed()<<" peak "<<rss()<<endl;
 }
 cache.clear();it=0;
 total=0;
 for(int c=N;c>=28;c--){
  auto&id=anti[c][c];id.init(dimn[c]);for(int i=0;i<dimn[c];i++){id.idx.push_back(i);id.end();}
  for(int p=c+1;p<=N;p++){
   auto &a=anti[c][p];a.init(dimn[c]);
   for(int i=0;i<dimn[c];i++){
    for(int j=c+1;j<=p;j++)Sq[c][j].compose(i,anti[j][p],acc);
    a.extract(acc,nblk(p));
   }
   a.idx.shrink_to_fit();total+=a.size();
  }
  for(int p=c+1;p<=N;p++)Sq[c][p]=SM();
  if(c%20==0||c==28)cerr<<"anti c "<<c<<" terms "<<total<<" elapsed "<<elapsed()<<" peak "<<rss()<<endl;
  if(rss()>700)exit(3);
 }
 auto fp=fopen(fc,"wb");assert(fp);
 for(int c=N;c>=28;c--)for(int p=c;p<=N;p++){
  auto&a=anti[c][p];assert(fwrite(a.row.data(),4,a.row.size(),fp)==a.row.size());
  assert(fwrite(a.idx.data(),2,a.idx.size(),fp)==a.idx.size());
 }
 fclose(fp);
}
inline int wtsum(U r){int a=0;while(r){a+=r&255;r>>=8;}return a;}

struct VH{size_t operator()(const V&v)const{
 U r=123;for(U x:v)r=(r^x)*11995408973635179863ULL;return r^(r>>32);
}};
struct Act{
 int c,n;unordered_map<V,SM,VH> memo;
 SM zero;
 long sum=0,refs=0,terms=0;
 Act(int c):c(c),n(dimn[c]){}
 const SM&get(const V&q,int p){
  refs++;
  if(q.empty())return zero;
  if(q.size()==1&&q[0]<256){assert(p-c==q[0]);auto&a=anti[c][p];return a.size()?a:zero;}
  auto it=memo.find(q);if(it!=memo.end())return it->second.size()?it->second:zero;
  int d=p-c;
  vector<V>C(d+1);for(U r:q)C[wtsum(r)].push_back(r);
  vector<pair<const SM*,const SM*>> action;
  for(int a=1;a<=d;a++)if(!C[a].empty()){
   auto v=par(std::move(C[a]));if(v.empty())continue;
   V u;u.reserve(v.size());
   for(U r:v){
    terms++;u.push_back(2*(r>>8));
    enumerate(C,r>>8,a,1,0,0,a);
   }
   assert(is_sorted(u.begin(),u.end()));
   auto &x=get(u,p-a);auto &A=anti[p-a][p];
   if(x.size()&&A.size())action.emplace_back(&x,&A);
  }
  auto &m=memo[q];
  if(action.empty())return zero;
  m.init(n);W acc[capW]={};
  for(int i=0;i<n;i++){
    for(auto b:action)b.first->compose(i,*b.second,acc);
    m.extract(acc,nblk(p));
  }
  if(!m.size()){m=SM();return zero;}
  m.idx.shrink_to_fit();sum+=m.size();return m;
 }
 void enumerate(vector<V>&tmp,U y,int a,int i,U ad,U m,int old){
  if(!y){
    if(!ad||ad&(m|a))return;
    U t=ad|(m|a);int j=wtsum(t);assert(j>old && j<tmp.size());tmp[j].push_back(t);return;
  }
  int b=y&255;
  for(int j=0;j<=b&&j<=a;j++){
   U d=U(2*(b-j))<<(8*(i-1));if(d&m)continue;
   enumerate(tmp,y>>8,a-j,i+1,ad|d,m|(U(j)<<(8*i)),old);
  }
 }
};
struct Reducer{
 struct Pivot{
  vector<W> dense;vector<unsigned> entries;bool pureD=false;
  bool empty()const{return dense.empty()&&entries.empty();}
  void apply(vector<W>&x)const{
   if(!dense.empty())for(int i=0;i<dense.size();i++)x[i]^=dense[i];
   else for(int k:entries)x[k>>6]^=W(1)<<(k&63);
  }
  void set(const vector<W>&x,int p,bool pure){
   pureD=pure;int ns=0;
   for(int i=0;i<=p;i++)ns+=__builtin_popcountll(x[i]);
   if(ns*2<=p+1){
    entries.reserve(ns);for(int i=0;i<=p;i++)for(W v=x[i];v;v&=v-1)entries.push_back(64*i+low(v));
   }else dense.assign(x.begin(),x.begin()+p+1);
  }
 };
 vector<Pivot>P;
 int bcut=0,pure=0,B=0,A=0;
 void init(int p,int d){P.resize(p);bcut=d;}
 void add(vector<W>&x,bool d){
  int p=x.size()-1;
  while(p>=0){
   if(!x[p]){p--;continue;}
   int r=p*64+high(x[p]);auto &a=P[r];
   if(a.empty()){
    a.set(x,p,d);A++;if(r>=bcut)B++;if(d)pure++;
    return;
   }
   if(d&&!a.pureD){
    Pivot repl;repl.set(x,p,d);a.apply(x);a=std::move(repl);d=false;pure++;
   }else a.apply(x);
  }
 }
};
struct Layout{
 int D=0,T=0;vector<int>doff,boff;
 Layout(int s,int t){
  int B=0;
  for(auto&v:sphere[s]){
   int c=t-v.r-s;if(c<28)break;
   doff.push_back(D);boff.push_back(B);
   D+=Ddim[c];B+=dimn[c]-Ddim[c];
  }
  for(int &x:boff)x+=D;
  T=D+B;
 }
};
void compute(int s,int t){
 Layout x(s,t),y(s-1,t);Reducer R;R.init(y.T,y.D);vector<char>buf;
 cerr<<"s "<<s<<" t "<<t<<" matrix "<<x.T<<" "<<y.T<<" D "<<x.D<<" "<<y.D<<endl;
 long total=0,memos=0;
 for(int v=0;v<x.doff.size();){
  int c=t-s-sphere[s][v].r,n=dimn[c];
  if(csolo&&c!=csolo){v++;continue;} Act act(c);
  for(;v<x.doff.size()&&t-s-sphere[s][v].r==c;v++){
   auto&z=sphere[s][v];buf.resize(z.len+1);
   assert(fseek(csv,z.pos,SEEK_SET)==0&&fread(buf.data(),1,z.len,csv)==z.len);
   auto p=buf.data();assert(*p=='"');
   vector<vector<W>>batch(n,vector<W>((y.T+63)/64));
   map<int,V> op;
   do{
    ++p;U x=decimal(p);
    for(int i=8;*p==',';i+=8){++p;assert(i<64);x|=U(decimal(p))<<i;}
    assert(*p++==':');int w=decimal(p);int m=t-(s-1)-sphere[s-1][w].r;
    assert(w>=0&&w<y.doff.size()&&weight(x)==m-c);
    op[w].push_back(x);
   }while(*p=='+');assert(*p=='"');
   for(auto&[w,oo]:op){
    int m=t-(s-1)-sphere[s-1][w].r;
    auto&X=act.get(par(std::move(oo)),m);if(!X.size())continue;
    int b=Ddim[m];
    for(int i=0;i<n;i++)for(int j=X.row[i];j<X.row[i+1];j++){
      int u=X.idx[j];int r=(u<b?y.doff[w]:y.boff[w]-b)+u;
      batch[i][r>>6]^=W(1)<<(r&63);
    }
   }
   for(int i=0;i<n;i++)R.add(batch[i],i<Ddim[c]);
  }
  total+=act.sum;memos+=act.memo.size();
  if(csolo||c%10==0||act.memo.size()>2000||v>=x.doff.size())cerr<<"v "<<v<<" c "<<c<<" memo "<<act.memo.size()<<" terms "<<act.sum<<" total "<<total<<" ex "<<act.terms<<" refs "<<act.refs<<" elapsed "<<elapsed()<<" peak "<<rss()<<endl;
  if(rss()>870){cerr<<"soft cap";exit(3);}
 }
 cout<<s<<" "<<t<<" "<<x.D<<" "<<x.T-x.D<<" "<<R.pure<<" "<<R.B<<" "<<R.A<<" "<<R.A-R.pure-R.B<<endl;
}
int main(int argc,char**argv){
 N=H=atoi(argv[1]);G=10;indexfile("index.txt");csv=fopen("first.csv","rb");assert(csv);
 if(getenv("C"))csolo=atoi(getenv("C"));setup();
 for(int i=2;i<argc;i+=2)compute(atoi(argv[i]),atoi(argv[i+1]));
}
