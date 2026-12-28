// The two comparison products start with the choices of sections 54 and 61.
#include "../54-grade23/nu32.hpp"
#include "../54-grade23/nu6.hpp"

void check(const Computation& c){
    check_nu32(c);
    check_nu6(c);
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return u(200,s,b);};
    auto Y=[&](int s,Id b){return u(199,s,b);};
    auto Z=[&](int s,Id b){return u(201,s,b);};
    auto W=[&](int s,Id b){return u(202,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    const Row one{0},zero{};
    // Scalar, Sq^1, Sq^2 and Sq^4 entries are all first Milnor coordinates.
    auto entry=[&](int x,int y){
        Row r;
        if(!h(x,y))return r;
        int d=P.degree(x,y);
        assert(h(x,y)==1 && d>=0 && d<=c.stored_width(P.gap(x,y)));
        for(auto &[i,a]:c.operation(x,y))
            if(i==alg.base[d])plus_in(r,c.equations.reduce(a));
        return r;
    };
    const vector<int> src{Z(13,8),Z(13,32),Z(14,8),Z(15,1)};
    auto ac=[&](const vector<int>& v){for(int x:v)for(int y:v)assert(!h(x,y));};
    ac(src);
    vector<int> reached;
    auto sum=[&](int y){
        Row r;
        for(int x:src)plus_in(r,entry(x,y));
        return r;
    };
    for(int s=14;s<=18;++s)for(int y:P.group[200][s]){
        assert(sum(y).empty());
        for(int x:src)if(h(x,y)){reached.push_back(y);break;}
    }
    ac(reached);
    cout<<"PASS Z13[40] + Z14[8] + Z15[1] lifts through 18"<<endl;

    vector<int> tests;
    for(int s:{14,15})for(int y:P.group[202][s])tests.push_back(y);
    for(int y:{W(16,1),W(16,8),W(17,1)})tests.push_back(y);
    ac(tests);
    for(int y:tests){
        assert(sum(y)==((y==W(15,32)||y==W(16,8))?one:zero));
        for(int s=14;s<P.cells[y].s;s++)for(int x:P.group[201][s]){
            bool successor=false;
            for(int a:src)if(h(a,x))successor=true;
            if(successor)assert(!h(x,y));
            if(s>=16)assert(entry(x,y).empty());
        }
        for(int s=15;s<P.cells[y].s;s++)for(int x:P.group[202][s])assert(!h(x,y));
        for(int s=15;s<P.cells[y].s;s++)for(int x:P.group[203][s])assert(entry(x,y).empty());
    }
    cout<<"PASS eta product has W15[32], bits 0,1 at W16 and bit 0 at W17[1]"<<endl;
    Row first,second;
    for(int x:{Y(14,32),Y(15,4),Y(16,64)})plus_in(first,entry(x,W(17,1)));
    for(int x:{Y(15,1),Y(16,32),Y(16,64)})plus_in(second,entry(x,W(17,1)));
    assert(first==one && second.empty());
    for(int x:P.group[202][16])
        assert(entry(x,Z(18,64))==(P.cells[x].i<3?one:zero));
    cout<<"PASS the two nu products give bits 1 and 0 at W17[1]"<<endl;
}
