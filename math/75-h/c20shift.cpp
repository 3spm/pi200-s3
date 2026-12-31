#include "linear.hpp"
enum{A,B,U,X,W,Z};
constexpr int ns=6;
int lo,hi,a,b,M,dim[25],off[25];
Id mp[256][256];
struct Entry { int z,d,t; Row v; };
struct Cell { int c,n,s,i; vector<Entry> out[ns]; };
vector<Cell>C;
vector<int>g[ns][230][40];
void use(int j,int y,int d,int t,Row r){if(!r.empty())C[j].out[C[y].c].push_back({y,d,t,r});}
void read(){
cin>>lo>>hi>>a>>b>>M;
for(int i=0;i<=M;i++)cin>>dim[i],off[i+1]=off[i]+dim[i];
for(int i=0;i<=M;i++)for(int j=0;i+j<=M;j++)
for(int u=off[i];u<off[i+1];u++)for(int v=off[j];v<off[j+1];v++)cin>>mp[u][v];
int k;cin>>k;
for(int z=0;z<k;z++){int c,n,s,i;cin>>c>>n>>s>>i;auto&r=g[c][n][s];assert(i==r.size());r.push_back(z);C.push_back({c,n,s,i});}
int x,y;
while(cin>>x&&x>=0){Id m;cin>>y>>m;int d=C[y].n+1-C[x].n;
bits(m,[&](int h){assert(h<dim[d]);use(x,y,d,h,{0});});}
for(int i=0;i<4;i++)while(cin>>x&&x>=0){
  int q,L;cin>>y>>q>>L;
  Row v(L);for(auto&r:v){cin>>r;r=ring.variable(i+1,r);}
  normalize(v);
  int d=C[y].n+1-C[x].n;
  assert(q<dim[d]);use(x,y,d,q,v);
}
assert(cin);
}
System sys;
int gid=0;
Id PIV;

using change_map=unordered_map<Wide,Row>;
Wide key3(int x,int y,int k){return (Wide(x)<<32)+(y<<6)+k;}
void gauge(int c,int t,bool raw){
  auto pair=[](int x,int y,int p){return key3(x,y,p);};
  change_map rows;
  vector<vector<Entry>> pre(C.size());
  for(int x=0;x<C.size();x++)if(C[x].c==c)
    for(auto&f:C[x].out[c])pre[f.z].push_back({x,f.d,f.t,{}});
  Id pos=cutoff;
  for(int x=0;x<C.size();x++)if(C[x].c==c){
    auto&u=C[x];
    for(int e=0;e<M&&u.n+e<=hi;e++)for(int y:g[t][u.n+e][u.s])
    for(int p=0;p<dim[e];p++){
       Id k=pos++;
       for(auto&f:pre[x])if(f.d+e<=M){
          Id m=mp[off[e]+p][off[f.d]+f.t];
          bits(m,[&](int r){rows[pair(f.z,y,r)].push_back(k);});
       }
       for(auto&f:C[y].out[t])if(f.d+e<=M){
          Id m=mp[off[f.d]+f.t][off[e]+p];
          bits(m,[&](int r){rows[pair(x,f.z,r)].push_back(k);});
       }
    }
  }
  change_map base;System G;
  if(!raw)for(int x=0;x<C.size();x++)if(C[x].c==c){
     auto&out=C[x].out[t];
     for(auto&v:out)base[pair(x,v.z,v.t)]=std::move(v.v);
     out.clear();
  }
  size_t count=0,weight=0;
  for(int e=0;e<=M;e++)for(int x=0;x<C.size();x++)if(C[x].c==c){
    auto&u=C[x];if(u.s>=b||u.n+e>hi)continue;
    for(int y:g[t][u.n-1+e][u.s+1])for(int i=0;i<dim[e];i++){
      auto key=pair(x,y,i);
      auto affected=rows.find(key);
      if(raw){
        if(affected!=rows.end()&&G.add(affected->second)){
            Id label=0;
            for(auto&v:C[x].out[t])if(v.z==y&&v.t==i){assert(v.v.size()==1);label=v.v[0];break;}
            assert(label>=cutoff);sys.add({label});
        }
        continue;
      }
      Row v=std::move(base[key]);
      if(affected!=rows.end()){
         auto&go=affected->second;
         v.insert(v.end(),go.begin(),go.end());v=G.reduce(v);
         if(v.size()&&v.back()>=cutoff){assert(G.add(v));v.clear();}
      }
      if(!v.empty()){use(x,y,e,i,v);count++;weight+=v.size();}
    }
  }
}

