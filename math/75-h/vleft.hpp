void check(const Computation& c) {
    int x=P.index(200,20,0);
    for(int n=199;n<=202;n++)for(int y:P.group[n][22]){
        if(!order.height[x][y])continue;
        assert(order.height[x][y]==1);
        for(auto &[k,r]:c.operation(x,y))assert(c.equations.reduce(r).empty());
    }
    cout<<"PASS all secondary entries from X20[1] to stems 199 through 202 vanish"<<endl;
    int a=P.index(199,22,4), b=P.index(202,24,4);
    if(order.height[a][b]){
        assert(order.height[a][b]==1);
        for(auto &[k,r]:c.operation(a,b))
            if(k==alg.base[4])assert(c.equations.reduce(r).empty());
    }
    cout<<"PASS secondary Sq4 entry from Y22[16] to W24[16] vanishes"<<endl;
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    const Row one{0},zero{};
    auto row=[&](int a,int b) {
        if(!order.height[a][b])return Row{};
        assert(order.height[a][b]==1);
        int d=P.degree(a,b);
        assert(0<=d && d<=2);
        Row r;
        for(auto &[k,q]:c.operation(a,b))if(k==alg.base[d])
            plus_in(r,c.equations.reduce(q));
        return r;
    };
    for(int n:{199,200})for(int y:P.group[n][22])
        assert(row(at(200,20,2),y).empty());
    for(int b:{4,16})
        assert(row(at(202,21,4),at(203,23,b))==(b==4?one:zero));
    auto ac=[](const vector<int>& a){for(int i:a)for(int j:a)assert(!order.height[i][j]);};
    vector<int> I{at(200,20,2),at(200,21,2),at(200,21,32),at(200,22,2)},O;
    ac(I);
    for(int s=21;s<=25;s++)for(int y:P.group[199][s]){
        Row sum;
        for(int z:I)if(order.height[z][y]){
            O.push_back(y);
            plus_in(sum,row(z,y));
        }
        if(s!=25 || P.cells[y].i!=0)
            assert(sum==((s==25 && ((1u<<P.cells[y].i)&12))?one:zero));
    }
    ac(O);
    for(int s:{23,24})for(int z:P.group[201][s])
        assert(row(z,at(200,26,4))==(z==at(201,23,4)?one:zero));
    int l=at(199,24,8), r=at(199,25,4);
    ac({l,r});
    I.clear();
    for(int s=21;s<=24;s++)for(int z:P.group[200][s]){
        if(order.height[z][l] || order.height[z][r])I.push_back(z);
        assert(row(z,l)==row(z,r));
    }
    ac(I);
    cout<<"PASS Y25[12] modulo 1, hidden left product on X20[2] and Z23[4] tests"<<endl;
}
