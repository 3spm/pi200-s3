// Normalized ordinary and Moore rows through 21, from grade 14.
void check_joint21(const Computation& c) {
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int s,Id b){return P.index(199,s,countr_zero(b));};
    auto Z=[](int s,Id b){return P.index(201,s,countr_zero(b));};
    auto ac=[](const vector<int>& S){
        for (int x:S) for (int y:S) assert(!order.height[x][y]);
    };
    const Row zero{},one{0};
    auto get=[&](int x,int y){
        if (!order.height[x][y]) return Row{};
        int d=P.degree(x,y);
        assert((d==0 || d==1) && d<=c.stored_width(P.gap(x,y)));
        const auto& op=c.operation(x,y,0);
        if (op.empty()) return Row{};
        assert(op.size()==1 && op[0].first==alg.base[d]);
        return c.equations.reduce(op[0].second);
    };
    assert(P.group[200][14].size()==7 && P.group[200][15].size()==9);
    vector<int> S{X(14,8),X(14,32)};
    for (int s=15;s<=20;++s) for (int x:P.group[200][s]) S.push_back(x);
    auto check_early=[&](int y,Id mask) {
        for (int x:S) {
            assert(order.height[x][y]<=1);
            bool hit=P.cells[x].s==15 && ((1u<<P.cells[x].i)&mask);
            assert(get(x,y)==(hit?one:zero));
            if(!hit) assert(!order.height[x][y]);
        }
    };
    check_early(Y(17,8),65);
    check_early(Y(18,64),128);
    for (int n:{200,201}) for (int x:P.group[n][15])
        for (int y:{X(14,8),X(14,32)}) assert(!order.height[y][x]);
    for (int s=15;s<=17;++s) for(int y:P.group[200][s]){
        for (int x:S) {
            assert(order.height[x][y]<=1);
            bool hit=(y==X(17,64)&&(x==X(15,1)||x==X(15,64))) ||
                     ((y==X(17,2)||y==X(17,8))&&x==X(15,4));
            assert(get(x,y)==(hit?one:zero));
            if(!hit) assert(!order.height[x][y]);
        }
        // A top correction in grade 16 has no adjacent scalar.
        for (int x:P.group[201][16]) assert(!order.height[x][y]);
        assert(order.height[Z(15,1)][y]<=1);
        assert(get(Z(15,1),y)==((y==X(17,2)||y==X(17,8))?one:zero));
    }
    int A=X(21,16),B=X(21,32),u=X(15,4),v=Z(15,1);
    for(int z:{X(17,2),X(17,8)}) {
        assert(!order.height[z][X(19,8)] && !order.height[z][Y(21,16)]);
        for(int x:S) if(x!=u && x!=X(15,128)) assert(!order.height[x][z]);
        for(int j=15;j<=16;++j) for(int x:P.group[201][j])
            if(x!=v) assert(!order.height[x][z]);
        assert(order.height[z][A]==1 && order.height[z][B]==1);
    }
    vector<vector<int>> tests{{Y(21,2)},{Y(21,8),Y(20,1)},
        {Y(21,1),Y(20,1)},{A,B,Y(21,16),X(19,8)}};
    for (auto out:tests) {
        bool moore=out[0]==A;
        vector<int> in;
        if(moore) for (int s=15;s<=20;++s) for (int x:P.group[201][s])
            S.push_back(x);
        Row pair65,pair4;
        ac(out);
        for (int x:S) {
            if (x==X(15,128)) continue;
            bool used=false;
            Row r;
            for (int y:out) {
                if (P.degree(x,y)<0) assert(!order.height[x][y]);
                if (!order.height[x][y]) continue;
                used=true;
                if ((x==u || x==v)&&(y==A||y==B)) {
                    assert(order.height[x][y]==2);
                    int mask=0;
                    c.middle(x,y,left_stem,right_stem,[&](int z){
                        assert(z==X(17,2)||z==X(17,8));
                        mask|=1<<P.cells[z].i;
                        assert(order.height[x][z]==1&&order.height[z][y]==1);
                        assert(get(x,z)==one&&get(z,y)==one);
                    });
                    assert(mask==10);
                } else assert(order.height[x][y]==1);
                plus_in(r,get(x,y));
            }
            if(used && !(moore&&(x==X(17,2)||x==X(17,8)))) in.push_back(x);
            if(x==X(15,1)||x==X(15,64)) plus_in(pair65,r);
            else if(moore&&(x==u||x==v)) plus_in(pair4,r);
            else assert(r.empty());
        }
        ac(in);
        assert(pair65.empty()&&pair4.empty());
    }
    cout<<"PASS joint ordinary and Moore obstructions through 21 from 14"<<endl;
}
