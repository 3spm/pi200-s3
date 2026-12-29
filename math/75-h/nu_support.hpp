void check_nu(const Computation& c) {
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
    V inputs=range(196,14,17);
    erase(inputs,B(14,2));erase(inputs,B(14,4));
    assert(P.group[196][14].size()==3);
    int d=at(195,17,4);
    direct(inputs,{d});
    for(int x:inputs)assert(val(x,d)==(x==B(15,4)?one:zero));
    assert(!h(B(14,1),B(15,4)));
    erase(inputs,B(15,4));
    V outputs=range(199,15,16);
    erase(outputs,Y(16,256));
    for(int y:{Y(17,1),Y(18,1),Y(18,2),Y(18,4)})outputs.push_back(y);
    for(int x:range(200,12,17))if(x!=at(200,12,1))inputs.push_back(x);
    for(int y:outputs){
        direct(inputs,{y});
        for(int x:inputs)assert(val(x,y)==zero);
    }
    cout<<"PASS nu(B) and correction supports through 18"<<endl;
}
