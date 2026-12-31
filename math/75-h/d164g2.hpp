// Simultaneous ordinary and cone tests for two right products.
void check(const Computation& c) {
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto sym=[&](int n,int s,Id b){
        vector<int> ans;
        while(b) {ans.push_back(at(n,s,b)); b&=b-1;}
        return ans;
    };
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    const Row one{0};
    auto scalar=[&](int x,int y){
        assert(P.degree(x,y)==0 && order.height[x][y]<=1);
        return order.height[x][y] ? c.scalar(x,y) : Row{};
    };
    Row d=scalar(at(164,11,4),at(163,15,2));
    auto test=[&](int n,int s,Id mask,int last,auto expected){
        auto in=sym(n,s,mask);
        for(int i=s+1;i<s+4;i++)
            for(int x:P.group[n][i])in.push_back(x);
        vector<int> a,b;
        for(int m:{n-1,last})for(int j=s+1;j<=s+(m==n-1?4:2);j++)
            for(int y:P.group[m][j])for(int x:in){
                if(j<=P.cells[x].s)continue;
                Row v;
                if(order.height[x][y]){
                    a.push_back(x);b.push_back(y);
                    assert(order.height[x][y]==1);
                    int q=P.degree(x,y);
                    assert(q==m+1-n);
                    for(auto &[k,r]:c.operation(x,y))if(k==alg.base[q])
                        plus_in(v,c.equations.reduce(r));
                }
                assert(v==expected(x,y));
            }
        ac(a);ac(b);
    };
    const int a=at(157,11,4),p=at(157,12,1);
    const int j=at(156,14,8), k=at(156,15,4);
    Row t=scalar(a,j),alpha=scalar(a,k);
    ac({a,p});
    test(157,11,4,157,[&](int x,int y){
        if(x==a){
            if(y==k)return alpha;
            if(y==j || y==at(157,13,2) || y==at(157,13,4) || y==at(157,13,8))
                return t;
        }
        if(x==p && y==j)return one;
        return Row{};
    });
    const int b=at(156,11,2), l=at(155,15,16);
    Row beta=scalar(b,l);
    test(156,11,2,157,[&](int x,int y){
        if(x==b && (y==l || y==at(155,15,8)))return beta;
        if((x==at(156,13,1) || x==at(156,13,4)) && y==at(155,15,2))return one;
        return Row{};
    });
    for(int n:{200,201}){
        int i=at(n,15,n==200?8:2), u=at(n,16,1);
        int o=at(n-1,19,n==200?8:2), z=at(201,17,4);
        test(n,15,n==200?296:14,201,[&](int x,int y){
            if(y==o && x==i)return d;
            if((y==o || y==z) && x==u)return one;
            if(n==201 && y==at(200,19,4) && (x==at(n,15,4)||x==at(n,16,16)))return one;
            return Row{};
        });
    }
    for(int x:P.group[202][15])for(int y:P.group[201][17])assert(!order.height[x][y]);
    cout<<"PASS signed fourth and cone tests in degrees 156,157,200,201"<<endl;
}
