// Absolute stems 197,198,199,200 are the obstruction stems of
// the bottom sphere, Moore source and the two cones tested here.
void check(const Computation& c) {
    auto u=[](int n,int s,Id b){ return P.index(n,s,countr_zero(b)); };
    auto ac=[](const vector<int>& S){
        for(int x:S)for(int y:S)assert(!order.height[x][y]);
    };
    auto bit=[](int y){return 1<<P.cells[y].i;};
    auto get=[&](int x,int y){
        Row a;
        if(!order.height[x][y])return a;
        assert(order.height[x][y]==1);
        int d=P.degree(x,y);
        assert(0<=d && d<=3 && d<=c.stored_width(P.gap(x,y)));
        for(auto& [op,r]:c.operation(x,y)){
            if(d==3 && op==alg.base[3])continue;
            assert(op==alg.base[d]+(d==3));
            plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    int l=u(198,27,8), m=u(198,28,1), h=u(199,27,8);
    int j=u(198,29,2), k=u(198,30,8), z=u(201,27,1);
    vector<int> cells{l,m,h,j,k}, hit;
    ac(cells);
    for(int x:cells)for(int n:{197,198})for(int s=P.cells[x].s+1;s<=31;++s)
        for(int y:P.group[n][s]){
            if(order.height[x][y])hit.push_back(y);
            Row r=get(x,y);
            if(n==197 || s<31){ assert(r.empty()); continue; }
            if((x==l || x==h) && bit(y)==16)continue;
            if(x==h && bit(y)==32)continue;
            int a=(x==l || x==h)?3:(x==k?32:16);
            assert(r==((a&bit(y))?Row{0}:Row{}));
        }
    ac(hit);
    cout<<"PASS bottom T27[8], top Y27[8] and either T28[1] lift through 31"<<endl;


    // All sources, with the two-cell conventions of the Moore source.
    auto T=[&](int s,Id mask){return u(198,s,mask);};
    auto Y=[&](int s,Id mask){return u(199,s,mask);};
    auto Z=[&](int s,Id mask){return u(201,s,mask);};
    vector<int> S;
    for(int n:{198,199})for(int s=27;s<=30;++s)
        for(int x:P.group[n][s])S.push_back(x);
    auto first=[&](int y,vector<int> expected){
        for(int x:S)if(P.cells[x].s<P.cells[y].s){
            bool one=find(expected.begin(),expected.end(),x)!=expected.end();
            assert(get(x,y)==(one?Row{0}:Row{}));
            if(order.height[x][y])
                for(int t:S)assert(!order.height[t][x]);
        }
    };
    auto discard=[&](int i){S.erase(find(S.begin(),S.end(),i));};
    first(u(197,29,8),{T(27,4)}); discard(T(27,4));
    first(u(197,30,1),{T(27,1)}); discard(T(27,1));
    first(u(197,31,1),{T(28,2)}); discard(T(28,2));
    first(u(197,31,4),{T(29,1)}); discard(T(29,1));
    first(T(31,1),{l,h});
    for(int x:S)assert(!order.height[x][m]);
    cout<<"PASS all lifts through 31 satisfy [8]T27=[8]Y27"<<endl;

    // Check both projections and every later correction.
    vector<int> aux{Z(25,8),Z(26,1),Z(27,1),Z(26,2)};
    for(int x:aux)S.push_back(x);
    for(int x:S)for(int y:aux)assert(!order.height[x][y]);
    auto check_columns=[&](int n,const map<int,array<int,3>>& expected){
        hit.clear();
        for(int x:S){
            if(n==199 && P.cells[x].n!=198)continue;
            for(int s=26;s<=30;s++)for(int y:P.group[n][s]){
                if(s<=P.cells[x].s)continue;
                if(n==200 && s==30 && !(bit(y)&11))continue;
                if(order.height[x][y]){
                    hit.push_back(y);
                    for(int t:S)if(n==200 || P.cells[t].n==198)
                        assert(!order.height[t][x]);
                }
                int a=(s<28 || !expected.count(x))?0:expected.at(x)[s-28];
                assert(get(x,y)==((a&bit(y))?Row{0}:Row{}));
            }
        }
        ac(hit);
    };
    check_columns(199,{
        {T(27,2),{0,0,16}}, {l,{0,4,3}}, {m,{0,4,0}},
        {T(28,4),{0,0,16}}, {T(28,8),{0,0,16}}, {T(28,16),{0,8,16}}
    });
    check_columns(200,{
        {T(27,2),{2,18,0}}, {l,{0,8,2}}, {m,{0,4,0}},
        {T(28,4),{0,8,2}}, {T(28,8),{0,8,2}},
        {Y(27,2),{0,8,2}}, {Y(27,4),{8,0,0}}, {h,{0,4,3}},
        {Y(28,8),{0,16,0}}, {Z(25,8),{10,18,0}},
        {Z(26,1),{2,2,0}}, {z,{0,8,2}}, {Z(26,2),{0,16,0}}
    });
    cout<<"PASS eta and coextended eta on all relative Moore lifts"<<endl;
}
