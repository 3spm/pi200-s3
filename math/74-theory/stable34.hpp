// S(196,29)[1] on the joint test, and the three inputs for the d5.
void check(const Computation& c) {
    const Row one{0};
    auto key=[](int s,Id b){return P.index(196,s,countr_zero(b));};
    auto bit=[](int j){return 1u<<P.cells[j].i;};
    auto col=[&](int s,Id x,int t,Id mask,Id values){
        int u=key(s,x);
        for(int v:P.group[195][t])if(mask&bit(v)){
            assert(order.height[u][v]<=1);
            assert(c.scalar(u,v)==((values&bit(v))?one:Row{}));
        }
    };
    assert(P.group[196][28].size()==5 && P.group[196][29].size()==5);
    assert(P.group[195][33].size()==5);
    for (int x:P.group[196][28]) {
        col(28,bit(x),30,~0u,bit(x)==1?2:bit(x)==4?16:0);
        if (bit(x)==2 || bit(x)==8) {
            col(28,bit(x),31,~0u,0);
            col(28,bit(x),32,~0u,0);
            col(28,bit(x),33,6,0);
        }
        Row r;
        for (const auto& [op,a]:c.operation(x,key(29,16))) {
            assert(op==alg.base[1]);
            plus_in(r,c.equations.reduce(a));
        }
        assert(r==(bit(x)==16 ? one:Row{}));
    }
    assert(P.group[196][31].size()>=2);
    for(auto x:{1u,2u,4u,8u,16u}){
        col(29,x,33,6,x==1?6:0);
        col(29,x,31,~0u,x==4?2:x==8?4:0);
        if(x==1||x==4||x==8)col(29,x,32,~0u,0);
    }
    for(int t=29;t<=33;++t)col(28,16,t,t<33?~0u:7,t==31?6:t==33?4:0);
    for(int v:P.group[196][30])col(30,bit(v),33,6,0);
    for(int v:P.group[196][31])col(31,bit(v),33,~0u,bit(v)==1?8:bit(v)==2?16:0);
    for(int j:{4,8}){
        assert(!order.height[key(28,16)][key(29,j)]);
        col(29,j,33,1,0);
    }
    // The absence of a common intermediate gives the simultaneous test.
    for(int u:P.group[196][29])for(int t:{30,31})for(int v:P.group[196][t])
        if(order.height[u][v])for(int w:P.group[195][33])
            if(bit(w)&6)assert(!order.height[v][w]);
    cout<<"PASS S(195,33) d2 image 8,16 and test [6] zero through d4"<<endl;
    cout<<"PASS d5 needs S(196,28) bit 16, detected by h0 to S(196,29)"<<endl;
    cout<<"PASS d5 S(196,28)[16] with S(196,29)[12] gives S(195,33)[4] mod 8,16"<<endl;
}
