// Synchronize the readings of Y18 for a boundary supported on Y17[4].
void check_bridge(const Computation& c) {
    int a=P.index(199,16,5), b=P.index(199,17,2);
    for(int y:P.group[199][17]){
        if(y==b){
            assert(order.height[a][y]==1);
            const auto& op=c.operation(a,y);
            assert(op.size()==1 && op[0].first==alg.base[1]);
            assert(c.equations.reduce(op[0].second)==Row{0});
        } else assert(!order.height[a][y]);
        for(int z:P.group[199][18])assert(!order.height[y][z]);
    }
    for(int z:P.group[199][18])assert(!order.height[a][z]);
    cout<<"PASS common projection to Y18 over Y17[4]"<<endl;
}
