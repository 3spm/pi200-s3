// An auxiliary W15[32] product with prescribed W16 and W17 tests.
void check_nu32(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto Y=[&](int s,Id b){return cell(199,s,b);};
    auto W=[&](int s,Id b){return cell(202,s,b);};
    auto T=[&](int s,Id b){return cell(198,s,b);};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto entry=[&](int x,int y){
        Row a;
        if(!order.height[x][y])return a;
        int d=P.degree(x,y);
        assert(0<=d && d<=4 && d<=c.stored_width(P.gap(x,y)));
        assert(order.height[x][y]==1);
        for(auto& [i,r]:c.operation(x,y))if(i==alg.base[d])plus_in(a,c.equations.reduce(r));
        return a;
    };
    vector<int> init{Y(14,32),Y(15,4),Y(16,64)},inputs=init,outputs;
    int u=Y(16,8);
    inputs.push_back(u);
    ac(inputs);
    auto sum=[&](int y){
        Row a;
        for(int x:init)plus_in(a,entry(x,y));
        return a;
    };
    Row h=sum(T(18,4));
    for(int s=15;s<=20;s++)for(int y:P.group[198][s]){
        bool used=false;
        for(int x:inputs)if(order.height[x][y])used=true;
        if(used)outputs.push_back(y);
        Row v=entry(u,y);
        assert(v.empty() || v==Row{0});
        assert(sum(y)==(v.empty()?Row{}:h));
    }
    ac(outputs);
    // No other Y through 16 in this closure can change the product.
    for(int s:{15,16})for(int y:P.group[199][s])for(int x:inputs)
        assert(!order.height[x][y]);
    for(int y:P.group[202][15])assert(sum(y)==(y==W(15,32)?Row{0}:Row{}));
    assert(sum(W(16,1)).empty() && sum(W(16,8))==Row{0});
    assert(sum(W(17,1))==sum(W(17,2)) && sum(W(17,4)).empty());
    for(int y:{W(16,1),W(16,8),W(17,1),W(17,2),W(17,4)}){
        assert(entry(u,y).empty());
        for(int s=15;s<P.cells[y].s;s++)for(int x:P.group[202][s])
            assert(!order.height[x][y]);
    }
    for(int s:{14,15,16})for(int x:P.group[203][s]){
        assert(entry(x,W(16,1)).empty() && entry(x,W(16,8)).empty());
        assert(entry(x,W(17,1))==entry(x,W(17,2)) && entry(x,W(17,4)).empty());
    }
    cout<<"PASS nu lift from Y14[32] with prescribed coextension tests"<<endl;
}
