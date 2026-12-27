// Ordinary endpoint and crossing tests. In this file a mask on a
// source denotes a single unit unless otherwise stated.
void check_crossings(const Computation& c) {
    auto idx=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto col=[&](int n,int s,Id b,int g,Id expected,Id omit=0) {
        int x=idx(n,s,b);
        assert(expected<(1u<<P.group[n-1][s+g].size()));
        for (int y:P.group[n-1][s+g]) if (!(omit&bit(y))) {
            assert(order.height[x][y]<=1);
            assert(c.scalar(x,y)==((expected&bit(y)) ? Row{0} : Row{}));
        }
    };
    auto d2=[&](int n,int s,vector<Id> cols) {
        assert(cols.size()==P.group[n][s].size());
        for (int x:P.group[n][s]) col(n,s,bit(x),2,cols[P.cells[x].i]);
    };
    d2(201,33,{74,2,72,8,8,0});
    d2(201,34,{4,0,16,0,0,0});
    d2(200,35,{20,0,4,0,144,0,0});
    d2(200,36,{19,2,0,16,0,0,0});
    d2(200,37,{108,32,0,32,32,0});
    d2(200,38,{0,2,2,48,16,0,0});
    d2(199,38,{0,0,118,16,0,16});
    d2(199,39,{2,288,8,8,256,0,0,0});
    d2(199,40,{1,0,22,4,0,0,0,0});
    assert(P.group[199][37].size()==8 && P.group[199][39].size()==8);
    assert(P.group[199][40].size()==8);

    // The third columns in this block can be computed from one unit
    // without an earlier scalar path. "omit" allows the indicated
    // coordinates to vary.
    auto third=[&](int n,int s,Id b,Id target,Id omit=0) {
        int x=idx(n,s,b);
        for (int y:P.group[n-1][s+2]) assert(!order.height[x][y]);
        col(n,s,b,3,target,omit);
    };
    third(201,33,32,48);
    third(199,39,128,16);
    third(200,35,32,0);
    third(200,36,64,0,32);
    for (int y:P.group[199][38]) assert(!order.height[idx(200,35,32)][y]);

    // Failure by grade 39 and by grade 40 with all corrections allowed.
    assert(targets::ruled_out(c,200,35,32,{{38,1},{39,4},{39,64}}));
    assert(targets::ruled_out(c,200,36,64,{{40,128}}));
    cout << "PASS ordinary fourth losses from X35 and X36, d2 images at Y37..40" << endl;
}
