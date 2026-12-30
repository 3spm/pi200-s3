void check(const Computation& c){
    using V=vector<int>;
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto rg=[](int n,int a,int b){
        V r;
        for(int s=a;s<=b;++s)for(int x:P.group[n][s])r.push_back(x);
        return r;
    };
    auto plus=[](V x,V y){x.insert(x.end(),y.begin(),y.end());return x;};
    auto ld=[](int n,int s,Id b){
        V r;
        for(;b;b&=b-1)r.push_back(P.index(n,s,countr_zero(b)));
        return r;
    };
    auto h=[](int x,int y){return order.height[x][y];};
    auto ac=[&](const V& v){for(int x:v)for(int y:v)assert(!h(x,y));};
    auto test=[&](const V& i,const V& o,bool lift=false){
        V q,t;
        for(int x:i)for(int y:o)if(h(x,y)){
            assert(h(x,y)==1);
            q.push_back(x);t.push_back(y);
        }
        ac(lift?i:q);ac(t);
        for(int y:t)for(int x:q)assert(!h(y,x));
    };
    auto val=[&](int x,int y){
        Row v;
        if(h(x,y)){
            assert(h(x,y)==1);
            int d=P.degree(x,y);assert(d>=0&&P.cells[y].s-P.cells[x].s<=max_gap&&d<=c.stored_width(P.cells[y].s-P.cells[x].s));
            for(auto& [k,a]:c.operation(x,y))if(k==alg.base[d])plus_in(v,c.equations.reduce(a));
        }
        return v;
    };
    auto sum=[&](V i,V o){Row r;for(int x:i)for(int y:o)plus_in(r,val(x,y));return r;};
    const Row one{0},z{};

    V i=plus(ld(185,14,25),ld(186,13,4));
    V o=plus(rg(184,15,17),rg(185,14,16));
    test(i,o,true);
    for(int y:o){
        Row r=sum(i,{y});
        if(y==at(185,16,2))continue;
        assert(r.empty());
    }
    V j=ld(184,14,9);
    auto a=plus(rg(184,15,15),rg(199,15,15));
    test(j,a,true);
    for(int y:a)assert(sum(j,{y})==(P.cells[y].n==199 && (363>>P.cells[y].i&1)?one:z));
    V x=rg(200,13,13);
    auto y=rg(199,15,15);
    test(x,y);
    for(int u:x)for(int t:y)assert(val(u,t)==z);
    cout<<"PASS the mixed Moore lift, the primary product, and incoming tests"<<endl;
}
