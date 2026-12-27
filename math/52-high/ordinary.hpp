// Short columns in the ordinary window of section 49.
void check52(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto direct=[&](int x,int y) {
        int d=P.degree(x,y);
        assert(0<=d && d<=2 && order.height[x][y]<=1);
        const auto& op=c.operation(x,y);
        if (op.empty()) return Row{};
        assert(op.size()==1 && op[0].first==alg.base[d]);
        return c.equations.reduce(op[0].second);
    };
    auto col=[&](int n,int s,Id b,int gap,Id mask,Id omit=0) {
        int x=cell(n,s,b);
        assert(mask<(1u<<P.group[n-1][s+gap].size()));
        for (int y:P.group[n-1][s+gap]) if (!(omit&bit(y)))
            assert(direct(x,y)==((mask&bit(y)) ? Row{0} : Row{}));
    };
    auto d2=[&](int n,int s,vector<Id> cols) {
        assert(cols.size()==P.group[n][s].size());
        for (int x:P.group[n][s]) col(n,s,bit(x),2,cols[P.cells[x].i]);
    };
    auto d3=[&](int n,int s,Id b,Id mask,Id omit=0) {
        int x=cell(n,s,b);
        for (int y:P.group[n-1][s+2]) assert(!order.height[x][y]);
        col(n,s,b,3,mask,omit);
    };

    // Boundaries through grade 36.
    d2(200,29,{8,0,0,0,0});
    d2(200,30,{0,0,0,12,0,0,0});
    d2(200,31,{8,8,8});
    d2(200,32,{0,1,0,0,4,72,0,64,0});
    d2(200,33,{23,0,2,0,4,0,0,0});
    d2(200,34,{0,64,64,64});
    d2(199,36,{1,1,0,32,48,16,0,0});
    d3(200,29,2,1);
    d3(200,33,2,4,67);
    d3(200,33,128,128);
    // X31[5] has matching second columns. No path through the
    // middle layers can affect the bit of weight 32 on Y34.
    int t=cell(199,34,32);
    for (int y:P.group[199][33]) assert(!order.height[y][t]);
    for (int y:P.group[200][32]) assert(direct(y,t).empty());
    for (Id b:{1,4})
        assert(direct(cell(200,31,b),t)==(b==1 ? Row{0} : Row{}));
    cout << "PASS ordinary incoming columns at Y32 and Y34..36" << endl;

    // Hidden eta at Y32 and earlier boundaries at X34.
    d2(199,32,{0,8,8,8});
    d2(201,31,{0,0,32,64,0});
    d2(201,32,{1,0,0,0,12,0,0,0});
    for (Id b:{1,2,16}) d3(201,31,b,0);
    for (int s:{32,33}) for (int x:P.group[199][s])
        for (int y:P.group[200][s+1]) assert(!order.height[x][y]);
    for (Id b:{2,4}) for (int y:P.group[200][34])
        assert(direct(cell(199,32,b),y)==(bit(y)==b ? Row{0} : Row{}));
    cout << "PASS hidden eta Y32[6] to X34[6], d2 and d3 into X34" << endl;
}
