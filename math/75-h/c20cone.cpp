#include "linear.hpp"
using namespace std;
int lo,hi,a,b,M;
Id dim[20],off[20],mul[256][256];
struct edge { int v,d; Id m; };
struct cell {int n,s,i; vector<edge> in,out; };
struct op{ int j,d,t; Row row; };
vector<cell> U,S;
vector<int> ua[220][40],sa[220][40];
vector<op> J[5000],F[220][40][32];
unordered_map<Wide,Id> prod;
Id premul(Id p,Id q){
  if(!p&&!q)return 0;
  Wide key=(Wide(p)<<32)+q;
  auto [it,ad]=prod.try_emplace(key,Id(prod.size()+1));
  return it->second;
}
unordered_map<Wide,Id> kmap;
constexpr Id K0=1u<<24;
Id kval(int x,int y,int k){
  Wide key=(Wide(x)<<32)+(y<<6)+k;
  auto [it,ad]=kmap.try_emplace(key,K0+Id(kmap.size()));
  return it->second;
}
System L;
void input(){
  cin>>lo>>hi>>a>>b>>M;
  for(int i=0;i<=M;++i){cin>>dim[i];off[i+1]=off[i]+dim[i];}
  for(int i=0;i<=M;++i)for(int j=0;j+i<=M;++j)
      for(Id u=off[i];u<off[i+1];++u)for(Id v=off[j];v<off[j+1];++v)cin>>mul[u][v];
  for(int k=0;k<=1;++k){
    int h;cin>>h;
    auto& groups=k?sa:ua;
    auto& cells=k?S:U;
    vector<tuple<int,int,int,Id>> post;
    while(h--){
      int n,s,i,c;cin>>n>>s>>i>>c;
      auto &g=groups[n][s];
      assert(i==g.size());
      g.push_back(cells.size());cells.push_back({n,s,i});
      while(c--){int p,j;Id z;cin>>p>>j>>z;post.emplace_back(g.back(),p,j,z);}
    }
    for(auto [i,p,j,z]:post){
      auto& y=cells[i];int x=groups[p][y.s-1].at(j);int d=y.n+1-p;
      assert(d>0&&d<=M);
      y.in.push_back({x,d,z});cells[x].out.push_back({i,d,z});
    }
  }
  for(int k=0;k<=1;k++){
    int n,s,i,d,j,t,len;
    while(cin>>n&&n>=0){
      cin>>s>>i>>d>>j>>t>>len;
      Row r(len);for(Id& u:r)cin>>u;
      assert(t<dim[d]&&j<32&&i<32);
      if(k)F[n][s][i].push_back({j,d,t,r});
      else J[ua[n][s].at(i)].push_back({j,d,t,r});
    }
    cin>>len;cerr<<k<<" seen "<<len<<endl;
  }
  assert(cin);
}
void feed(int x,int d){
  auto& u=U[x];int t=u.s;int n=u.n;
  auto& ys=sa[n+d][t];
  vector<Rows> rows(ys.size(),Rows(dim[d]));
  for(auto &j:J[x])if(j.d<=d)for(auto& f:F[n+j.d][t][j.j])if(j.d+f.d==d){
    Id z=mul[off[f.d]+f.t][off[j.d]+j.t];
    bits(z,[&](int h){
      for(auto p:j.row)for(auto q:f.row)rows.at(f.j)[h].push_back(premul(p,q));
    });
  }
  for(int y:ys){
    auto& r=rows[S[y].i];
    for(auto [z,e,m]:u.out)if(e<=d)
      for(int k=0;k<dim[d-e];k++){
        Id w=0;bits(m,[&](int i){w^=mul[off[d-e]+k][off[e]+i];});
        bits(w,[&](int h){r[h].push_back(kval(z,y,k));});
      }
    for(auto [z,e,m]:S[y].in)if(e<=d)
      for(int k=0;k<dim[d-e];k++){
        Id w=0;bits(m,[&](int i){w^=mul[off[e]+i][off[d-e]+k];});
        bits(w,[&](int h){r[h].push_back(kval(x,z,k));});
      }
    for(auto& a:r)L.add(a);
  }
}

int main(){
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  input();
  assert(sa[200][20].size()==5&&ua[199][21].size()==5);
  for(int d=0;d<=M;++d){
    for(int x=0;x<U.size();x++)if(U[x].s<=b&&U[x].n+d<=hi)feed(x,d);
  }
  assert(prod.size()<K0);
  for(int j=0;j<5;++j)for(auto mask:{6,24}){
    int y=sa[200][20][j];
    Row q;
    bits(mask,[&](int i){q.push_back(kval(ua[199][21].at(i),y,0));});
    if(mask==24&&(18>>j&1))q.push_back(0);
    assert(L.reduce(q).empty());
  }
  cout<<"PASS primary stabilization of the two lifts at 20"<<endl;
}
