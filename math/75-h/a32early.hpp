// Stable obstruction on B31 and the two earlier projections on T21,T23.
void check(const Computation& c) {
    using V=vector<int>;
    const Row one{0};
    auto cell=[](int n,int s,Id m){return P.index(n,s,countr_zero(m));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto B=[&](int s,Id m){return cell(194,s,m);};
    auto T=[&](int s,Id m){return cell(195,s,m);};
    auto U=[&](int s,Id m){return cell(196,s,m);};
    auto A=[&](int s,Id m){return cell(197,s,m);};
    auto row=[&](int x,int y){
        Row r;
        if (!order.height[x][y]) return r;
        assert(order.height[x][y]==1);
        int d=P.degree(x,y);
        assert(d==0 || d==1 || d==2);
        for (const auto& [op,q]:c.operation(x,y)) {
            assert(op==alg.base[d]);
            plus_in(r,c.equations.reduce(q));
        }
        return r;
    };
    auto block=[&](int n,int a,int b){
        V v;
        for(int s=a;s<=b;++s)for(int x:P.group[n][s])v.push_back(x);
        return v;
    };
    auto combine=[](V x,const V& y){x.insert(x.end(),y.begin(),y.end());return x;};
    auto keep=[&](V v,int s,Id mask){
        v.erase(remove_if(v.begin(),v.end(),[&](int x){return P.cells[x].s==s && !(bit(x)&mask);}),v.end());
        return v;
    };
    auto direct=[&](const V& v,const V& tests,const vector<pair<int,int>>& ones,
                    const vector<pair<int,int>>& free=vector<pair<int,int>>{}){
        V inputs,outputs;
        for(int x:v){
            bool used=false;
            for(int y:tests){
                if(order.height[x][y])used=true;
                auto p=make_pair(x,y);
                Row z=row(x,y);
                if(find(free.begin(),free.end(),p)!=free.end())continue;
                assert(z==(find(ones.begin(),ones.end(),p)!=ones.end()?one:Row{}));
            }
            if(used)inputs.push_back(x);
        }
        for(auto [x,y]:ones){
            assert(find(v.begin(),v.end(),x)!=v.end());
            assert(find(tests.begin(),tests.end(),y)!=tests.end());
        }
        for(int y:tests)if(any_of(v.begin(),v.end(),[&](int x){return order.height[x][y];}))
            outputs.push_back(y);
        for(int x:inputs)for(int y:inputs)assert(!order.height[x][y]);
        for(int y:outputs){
            for(int x:outputs)assert(!order.height[x][y]);
            for(int x:inputs)assert(!order.height[y][x]);
        }
    };
    auto no_predecessor=[&](const V& v,int y){for(int x:v)assert(!order.height[x][y]);};
    // The late eta test.
    direct({T(29,8),T(29,64)},block(194,30,31),
           {{T(29,8),B(31,2)},{T(29,64),B(31,8)}});
    direct(combine(block(194,31,32),block(196,29,32)),{T(33,2),T(33,4)},
           {{U(29,1),T(33,2)},{U(29,1),T(33,4)},{B(31,4),T(33,4)}});
    cout<<"PASS eta at B31[4] detected on [29,33]"<<endl;
    // T23[1] is unaffected by any of the removals.
    int b=T(23,1);
    no_predecessor(block(195,18,22),b);
    no_predecessor(block(196,17,22),b);
    V early=block(195,21,27);
    direct(combine(block(195,21,25),block(196,21,25)),
           {T(22,8),T(24,2),T(26,2)},
           {{T(21,16),T(22,8)},{b,T(24,2)},{U(21,1),T(24,2)},{U(21,1),T(26,2)}},
           {{T(21,16),T(24,2)}});
    cout<<"PASS relative Moore test from 21 through 26"<<endl;
    // T21 and T22 removals.
    direct(early,{B(23,2)},{{T(21,8),B(23,2)}});
    direct({U(19,32)},block(195,20,21),{{U(19,32),T(21,16)}});
    V e=keep(keep(early,21,6),23,30);
    for(int y:{T(22,2),T(22,4),T(23,4)})no_predecessor(e,y);
    direct(e,{B(24,8),B(25,2),B(25,8)},
           {{T(22,4),B(24,8)},{T(22,2),B(25,2)},{T(23,4),B(25,8)}});
    e=keep(keep(e,22,9),23,26);
    no_predecessor(e,T(23,16));
    direct(e,{B(25,32)},{{T(23,16),B(25,32)}});
    e=keep(e,23,10);
    no_predecessor(e,T(24,4));
    direct(e,{B(27,16),B(28,8)},
           {{T(24,4),B(27,16)},{T(21,2),B(28,8)},{T(21,4),B(28,8)},{T(24,4),B(28,8)}});
    direct({U(17,1),U(17,4)},keep(block(195,18,21),21,15),
           {{U(17,1),T(20,4)},{U(17,1),T(20,32)},
            {U(17,4),T(20,4)},{U(17,4),T(20,32)},
            {U(17,4),T(21,2)},{U(17,4),T(21,4)}});
    direct({U(19,1),U(20,8)},block(195,20,22),
           {{U(19,1),T(22,1)},{U(20,8),T(22,8)}});
    cout<<"PASS T21 and T22 exclusions and removals"<<endl;
    // The remaining bottom cells.
    V tail=keep(block(195,23,27),23,30);
    for(int y:{T(24,1),T(25,1),T(25,2)})no_predecessor(tail,y);
    direct(tail,{B(25,8),B(25,32),B(26,1),B(26,4)},
           {{T(23,4),B(25,8)},{T(23,4),B(26,1)},{T(23,16),B(25,32)},
            {T(24,1),B(26,1)},{T(23,8),B(26,4)}});
    direct(tail,{B(28,1),B(28,4)},
           {{T(23,2),B(28,4)},{T(23,4),B(28,1)},{T(25,1),B(28,1)},{T(25,1),B(28,4)}},
           {{T(24,1),B(28,1)}});
    tail=keep(block(195,24,27),24,6);
    direct(tail,{B(27,4),B(27,16),B(28,1)},
           {{T(25,2),B(27,4)},{T(24,4),B(27,16)},{T(25,1),B(28,1)}});
    V bottom=keep(keep(tail,24,2),25,12),top{A(24,4),A(25,1),A(26,2)};
    for(int y:top)no_predecessor(combine(bottom,top),y);
    direct(combine(bottom,top),block(196,25,28),
           {{T(26,2),U(27,4)},{T(27,1),U(28,2)},
            {A(24,4),U(27,4)},{A(24,4),U(28,8)},{A(25,1),U(28,2)},{A(26,2),U(28,8)}},
           {{T(24,2),U(28,8)},{A(24,4),U(28,2)}});
    cout<<"PASS cone lift through 28 for the remaining T23 and later inputs"<<endl;
}