void stage(int c,int t,initializer_list<int> rel,bool check=false){
int maxc=c==A&&t==B?202:c==B&&t==U?201:c==B&&t==X?203:c==X&&t==W?199:0;
if(!check){
PIV=cutoff;
for(int e=0;e<=M;e++)for(int x=0;x<C.size();x++)if(C[x].c==c){
   auto&u=C[x];if(u.s>=b||u.n+e>hi||u.n+e<=maxc)continue;
   for(int y:g[t][u.n-1+e][u.s+1])for(int i=0;i<dim[e];i++)use(x,y,e,i,{PIV++});
}}
if((c==A&&t!=B)||(c==B&&t==W))gauge(c,t,true);
for(int d=0;d<=M;d++)for(int x=0;x<C.size();x++)if(C[x].c==c){
auto&u=C[x];if(u.n==lo||u.s+2>b||u.n+d>hi||u.n+d-2<lo)continue;
auto&ys=g[t][u.n+d-2][u.s+2];
if(!ys.size())continue;
vector<Rows> tmp(ys.size(),Rows(dim[d]));
for(int p:rel)for(auto&f:u.out[p])if(f.d<=d){
for(auto&h:C[f.z].out[t])if(!f.v.empty()&&!h.v.empty()&&f.d+h.d==d){
  Id m=mp[off[h.d]+h.t][off[f.d]+f.t];if(!m)continue;
  assert(ys.at(C[h.z].i)==h.z);
  Row v;
  if(h.v==Row{0})v=f.v;
  else if(f.v==Row{0})v=h.v;
  else {assert(f.v.back()<cutoff&&h.v.back()<cutoff);v=ring.product(f.v,h.v);}
  bits(m,[&](int r){auto&w=tmp[C[h.z].i][r];w.insert(w.end(),v.begin(),v.end());});
}}
for(auto&rows:tmp)for(auto&r:rows)if(r.size()){
  if(check){normalize(r);if(!r.empty()){cerr<<"FAILED primary verification "<<c<<" "<<t<<" "<<u.n<<" "<<u.s<<" "<<u.i<<" "<<d<<" size "<<r.size()<<endl;abort();}}
  else sys.add(r);
}
}
if(check)return;
int k=++gid+10;
for(auto&u:C)if(u.c==c)for(auto&f:u.out[t]){
  if(c==A&&t==W&&f.d>0)continue; auto r=sys.reduce(f.v);
  for(auto&p:r)if(p>=cutoff)p=ring.variable(k,p);
  normalize(r);f.v=r;
}
sys.forget_local();
}
Row entry(int c,int n,int s,int mask,int t,int j){
  Row r;
  bits(mask,[&](int i){
    int x=g[c][n][s].at(i);
    int y=g[t][n-1][s+1].at(j);
    for(auto& f:C[x].out[t])if(f.z==y){
      assert(!f.d&&f.t==0);r.insert(r.end(),f.v.begin(),f.v.end());
    }
  });
  return sys.reduce(r);
}
void verify(int c,int n,int s,int mask,int t,int trg,int tests=0){
  for(int j=0;j<g[t][n-1][s+1].size();j++){
    if(tests&&!(tests>>j&1))continue;
    Row r=entry(c,n,s,mask,t,j);
    if(trg>>j&1)r.push_back(0);
    assert(sys.reduce(r).empty());
  }
}
int main(){
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  read();
  assert(lo==193&&hi==202&&a==19&&b==25&&M==6);
  for(auto [c,t]:vector<pair<int,int>>{{A,B},{B,U},{B,X},{X,W},{U,W},{Z,U}})
    stage(c,t,{c,t},c==U||c==Z);
  stage(Z,W,{Z,U,W},true);
  for(auto [c,t]:vector<pair<int,int>>{{A,B},{B,U},{B,X},{X,W}})gauge(c,t,false);
  stage(A,U,{A,B,U});
  stage(A,X,{A,B,X});
  stage(B,W,{B,U,X,W});
  stage(A,W,{A,B,U,X,W});
  verify(B,196,21,1,X,0);
  verify(B,196,21,1,U,0);
  for(int n:{196,199})for(int c:{X,U})for(int j=0;j<g[c][n][21].size();j++)
    verify(c,n,21,1<<j,W,0,n==196?1:15);
  Row theta=entry(B,196,21,1,W,0);
  assert(g[B][199][21].size()==2&&g[W][198][22].size()==6);
  verify(B,199,21,1,X,1);
  verify(B,199,21,2,X,0);
  verify(B,199,21,2,W,0,15);
  verify(B,199,21,3,U,0);
  verify(B,199,21,1,U,0);
  verify(Z,199,21,1,U,18);
  verify(Z,199,21,1,W,0,15);
  assert(g[X][198][22].size()==6);
  verify(A,199,21,20,B,0);
  verify(A,199,21,20,U,0);
  verify(A,199,21,20,X,0,62);
  for(int y:{6,24}){
    verify(A,199,21,y,B,0);
    verify(A,199,21,y,X,0);
    verify(A,199,21,y,U,y==6?0:18);
    for(int j=0;j<4;j++){
      Row r=entry(A,199,21,y,W,j);
      if(y==24&&(j==1||j==3)){
        r.insert(r.end(),theta.begin(),theta.end());
        r.push_back(0);
      }
      r=sys.reduce(r);
      for(int it=0;it<4&&!r.empty();it++){
        Row total;
        for(Id mon:r){
          Row w{0};
          auto factors=ring.monomials().at(mon);
          for(Id l:factors)w=ring.product(w,sys.reduce({l}));
          total.insert(total.end(),w.begin(),w.end());
        }
        r=sys.reduce(total);
      }
      assert(r.empty());
    }
  }
  cout<<"PASS initial discrepancy in W20 = 10 b (1+theta) on the first four coordinates"<<endl;
}
