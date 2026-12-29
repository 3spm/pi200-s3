void check(const Computation& c) {
    auto unit = [](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    // Coefficient of the scalar, Sq^1, Sq^2 or Sq^4 respectively.
    // The latter evaluates on the primitive xi_1^4, at Milnor index zero.
    auto direct = [&](int x,int y,int wanted) {
        assert(order.height[x][y] <= 1);
        Row r;
        if (order.height[x][y]) {
            int d = P.degree(x,y);
            assert(d == 0 || d == 1 || d == 2 || d == 4);
            for (auto& [op,row]:c.operation(x,y)) if (op == alg.base[d])
                plus_in(r,c.equations.reduce(row));
        }
        if (wanted == 0) assert(r.empty());
        if (wanted == 1) assert(r == Row{0});
    };
    if (right_stem < 200) {
        for (int x:{unit(180,26,1),unit(180,27,1),unit(180,27,2)})
            for (int t=P.cells[x].s+1;t<=28;++t)
                for (int y:P.group[180][t]) direct(x,y,0);
        for (int s=26;s<=29;++s) for (int x:P.group[180][s])
            direct(x,unit(179,30,32),0);
        cout<<"PASS doubles of the three late inputs and the bit 32 test"<<endl;
        int a = unit(180,22,4), b = unit(180,23,4), d = unit(180,23,8);
        for (int s=22;s<=27;++s) for (int x:P.group[180][s]) {
            direct(x,unit(179,25,2),x == a);
            direct(x,unit(179,27,2),x == b);
            direct(x,unit(179,28,2),x == b ? -1 : x == d);
            if (x != a && x != b && x != d)
                for (int t=s+1;t<=26;++t) for (int y:P.group[181][t])
                    assert(!order.height[x][y]);
        }
        cout<<"PASS eta product from grade 22"<<endl;
        a = unit(180,29,4);
        b = unit(180,29,32);
        for (int s=28;s<=31;++s) for (int x:P.group[180][s]) {
            if (s == 28 && x != unit(180,28,2)) continue;
            direct(x,unit(179,31,4),x == a);
            direct(x,unit(179,32,32),x == a ? -1 : x == b);
            if (x != a && x != b)
                for (int t=s+1;t<=31;++t) for (int y:P.group[183][t]) {
                    if (t == 31 && (y==unit(183,31,2) || y==unit(183,31,8))) continue;
                    direct(x,y,0);
                }
        }
        cout<<"PASS nu product from grade 28"<<endl;
    } else {
        int a = unit(200,29,4), b = unit(202,26,1), d = unit(202,26,2);
        for (int n:{200,202}) for (int s=(n==200?29:25);s<=30;++s)
            for (int x:P.group[n][s]) {
                if (n==200 && s==29 && x!=a) continue;
                direct(x,unit(201,28,2),x == d);
                direct(x,unit(201,30,16),x == d ? -1 : x == a || x == b);
                direct(x,unit(201,31,2),x == b);
            }
        cout<<"PASS eta product of the temporary class"<<endl;
    }
}
