// The new X21[16] denotes the old X21[18].
void check(const Computation& c) {
    auto cell=[](int n,int s,Id m) {
        assert(has_single_bit(m));
        return P.index(n,s,countr_zero(m));
    };
    auto X=[&](int s,Id m){return cell(200,s,m);};
    auto Y=[&](int s,Id m){return cell(199,s,m);};
    auto Z=[&](int s,Id m){return cell(201,s,m);};
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    auto coef=[&](int x,int y,int d){
        Row v;
        if(order.height[x][y]){
            assert(P.gap(x,y)<=max_gap && P.degree(x,y)==d);
            assert(order.height[x][y]==1);
            for(auto& [k,r]: c.operation(x,y))
                if(k==alg.base[d])plus_in(v,c.equations.reduce(r));
        }
        return v;
    };
    int a=X(21,16), b=X(21,8), u=X(22,1), v=X(22,2), w=X(22,8), h=X(24,2);
    const Row zero, one{0};
    // The grade-22 coordinates are independent of the choice of
    // trivialization on the earlier cells.
    for(int x:{a,b})for(int y:P.group[200][22])assert(!order.height[x][y]);
    auto test=[&](int y,const vector<int>& skip,const vector<int>& ones){
        vector<int> S{a,b};
        for(int s=22;s<P.cells[y].s;++s)for(int x:P.group[200][s])S.push_back(x);
        vector<int> used;
        for(int x:S){
            if(find(skip.begin(),skip.end(),x)!=skip.end())continue;
            if(order.height[x][y])used.push_back(x);
            bool bit=find(ones.begin(),ones.end(),x)!=ones.end();
            assert(coef(x,y,0)==(bit?one:zero));
        }
        ac(used);
    };
    test(Y(24,4),{},{v});
    test(Y(25,1),{v},{u});
    test(Y(27,2),{u,v},{b});
    test(Y(27,1),{u,v,b},{a,h});
    test(Y(28,16),{u,v,b},{w,h});
    assert(!order.height[a][h]);
    for(int t=22;t<24;++t)for(int x:P.group[200][t])
        if(x!=u&&x!=v)assert(!order.height[x][h]);
    cout<<"PASS all five ordinary rows, common corrections"<<endl;

    // On the eta cone take W19[16] as an auxiliary input.
    int g=cell(202,19,16);
    vector<int> S{g,a};
    for(int x:P.group[200][22])if(x!=u&&x!=v)S.push_back(x);
    ac(S);
    vector<int> T;
    for(int t=20;t<=23;++t)for(int y:P.group[201][t]){
        bool hit=false;
        for(int x:S){
            bool bit=(x==g && (y==Z(22,16)||y==Z(23,8)||y==Z(23,32)))||
                     (x==a && (y==Z(22,16)||y==Z(23,8)))||
                     (x==w && y==Z(23,32));
            assert(coef(x,y,x==g?0:2)==(bit?one:zero));
            hit|=bool(order.height[x][y]);
        }
        if(hit)T.push_back(y);
    }
    ac(T);
    cout<<"PASS eta product through grade 23"<<endl;
}
