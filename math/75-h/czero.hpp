// Include after the stable portion of input19.hpp and trans13::Expansion.
void check(const Computation& c) {
    using namespace sigma;
    using trans13::Poly;
    using trans13::sum;
    using trans13::product;
    const Poly unit{Row{}};
    MatrixTest m{c};
    trans13::Expansion expand(c);
    auto T=[](int s,Id b=1){return cell(195,s,b);};
    auto B=[](int s,Id b=1){return cell(194,s,b);};
    auto U=[](int s,Id b=1){return cell(196,s,b);};
    auto V=[](int s,Id b=1){return cell(197,s,b);};
    auto has=[](const List& L,int y){return find(L.begin(),L.end(),y)!=L.end();};
    auto f=[&](int x,int y){
        assert(h(x,y)<=1);
        return expand.row(m.entry(x,y),true);
    };
    auto all=[](int n,int a,int b){List l;append(l,n,a,b);return l;};
    change_of_placement(c);
    const int a=T(20), b=T(23,2), v=T(23,8), w=T(24), u=U(23), e=V(22,2);
    const List I{a,b,v,w}, M{a,b,v,w,u}, E{a,b,v,w,e};
    ac(M);ac(E);
    for(int x:I)for(int y:all(195,21,21))assert(!h(x,y));
    for(int x:{a,u})for(int y:all(197,21,21))assert(!h(x,y));
    const auto q=f(a,B(26,4));
    auto dot=[&](const List& in,int y){
        Poly z;
        for(int x:in)z=sum(z,product(x==v?q:unit,f(x,y)));
        return z;
    };
    const List held{B(28,16),B(29,4),T(26,4),T(27,2),T(28,2)};
    List direct_tests;
    auto test=[&](const List& in,int y){
        if(has(held,y))return;
        if(any_of(in.begin(),in.end(),[&](int x){return h(x,y);}))
            direct_tests.push_back(y);
        assert(dot(in,y).empty());
    };
    for(int y:all(194,20,29))test(M,y);
    for(int y:all(195,20,28))test(M,y);
    test(M,T(29,2));
    ac(direct_tests);
    for(int y:direct_tests){
        for(int x:M)assert(!h(y,x));
        for(int x:held)assert(!h(x,y));
    }
    List exact{B(25,8),B(26),B(26,4),B(28,4),B(29),T(27),T(28,4),T(29,2)};
    assert(exact==direct_tests);
    Poly r=f(a,T(29,2));
    for(int y:exact)for(int x:M){
        Poly z;
        if(y==B(26)||y==B(29))z=(x==a||x==w)?unit:Poly{};
        if(y==B(26,4))z=(x==a?q:x==v?unit:Poly{});
        if(y==B(28,4))z=(x==a||x==b)?unit:Poly{};
        if(y==T(27))z=(x==a||x==u)?unit:Poly{};
        if(y==T(28,4))z=(x==w||x==u)?unit:Poly{};
        if(y==T(29,2))z=(x==a?r:x==w?unit:x==u?sum(unit,r):Poly{});
        assert(f(x,y)==z);
    }
    assert(f(u,T(27))==unit && f(u,T(28,4))==unit);
    assert(f(v,B(26,4))==unit);
    cout<<"PASS all direct Moore tests, including the simultaneous terminal bit 2"<<endl;
    for(int y:all(194,20,29))if(h(u,y))assert(P.degree(u,y)<0);
    for(int y:all(196,20,24))assert(dot(E,y).empty());
    assert(f(a,U(24,2))==unit && f(e,U(24,2))==unit);
    for(int x:I)for(int y:all(196,20,24))if(h(x,y))assert(y==U(24,2));
    for(int y:all(196,20,24))if(h(e,y))assert(y==U(24,2));
    for(int x:all(195,21,24))for(int i:I)assert(!h(i,x));
    for(int y:all(195,21,24))assert(!h(u,y));
    cout<<"PASS eta cone through 24 and support at 20 and 21"<<endl;
    // Top connecting changes, taken consecutively, not as a direct matrix.
    List extra{U(24,8),U(24,2),U(26,8)};
    for(int i:extra){
        for(int j:M)assert(!h(i,j));
        for(int y:direct_tests)assert(!h(i,y));
        for(int y:all(194,25,29))assert(!h(i,y));
    }
    for(auto [x,y]:{pair{U(24,8),T(26,4)},pair{U(24,2),T(27,2)},pair{U(26,8),T(28,2)}}){
        for(int z:all(195,P.cells[x].s+1,28)){
            if(z==T(28,2)&&x==U(24,8))continue;
            if(z==y)assert(f(x,z)==unit);
            else assert(!h(x,z));
        }
        assert(!h(x,T(29,2)));
    }
    for(auto [x,y]:{pair{B(28,16),B(29,4)},pair{B(29,4),B(30,256)}}){
        for(int z:all(194,P.cells[x].s,P.cells[x].s))
            assert(f(z,y)==(x==z?unit:Poly{}));
    }
    for(int x:all(195,28,28))assert(!h(x,T(29,2)));
    cout<<"PASS three top corrections and both primary Sq^1 exclusions"<<endl;
}
