// Use §67 coordinates throughout. In particular X(15,1) is old unit 65.
void check(const Computation& c) {
    auto X=[](int s, Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int s, Id b){return P.index(199,s,countr_zero(b));};
    auto h=[](int x,int y){return order.height[x][y];};
    map<Id,const Row*> aliases;
    for(auto& [r,k]:ring.aliases) aliases[k]=&r;
    auto expand=[&](Row r){
        while(true){
            r=c.equations.reduce(r);
            auto it=find_if(r.rbegin(),r.rend(),[&](Id k){return aliases.count(k);});
            if(it==r.rend()) return r;
            Id k=*it;
            const Row& a=*aliases.at(k);
            assert(!a.empty() && a.back()<k);
            plus_in(r,Row{k});
            plus_in(r,a);
        }
    };
    bool ok=true;
    auto require=[&](bool b,string label,int x,int y){
        if(!b){cerr<<label<<" "<<x<<" "<<y<<endl;ok=false;}
    };
    auto scalar=[&](int x,int y) {
        if(!h(x,y))return Row{};
        require(h(x,y)==1,"height",x,y);
        if(h(x,y)!=1)return Row{};
        assert(P.degree(x,y)==0 && P.gap(x,y)<=8 && c.stored_width(P.gap(x,y))>=0);
        const auto& a=c.operation(x,y,0);
        if(a.empty())return Row{};
        assert(a.size()==1 && a.front().first==alg.base[0]);
        return c.equations.reduce(a.front().second);
    };
    const int e=X(13,32),u=X(15,64),v=X(15,128);
    vector<int> all{e};
    for(int s=14;s<=20;++s)for(int x:P.group[200][s]){
        if(s<=15)require(!h(e,x),"successor",x,e);
        if(s>=15)all.push_back(x);
    }
    const Row one{0};
    // Repeat the two-input normalization of §61 in this signed basis.
    for(int s=14;s<=17;++s)for(int y:P.group[199][s])if(y!=Y(17,8))
        for(int x:{e,u})require(expand(scalar(x,y)).empty(),"initial",x,y);
    // The only nonzero row of the prescription is checked on every input here.
    for(int x:all){
        require(expand(scalar(x,Y(17,8)))==((x==e||x==u)?one:Row{}),"u",x,e);
        require(expand(scalar(x,Y(18,64)))==(x==v?one:Row{}),"v",x,e);
    }
    auto ac=[&](const vector<int>& v){for(int x:v)for(int y:v)
        require(!h(x,y),"antichain",x,y);};
    for(const auto& out:vector<vector<int>>{{Y(21,2)},{Y(21,1),Y(20,1)}}){
        ac(out);
        Row total;
        vector<int> used;
        for(int x:all){
            if(x==v)continue;
            bool hit=false;
            Row col;
            for(int y:out)if(h(x,y)){
                hit=true;
                plus_in(col,scalar(x,y));
            }
            if(!hit)continue;
            used.push_back(x);
            if(x==e||x==u)plus_in(total,col);
            else require(expand(col).empty(),"late",x,out.front());
        }
        ac(used);
        require(expand(total).empty(),"sum",e,out.front());
    }
    assert(ok);
    cout<<"PASS two coordinates of the relative eta product"<<endl;
}
