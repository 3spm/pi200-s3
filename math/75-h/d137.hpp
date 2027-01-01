// Ordinary, Moore and eta projections in the same low window as d138.
void check(const Computation& c) {
    d138_check(c);
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto entries=[](int n,int a,int b){
        vector<int> ans;
        for(int s=a;s<=b;s++)for(int x:P.group[n][s])ans.push_back(x);
        return ans;
    };
    auto op=[&](int x,int y){
        Row r;
        assert(order.height[x][y]<=1);
        if(order.height[x][y]){
            int d=P.degree(x,y);
            assert(d>=0 && d<=2);
            for(const auto& [k,w]:c.operation(x,y))
                if(k==alg.base[d])plus_in(r,c.equations.reduce(w));
        }
        return r;
    };
    auto ac=[](const vector<int>& a){
        for(int x:a)for(int y:a)assert(!order.height[x][y]);
    };
    auto sum=[](Row a,const Row& b){plus_in(a,b);return a;};
    const Row one{0};
    const int p=at(138,10,1),z=at(137,10,2),v=at(137,10,8);
    const int f=at(137,13,2),q=at(137,14,1),l=at(136,14,1);
    Row h=op(p,f),u=op(z,l),b=op(p,q),k=op(v,l);
    Row r=sum(op(z,q),b);
    assert(u.size()==1 && r.size()==1);
    const auto& factors=ring.monomials().at(r[0]);
    assert(count(factors.begin(),factors.end(),u[0]));
    vector<int> a,both;
    auto projection=[&](vector<int> in,vector<int> out,auto expected){
        for(int x:in)for(int y:out){
            assert(op(x,y)==expected(x,y));
            if(order.height[x][y]){a.push_back(x);both.push_back(y);}
        }
    };
    auto prefix=entries(137,11,13);
    prefix.push_back(z);prefix.push_back(v);
    projection(prefix,entries(136,11,14),[&](int x,int y){
        if(x==z && y==l)return u;
        if(x==v && y==l)return k;
        if(x==at(137,11,1) && (y==at(136,14,2)||y==at(136,14,8)||y==at(136,14,16)))return one;
        return Row{};
    });
    projection(prefix,entries(137,11,14),[&](int x,int y){
        if(x==z && y==q)return sum(b,r);
        if(x==z && (y==f||y==at(137,14,4)))return sum(h,u);
        if(x==z && y==at(137,14,2))return u;
        if(x==v && y==at(137,14,2))return k;
        if(x==at(137,11,1) && y==at(137,14,4))return one;
        return Row{};
    });
    projection(entries(138,10,13),entries(137,11,14),[&](int x,int y){
        if(x==p && y==q)return b;
        if(x==p && (y==f||y==at(137,14,4)))return h;
        return Row{};
    });
    ac(a);ac(both);
    a.clear();both.clear();
    projection(entries(136,11,12),{f},[](int,int){return Row{};});
    ac(a);
    auto test=[&](int n,int x,int rx,int top,Row expected){
        a.clear();both.clear();
        auto in=entries(n,11,12);
        in.push_back(x);
        projection(in,entries(n-1,11,13),[&](int i,int y){
            if(i==p && y==f)return h;
            return Row{};
        });
        projection(in,entries(n,11,13),[&](int i,int y){
            if(i==x && y==top)return expected;
            if(i==p && y==at(138,13,16))return expected;
            if(i==p && y==at(138,13,32))return h;
            return Row{};
        });
        projection(entries(n+1,10,12),entries(n,11,13),[&](int i,int y){
            return i==p && y==f ? h:Row{};
        });
        ac(a);ac(both);
        a.clear();both.clear();
        auto rin=entries(n-1,11,12);
        rin.push_back(rx);
        projection(rin,{top},[&](int i,int y){
            return i==at(136,10,2) && y==f ? h:Row{};
        });
        ac(a);
    };
    int t=at(137,10,4),g=at(138,13,4);
    test(137,t,at(136,10,2),f,op(t,f));
    test(138,p,v,g,op(p,g));
    cout<<"PASS the fourth obstruction and the Moore test in degree 137"<<endl;
}
