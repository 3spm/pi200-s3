// Use in the signed ordinary chart of section 57, or the small test window.
void check_grade15(const Computation& c) {
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto v=[&](int x,int y) {
        int d=P.degree(x,y);
        assert(d>=0 && d<=1 && order.height[x][y]<=1);
        Row a;
        for(auto& [k,r]:c.operation(x,y)){
            assert(k==alg.base[d]);
            plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    assert(P.group[200][15].size()==9 && P.group[201][15].size()==5);
    const Row zero{},one{0};
    auto X=[&](Id b){return u(200,15,b);};
    auto Z=[&](Id b){return u(201,15,b);};
    int t=u(200,18,8);
    Row p=v(Z(2),t);
    for (int s=16;s<=18;++s) for (int y:P.group[200][s]) {
        Id b=1u<<P.cells[y].i;
        for (int j=16;j<s;++j) for(int n:{200,201})
            for(int x:P.group[n][j]) assert(!order.height[x][y]);
        for(int i:{1,2,4,8,16,32,64,128,256}){
            Row w=v(X(i),y);
            if(y==t) {
                if(i==8) assert(w==p);
                if(i==16||i==32||i==256) assert(w.empty());
            } else {
                Id m=(i==1||i==64)?64:(i==4?10:0);
                assert(w==((s==17 && (b&m))?one:zero));
            }
        }
        for (int i:{1,2,4,8,16}) {
            Row w=v(Z(i),y);
            if (y==t) {
                if (i>2) assert(w.empty());
            } else assert(w==((i==1 && s==17 && (b&10))?one:zero));
        }
    }
    for (int s=16;s<=18;++s) for (int y:P.group[199][s]) {
        Id b=1u<<P.cells[y].i;
        for (int j=16;j<s;++j)for(int x:P.group[200][j])assert(!order.height[x][y]);
        for(int i:{1,2,4,8,16,32,64,128,256}) {
            bool hit=((i==1||i==64) && ((s==17&&b==8)||(s==18&&b==32)))
                    ||(i==128&&s==18&&b==64);
            assert(v(X(i),y)==(hit?one:zero));
        }
    }
    cout<<"PASS grade 15 kernel and doubling on 8,16,32,256"<<endl;
}
