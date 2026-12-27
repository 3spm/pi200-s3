// Work in the signed, minimal ordinary tower. The test at X32
// is the sum of coordinates 1 and 4.
void check(const Computation& c) {
    const Row one{0};
    auto bit=[](int j) { return 1u<<P.cells[j].i; };
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto Z=[](int s,Id b){return P.index(201,s,countr_zero(b));};
    assert(P.group[200][32].size()==9);

    // The two preferred lifts through 32. Read the primary Sq1 and
    // Sq2 from their respective initial cells to X30[64].
    int u=X(30,64);
    for (int n:{199,200}) {
        int x=P.index(n,29,2);
        for (int s=30;s<=32;++s) {
            for (int y:P.group[n-1][s]) {
                assert(order.height[x][y]<=1);
                assert(c.scalar(x,y).empty());
            }
            for (int y:P.group[200][s]) {
                if (s==32 && bit(y)!=1 && bit(y)!=4) continue;
                assert(order.height[x][y]==(y==u));
            }
        }
        const auto& op=c.operation(x,u);
        assert(op.size()==1 && op[0].first==alg.base[201-n] && op[0].second==one);
    }
    for (int s:{31,32}) {
        for (int y:P.group[199][s]) assert(!order.height[u][y]);
        for (int y:P.group[200][s]) assert(!order.height[u][y]);
    }
    // Each possible change of lift from 30 has zero primary
    // product in X31 and cannot reach either tested cell in X32.
    for (int n:{199,200}) {
        for (int x:P.group[n][30]) for (int y:P.group[200][31])
            assert(!order.height[x][y]);
        for (int s:{30,31}) for (int x:P.group[n][s]) for (int y:{X(32,1),X(32,4)})
            assert(!order.height[x][y]);
    }
    // Simultaneous raw coordinates of the boundary on Z28[8].
    int z=Z(28,8);
    for (int t=29;t<=32;++t) for (int y:P.group[200][t]) {
        assert(order.height[z][y]<=1);
        if (t<32) assert(c.scalar(z,y)==(y==u ? one : Row{}));
    }
    assert(c.scalar(z,X(32,1)).empty());
    assert(c.scalar(z,X(32,4))==one);
    // Through page three the boundary space is exactly
    // <13,8,64,256>. Allow two free coefficients on the first column.
    auto column=[&](int x,int t,Id mask,Id free=0) {
        for (int y:P.group[200][t]) {
            assert(order.height[x][y]<=1);
            if (!(bit(y)&free))
                assert(c.scalar(x,y)==(mask&bit(y) ? one : Row{}));
        }
    };
    assert(P.group[201][30].size()==5 && P.group[201][29].size()==5);
    column(Z(30,1),32,13,64+256);
    column(Z(30,2),32,8);
    column(Z(30,8),32,64+256);
    for (int b:{4,16}) column(Z(30,b),32,0);
    column(Z(29,1),31,6);
    for (int b:{2,4,8,16}) {
        column(Z(29,b),31,0);
        column(Z(29,b),32,(b==2 || b==4) ? 64 : 0);
    }
    cout << "PASS doubles of X29[4] and eta on Y29[4] give [5] = 1 at X32" << endl;

    // The only candidate at X30 has a lift with zero double to 34.
    auto Y=[](int s,Id b){return P.index(199,s,countr_zero(b));};
    for (int x:{X(30,1),X(30,2)}) for (int t=31;t<=34;++t) {
        for (int y:P.group[200][t]) assert(!order.height[x][y]);
        for (int y:P.group[199][t]) {
            assert(order.height[x][y]<=1);
            assert(c.scalar(x,y)==(y==Y(33,2) ? one : Row{}));
        }
    }
    // At X31 only 6 can lift through 34. It is a second boundary.
    assert(P.group[200][31].size()==3);
    for (int x:P.group[200][31]) {
        assert(order.height[x][Y(33,8)]==1);
        assert(c.scalar(x,Y(33,8))==one);
        assert(order.height[x][Y(34,32)]<=1);
        assert(c.scalar(x,Y(34,32))==(bit(x)==1 ? one : Row{}));
    }
    for (int x:P.group[200][32])
        assert(!order.height[x][Y(34,32)]);
    // At X32 the second kernel is supported on 1,4,8,64,256.
    for (int x:P.group[200][32]) {
        for (int y:P.group[199][34]) {
            assert(order.height[x][y]<=1);
            Id m=bit(x)==2 ? 1 : bit(x)==16 ? 4 : bit(x)==32 ? 72 : bit(x)==128 ? 64 : 0;
            assert(c.scalar(x,y)==((m&bit(y)) ? one : Row{}));
        }
        for (int y:P.group[200][33]) assert(!order.height[x][y]);
        if (bit(x)&(1+4+8+64+256))
            for (int y:P.group[200][34]) if (bit(y)!=1) assert(!order.height[x][y]);
    }
    for (int x:P.group[200][33]) for (int y:P.group[200][34]) assert(!order.height[x][y]);
    column(Z(32,1),34,1);
    cout << "PASS X30[3] lifts through X34 with zero double modulo boundaries" << endl;
}
