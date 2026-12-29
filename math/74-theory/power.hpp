void check(const Computation& c) {
    const Row one{0};
    auto bit=[](int j){ return 1u<<P.cells[j].i; };
    auto get=[&](int x,int y) {
        const int d=P.degree(x,y);
        assert(d==0 || d==2);
        assert(order.height[x][y]<=1);
        Row r;
        if (order.height[x][y]) for (const auto& [op,a]:c.operation(x,y)) {
            assert(op==alg.base[d]);
            plus_in(r,c.equations.reduce(a));
        }
        return r;
    };
    for (auto [n,s]:{pair{198,32},pair{199,32},pair{199,33}}) {
        for (int x:P.group[n][s]) for(int y:P.group[n][s+1]) {
            assert(!order.height[x][y]);
        }
    }
    const int t4=P.index(198,33,2);
    for (int s:{30,31}) for(int x:P.group[199][s]) {
        assert(!order.height[x][t4]);
    }
    const int a=P.index(199,29,0);
    for (int y:P.group[198][31]) assert(get(a,y).empty());
    for (int y:P.group[198][32]) {
        assert(get(a,y)==((bit(y)&5)?one:Row{}));
        for (int x:P.group[199][30]) {
            Id out=(bit(x)&12);
            assert(get(x,y)==((bit(y)&out)?one:Row{}));
        }
    }
    cout<<"PASS T32[5,8] enter from Y29 and Y30, and T33 bit 4 misses these short corrections"<<endl;
    for (int x:P.group[198][32]) {
        for (int y:P.group[199][33]) assert(get(x,y).empty());
        for (int y:P.group[199][34]) if (bit(y)&48) {
            assert(get(x,y)==((bit(y)==16 && bit(x)==16)?one:Row{}));
        }
    }
    for (int x:P.group[198][33]) for (int y:P.group[199][34])
        if (bit(y)&48)
            assert(get(x,y)==((bit(y)==32 && bit(x)==4)?one:Row{}));
    for (int s:{31,32}) for (int x:P.group[200][s]) {
        for (int y:P.group[199][34]) if (bit(y)==16) assert(get(x,y).empty());
    }
    cout<<"PASS eta from T32 and T33 to Y34 bits 16,32 and scalar at bit 16"<<endl;
}
