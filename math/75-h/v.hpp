// Sphere tests of the two coordinates of the stable Hopf image.
void check(const Computation& c) {
    auto at=[](int n,int s,Id a){return P.index(n,s,countr_zero(a));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    const Row one{0};
    auto test=[&](int n,int s,Id mask,int t,Id out,Id expected) {
        for(int x:P.group[n][s])if(bit(x)&mask)
            for(int y:P.group[n-1][t])if(bit(y)&out) {
                assert(order.height[x][y]<=1);
                assert(c.scalar(x,y)==((bit(y)&expected)?one:Row{}));
            }
    };
    auto d2=[&](int n,int s,vector<Id> cols){
        assert(P.group[n][s].size()==cols.size());
        for(int x:P.group[n][s])test(n,s,bit(x),s+2,~0u,cols[P.cells[x].i]);
    };
    auto h0=[&](int n,int s,vector<Id> cols){
        assert(P.group[n][s].size()==cols.size());
        for(int x:P.group[n][s])for(int y:P.group[n][s+1]) {
            assert(order.height[x][y]<=1);
            Row r;
            for(const auto &[op,q]:c.operation(x,y)){
                assert(op==alg.base[1]);
                plus_in(r,c.equations.reduce(q));
            }
            assert(r==((cols[P.cells[x].i]&bit(y))?one:Row{}));
        }
    };
    d2(197,20,{2,0,0,8});
    d2(197,21,{0,0,8,0});
    d2(197,22,{1,2,0,0,0,16});
    d2(197,23,{0,8,0});
    d2(196,23,{0,12,0,0});
    d2(196,24,{0,0,0,4,0});
    d2(196,25,{2,0,0,0});
    test(196,23,1,27,1,1);
    test(196,23,4,27,1,0);
    test(196,24,~0u,27,1,0);
    test(196,25,2,29,4,0);
    test(196,25,4,29,4,4);
    test(196,26,~0u,29,4,0);
    test(196,27,~0u,29,4,0);
    cout<<"PASS sphere source reductions at 22 through 25"<<endl;
    d2(196,26,{0,0,0,2,0,0});
    d2(196,27,{0,32,0,32,0});
    d2(196,28,{2,0,16,0,0});
    d2(196,29,{0,0,2,4,0});
    d2(197,24,{2,0,0,0,32});
    d2(197,25,{0,0,0,0,0,16});
    d2(197,26,{0,8,0,0});
    test(197,24,4,27,~0u,4);
    test(197,25,1,28,~0u,2);
    test(196,26,1,29,~0u,1);
    test(196,26,4,29,~0u,16);
    test(196,26,16,29,~0u,0);
    test(196,26,16,30,4,4);
    test(196,27,~0u,30,4,0);
    h0(195,29,{0,8,16,0,0,0,32});
    test(196,27,2,30,~0u,8);
    test(196,27,8,30,~0u,16);
    assert(P.group[195][34].size()==2);
    for(int s=29;s<=32;++s){
        Id unused=s==29?~5u:~0u;
        test(196,s,unused,34,1,0);
    }
    for(int x:P.group[196][29]){
        assert(order.height[x][at(195,34,1)]<=1);
        test(196,29,bit(x),33,2,bit(x)==1?2:0);
    }
    for(int s=30;s<=31;++s)test(196,s,~0u,33,2,0);
    d2(195,34,{8,8});
    h0(195,32,{0,0,0,0});
    test(195,32,1,34,~0u,0); // sphere scalar to stem 194
    for(int y:P.group[195][34]){
        int x=at(195,32,1);
        assert(order.height[x][y]<=1);
        Row r;
        for(const auto &[op,q]:c.operation(x,y)) {
            assert(op==alg.base[1]);
            plus_in(r,c.equations.reduce(q));
        }
        assert(r==one);
    }
    cout<<"PASS sphere source reductions at 26 through 32 and hidden double at 34"<<endl;
}
