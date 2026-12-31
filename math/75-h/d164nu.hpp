// The ordinary scalar and two cone projections, in one signed placement.
void check(const Computation& c) {
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& cells){
        for(int x:cells)for(int y:cells)assert(!order.height[x][y]);
    };
    int u=at(164,11,4), v=at(163,15,2);
    assert(order.height[u][v]==1 && P.degree(u,v)==0);
    Row d=c.scalar(u,v),one{0};
    int a=at(200,15,8), b=at(200,15,32), p=at(200,16,1);
    int y=at(199,19,8), z=at(201,17,4), t=at(203,17,4);
    vector<int> inputs{a,b},before,after;
    for(int s=16;s<=18;++s)for(int x:P.group[200][s])inputs.push_back(x);
    for(int n:{199,201,203})for(int s=16;s<=(n==199?19:17);s++)
        for(int q:P.group[n][s])for(int x:inputs){
            if(P.cells[x].s>=s)continue;
            Row r;
            if(order.height[x][q]){
                assert(order.height[x][q]==1);
                before.push_back(x);
                after.push_back(q);
                int j=P.degree(x,q);
                assert(j==n-199);
                for(auto &[k,f]:c.operation(x,q))if(k==alg.base[j])
                    plus_in(r,c.equations.reduce(f));
            }
            if(q==y && x==a)assert(r==d);
            else if((x==p && (q==y||q==z||q==t))||(x==a && q==t))assert(r==one);
            else assert(r.empty());
        }
    // No possible d2 boundaries in either relative product at 17.
    for(int n:{201,203})for(int x:P.group[n+1][15])
        for(int q:P.group[n][17])assert(!order.height[x][q]);
    ac(before);ac(after);ac({a,b,p});
    cout<<"PASS X15[8] and X15[40]: correction d, eta d, nu 1+d"<<endl;
    int a1=at(201,15,2), p1=at(201,16,1), r1=at(201,16,16);
    int y1=at(200,19,2), y2=at(200,19,4);
    inputs={a1};
    before.clear();
    after.clear();
    for(int s=16;s<=18;++s)for(int x:P.group[201][s])inputs.push_back(x);
    for(int n:{200,201})for(int s=16;s<=(n==200?19:17);s++)
        for(int q:P.group[n][s])for(int x:inputs){
            if(P.cells[x].s>=s)continue;
            Row r;
            if(order.height[x][q]){
                assert(order.height[x][q]==1);
                before.push_back(x);
                after.push_back(q);
                int j=P.degree(x,q);
                assert(j==n-200);
                for(auto &[k,f]:c.operation(x,q))if(k==alg.base[j])
                    plus_in(r,c.equations.reduce(f));
            }
            if(q==y1 && x==a1)assert(r==d);
            else if((x==p1 && (q==y1||q==z))||(x==r1 && q==y2))assert(r==one);
            else assert(r.empty());
        }
    ac(before);ac(after);ac({a1,p1});
    // The preceding layer changes the relative answer.
    int w=at(202,14,2);
    vector<int> hit;
    for(int s=15;s<=17;s++)for(int q:P.group[201][s]){
        assert(order.height[w][q]<=1);
        if(order.height[w][q])hit.push_back(q);
        Row r=order.height[w][q] ? c.scalar(w,q) : Row{};
        assert(r==(q==z?one:Row{}));
    }
    ac(hit);
    cout<<"PASS Z15[2]: relative double through 17 reads d"<<endl;
}
