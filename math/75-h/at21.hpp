void check(const Computation& c) {
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    int x=at(200,17,64), w=at(202,16,2), z=at(201,18,64);
    int a=at(200,17,2), b=at(200,17,32);
    auto ac=[](const vector<int>& v){
        for(int i:v)for(int j:v)assert(!order.height[i][j]);
    };
    auto project=[&](const vector<int>& v,int y){
        Row r;
        for(int i:v)if(order.height[i][y]){
            assert(order.height[i][y]==1);
            int d=P.degree(i,y);
            assert(d==0 || d==2);
            for(auto &[k,q]:c.operation(i,y))if(k==alg.base[d])
                plus_in(r,c.equations.reduce(q));
        }
        return r;
    };
    ac({a,b,x,w});
    vector<int> outs;
    for(int s=17;s<=22;s++)for(int y:P.group[199][s]){
        for(int i:{x,a,b})if(order.height[i][y])outs.push_back(y);
        assert(project({x,a,b},y).empty());
        if(s<22)assert(!order.height[x][y]);
        else assert(project({x},y)==(y==at(199,22,8)?Row{0}:Row{}));
    }
    ac(outs);
    cout<<"PASS X17[64] hits Y22[8] and X17[98] lifts through 22"<<endl;
    for(int s=17;s<=19;s++)for(int y:P.group[201][s]){
        for(int i:{x,a,b,w})if(order.height[i][y])outs.push_back(y);
        assert(project({x,w},y).empty());
        assert(project({x},y)==(y==z?Row{0}:Row{}));
        bool on=y==at(201,19,2)||y==at(201,19,4);
        assert(project({a,b,x,w},y)==(on?Row{0}:Row{}));
    }
    ac(outs);
    cout<<"PASS eta products corrected by W16[2] through 19 are zero and Z19[6]"<<endl;
    for(int i:P.group[203][18])for(int y:P.group[202][20])
        assert(!order.height[i][y]);
    cout<<"PASS no second images into W20"<<endl;
}
