// Produce W16[6] by nu in the same splitting as the W17 tests.
void check_nu6(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto Y=[&](int j,Id b){return cell(199,j,b);};
    auto T=[&](int j,Id b){return cell(198,j,b);};
    auto W=[&](int j,Id b){return cell(202,j,b);};
    const Row zero{},one{0};
    auto entry=[&](int x,int y){
        if(P.cells[x].s>=P.cells[y].s||!order.height[x][y])return Row{};
        int d=P.degree(x,y);
        assert(d>=0 && d<=c.stored_width(P.gap(x,y)));
        assert(order.height[x][y]==1);
        Row r;
        for(auto& [a,v]:c.operation(x,y,0)) if(a==alg.base[d])plus_in(r,c.equations.reduce(v));
        return r;
    };
    // Every member of the upward closure of these inputs in stem 198
    // is a direct endpoint. Compare the scalar rows there.
    auto calc=[&](const vector<int>& ins,int end,Id out){
        vector<int> targets;
        ac(ins);
        for(int j=P.cells[ins[0]].s+1;j<=end;j++)for(int y:P.group[198][j]){
            bool used=false;
            Row r;
            for(int x:ins){
                if(order.height[x][y])used=true;
                plus_in(r,entry(x,y));
            }
            if(used)targets.push_back(y);
            assert(r==((j==end && ((1u<<P.cells[y].i)&out))?one:zero));
        }
        ac(targets);
    };
    vector<int> init{Y(15,1),Y(16,32),Y(16,64)};
    calc(init,20,0);
    // Read the product on W16 and the low bits of W17.
    for(int y:P.group[202][16]){
        bool set=y==W(16,2)||y==W(16,4);
        assert(entry(init[0],y)==(set?one:zero));
    }
    for(int x:init){
        assert(entry(x,W(17,1))==entry(x,W(17,2)));
        assert(entry(x,W(17,4)).empty());
    }
    for(int y:{W(17,1),W(17,2),W(17,4)}){
        for(int x:P.group[202][16])assert(!order.height[x][y]);
        for(int j:{15,16})for(int x:P.group[203][j])assert(!order.height[x][y]);
    }
    cout<<"PASS nu on Y15[1] with symbol W16[6]"<<endl;
}
