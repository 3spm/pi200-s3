// A comparison lifting D14[32] through 20 via the Moore lift of sigma^2.
void check_sigma20(const Computation& c) {
    auto U=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    const int x=U(189,13,2), v=U(189,16,32), a=U(188,18,8);
    const int paid=U(189,16,8), z=U(190,14,2);
    const Row one{0}, zero{};

    // Through 16 doubling the lift can only reach a paid image.
    for (int s=14; s<=16; ++s) for (int y : P.group[189][s])
        if (y!=paid) assert(!order.height[x][y]);
    for (int y : P.group[189][16])
        assert(c.scalar(z,y)==(y==paid ? one : zero));

    // Through 19 all possible obstruction cells are incomparable.
    // The entry from x to a is arbitrary. Correct it with v.
    vector<int> targets;
    for (int t=14; t<=19; ++t) for (int y : P.group[188][t]) {
        bool allowed=y==a || y==U(188,19,4) || y==U(188,19,64);
        for (int u : {x,v}) if (P.cells[u].s<t)
            assert(order.height[u][y]<=int(allowed));
        if (allowed) {
            for (int q : targets) assert(!order.height[q][y]);
            targets.push_back(y);
        }
    }
    assert(c.scalar(v,a)==one);

    // H16 on the Moore bottom and the ordinary h0 and sigma columns.
    auto square=[](int x,int degree){
        Id v=0;
        for (auto [y,b] : P.cells[x].out)
            if (P.degree(x,y)==degree && (b&1)) v^=1u<<P.cells[y].i;
        return v;
    };
    assert(square(x,16)==32);
    for (int y : {U(188,19,4),U(188,19,64)}) {
        assert(!square(y,16));
        assert(!square(y,1));
    }
    assert(P.group[189][17].size()==3);
    for (int u : P.group[189][17]) assert(!square(u,8));
    for (int u : P.group[189][18])
        assert(square(u,8)==(u==U(189,18,32) ? 2u : 0u));
    assert(!square(U(196,19,2),8));
    for (int u : P.group[197][17]) for (int y : P.group[196][19])
        assert(c.scalar(u,y)==zero);
    cout << "PASS Moore lift from stem 189 and primary comparisons for D14[32]" << endl;
}
