// Replay in the section 45 window.
void check_q5(const Computation& c){
    auto W=[](int j,Id b){return P.index(202,j,countr_zero(b));};
    auto V=[](int j,Id b){return P.index(203,j,countr_zero(b));};
    const Row zero{},one{0};
    Row q=c.scalar(V(14,1),W(16,2));
    for(int x:P.group[203][14])for(int y:P.group[202][16]){
        assert(order.height[x][y]<=1);
        assert(c.scalar(x,y)==(x==V(14,1)&&(y==W(16,2)||y==W(16,4))?q:zero));
    }
    for(int j:{14,15})for(int x:P.group[202][j])for(int y:P.group[202][j+1])
        assert(!order.height[x][y]);
    for(int x:P.group[202][14])for(int y:P.group[202][16]){
        assert(order.height[x][y]<=1);
        Row r;
        for(auto& [a,v]:c.operation(x,y,0))if(a==alg.base[1])
            plus_in(r,c.equations.reduce(v));
        assert(r==(x!=W(14,4)&&(y==W(16,2)||y==W(16,4))?one:zero));
    }
    cout<<"PASS Moore top test at W16"<<endl;
}
