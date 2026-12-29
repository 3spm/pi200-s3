void check(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto col=[&](int x,int y){
        assert(P.degree(x,y)==0 && 1<=P.gap(x,y) && P.gap(x,y)<=max_gap);
        assert(order.height[x][y]<=1);
        return order.height[x][y] ? c.scalar(x,y) : Row{};
    };
    const Row one{0};
    const int u=cell(164,11,4), v=cell(163,15,2);
    const int a=cell(201,14,4), b=cell(200,18,8);
    for (auto [x,y] : vector<pair<int,int>>{{u,v},{a,b}}) {
        int n=P.cells[x].n,s=P.cells[x].s,t=P.cells[y].s;
        vector<int> reached;
        for(int j=s+1;j<=t;j++)for(int w:P.group[n-1][j]) {
            if(order.height[x][w])reached.push_back(w);
            Row r=col(x,w);
            if(j<t || (x==a && w!=b))assert(r.empty());
        }
        for(int p:reached)for(int q:reached)assert(!order.height[p][q]);
    }
    for(int j:{12,13,14})for(int w:P.group[164][j])assert(col(w,v).empty());
    assert(col(cell(164,13,1),cell(163,15,1))==one);
    // The test at 17 forces the only possible intervening correction to vanish.
    int u17=cell(200,17,2),z=cell(201,15,1);
    assert(!order.height[a][z] && !order.height[u17][b]);
    for(int j:{15,16,17})for(int w:P.group[201][j]){
        if(j<17)assert(col(w,u17)==(w==z?one:Row{}));
        assert(col(w,b)==(w==z?one:Row{}));
    }
    Row d=col(u,v), r=col(a,b);
    plus_in(r,d);
    assert(r==one);
    assert(col(cell(187,12,1),cell(186,16,1))==d);
    cout<<"PASS A3 + d4(164.11[4])[2] = 1"<<endl;
    Row e=col(cell(187,11,1),cell(186,16,1));
    plus_in(e,col(cell(201,13,4),b));
    assert(e==one);
    cout<<"PASS A6 plus the raw entry at (187,11) is one"<<endl;
}
