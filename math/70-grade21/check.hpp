// Unit 16 at X21 represents 18. Unit 4 at X23 represents 12.
void check(const Computation& c) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return unit(200,s,b);};
    auto Y=[&](int s,Id b){return unit(199,s,b);};
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    const Row zero, one{0};
    auto get=[&](int x,int y){
        assert(P.degree(x,y)==0 && 1<=P.gap(x,y) && P.gap(x,y)<=max_gap);
        assert(order.height[x][y]<=1);
        return order.height[x][y] ? c.scalar(x,y) : zero;
    };
    int a=X(21,16), u=X(22,1), v=X(22,2), w=X(22,8);
    for(int x:P.group[200][22])assert(!order.height[a][x]);
    vector<int> S{a};
    for(int s=22;s<30;++s)for(int x:P.group[200][s])S.push_back(x);
    for(int y:{Y(24,4),Y(25,1)}){
        vector<int> used;
        for(int x:S)if(P.gap(x,y)>0){
            if(y==Y(25,1) && x==v)continue;
            if(order.height[x][y])used.push_back(x);
            assert(get(x,y)==(x==(y==Y(24,4)?v:u)?one:zero));
        }
        ac(used);
    }
    const int r=X(23,4), q=X(23,8), b=Y(26,32), t=Y(30,1);
    ac({b,t});
    vector<int> used;
    Row alpha=get(r,t), beta=get(q,t);
    for(int x:S){
        if(x==u || x==v)continue;
        if(order.height[x][b]||order.height[x][t])used.push_back(x);
        if(P.gap(x,b)>0)assert(get(x,b)==(x==w||x==q?one:zero));
        Row expected;
        if(x==w || x==r)plus_in(expected,alpha);
        if(x==w || x==q)plus_in(expected,beta);
        assert(get(x,t)==expected);
    }
    ac(used);
    cout<<"PASS common rows at 26 and 30, ninth differential zero"<<endl;

    // The residual coefficient equals a direct scalar test in stem 189.
    int l=unit(189,23,1), m=unit(189,24,2);
    ac({l,m});
    vector<int> reached;
    for(int s=24;s<=29;++s)for(int y:P.group[188][s]){
        if(order.height[l][y]||order.height[m][y])reached.push_back(y);
        const Row& value = y==unit(188,29,4) ? alpha : (y==unit(188,29,16) ? one : zero);
        assert(get(l,y)==value);
        if(s>24)assert(get(m,y)==(y==unit(188,29,16)?one:zero));
    }
    ac(reached);
    for(int s=24;s<29;++s)for(int x:P.group[189][s])
        assert(get(x,unit(188,29,4)).empty());
    cout<<"PASS same coefficient in stems 189 and 200"<<endl;

    // A lift of Z23[32] through 31 whose last two tests also vanish.
    auto Z=[&](int s,Id b){return unit(201,s,b);};
    vector<int> inputs{Z(23,32),Z(26,2),Z(27,4),Z(28,8),Z(29,1)};
    ac(inputs);
    reached.clear();
    Row theta=get(inputs[0],X(30,64));
    for(int s=24;s<=32;++s)for(int y:P.group[200][s]){
        if(s==32 && y!=X(32,1) && y!=X(32,4))continue;
        Row sum;
        bool hit=false;
        for(int x:inputs)if(P.gap(x,y)>0){
            hit|=bool(order.height[x][y]);
            if(x==Z(28,8)){
                bool pivot=y==X(30,64)||y==X(32,4);
                assert(get(x,y)==(pivot?one:zero));
                if(pivot)plus_in(sum,theta);
            }else plus_in(sum,get(x,y));
        }
        if(hit)reached.push_back(y);
        assert(sum.empty());
    }
    ac(reached);
    cout<<"PASS Z23[32] through 31, both tests at 32 vanish"<<endl;

    // The same alpha controls the incoming test on the lift from Z22.
    int z=Z(22,2), f=Z(23,4), j=Z(23,16), t30=X(30,1);
    for(int s=23;s<=25;++s)for(int y:P.group[200][s])assert(!order.height[z][y]);
    vector<int> sources{z}, tests{X(26,2),X(26,4),X(26,8),t30};
    for(int s=23;s<30;++s)for(int x:P.group[201][s])sources.push_back(x);
    ac(tests);
    used.clear();
    for(int x:sources){
        bool hit=false;
        for(int y:tests)if(P.gap(x,y)>0){
            hit|=bool(order.height[x][y]);
            auto value=get(x,y);
            if(y==t30){
                if(x!=j)assert(value==(x==f?alpha:zero));
            }else{
                bool nonzero=(y==X(26,4)&&(x==z||x==f))||(y==X(26,8)&&x==j);
                assert(value==(nonzero?one:zero));
            }
        }
        if(hit)used.push_back(x);
    }
    ac(used);
    cout<<"PASS Z22[2] and the same coefficient at X30[1]"<<endl;
}
