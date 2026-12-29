// Empty or direct intervals for the two low-degree Moore factors and the nu product.
void check(const Computation& c) {
    const Row one{0}, zero{};
    auto u=[](int n,int s,Id a){return P.index(n,s,countr_zero(a));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto at=[&](int x,int y){
        Row r;
        if(!order.height[x][y])return r;
        int d=P.degree(x,y);
        assert(order.height[x][y]==1 && d>=0 && d<=c.stored_width(P.gap(x,y)));
        for(auto &[k,v]:c.operation(x,y))if(k==alg.base[d])
            plus_in(r,c.equations.reduce(v));
        return r;
    };
    if(first_grade==6) {
        int a=u(67,11,1), b=u(69,11,2), target=u(68,15,1);
        assert(P.group[67][11].size()==2 && P.group[67][12].size()==1);
        assert(at(u(67,11,2),u(67,12,1))==one);
        for(int s=12;s<=15;s++)for(int n:{66,67,68})for(int y:P.group[n][s]){
            if(y==target)continue;
            assert(!order.height[a][y] && !order.height[b][y]);
        }
        assert(order.height[a][target]==1 && at(b,target)==one);
        at(a,target);
        for(int s=12;s<=14;s++)for(int y:P.group[69][s])
            assert(!order.height[a][y]);
        assert(P.group[70][11].empty() && P.group[70][13].empty());
        assert(P.group[70][12].size()==1 && at(a,u(70,12,1))==one);
        cout<<"PASS Delta^2 c_1 on two Moore cells, joint eta null, nu symbol"<<endl;
        return;
    }
    assert(first_grade==8);
    Id m=0;
    for(int x:P.group[194][11])for(int y:P.group[194][12])
        if(at(x,y)==one)m |= bit(y);
    assert(m==28);
    assert(at(u(194,11,4),u(194,12,4))==one);
    for(int y:P.group[194][12])if(bit(y)!=4)
        assert(at(u(194,11,4),y).empty());
    for(int x:P.group[193][13])for(int y:P.group[196][14])
        assert(at(x,y).empty());
    for(int j:{1,4}) {
        int y=u(196,15,j);
        vector<int> possible;
        for(int s=13;s<=14;s++)for(int x:P.group[193][s]) {
            assert(at(x,y).empty());
            if(order.height[x][y])possible.push_back(x);
        }
        for(int x:possible)for(int z:possible)assert(!order.height[x][z]);
    }
    Id image=0;
    for(int x:P.group[196][14]){
        Id w=0;
        for(int y:P.group[196][15])if(at(x,y)==one)w |= bit(y);
        assert(!(w&(w-1)));
        image |= w;
    }
    assert(P.group[196][15].size()==7 && image==122);
    cout<<"PASS h0 images and the zero nu columns from S193"<<endl;
}
