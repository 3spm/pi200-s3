// Two projections allow one earlier top correction at 31.
void check(const Computation& c){
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto Y=[&](int s,Id b){return unit(199,s,b);};
    auto X=[&](int s,Id b){return unit(200,s,b);};
    auto coeff=[&](int x,int y){
        Row r;
        if(!order.height[x][y])return r;
        assert(order.height[x][y]==1);
        int d=P.degree(x,y);
        assert(d==0 || d==1);
        for(auto& [k,q]:c.operation(x,y)){
            assert(k==alg.base[d]);
            plus_in(r,c.equations.reduce(q));
        }
        return r;
    };
    auto checkrow=[&](int s,int y,auto pred){
        vector<int> src;
        for(int n:{199,200})for(int i=s;i<P.cells[y].s;i++)for(int x:P.group[n][i]){
            if(order.height[x][y])src.push_back(x);
            assert(coeff(x,y)==pred(x));
        }
        for(int x:src)for(int z:src)assert(!order.height[x][z]);
    };
    Row zero{},one{0};
    checkrow(28,Y(32,2),[&](int){return zero;});
    Row v=coeff(X(31,1),Y(36,16));
    checkrow(31,Y(36,16),[&](int x){
        return (x==Y(31,2) || x==X(31,1) || x==X(31,2) || x==X(31,4))?v:zero;
    });
    for(int y:P.group[199][33])for(int x:P.group[200][31]){
        assert(coeff(x,y)==(y==Y(33,8)?one:zero));
    }
    assert(P.group[200][31].size()==3);
    auto t=Y(34,32);
    for(int x:P.group[200][32])assert(coeff(x,t)==zero);
    auto r=coeff(X(31,1),t);
    plus_in(r,coeff(X(31,4),t));
    assert(r==one);
    cout<<"PASS Y32 bit 2 is zero on Moore inputs from 28"<<endl;
    cout<<"PASS X31 mask 5 accounts for the two late tests on an A32 witness"<<endl;
}
