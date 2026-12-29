// Right product on the lift starting on X21[8].
void check(const Computation& c) {
    int x=P.index(200,21,3);
    assert(P.group[201][22].size()==5 && P.group[201][23].size()==6);
    for(int s:{22,23})for(int y:P.group[201][s]){
        assert(order.height[x][y]<=1);
        Row sum;
        if(order.height[x][y])for(auto&[op,q]:c.operation(x,y)){
            assert(op==alg.base[2]);
            plus_in(sum,c.equations.reduce(q));
        }
        assert(sum==((s==23 && P.cells[y].i==3)?Row{0}:Row{}));
    }
    for(int z:P.group[200][22])
        assert(!order.height[z][P.index(201,23,3)]);
    cout<<"PASS direct eta test on X21[8] through 23"<<endl;
}
