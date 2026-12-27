// The double Moore comparison at W12[2], in the section 57 common chart.
void check_w12(const Computation& c) {
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto v=[&](int x,int y) {
        int d=P.degree(x,y);
        assert(order.height[x][y]<=1 && 0<=d && d<=2);
        Row a;
        for (auto& [k,r]:c.operation(x,y)) {
            assert(k==alg.base[d]);
            plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    const Row zero{},one{0};
    auto sum=[](Row a,const Row& b){plus_in(a,b);return a;};
    int z=u(201,12,2),w=u(202,12,2),p=u(201,15,8),q=u(202,15,8);
    Row e=v(u(201,13,4),u(202,16,2));
    for(int a=13;a<=15;a++)for(int n=201;n<=202;n++)
        for(int y:P.group[n][a]){
            Row r=v(w,y);
            if (y==p) assert(r==sum(one,e));
            else if (y!=u(202,15,16)&&y!=u(202,15,32)) assert(r.empty());
        }
    for(int a:{13,14})for(int n:{200,201,202})for(int y:P.group[n][a])
        assert(v(z,y).empty());
    assert(v(z,q).empty());
    for(int a:{13,14}){
        for(int x:P.group[201][a]){
            v(x,p);
            assert(v(x,q).empty());
        }
        for(int x:P.group[202][a]){
            auto r=(a==13&&(x==u(202,13,2)||x==u(202,13,4)))?one:zero;
            assert(v(x,p)==r && v(x,q)==r);
        }
        for(int x:P.group[203][a])assert(v(x,q).empty());
    }
    // For the source Moore input and the four-cell image, no
    // obstruction factor through 14 is in the upward closure.
    for(int a:{13,14})for(int n:{200,201,202})for(int y:P.group[n][a]){
        assert(!order.height[z][y]);
        assert(!order.height[w][y]);
    }
    // All correction factors in the downward closure of p and q lie
    // at 13 and form an antichain with the chosen initial factors.
    for(int a:{13,14})for(int n:{201,202,203})for(int y:P.group[n][a])
        if(order.height[y][p] || order.height[y][q]){
            assert(a==13 && !order.height[w][y] && !order.height[z][y]);
            assert(order.height[y][p]<=1 && order.height[y][q]<=1);
        }
    assert(v(z,p)==one);
    cout<<"PASS double Moore test on W12[2] at grade 15"<<endl;
}
