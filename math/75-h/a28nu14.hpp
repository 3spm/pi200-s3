// U(203,13) and U(203,15) projections and the ordinary tests on Y14.
void check(const Computation& c){
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto m=[](int x){return Id{1}<<P.cells[x].i;};
    const Row one{0},zero{};
    auto entry=[&](int x,int y){
        assert(order.height[x][y]<=1);
        Row r;
        if(order.height[x][y])for(auto &[i,t]:c.operation(x,y)){
            assert(P.degree(x,y)==0 && i==0);
            plus_in(r,c.equations.reduce(t));
        }
        return r;
    };
    for(int x:P.group[203][13])assert(entry(x,unit(202,15,32))==zero);
    cout<<"PASS no incoming second change on W15[32]"<<endl;
    for(int x:P.group[203][15]){
        for(int y:P.group[202][17])
            assert(entry(x,y)==((m(x)==1&&m(y)==16)||(m(x)==16&&m(y)==32)?one:zero));
        if(m(x)&17)continue;
        Row t=entry(x,unit(202,18,8));
        plus_in(t,entry(x,unit(202,18,16)));
        assert(t==(m(x)==8?one:zero));
    }
    for(int x:P.group[203][16])for(int b:{8,16})
        assert(entry(x,unit(202,18,b))==zero);
    cout<<"PASS the second and third tests on V15"<<endl;
    for(int x:P.group[199][14]){
        for(int y:P.group[198][16])assert(entry(x,y)==zero);
        assert(entry(x,unit(198,17,16))==(m(x)==1?one:zero));
        if(m(x)!=1)assert(entry(x,unit(198,17,4))==(m(x)==2?one:zero));
    }
    for(int x:P.group[199][15])for(int b:{4,16})
        assert(entry(x,unit(198,17,b))==zero);
    cout<<"PASS the third tests on Y14"<<endl;
}
