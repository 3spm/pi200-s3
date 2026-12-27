// The second V12 unit gives a connecting class starting at W16.
// The sum on W17 equals its bit 8 at W16.
void check_v12(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto W=[&](int s,Id b){return cell(202,s,b);};
    auto direct=[&](int x,int y) {
        Row a;
        assert(order.height[x][y]<=1);
        int d=P.degree(x,y);
        if(order.height[x][y])
            for(auto& [i,r]:c.operation(x,y))
                if(i==alg.base[d]) plus_in(a,c.equations.reduce(r));
        return a;
    };
    int v=cell(203,12,2);
    for(int j=13;j<=15;++j)for(int y:P.group[202][j])assert(!order.height[v][y]);
    Row force{ring.variable(30,1011),ring.variable(30,1012)};
    normalize(force);
    assert(direct(v,W(16,1))==c.equations.reduce(force));
    Row a;
    for(int j:{1,2})plus_in(a,direct(v,W(17,j)));
    assert(a==direct(v,W(16,8)));
    assert(!order.height[v][W(17,4)]);
    cout<<"PASS connecting image from V12[2] through W17"<<endl;
}
