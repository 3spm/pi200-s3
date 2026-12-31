// Included after the comparison solver of c20shift.cpp.
Row reduce_products(Row v) {
  v=sys.reduce(v);
  for(int h=0;h<6;h++){
    Row a;
    for(auto j:v){
      Row x{0};
      auto mon=ring.monomials().at(j);
      for(auto i:mon)x=ring.product(x,sys.reduce({i}));
      a.insert(a.end(),x.begin(),x.end());
    }
    auto w=sys.reduce(a);
    if(w==v)break;
    v=w;
  }
  return v;
}
void append(Row& r,const Row& v){r.insert(r.end(),v.begin(),v.end());}
void primary(int x,int z,int t,int degree,Row& r){
  for(auto& h:C[x].out[t])if(h.z==z&&h.t==0){
    assert(h.d==degree);append(r,h.v);
  }
}
int main(){
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  read();
  assert(lo==188&&hi==201&&a==17&&b==24&&M==8);
  ring.product_limit=150;
  for(auto [c,t]:vector<pair<int,int>>{{B,U},{B,X},{X,W}}){
    stage(c,t,{c,t});
    gauge(c,t,false);
  }
  stage(B,W,{B,U,X,W});
  assert(g[B][198][18].size()==5&&g[W][198][20].size()==5);
  assert(g[W][197][19].size()==6&&g[W][198][19].size()==4);

  // Scalar indeterminacies in the formula.
  for(int x:g[X][198][18])for(auto& h:C[x].out[W])
    if(h.d==0&&C[h.z].i<2)assert(sys.reduce(h.v).empty());
  for(int x:g[X][199][19])for(auto& h:C[x].out[W])
    if(h.d==0)assert(sys.reduce(h.v).empty());
  for(int x:g[U][198][18])for(auto& h:C[x].out[U])
    if(h.d==2)assert(C[h.z].i>=2);
  for(int x:g[W][198][19])for(auto& h:C[x].out[W])
    if(h.d==1)assert(C[h.z].i!=0&&C[h.z].i!=3);
  for(int i=0;i<6;i++){
    int x=g[W][197][19].at(i);
    int image=0;
    for(auto& h:C[x].out[W])if(h.d==2){
      assert(h.v==Row{0});image^=1<<C[h.z].i;
    }
    assert(image==(i==0?1:i==1?8:0));
  }

  for(int n:{1,2}){
    int x=g[B][198][18].at(n);
    verify(B,198,18,1<<n,U,0);
    int twice=0;
    for(auto& h:C[x].out[B])if(h.d==1){
      assert(h.v==Row{0});twice^=1<<C[h.z].i;
    }
    assert(twice==(n==1?0:8));
    assert(g[X][198][20].size()==g[B][198][19].size());
    for(int y:g[X][198][20]){
      Row r;
      for(auto& f:C[x].out[X])if(!f.d)
        for(auto& h:C[f.z].out[X])if(h.z==y&&h.d==2)append(r,f.v);
      if(twice>>C[y].i&1)r.push_back(0);
      assert(sys.reduce(r).empty());
    }
    for(int j:{0,3}){
      int z=g[W][198][20].at(j);
      Row r;
      for(auto& f:C[x].out[W])if(!f.d)
        for(auto& h:C[f.z].out[W])if(h.z==z&&h.t==0){
          assert(h.d==2&&h.v==Row{0});append(r,f.v);
        }
      for(auto& f:C[x].out[X])if(!f.d)
        for(auto& h:C[f.z].out[W])if(h.z==z&&h.t==0){
          assert(h.d==2);append(r,ring.product(f.v,h.v));
        }
      if(n==2)primary(g[X][198][19].at(n),z,W,1,r);
      if(n==2&&j==3){
        append(r,entry(X,198,19,4,W,5));
        append(r,entry(X,199,21,16,W,5));
      }
      assert(reduce_products(r).empty());
    }
  }
  cout<<"PASS two initial discrepancies after stabilization"<<endl;
}
