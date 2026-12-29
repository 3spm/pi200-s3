// Cone of eta into the stable tower and tests for its terminal value.
void check(const Computation& c) {
    const Row one{0};
    auto key=[](int n,int s,Id m){return P.index(n,s,countr_zero(m));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto get=[&](int x,int y) {
        assert(order.height[x][y]<=1);
        Row r;
        if (!order.height[x][y]) return r;
        const int d=P.degree(x,y);
        assert(d==0 || d==2);
        for (const auto& [op,a]:c.operation(x,y)) {
            assert(op==alg.base[d]);
            plus_in(r,c.equations.reduce(a));
        }
        return r;
    };
    int A=key(193,33,2), C=key(193,34,4),
        D=key(195,33,8), E=key(195,33,16),
        U=key(195,34,1), V=key(195,34,2);
    int a=key(194,31,1), b=key(194,32,1),
        d=key(196,31,1), e=key(196,31,2);
    vector<int> fixed{key(194,30,4),key(194,30,64),key(196,29,4),key(196,30,1)};
    vector<int> extra{key(194,30,1),key(194,31,4),key(196,29,1)};
    vector<int> I{a,b,d,e}, O;
    for (auto x:fixed) I.push_back(x);
    for (auto x:extra) I.push_back(x);
    for (int n:{193,195}) for(int s=29;s<=34;++s) for(int y:P.group[n][s])
        if(any_of(I.begin(),I.end(),[&](int x){return order.height[x][y]>0;}))
            O.push_back(y);
    for (int x:I) for(int y:I) assert(!order.height[x][y]);
    for (int x:O) {
        for(int y:O) assert(!order.height[x][y]);
        for(int y:I) assert(!order.height[x][y]);
    }
    auto sum=[&](const vector<int>& xs,int y){
        Row r;
        for(auto x:xs) plus_in(r,get(x,y));
        return r;
    };
    for (int y:O) {
        assert(get(a,y)==(y==A?one:y==C||y==V?get(a,V):Row{}));
        assert(get(b,y)==(y==C||y==V?one:Row{}));
        assert(get(d,y)==(y==D?one:Row{}));
        assert(get(e,y)==(y==E||y==V?one:Row{}));
        if (y!=A && y!=C && y!=D && y!=E && y!=U && y!=V) {
            assert(sum(fixed,y).empty());
            assert(sum(extra,y).empty());
        }
    }
    assert(P.group[195][34].size()==2);
    int g4=key(195,33,2);
    for(int y:P.group[194][35]) assert(get(g4,y).empty());
    for(int y:P.group[194][36]) if(bit(y)!=1) assert(get(g4,y).empty());
    Row alpha=get(g4,key(194,36,1));
    for(auto xs:{fixed,extra}) {
        Row r=alpha;
        if(xs==extra) plus_in(r,one);
        assert(sum(xs,U)==r);
        for(auto y:{V,C,E}) plus_in(r,sum(xs,y));
        assert(r.empty());
    }
    cout<<"PASS relative eta coefficients alpha, 1+alpha agree on both output bits"<<endl;
    int L=key(195,31,2), M=key(195,33,2);
    for (int y:{L,M,U}) for(int z:{L,M,U}) assert(!order.height[y][z]);
    for(int s=29;s<=33;++s) for(int x:P.group[196][s]) {
        bool l=x==key(196,29,4),m=x==key(196,29,1);
        assert(get(x,L)==(l?one:Row{}));
        assert(get(x,M)==(m?one:Row{}));
        if(!l && !m) assert(get(x,U).empty());
    }
    cout<<"PASS S(195,34)[3] nonzero in [29,34]"<<endl;
    // Generate all tails starting at 31. For each generator prescribe an
    // extension over the cone, after enlarging to [28,34].
    assert(P.group[194][31].size()==4 && P.group[194][32].size()==2);
    auto zero=[&](vector<int> inputs,bool adjust) {
        vector<int> obs;
        if(adjust) inputs.push_back(e);
        for (int n:{193,195}) for(int s=28;s<=34;++s) for(int y:P.group[n][s])
            if(any_of(inputs.begin(),inputs.end(),[&](int x){return order.height[x][y]>0;}))
                obs.push_back(y);
        for(int x:inputs) for(int y:inputs) assert(!order.height[x][y]);
        for(int x:obs) {
            for(int y:obs) assert(!order.height[x][y]);
            for(int y:inputs) assert(!order.height[x][y]);
        }
        if(adjust) inputs.pop_back();
        for(int y:obs) assert(sum(inputs,y)==(adjust && (y==E || y==V)?sum(inputs,E):Row{}));
    };
    zero({key(194,31,2),b,e},false);
    zero({key(194,31,4),key(196,28,16),key(196,29,4),key(196,29,8),d},true);
    zero({key(194,31,8)},false);
    zero({key(194,32,2)},false);
    for(int x:P.group[194][33]) zero({x},false);
    cout<<"PASS all stable (194,31+) tails through 34 have zero eta on [28,34]"<<endl;
}
