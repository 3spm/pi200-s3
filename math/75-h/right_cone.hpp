void check(const Computation& c) {
    auto unit = [](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto test = [&](int s,Id b,Id allowed,bool exact) {
        int x = unit(183,s,b);
        // In C eta the bottom's ordinary scalar and the operation
        // Sq^2 to the top are the two possible obstruction columns.
        for (int n : {182,184}) for (int t : {s+1,s+2}) {
            for (int y : P.group[n][t]) {
                assert(order.height[x][y] <= 1);
                Row r;
                if (order.height[x][y]) {
                    int d = P.degree(x,y);
                    assert(d == n-182);
                    for (auto& [op,row]:c.operation(x,y)) {
                        assert(op == alg.base[d]);
                        plus_in(r,c.equations.reduce(row));
                    }
                }
                bool possible = t == s+2 && n == 184 && ((allowed>>P.cells[y].i)&1);
                if (!possible) assert(r.empty());
                else if (exact) assert(r == Row{0});
            }
        }
    };
    assert(P.group[184][31].size() == 4);
    test(28,1,0,true);
    test(28,2,16,false);
    test(29,1,2,true);
    test(29,16,4,true);
    test(29,32,8,true);
    cout<<"PASS eta-cone second columns at 28 and 29"<<endl;
}
