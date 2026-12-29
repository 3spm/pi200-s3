// Right eta on a partial sphere lift starting in S(195,23).
void check(const Computation& c) {
    int y=P.index(196,25,1);
    assert(P.group[195][23].size()==5 && P.group[195][24].size()==3);
    for(int s:{23,24}) for(int x:P.group[195][s]) {
        assert(order.height[x][y]<=1);
        for(const auto& [op,q]:c.operation(x,y)) {
            assert(op==alg.base[2]);
            assert(c.equations.reduce(q).empty());
        }
    }
    // The primary stable image of the preimage c16 is zero in every bit.
    assert(P.group[196][25].size()==4);
    for(int x:P.group[195][24]) for(int z:P.group[196][25]) {
        assert(order.height[x][z]<=1);
        for(const auto& [op,q]:c.operation(x,z)) {
            assert(op==alg.base[2]);
            assert(c.equations.reduce(q).empty());
        }
    }
    // The only possible primary eta output one grade earlier is 4.
    for(int x:P.group[195][23]) for(int z:P.group[196][24]) {
        assert(order.height[x][z]<=1);
        Row r;
        for(const auto &[op,q]:c.operation(x,z)){
            assert(op==alg.base[2]);
            plus_in(r,c.equations.reduce(q));
        }
        assert(r==((P.cells[x].i==0 && P.cells[z].i==2)?Row{0}:Row{}));
    }
    cout<<"PASS stable eta into S(196,25)[2] from grades 23 and 24"<<endl;
}
