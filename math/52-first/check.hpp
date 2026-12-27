// On the two-cell Moore source the bottom contributes Sq^1 and
// the top contributes the scalar when the obstruction is read on top.
void check(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    const vector<int> X{cell(200,15,1),cell(200,15,4),cell(200,15,64)};
    const vector<int> Z{cell(201,15,1),cell(201,15,2)};
    const Row zero{}, one{0};
    auto direct=[&](int x,int y) {
        int d=P.degree(x,y);
        assert((d==0 || d==1) && order.height[x][y]<=1);
        const auto& op=c.operation(x,y);
        if (op.empty()) return Row{};
        assert(op.size()==1 && op[0].first==alg.base[d]);
        return c.equations.reduce(op[0].second);
    };

    // No later ordinary or Moore correction contributes on these outputs.
    for (int s=16; s<=18; ++s) for (int y : P.group[200][s]) {
        for (int t=16; t<s; ++t) for (int n : {200,201})
            for (int u : P.group[n][t]) assert(!order.height[u][y]);
        for (int u : P.group[200][15]) assert(order.height[u][y]<=1);
        for (int u : P.group[201][15]) assert(order.height[u][y]<=1);
        Id b=1u<<P.cells[y].i;
        Row total;
        for (int x : {X[0],X[1],X[2],Z[0],Z[1]}) {
            Row v=direct(x,y);
            if (s==17) {
                Id mask=x==X[0] || x==X[2] ? 64 : x==Z[1] ? 0 : 10;
                assert(v==((b&mask) ? one : zero));
            }
            plus_in(total,v);
        }
        if (s==18 && b==8) {
            Row p={ring.variable(30,1011),ring.variable(30,1012)};
            normalize(p);
            assert(total==c.equations.reduce(p));
        } else assert(total.empty());
    }
    // X15[69] passes the first two ordinary obstructions.
    // The second and third images on 1 and 64 agree.
    for (int s=16; s<=18; ++s) for (int y : P.group[199][s]) {
        Id b=1u<<P.cells[y].i;
        for (int x : X) {
            bool hit=x!=X[1] && ((s==17 && b==8) || (s==18 && b==32));
            assert(direct(x,y)==(hit ? one : zero));
        }
        for (int x : P.group[200][16]) assert(!order.height[x][y]);
        if (s==18 && b==64) assert(direct(cell(200,15,128),y)==one);
    }
    cout << "PASS Moore bottom 69, top 3 at 15, obstruction at 18 equals "
         << "8 times (p1011 + p1012)" << endl;
}
