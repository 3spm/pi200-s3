// Included after the ordinary comparison and the secondary certificate rows.
// An entry specifies (n,s,index,m,t,index,Milnor index), all indices zero based.
void incoming18(const Computation& c) {
    using Entry=array<int,7>;
    const vector<Entry> six{
        {200,11,0,200,13,0,0}, {196,11,0,200,13,0,0},
        {196,13,0,201,15,1,2}, {199,14,5,204,16,4,2},
        {190,13,1,197,15,2,2}, {190,13,1,198,15,0,1}
    };
    trans13::Expansion e(c);
    using trans13::Poly;
    const Poly one{Row{}};
    auto read=[&](const Entry& a){
        auto [n,s,i,m,t,j,k]=a;
        const int x=P.index(n,s,i), y=P.index(m,t,j);
        const int d=P.degree(x,y);
        assert(t==s+2 && order.height[x][y]<=2 && 0<=d && d<=c.stored_width(2));
        assert(0<=k && k<alg.count[d]);
        Row r;
        for(const auto& [a,b]:c.operation(x,y,0))
            if(a==alg.base[d]+k) plus_in(r,c.equations.reduce(b));
        return e.row(r,true);
    };
    Poly Q;
    for(const Entry& t:six){
        assert(count(residual.begin(),residual.end(),t)==1);
        Q=trans13::sum(Q,read(t));
    }
    for(const Entry& t:residual)
        if(find(six.begin(),six.end(),t)==six.end()) assert(read(t).empty());
    cout<<"PASS all residual entries apart from the six vanish"<<endl;
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    const int f=at(200,18,8);
    assert(P.group[200][18].size()==5);
    Poly total;
    for (Id b:{2,4}) {
        const int x=at(201,14,b);
        for(int s=15;s<=18;++s) for(int y:P.group[200][s]){
            const int h=order.height[x][y];
            assert(h<=1);
            if(!h) continue;
            assert(y==f);
            total=trans13::sum(total,e.row(c.scalar(x,y),true));
        }
    }
    assert(total==trans13::sum(one,Q));
    cout<<"PASS both columns through 18, A2 + A3 = 1 + Q"<<endl;
}
