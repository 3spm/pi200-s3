// Same unrotated units at Z13, Z14, degree 204 in both placements.
void check(const Computation& c){
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto h=[](int x,int y){return order.height[x][y];};
    auto D=[&](int x,int y){
        Row r;
        if(!h(x,y))return r;
        int d=P.degree(x,y);
        assert(h(x,y)==1&&d>=0&&d<=c.stored_width(P.gap(x,y)));
        for(auto &[i,v]:c.operation(x,y))if(i==alg.base[d])
            plus_in(r,c.equations.reduce(v));
        return r;
    };
    const Row zero{},one{0};
    const int a=u(201,13,8),b=u(201,13,32);
    for(int x:{a,b}){
        for(int y:P.group[201][14])assert(!h(x,y));
        for(int y:P.group[204][14])assert(!h(x,y));
    }
    for(int j:{4,8}){
        int y=u(204,15,j);
        for(int x:{a,b})assert(!h(x,y));
        for(int x:P.group[204][14])assert(!h(x,y));
        for(int x:P.group[201][14])
            assert(D(x,y)==(x==u(201,14,j==4?2:1)?one:zero));

    }
#ifdef RANK13_PREFIX
    cout<<"PASS both nu markers in the section 72 placement"<<endl;
#else
    for(int s:{15,16}){
        for(int y:P.group[200][s])if(P.stable[y]){
            bool hit=y==P.index(200,16,P.nn[200][16]+2);
            for(int x:{a,b})assert(D(x,y)==(hit?one:zero));
            for(int x:P.group[201][14])if(!P.stable[x]&&P.cells[x].i>=2)
                assert(D(x,y)==zero);
            if(s==16){
                for(int x:P.group[200][15])if(P.stable[x])assert(!h(x,y));
                for(int x:P.group[201][15])assert(!h(x,y));
            }
        }
    }
    cout<<"PASS same nu markers and zero mixed R through 14"<<endl;
#endif
}
