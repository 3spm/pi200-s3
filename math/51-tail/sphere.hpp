// Four layers of the sphere tower in the Lin basis.
void check(const Computation& c) {
    auto bit=[](int j) { return 1u<<P.cells[j].i; };
    const Row zero{}, one{0};
    auto column=[&](int n,int s,Id input,int g,Id mask) {
        int x=P.index(n,s,countr_zero(input));
        assert(mask<(1u<<P.group[n-1][s+g].size()));
        for (int y:P.group[n-1][s+g]) {
            assert(order.height[x][y]<=1);
            assert(c.scalar(x,y)==((bit(y)&mask) ? one : zero));
        }
    };
    auto second=[&](int n,int s,vector<Id> cols) {
        assert(P.group[n][s].size()==cols.size());
        for (int x:P.group[n][s]) column(n,s,bit(x),2,cols[P.cells[x].i]);
    };
    assert(P.group[195][37].size()==2 && P.group[195][38].size()==5);
    second(195,35,{1,4,0,0});
    second(195,36,{0,1,0,0,0});
    second(196,35,{1,0,0});
    second(196,36,{0,8,8});
    column(195,35,4,3,0);
    column(195,35,8,3,0);
    column(196,35,2,3,0);
    column(196,35,4,3,8);
    for (int n:{195,196}) for (int x:P.group[n][35])
        for (int y:P.group[n][36]) assert(!order.height[x][y]);
    for (int n:{194,195}) for (int x:P.group[n][37])
        for (int y:P.group[n][38]) assert(!order.height[x][y]);

    // Each input here has a lift in its upward closure. Every additional
    // cell in the same stem is terminal, with a direct or absent edge.
    // Except at bit 8 its degree-one operation vanishes.
    for (auto [s,mask]:vector<pair<int,Id>>{{35,12},{36,29},{37,3}}) {
        for (int x:P.group[195][s]) if (bit(x)&mask) {
            for (int t=s+1;t<=38;++t) {
                for (int y:P.group[194][t]) {
                    assert(order.height[x][y]<=1);
                    assert(c.scalar(x,y).empty());
                }
                for (int y:P.group[195][t]) {
                    if (t<38) assert(!order.height[x][y]);
                    assert(order.height[x][y]<=1);
                    if (bit(y)==8) continue;
                    for (const auto& [a,r]:c.operation(x,y))
                        assert(c.equations.reduce(r).empty());
                }
            }
        }
    }
    cout << "PASS sphere quotient in stem 195, lengths 2+4+1+4 and zero doubling" << endl;
}
