// The new X21[16] denotes the old X21[18].
void check_xi(const Computation& c) {
    auto cell=[](int n,int s,Id m) {
        assert(has_single_bit(m));
        return P.index(n,s,countr_zero(m));
    };
    auto X=[&](int s,Id m){return cell(200,s,m);};
    auto Y=[&](int s,Id m){return cell(199,s,m);};
    auto Z=[&](int s,Id m){return cell(201,s,m);};
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    auto coef=[&](int x,int y,int d){
        Row v;
        if(order.height[x][y]){
            assert(P.gap(x,y)<=max_gap && P.degree(x,y)==d);
            assert(order.height[x][y]==1);
            for(auto& [k,r]: c.operation(x,y))
                if(k==alg.base[d])plus_in(v,c.equations.reduce(r));
        }
        return v;
    };
    auto W=[&](int s,Id m){return cell(202,s,m);};
    using List=vector<int>;
    const Row zero,one{0};
    auto has=[](const List& a,int x){return find(a.begin(),a.end(),x)!=a.end();};
    auto proj=[&](const List& inputs,const List& targets){
        List used,reached;
        for(int x:inputs)for(int y:targets)if(order.height[x][y]){
            assert(order.height[x][y]==1);
            if(!has(used,x))used.push_back(x);
            if(!has(reached,y))reached.push_back(y);
        }
        ac(used);ac(reached);
        return used;
    };
    int b=X(19,1);
    List all{b};
    for(int s=20;s<=27;++s)for(int x:P.group[200][s])all.push_back(x);
    for(int s=20;s<=22;++s)for(int x:P.group[200][s])
        if(x!=X(22,4))for(int w:all)assert(!order.height[w][x]);
    auto row=[&](const List& inputs,int y,const List& ones){
        for(int x:inputs)if(coef(x,y,0)!=(has(ones,x)?one:zero)){
            cerr<<"unexpected "<<P.cells[x].s<<"/"<<(1<<P.cells[x].i)<<" to "<<P.cells[y].s<<"/"<<(1<<P.cells[y].i)<<" : ";
            for(Id i:coef(x,y,0))cerr<<i<<" ";cerr<<endl;
            assert(false);
        }
        for(int x:ones)assert(has(inputs,x));
    };
    proj(all,{Y(23,1),Y(24,4),Y(25,8),Y(25,2),Y(27,4)});
    row(all,Y(23,1),{X(20,2),X(21,2)});
    row(all,Y(24,4),{X(21,2),X(22,2)});
    row(all,Y(25,8),{X(22,2)});
    row(all,Y(25,2),{X(20,1),X(20,2),X(21,2)});
    row(all,Y(27,4),{X(20,1),X(20,4),X(22,2)});
    cout<<"PASS early eliminations"<<endl;
    List rest;
    for(int x:all)if(!has({X(20,2),X(20,4),X(21,2),X(22,2)},x))rest.push_back(x);
    proj(rest,{Y(24,8),Y(24,16),Y(25,1),Y(27,2),Y(26,16),Y(27,1),Y(28,16)});
    row(rest,Y(24,8),{b,X(21,1),X(21,4)});
    row(rest,Y(24,16),{X(20,1),X(20,8),X(21,4),X(21,32)});
    // Substitute X20[1]=0, X21[1]=1+a and X21[32]=a+r.
    List fixed{b,X(21,1)};
    List change_a{X(21,1),X(21,4),X(21,32)};
    List change_r{X(20,8),X(21,32)};
    auto project=[&](const List& xs,const List& ys){
        Row r;
        for(int x:xs)for(int y:ys)plus_in(r,coef(x,y,P.degree(x,y)));
        return r;
    };
    List p{Y(25,1),Y(27,2)},q{Y(27,1),Y(28,16)},t{Y(27,1),Y(26,16)};

    auto triple=[&](List v,Row r1,Row r2,Row r3){
        assert(project(v,p)==r1);
        assert(project(v,q)==r2);
        assert(project(v,t)==r3);
    };
    triple(fixed,zero,one,one);
    triple(change_a,one,one,one);
    triple(change_r,zero,zero,zero);
    for(int x:rest)if(!has(fixed,x)&&x!=X(21,4)&&x!=X(21,32)&&x!=X(20,8)&&x!=X(20,1)){
        if(x==X(21,8))triple({x},one,zero,zero);
        else if(x==X(21,16)||x==X(22,8))triple({x},zero,one,zero);
        else triple({x},zero,zero,zero);
    }
    cout<<"PASS three common sums"<<endl;
    // Cone of eta with prescribed bottom. Allow an arbitrary bottom
    // coordinate at X22[1] or X22[4], neither can contribute.
    List cone{W(19,2),W(19,16),W(20,1)},top;
    for(int x:rest)if(P.cells[x].s<=22)cone.push_back(x);
    for(int s=20;s<=23;++s)for(int y:P.group[201][s])top.push_back(y);
    auto used=proj(cone,top);
    for(int x:used)for(int v:cone)assert(!order.height[v][x]);
    for(int y:top)for(int x:{X(22,1),X(22,4)})assert(project({x},{y}).empty());
    int cases=0;
    for(int i=0;i<32;++i){
        int a=i&1,r=i>>1&1,c0=i>>2&1,w=i>>3&1,d=i>>4&1;
        if((a^d)||(1^a^c0^w)||(1^a))continue;
        assert(a && d && w==c0);
        List input{b,W(19,2)};
        auto put=[&](int x,int k){if(k)input.push_back(x);};
        put(X(20,8),r);put(X(21,4),a);put(X(21,8),d);
        put(X(21,16),c0);put(X(21,32),1^r);put(X(22,8),w);
        put(W(19,16),1^c0);put(W(20,1),1^r);
        for(int y:top)assert(project(input,{y})==(y==Z(23,32)?one:zero));
        ++cases;
    }
    assert(cases==4);
    cout<<"PASS ex through 23 = Z23[32] for all four choices"<<endl;
}
