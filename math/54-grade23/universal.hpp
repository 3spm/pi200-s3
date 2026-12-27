// Low comparison on P attached to the coextension of eta.
// Grade-12 input, if used, is supported on Z12[2].
void check_universal23(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto W=[&](int s,Id b){return cell(202,s,b);};
    auto X=[&](int s,Id b){return cell(200,s,b);};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto entry=[&](int x,int y){
        Row a;
        if(!order.height[x][y])return a;
        int d=P.degree(x,y);
        assert(0<=d && d<=3 && d<=c.stored_width(P.gap(x,y)));
        assert(order.height[x][y]==1);
        for(auto& [i,r]:c.operation(x,y))if(i==alg.base[d]+(d==3))
            plus_in(a,c.equations.reduce(r));
        return a;
    };
    auto test=[&](const vector<int>& out){
        ac(out);
        vector<int> in;
        for(int n:{200,201,203})for(int s=12;s<17;s++)for(int x:P.group[n][s]){
            if(s==12 && x!=cell(201,12,2))continue;
            bool used=false;
            Row a;
            for(int y:out)if(order.height[x][y]){
                used=true;
                plus_in(a,entry(x,y));
            }
            if(used)in.push_back(x);
            assert(a.empty());
        }
        ac(in);
    };
    for(int s:{13,14,15})for(int y:P.group[202][s])
        if(s<15 || P.cells[y].i<4)test({y});
    test({W(17,4)});
    test({X(16,4),X(16,8),W(15,64)});
    int u=cell(199,17,2);
    test({u,X(16,4),X(17,2),W(15,32),W(16,1),W(16,8)});
    test({u,W(15,16),W(16,1),W(17,1),W(17,2)});
    // The W tests are read after successively clearing earlier layers.
    // No W cell changes the reading of any of these specified coordinates.
    for(int y:{W(16,1),W(16,8),W(17,1),W(17,2),W(17,4)})
        for(int s=15;s<P.cells[y].s;s++)for(int x:P.group[202][s])
            assert(!order.height[x][y]);
    // Primary d2 on W16, used after W15 has been removed.
    for(int x:P.group[202][16])
        assert(entry(x,cell(201,18,64))==(P.cells[x].i<3?Row{0}:Row{}));
    assert(P.group[202][15].size()==7 && P.group[202][16].size()==4);
    assert(P.group[202][17].size()==6 && P.group[201][12].size()==2);
    cout<<"PASS Moore coextension identities through W17 with Z12[2]"<<endl;
}
