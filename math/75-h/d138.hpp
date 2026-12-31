// Common projection in the three-cell source and comparison with two spheres.
void check(const Computation& c) {
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto op=[&](int x,int y){
        Row a;
        assert(order.height[x][y]<=1);
        int d=P.degree(x,y);
        if(order.height[x][y]){
            assert(d==0 || d==2 || d==4);
            for(auto& [k,r]:c.operation(x,y))if(k==alg.base[d])
                plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    auto ac=[](auto& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    auto check_rows=[&](vector<int> in,vector<int> out,auto allowed,auto expected){
        vector<int> a,b;
        for(int x:in)for(int y:out)if(allowed(x,y)){
            assert(op(x,y)==expected(x,y));
            if(order.height[x][y]){a.push_back(x);b.push_back(y);}
        }
        ac(a);ac(b);
    };
    auto more=[](vector<int>& v,int n,int lo,int hi){
        for(int s=lo;s<=hi;s++)for(int x:P.group[n][s])v.push_back(x);
    };
    auto all=[](int,int){return true;};
    const Row one{0};
#ifdef TEST_G2_IMAGE
    // Include all corrections to the two bottom restrictions and the top.
    vector<int> in{at(166,12,1),at(166,12,4),at(164,14,1)};
    more(in,166,13,15);more(in,164,15,15);more(in,168,12,15);
    Row a=op(at(157,11,4),at(156,15,4));plus_in(a,one);
    check_rows(in,{at(167,16,1)},all,[&](int x,int){
        return x==at(166,12,1)?a:Row{};
    });
    cout<<"PASS product on the three-cell source at layer 16"<<endl;
#else
    const int u=at(157,11,4),v=at(157,12,1);
    const Row h=op(u,at(156,14,2));
    Row hc=h;plus_in(hc,one);
    vector<int> in{u},out;
    more(in,157,12,13);more(out,156,12,14);
    check_rows(in,out,all,[&](int x,int y){
        if(x==u && (y==at(156,14,2)||y==at(156,14,4)))return h;
        if(x==u && y==at(156,14,8))return hc;
        if(x==v && y==at(156,14,8))return one;
        return Row{};
    });
    const int p=at(138,10,1);
    const Row b=op(p,at(137,14,1));
    in={p};out.clear();
    more(in,138,11,13);more(out,137,11,14);
    check_rows(in,out,all,[&](int x,int y){
        if(x==p && y==at(137,14,1))return b;
        if(x==p && (y==at(137,13,2)||y==at(137,14,4)))return h;
        return Row{};
    });
    const int x0=at(122,8,1),x1=at(122,9,2),x2=at(120,10,1);
    in={x0,x1,x2};
    ac(in);
    out={at(123,12,1)};
    more(out,121,9,12);more(out,119,9,12);more(out,123,9,11);
    check_rows(in,out,[&](int x,int y){
        return P.cells[y].n==123 || P.cells[y].n==P.cells[x].n-1;
    },[&](int x,int y){
        if(x!=x2 && (y==at(121,11,2)||y==at(121,12,2)))return one;
        if(x==x0 && (y==at(121,12,1)||y==at(121,12,4)))return one;
        if(x==x0 && y==at(123,11,1))return h;
        if(x!=x1 && y==at(123,11,2))return one;
        if(x==x0 && y==at(123,12,1))return b;
        return Row{};
    });
    cout<<"PASS comparison of the three-cell obstruction at 12 and the degree-138 test"<<endl;
#endif
}
