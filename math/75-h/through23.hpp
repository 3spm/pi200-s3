// Constructing the symbol at 23. Use the late corrections of at22.md.
void check(const Computation& c) {
    auto get=[](int n,int s,Id m) {
        return P.index(n,s,countr_zero(m));
    };
    auto T=[&](int s,Id m){return get(195,s,m);};
    auto X=[&](int s,Id m){return get(196,s,m);};
    const Row one{0};
    auto a=[&](int x,int y){
        assert(order.height[x][y]<=1);
        Row r;
        if(order.height[x][y]) {
            assert(P.degree(x,y)==0);
            for(auto& [op,q]:c.operation(x,y)){
                assert(op==0);
                plus_in(r,c.equations.reduce(q));
            }
        }
        return r;
    };
    {
        // A separate projection for the reduction of the stable layer at 19.
        for(int y:{T(22,8),T(24,2),T(26,2)}) {
            for(int s=19;s<P.cells[y].s;++s)for(int x:P.group[196][s]){
                if(s==19&&x!=X(19,16)&&x!=X(19,64))continue;
                bool v=(y==T(22,8)?x==X(20,8):x==X(21,1)||(y==T(26,2)&&x==X(19,16)));
                if(v)assert(a(x,y)==one);else assert(!order.height[x][y]);
            }
        }
        assert(!order.height[X(19,16)][X(21,1)]&&!order.height[T(24,2)][T(26,2)]);
        cout<<"PASS stable layer 19, unit 16 excluded through 26"<<endl;
    }
    int A=X(23,4), B=X(25,1), C=X(26,1), D=X(26,4), E=X(26,16),
        F=X(27,2), G=X(27,8);
    vector<int> in{A,B,C,D,E,F,G};
    int p=T(27,2),q=T(29,1),r=T(29,16),s=T(29,32),t=T(30,4),u=T(30,8),v=T(32,1);
    vector<int> out{v};
    for(int i=24;i<=30;++i)for(int y:P.group[195][i]){
        if(i==30&&(y==T(30,1)||y==T(30,2)||y==T(30,16)))continue;
        if(any_of(in.begin(),in.end(),[&](int x){return order.height[x][y];}))
            out.push_back(y);
    }
    for(int x:in)for(int z:in)assert(!order.height[x][z]);
    for(int y:out){
        for(int z:out)assert(!order.height[y][z]);
        for(int x:in)assert(!order.height[y][x]&&order.height[x][y]<=1);
        if(y!=p&&y!=q&&y!=r&&y!=s&&y!=u&&y!=v)
            assert(a(A,y)==(y==t?one:Row{}));
        assert(a(B,y)==(y==p?one:Row{}));
        assert(a(C,y)==(y==q?one:Row{}));
        assert(a(D,y)==(y==r||y==v?one:Row{}));
        if(y!=v)assert(a(E,y)==(y==t?one:Row{}));
        assert(a(F,y)==(y==s||y==u?one:Row{}));
        assert(a(G,y)==(y==s?one:Row{}));
    }
    Row h=a(A,s);
    plus_in(h,a(A,u));
    assert(h==one);
    Row k=a(A,v);
    plus_in(k,a(A,r)); plus_in(k,a(E,v));
    assert(k.empty());
    for(int i=27;i<=31;++i)for(int x:P.group[196][i])assert(!order.height[x][v]);
    for(int i=30;i<=31;++i)for(int x:P.group[195][i])assert(!order.height[x][v]);
    for(int x:{X(27,1),X(28,1),X(28,4)}) {
        for(int y:P.group[195][29])assert(a(x,y).empty());
        for(int y:P.group[195][30]){
            if(x==X(27,1)&&y==T(30,1))continue;
            bool e=(x==X(28,1)&&y==T(30,2))||(x==X(28,4)&&y==T(30,16));
            assert(a(x,y)==(e?one:Row{}));
        }
    }
    cout<<"PASS stable source at 23 through 29 with corrected test at 32"<<endl;
}
