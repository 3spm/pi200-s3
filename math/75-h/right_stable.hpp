// The needed fourth entry is also a known second entry twenty stems higher.
void check(const Computation& c) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    int a=unit(174,29,4), b=unit(193,33,1);
    for (int s=30;s<=33;s++) for (int y:P.group[173][s]) {
        assert(order.height[a][y]<=1);
        if (s==33 && y==unit(173,33,8)) continue;
        if (s==33 && y==unit(173,33,4)) continue;
        assert(c.scalar(a,y).empty());
    }
    for (Id k : {1,4}) {
        int t=unit(173,33,k==1?4:8), u=unit(192,35,k);
        assert(order.height[a][t]==1 && order.height[b][u]==1);
        assert(c.scalar(a,t)==c.scalar(b,u));
    }
    int x=unit(174,29,1), z=unit(172,31,4);
    for (int u:{x,z}) for (int d=1;d<=4;d++) {
        for (int y:P.group[P.cells[u].n-1][P.cells[u].s+d]) {
            assert(order.height[u][y]<=1);
            if (d==4 && (P.cells[y].i==2 || P.cells[y].i==3)) continue;
            assert(c.scalar(u,y).empty());
        }
    }
    for(Id k:{4,8}){
        auto r=c.scalar(x,unit(173,33,k));
        plus_in(r,c.scalar(z,unit(171,35,k)));
        assert(r==(k==4?Row{}:Row{0}));
    }
    cout<<"PASS the two fourth columns by comparison with stems 193 and 172"<<endl;

    // Compare the Sq^2 entries of the eta cone at S(174,29)
    // with the scalar entries at S(196,33) in this same window.
    auto entry = [&](int x,int y) {
        assert(order.height[x][y] <= 1);
        Row r;
        if (order.height[x][y]) {
            int d = P.degree(x,y);
            assert(d == 0 || d == 2);
            for (auto& [op,row]:c.operation(x,y)) {
                assert(op == alg.base[d]);
                plus_in(r,c.equations.reduce(row));
            }
        }
        return r;
    };
    for (int s=29;s<=31;++s) for (int x:P.group[174][s]) {
        if (s == 29 && x != unit(174,29,1) && x != unit(174,29,4)) continue;
        for (int t=s+1;t<=32;++t) for (int y:P.group[175][t]) {
            Id bit = Id(1)<<P.cells[y].i;
            if (t==32 && bit!=1) continue;
            Row r=entry(x,y);
            if (x==unit(174,29,1) && t==31 && bit==4) {
                assert(r==Row{0});
            } else if (x==unit(174,29,4) && ((t==31 && (bit==1 || bit==4)) || t==32)) {
                assert(r==entry(unit(196,33,1),unit(195,t+4,bit)));
            } else {
                assert(r.empty());
            }
        }
    }
    int target=unit(195,36,1);
    assert(entry(unit(196,33,4),target).empty());
    for (int x:P.group[196][34]) assert(entry(x,target).empty());
    cout<<"PASS comparison of eta on S(174,29)[5] with the second and third scalar tests"<<endl;
}
