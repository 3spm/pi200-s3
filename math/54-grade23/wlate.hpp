// s=16..26, d<=2 through gap 6, d=0 through gap 9
void check_wlate(const Computation &c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto Y=[&](int j,Id b){return cell(199,j,b);};
    auto T=[&](int j,Id b){return cell(198,j,b);};
    auto X=[&](int j,Id b){return cell(200,j,b);};
    auto Z=[&](int j,Id b){return cell(201,j,b);};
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
    // This second scalar check can also be run in the early window.
    for(int x:P.group[200][24])for(int y:P.group[201][25])assert(entry(x,y).empty());
    for(int j=17;j<=20;j++)for(int x:P.group[199][j]){
        if(j==17&&x!=Y(17,4))continue;
        if(j==18&&((1u<<P.cells[x].i)&23u))continue;
        if(x==Y(18,8))assert(entry(x,T(21,2))==one);
        else assert(!order.height[x][T(21,2)]);
    }
    vector<int> tests{T(21,4),T(22,4),T(23,4),T(23,8),T(26,16),
                      X(19,8),X(20,8),X(21,16),X(21,32),X(23,8)},ins;
    ac(tests);
    for(int n:{199,201})for(int j=16;j<=25;j++)for(int x:P.group[n][j]){
        if(n==199 && (j==16 || (j==17&&x!=Y(17,4)) ||
                    (j==18&&x!=Y(18,32)&&x!=Y(18,64))))continue;
        if(n==201&&j>=23)continue;
        if(n==201&&j==16&&x!=Z(16,16)&&x!=Z(16,1))continue;
        bool used=false;
        for(int y:tests)if(order.height[x][y])used=true;
        if(!used)continue;
        ins.push_back(x);
        auto checkrow=[&](int y,initializer_list<int> units){
            assert(entry(x,y)==(count(units.begin(),units.end(),x)?one:zero));
        };
        checkrow(T(21,4),{Y(19,4),Y(19,16)});
        checkrow(T(22,4),{Y(17,4),Y(18,32),Y(20,2)});
        checkrow(T(23,4),{Y(19,4),Y(19,16),Y(20,2)});
        checkrow(T(23,8),{Y(19,1),Y(19,4),Y(20,2)});
        if(x!=Y(19,1)&&x!=Y(19,4)&&x!=Y(19,16)&&x!=Y(17,4)&&x!=Y(18,32)&&x!=Y(20,2))
            checkrow(T(26,16),{Y(22,4)});
        checkrow(X(19,8),{});
        checkrow(X(20,8),{Y(19,1),Y(19,16),Z(17,2)});
        assert(entry(x,X(21,16))==entry(x,X(21,32)));
        checkrow(X(23,8),{Z(17,2),Y(22,4)});
    }
    ac(ins);
    Row sum;
    for(int i:{1,4,16})plus_in(sum,entry(Y(19,i),T(26,16)));
    assert(sum.empty());
    assert(entry(Y(17,4),T(26,16))==entry(Y(18,32),T(26,16)));
    cout<<"PASS eta on the normalized connecting image from X12[2]"<<endl;
}
