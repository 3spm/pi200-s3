void check(const Computation& c) {
    using V=vector<int>;
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto range=[](int n,int a,int b){
        V r;
        for(int s=a;s<=b;++s)for(int x:P.group[n][s])r.push_back(x);
        return r;
    };
    auto h=[](int x,int y){return order.height[x][y];};
    auto ac=[&](const V& v){for(int x:v)for(int y:v)assert(!h(x,y));};
    auto direct=[&](const V& inputs,const V& outputs,bool lift){
        V i,o;
        for(int x:inputs)for(int y:outputs)if(h(x,y)){
            assert(h(x,y)==1);
            i.push_back(x);o.push_back(y);
        }
        ac(lift?inputs:i);ac(o);
        for(int y:o)for(int x:i)assert(!h(y,x));
    };
    auto val=[&](V inputs,int y){
        Row r;
        for(int x:inputs)if(h(x,y)){
            assert(h(x,y)==1);
            int d=P.degree(x,y);
            assert(d==0||d==1||d==4);
            assert(d<=c.stored_width(P.cells[y].s-P.cells[x].s));
            for(auto& [k,a]:c.operation(x,y))if(k==alg.base[d])plus_in(r,c.equations.reduce(a));
        }
        return r;
    };
    if(left_stem<=162){
        V targets=range(162,22,24);
        for(int y:range(163,22,24))targets.push_back(y);
        int u=at(163,21,1),v=at(163,21,2),x=at(163,22,2),
            b=at(164,21,1),z=at(164,21,8),t=at(164,22,2);
        direct({u,v,x,b,z,t},targets,true);
        Row one{0},r=val({b},at(163,23,8)),q=one;plus_in(q,r);
        for(int y:targets){
            assert(val({u,x,z,t},y).empty());
            auto p=val({x},y);
            assert(p.empty()||p==one);
            assert(val({v,b,z,t},y)==(p.empty()?Row{}:q));
        }
        cout<<"PASS two Moore lifts through 24"<<endl;
    } else {
        V targets=range(198,26,27);
        for(Id b:{4,8})targets.push_back(at(198,28,b));
        V i=range(195,25,27);
        direct(i,targets,false);
        for(int x:i)for(int y:targets)assert(val({x},y).empty());
        cout<<"PASS right nu through 27 and two terminal tests"<<endl;
    }
}
