void check(const Computation& c) {
    const Row one{0}, zero{};
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto ac=[](const vector<int>& a){for(int i:a)for(int j:a)assert(!order.height[i][j]);};
    auto row=[&](int x,int y) {
        if(!order.height[x][y])return Row{};
        assert(order.height[x][y]==1);
        int d=P.degree(x,y);
        assert(0<=d && d<=3);
        Row r;
        for(auto &[k,q]:c.operation(x,y))if(k==alg.base[d]+(d==3))
            plus_in(r,c.equations.reduce(q));
        return r;
    };
    vector<int> I{at(200,20,1),at(200,21,2),at(199,21,1),at(199,22,1)};
    vector<int> O;
    ac(I);
    for(int n:{198,199,201})for(int s=21;s<=(n==201?22:25);s++)
        for(int y:P.group[n][s]){
            Row sum;
            bool used=false;
            for(int x:I)if(order.height[x][y]){
                used=true;
                plus_in(sum,row(x,y));
            }
            if(used)O.push_back(y);
            Id goal=n==201 && s==22 ? 24 : n==198 && s==25 ? 16 : 0;
            assert(sum==((goal&bit(y))?one:zero));
        }
    for(int y:P.group[198][26])if(!(bit(y)&12)){
        Row sum;
        for(int x:I)if(order.height[x][y]){
            O.push_back(y);
            plus_in(sum,row(x,y));
        }
        assert(sum.empty());
    }
    auto direct=[&](int y){
        O.push_back(y);
        Row sum;
        for(int x:I)plus_in(sum,row(x,y));
        return sum;
    };
    Row a=direct(at(198,26,4));
    plus_in(a,direct(at(198,26,8)));assert(a.empty());
    assert(direct(at(199,26,1))==one);
    for(int x:I)for(int y:{at(198,27,4),at(199,26,8)})assert(!order.height[x][y]);
    int q=at(199,24,2);
    I.push_back(q);
    ac(I);
    for(int n:{198,199})for(int s=25;s<=26;s++)for(int y:P.group[n][s]){
        assert(row(q,y)==(n==198 && s==26 && (bit(y)&12)?one:zero));
        if(order.height[q][y])O.push_back(y);
    }
    assert(!order.height[q][at(198,27,4)]);
    ac(O);
    cout<<"PASS Moore class, obstruction at 25 and corrections through 26"<<endl;
    vector<int> S{at(198,25,16)};
    for(int b:{1,2,4,16,32})S.push_back(at(199,26,b));
    for(int n:{198,199})for(int x:P.group[n][27])
        if(n==199||bit(x)!=4)S.push_back(x);
    vector<int> OUT;
    for(int s=26;s<=28;s++)for(int y:P.group[200][s]){
        for(int x:S)if(order.height[x][y]){
            assert(order.height[x][y]==1);
            assert(row(x,y)==((s==27 && bit(y)==32 && x==at(199,26,2)) ||
                              (s==28 && bit(y)==8 && x==at(199,27,4)) ||
                              (s==28 && bit(y)==2 && (x==at(198,27,1)||x==at(198,27,2))) ? one:zero));
            OUT.push_back(y);
        }
    }
    vector<int> A{at(201,25,2),at(201,25,8),at(201,26,1)};
    for(int x:A)
        for(int s=27;s<=28;s++)for(int y:P.group[200][s]){
            if(order.height[x][y])OUT.push_back(y);
            auto target=x==at(201,25,2)?(s==27?32:2):s==27?0:x==at(201,25,8)?10:2;
            assert(row(x,y)==((target&bit(y))?one:zero));
        }
    ac(OUT);
    for(int x:S)for(int y:OUT)if(order.height[x][y])A.push_back(x);
    ac(A);
    cout<<"PASS correction by Z25[2], Z25[8] and Z26[1] through 28"<<endl;
}
