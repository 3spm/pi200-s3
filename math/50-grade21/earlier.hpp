// The old simultaneous lifts through 18 also control the next obstruction.
void check_earlier(const Computation& c) {
    auto L=[](int s, Id b){return P.index(189,s,countr_zero(b));};
    auto N=[](int s, Id b){return P.index(188,s,countr_zero(b));};
    const vector<int> S{L(12,2),L(13,1),L(14,2),L(15,4),L(16,32)};
    vector<int> T;
    for (int i:S) {
        for (int j:S) assert(!order.height[i][j]);
        assert(!order.height[i][N(19,16)]);
    }
    for (int s=13;s<=19;++s) for (int j:P.group[188][s]) {
        bool used=false;
        for (int i:S) if (P.cells[i].s<s) {
            assert(order.height[i][j]<=1);
            used |= order.height[i][j]!=0;
        }
        if (used) T.push_back(j);
    }
    for (int i:T) for (int j:T) assert(!order.height[i][j]);
    for (int i:S) {
        Row r=c.scalar(i,N(17,4));
        plus_in(r,c.scalar(i,N(19,2)));
        plus_in(r,c.scalar(i,N(19,8)));
        assert(r.empty());
    }
    auto nu=[](int i){
        Id a=0;
        for (auto [j,v]:P.cells[i].out)
            if (P.degree(i,j)==4 && (v&1)) a^=1u<<P.cells[j].i;
        return a;
    };
    assert(!nu(L(12,2)) && !nu(L(13,1)));
    for (int i:P.group[188][20])
        assert(nu(i)==(i==N(20,2) ? 1u : 0u));
    cout << "PASS two starts through grade 19 and the detecting nu column" << endl;
}
