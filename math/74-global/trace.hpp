// Direct sphere checks through the top cell of the smash of two Moore sources.
void check(const Computation& c) {
    const Row one{0}, zero{};
    auto u=[](int n,int s,Id a){return P.index(n,s,countr_zero(a));};
    auto H=[&](int s,Id a){return u(194,s,a);};
    auto Y=[&](int s,Id a){return u(195,s,a);};
    auto X=[&](int s,Id a){return u(196,s,a);};
    auto Z=[&](int s,Id a){return u(197,s,a);};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto at=[&](int x,int y){
        Row r;
        if(!order.height[x][y])return r;
        int d=P.degree(x,y);
        assert(order.height[x][y]==1 && d>=0 && d<=c.stored_width(P.gap(x,y)));
        for(auto &[k,v]:c.operation(x,y))if(k==alg.base[d])
            plus_in(r,c.equations.reduce(v));
        return r;
    };
    auto inputs=[&](vector<int>& a,int n,int s,Id m=~Id(0)){
        for(int x:P.group[n][s])if(bit(x)&m)a.push_back(x);
    };
    auto row=[&](const vector<int>& a,int y,vector<int> ones,vector<int> unknown={}){
        vector<int> sources;
        for(int x:a) {
            auto r=at(x,y);
            if(order.height[x][y])sources.push_back(x);
            if(find(unknown.begin(),unknown.end(),x)!=unknown.end())continue;
            assert(r==(find(ones.begin(),ones.end(),x)!=ones.end()?one:zero));
        }
        for(int x:ones)assert(find(sources.begin(),sources.end(),x)!=sources.end());
        for(int x:sources)for(int z:sources)assert(!order.height[x][z]);
    };
    int in=u(198,11,1);
    for(int y:P.group[197][13])
        assert(at(in,y)==((bit(y)&192)?one:zero));
    vector<int> b={Z(13,64),Z(13,128)};
    for(int s=14;s<=16;s++)inputs(b,197,s);
    int v=X(18,2);
    row(b,X(16,4),{Z(14,1)});
    row(b,X(17,2),{Z(14,4)});
    row(b,v,{},{Z(13,64),Z(14,1),Z(14,4)});
    cout<<"PASS second image 192 and the coefficient at S196.18[2]"<<endl;
    vector<int> p={Y(15,128)};
    inputs(p,195,16);
    row(p,H(18,1),{Y(16,1)});
    row(p,H(18,8),{Y(15,128),Y(16,2)});
    vector<int> a=p;
    inputs(a,196,14,96); inputs(a,196,15);
    row(a,Y(17,16),{X(14,32),Y(16,16),Y(16,32)});
    Id ker=0;
    for(int x:P.group[196][14]) {
        Id mask=0;
        for(int y:P.group[196][15])if(at(x,y)==one)mask|=bit(y);
        assert(mask==(bit(x)==1?2:bit(x)==4?16:bit(x)==8?32:
                      bit(x)==32?8:bit(x)==128?64:0));
        if(!mask)ker|=bit(x);
    }
    assert(ker==82);
    for(int y:P.group[196][15])row({Z(13,8),Z(13,64)},y,{});
    vector<int> w;
    inputs(w,196,14,82); inputs(w,196,15);
    row(w,Y(17,4),{X(14,16)});
    row(w,Y(17,8),{X(14,2)});
    vector<int> z={Z(13,8),Z(13,64),X(14,64),Y(15,128)};
    for(int s=14;s<=16;s++)inputs(z,197,s);
    for(int s=15;s<=17;s++)inputs(z,196,s);
    for(int s=16;s<=17;s++)inputs(z,195,s);
    row(z,X(16,4),{Z(14,1)});
    row(z,X(17,2),{Y(16,1),Z(14,4)});
    row(z,X(17,8),{Y(16,2),X(15,1),Z(14,1)});
    row(z,v,{Y(16,16),Y(16,32),X(15,1)},{Z(13,64),Z(14,1),Z(14,4)});
    vector<int> common={Y(15,128),Y(16,1),Y(16,2),Y(16,16),Y(16,32),
        X(14,64),X(15,1),Z(13,8),Z(13,64),Z(14,1),Z(14,4)};
    for(int x:common)for(int y:common)assert(!order.height[x][y]);
    cout<<"PASS sphere restrictions on the pinch and the upper cone"<<endl;
}
