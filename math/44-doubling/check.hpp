// Scalar coordinates in placement zero, in the order of the signed calculation.
void check(const Computation& c) {
    for (int x : {P.index(201,16,3), P.index(201,16,4), P.index(200,16,2)})
        for (int y : P.group[P.cells[x].n][17])
            assert(!order.height[x][y]);

    // Connecting image of Z14[16], retaining both layers.
    int x=P.index(201,14,4);
    for (auto [s,mask] : vector<pair<int,int>>{{16,4},{17,102}}) {
        for (int y : P.group[200][s]) {
            assert(order.height[x][y]<=1);
            Row expected=(mask >> P.cells[y].i & 1) ? Row{0} : Row{};
            assert(c.scalar(x,y)==expected);
        }
    }

    // Every remaining coefficient of a primary comparison parameter is
    // a linear test on ordinary secondary operations, possibly affine.
    using Test=tuple<int,int,int,vector<array<int,6>>>;
    int count=0;
    for (auto& [s,mask,parameter,terms] : vector<Test>{
        #include "mixed.inc"
    }) {
        Row r;
        for (auto [d,n,t,i,j,k] : terms) {
            if (d<0) {
                plus_in(r,Row{0});
                continue;
            }
            int u=P.index(n,t,i), v=P.index(n+d-1,t+2,j);
            assert(0<=k && k<alg.count[d]);
            for (auto& [a,q] : c.operation(u,v))
                if (a==alg.base[d]+k) plus_in(r,q);
        }
        assert(c.equations.reduce(r).empty());
        ++count;
    }
    assert(count==36);
    cout << "Verified the connecting image and " << count
         << " comparison coefficients.\n";
}
