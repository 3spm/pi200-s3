// The d3 on the preimage of S(196,25)[10] by sigma.
void check(const Computation& c) {
    const Row one{0};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto at=[](int n,int s,Id m){return P.index(n,s,countr_zero(m));};
    auto col=[&](int n,int s,Id m,int t,Id k) {
        int x=at(n,s,m),y=at(n-1,t,k);
        assert(order.height[x][y]<=1);
        return c.equations.reduce(c.scalar(x,y));
    };
    for(int s:{24,25})
        for(int x:P.group[189][s])
            for(int y:P.group[188][s+2])
                assert(col(189,s,bit(x),s+2,bit(y)).empty());
    for(int y:P.group[187][29])
        assert(col(188,27,4,29,bit(y)).empty());
    Row a=col(188,27,4,30,1);
    for(int y:P.group[187][30])
        if(bit(y)!=1) assert(col(188,27,4,30,bit(y)).empty());
    for(int y:P.group[188][27]){
        Row e;
        if(bit(y)&(2+4+16))e=a;
        if(bit(y)==4) plus_in(e,one);
        Row r=col(189,24,1,27,bit(y));
        plus_in(r,col(189,24,4,27,bit(y)));
        assert(r==e);
        assert(col(189,24,8,27,bit(y)).empty());
    }
    for(int x:P.group[189][24]){
        Row r=col(189,24,bit(x),27,2);
        plus_in(r,col(189,24,bit(x),27,4));
        assert(r==(bit(x)==1?one:Row{}));
    }
    cout<<"PASS sigma precursor column with parameter a"<<endl;
}
