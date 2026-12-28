// Input unit 4 at 14 now denotes 68, unit 1 at 15 denotes 65.
// The coefficient on 32 at 21 reads the old dot product with 48.
void check(const Computation& c) {
    auto X=[](int s, Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int s, Id b){return P.index(199,s,countr_zero(b));};
    auto Z=[](int s, Id b){return P.index(201,s,countr_zero(b));};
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
    auto get=[&](int x,int y) {
        if(!h(x,y))return Row{};
        const int d=P.degree(x,y);
        assert(h(x,y)==1 && d>=0 && d<=1 && d<=c.stored_width(P.gap(x,y)));
        const auto& a=c.operation(x,y,0);
        if(a.empty())return Row{};
        assert(a.size()==1 && a.front().first==alg.base[d]);
        return c.equations.reduce(a.front().second);
    };
    vector<int> initial{X(14,4),X(14,8),X(14,32),Z(14,2),Z(14,4)};
    vector<int> all=initial;
    for(int s=15;s<21;s++)for(int n:{200,201})for(int x:P.group[n][s]){
        if(s==15)for(int a:initial)if(h(a,x))assert(x==X(15,256)||x==Z(15,16));
        all.push_back(x);
    }
    const Row one{0};
    for(int x:all){
        if(P.cells[x].n==200){
            for(auto [y,z]:vector<pair<int,int>>{{Y(17,8),X(15,64)},{Y(18,64),X(15,128)}})
                assert(get(x,y)==(x==z?one:Row{}));
        }
        if(x!=X(15,128))
            assert(get(x,X(17,2))==((x==Z(15,1)||x==X(15,4))?one:Row{}));
    }
    vector<int> out{X(21,32),X(19,8),Y(21,16)}, used;
    auto ac=[&](const vector<int>& v){for(int x:v)for(int y:v)assert(!h(x,y));};
    ac(out);
    Row total;
    for(int x:all){
        if(x==X(15,64)||x==X(15,128))continue;
        bool hit=false;
        Row col;
        for(int y:out)if(h(x,y)){
            hit=true;
            plus_in(col,get(x,y));
        }
        if(!hit)continue;
        used.push_back(x);
        assert(x!=X(15,256)&&x!=Z(15,16));
        if(x==X(15,4)||x==Z(15,1))plus_in(total,col);
        else {
            auto r=expand(col);
            assert(r.empty());
        }
    }
    ac(used);
    assert(expand(total).empty());
    cout<<"PASS Moore test at 21 with the additional grade-14 top correction"<<endl;
}
