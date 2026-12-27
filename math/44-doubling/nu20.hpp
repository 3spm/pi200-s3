// A third test at V20. The same D15 coordinates occur in both grades.
void check_nu20(const Computation& c) {
    auto D=[](int s,Id b){return P.index(204,s,countr_zero(b));};
    auto V=[](int s,Id b){return P.index(203,s,countr_zero(b));};
    // Primary nu on Z13 measures the ambiguity of the top symbol.
    assert(P.group[201][13].size()==6);
    for (int z : P.group[201][13]) {
        Id col=0;
        for (auto [y,v] : P.cells[z].out)
            if (P.cells[y].n==204 && (v&1)) col ^= 1u<<P.cells[y].i;
        int i=P.cells[z].i;
        assert(col==(i==0 ? 24u : i==1 ? 8u : 0u));
    }
    const vector<int> S={D(14,8),D(14,16),D(14,32),D(15,1),D(15,2)};
    const vector<int> T={V(18,8),V(18,4),V(20,16)};
    for (auto& layer : {S,T})
        for (int u : layer) for (int v : layer)
            assert(!order.height[u][v]);
    for (int y : T) {
        for (int s=15; s<P.cells[y].s; ++s)
            for (int z : P.group[204][s])
                if (find(S.begin(),S.end(),z)==S.end()) assert(!order.height[z][y]);
        for (int x : S) assert(order.height[x][y]<=1);
    }

    Row p={ring.variable(30,1011),ring.variable(30,1012)};
    normalize(p);
    p=c.equations.reduce(p);
    // p=1 by the degree-73 comparison. The two other rows q,r are free.
    const Row q=c.scalar(D(15,1),V(20,16)), r=c.scalar(D(15,2),V(20,16));
    const Row zero{}, one{0};
    const vector<vector<Row>> cols={
        {p,zero,q}, {zero,zero,zero}, {zero,zero,zero},
        {p,zero,q}, {zero,one,r}
    };
    for (int i=0; i<5; ++i) for (int j=0; j<3; ++j)
        assert(c.scalar(S[i],T[j])==cols[i][j]);
    cout << "PASS common D15 corrections and the bit-16 test at V20" << endl;
}
