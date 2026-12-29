// Original coordinates.
void check(const Computation& c) {
    int x=P.index(200,22,2); // unit 4
    auto test=[&](int i,int j,int d){
        if(!order.height[i][j])return;
        assert(order.height[i][j]==1 && P.degree(i,j)==d);
        for(const auto& [k,r] : c.operation(i,j))
            if(k==alg.base[d])assert(c.equations.reduce(r).empty());
    };
    // A lift through 24 on just the prescribed input in the Moore source.
    for(int s:{23,24}) {
        for(int y:P.group[199][s])test(x,y,0);
        for(int y:P.group[200][s])test(x,y,1);
    }
    for(int i:P.group[200][23])
        for(int j:P.group[200][24])test(i,j,1);
    for(int i:P.group[201][21])
        for(int j:P.group[200][23])test(i,j,0);
    cout<<"PASS X22[4] has a Moore extension through 24, h0 X23 = d2 Z21 = 0"<<endl;
}
