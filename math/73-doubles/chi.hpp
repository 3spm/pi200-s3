// Repeat the full common-projection test for the original inputs.
#define check original_check
#include "../67-chi/check.hpp"
#undef check
void check(const Computation& c){
    original_check(c);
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
    int chi=X(21,32), b=X(19,8), a=X(18,8);
    vector<int> pinch{Z(13,4),Z(14,1),Z(14,2),Z(14,4)};
    vector<int> start=pinch;
    for(int v:{4,8,32})start.push_back(X(14,v));
    for(int x:start)for(int z:start)assert(!h(x,z));
    for(int x:pinch){
        for(int s=P.cells[x].s+1;s<=18;++s)for(int y:P.group[200][s]){
            assert(h(x,y)<=1);
            if(y!=a) assert(c.scalar(x,y).empty());
        }
        for(int j=P.cells[x].s+1;j<=15;j++)for(int z:P.group[201][j])
            if(h(x,z))assert(z==Z(15,16));
        assert(h(x,b)<=1 && h(x,chi)<=1);
        Row test=c.scalar(x,b);
        plus_in(test,c.scalar(x,chi));
        auto residual=expand(test);
        cout<<"Column at "<<P.cells[x].s<<" unit "<<(1<<P.cells[x].i)<<" residual "<<residual.size()<<endl;
        assert(residual.empty());
        assert(!h(x,Y(21,16)));
        if(x==Z(14,2)||x==Z(14,4))cout<<"Residual on bit 8 at 19: "<<expand(c.scalar(x,b)).size()<<endl;
    }
    cout<<"PASS the extra top inputs preserve the common test at 21"<<endl;

}
