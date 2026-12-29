void check(const Computation& c) {
    using V=vector<int>;
    const Row one{0},zero{};
    auto m=[](int x){return 1u<<P.cells[x].i;};
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto A=[&](int s,Id b){return at(197,s,b);};
    auto B=[&](int s,Id b){return at(196,s,b);};
    auto Y=[&](int s,Id b){return at(199,s,b);};
    auto range=[&](int n,int a,int b){
        V r;
        for(int s=a;s<=b;++s)for(int x:P.group[n][s])r.push_back(x);
        return r;
    };
    auto h=[](int x,int y){return order.height[x][y];};
    auto ac=[&](const V& v){for(int x:v)for(int y:v)assert(!h(x,y));};
    auto direct=[&](const V& v,const V& w){
        V q,r;
        for(int x:v)for(int y:w)if(h(x,y)){
            assert(h(x,y)==1);
            q.push_back(x);r.push_back(y);
        }
        ac(q);ac(r);
        for(int y:r)for(int x:q)assert(!h(y,x));
    };
    auto val=[&](int x,int y){
        Row r;
        if(h(x,y)){
            assert(h(x,y)==1);
            int d=P.degree(x,y);
            assert(d==0 || d==4);
            for(auto &[k,a]:c.operation(x,y))
                if(k==alg.base[d])plus_in(r,c.equations.reduce(a));
        }
        return r;
    };
    auto lift=[&](const V& inputs,int t,Id mask,int omit=-1){
        auto p=P.cells[inputs[0]];
        V outs=range(p.n-1,p.s+1,t);
        erase(outs,omit);
        ac(inputs);
        direct(inputs,outs);
        assert(mask>>P.group[p.n-1][t].size()==0);
        for(int y:outs){
            Row r;
            for(int x:inputs)plus_in(r,val(x,y));
            if(r!=((P.cells[y].s==t&&(mask&m(y)))?one:zero))
                cout<<"unexpected "<<p.n<<" "<<p.s<<" to "<<P.cells[y].n<<" "<<P.cells[y].s<<" "<<m(y)<<", "<<r.size()<<" terms"<<endl;
            assert(r==((P.cells[y].s==t && (mask&m(y)))?one:zero));
        }
    };
    V I{A(14,1),A(14,2),A(15,1),A(15,8),A(15,16)};
    V O=range(196,15,19);
    erase(O,B(19,2));
    ac(I);direct(I,O);
    Row r=val(A(14,2),B(17,4));
    for(int y:O){
        Row v;
        for(int x:I)if(x!=A(15,16))plus_in(v,val(x,y));
        Row u=val(A(15,16),y);
        assert(u.empty()||u==one);
        assert(v==(u.empty()?zero:r));
    }
    lift({A(16,2)},19,2);
    lift({A(17,2)},20,3,B(20,4));
    lift({A(18,2)},20,2);
    lift({A(18,4)},20,4);
    V aux{A(17,1),A(18,4)};
    auto P21=range(196,18,21);
    ac(aux);direct(aux,P21);
    for(int y:P21)if(y!=B(20,4)){
        assert(val(aux[0],y)==(y==B(21,1)?one:zero));
        assert(val(aux[1],y)==zero);
    }
    lift({A(17,64)},21,2);
    cout<<"PASS A14[3] through grade 21"<<endl;
    for(int y:P.group[200][15]){
        assert(val(A(14,1),y)==(m(y)==16?one:zero));
        assert(val(A(14,2),y)==(m(y)==256?one:zero));
    }
}
