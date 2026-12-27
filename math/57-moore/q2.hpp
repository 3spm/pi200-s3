// The section 57 Moore comparison, in the same common chart.
void check_q2(const Computation& c){
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto v=[&](int x,int y) {
        int d=P.degree(x,y);
        assert(!order.height[x][y]||order.height[x][y]==1);
        assert(d==0 || d==1 || d==2);
        Row a;
        for(auto& [k,r]:c.operation(x,y)) {
            assert(k==alg.base[d]);
            plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    const Row zero{},one{0};
    auto sum=[](Row a,const Row& b){plus_in(a,b);return a;};
    auto bit=[](int i){return 1u<<P.cells[i].i;};
    Row q=v(u(190,13,4),u(189,15,64));
    Row p=c.equations.reduce({ring.variable(30,1011),ring.variable(30,1012)});
    // The ordinary survivor through grade 16.
    for(int i:{4,8}) for(int s=14;s<=16;s++) for(int j:P.group[189][s])
        assert(v(u(190,13,i),j)==((s==15&&bit(j)==64)||(s==16&&bit(j)==8)?(i==4?q:one):zero));
    // Top obstruction of Gx at 15.
    for(int a:P.group[190][12]) for(int b:P.group[190][13])
        assert(v(a,b).empty());
    for(int i:{4,8})for(int s:{14,15})for(int j:P.group[189][s])
        assert(v(u(189,13,i),j).empty());
    for(int i:P.group[189][14])
        assert(v(i,u(189,15,64))==(bit(i)==2?one:zero));
    // Projection of the bottom obstruction at 17.
    for(int s=13;s<=16;s++) for(int a:P.group[189][s]){
        if(s==13&&bit(a)!=4&&bit(a)!=8)continue;
        for(int j=s+1;j<17;j++)for(int b:P.group[188][j])
            assert(v(a,b).empty());
        Row m=sum(v(a,u(188,17,4)),v(a,u(188,17,16)));
        assert(m==((s==13&&bit(a)==4)||(s==14&&bit(a)==2)?p:zero));
    }
    cout<<"PASS U(190,13)[4], Moore top at 15 and bottom at 17"<<endl;
    Row q5=v(u(203,14,1),u(202,16,2));
    Row r=v(u(199,13,2),u(198,16,32));
    for(int i:{2,16})for(int s=14;s<=16;s++)for(int j:P.group[198][s])
        assert(v(u(199,13,i),j)==(i==2&&s==16&&bit(j)==32?r:zero));
    for(int a:P.group[199][12])for(int b:P.group[199][13])
        assert(v(a,b).empty()||bit(b)==16);
    for(int s=14;s<=16;s++)for(int n:{197,198})for(int b:P.group[n][s]) {
        if(s==16&&(n==197||bit(b)!=32))continue;
        assert(v(u(198,13,1),b).empty());
    }
    for(int n:{198,199})for(int s:{14,15})for(int i:P.group[n][s])
        assert(v(i,u(198,16,32))==(s==14&&bit(i)==1?q5:zero));
    cout<<"PASS Y13[2] Moore top at 16"<<endl;
    Row a=sum(v(u(201,15,2),u(200,18,8)),v(u(202,14,2),u(201,17,4)));
    Row e=v(u(201,13,4),u(202,16,2));
    assert(sum(sum(a,q),sum(e,r)).empty());
    assert(v(u(205,13,4),u(204,16,16))==sum(one,e));
    assert(v(u(205,14,1),u(204,16,16))==q);
    cout<<"PASS remaining third scalar and hidden eta coefficient"<<endl;
}
