void check(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto Y=[&](int s,Id b){return cell(199,s,b);};
    auto T=[&](int s,Id b){return cell(198,s,b);};
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    auto get=[&](int x,int y){
        const int d=P.degree(x,y);
        assert(d==0 || d==2);
        assert(1<=P.gap(x,y) && P.gap(x,y)<=max_gap && order.height[x][y]<=1);
        Row r;
        if(order.height[x][y])for(auto& [op,a]:c.operation(x,y)){
            assert(op==alg.base[d]);plus_in(r,c.equations.reduce(a));
        }
        return r;
    };
    const Row one{0};
    const int v=Y(31,1), b=T(36,8);
    // A partial preimage of Y29[4] under right multiplication by eta.
    vector<int> inputs{T(28,1),T(30,8)}, reached;
    ac(inputs);
    for(int j=29;j<=32;++j)for(int y:P.group[197][j]){
        for(int x:inputs)if(P.gap(x,y)>0){
            if(order.height[x][y])reached.push_back(y);
            assert(get(x,y)==(y==cell(197,32,16)?one:Row{}));
        }
    }
    ac(reached);
    for(int y:P.group[199][29])assert(get(inputs[0],y)==(y==Y(29,4)?one:Row{}));
    for(int n:{198,199,200})for(int j=28;j<=30;++j)
        for(int x:P.group[n][j])assert(!order.height[x][v]);
    cout<<"PASS corrected T28[1] lifts through 32 and its eta product misses Y31[1]"<<endl;
    // Potential sources at 29 and all later corrections.
    vector<int> S{Y(29,4),Y(29,8)};
    for(int s=30;s<36;s++)for(int x:P.group[199][s])S.push_back(x);
    for(int x:S)if(P.cells[x].s==29)
        for(int y:P.group[199][30])assert(!order.height[x][y]);
    for(int x:S)if(P.cells[x].s<=30)assert(!order.height[x][Y(31,4)]);
    for(int y:{T(32,4),T(32,8),T(33,2),T(33,16),b}){
        vector<int> used;
        for(int x:S)if(P.cells[x].s<P.cells[y].s){
            if(P.cells[y].s>=33 && (x==Y(30,4)||x==Y(30,8)))continue;
            if(y==b && x==Y(31,4))continue;
            if(order.height[x][y])used.push_back(x);
            bool hit=(y==T(32,4)&&x==Y(30,4)) || (y==T(32,8)&&x==Y(30,8))
                    || (y==T(33,2)&&(x==Y(30,1)||x==Y(30,2)))
                    || (y==T(33,16)&&x==Y(31,4)) || (y==b&&(x==v||x==Y(29,4)));
            Row r=get(x,y);
            assert(r==(hit?one:Row{}));
        }
        ac(used);
    }
    cout<<"PASS Y30 uses only 3 and 16, and Y31 misses bit 4, through 33"<<endl;
    cout<<"PASS a lift through 36 from Y29 has Y31[1] = Y29[4]"<<endl;
}
