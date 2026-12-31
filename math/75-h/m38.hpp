#define check check_compat
#include "compat.hpp"
#undef check
void check(const Computation& c) {
    check_compat(c);
    using namespace sigma;
    const Row one{0};
    auto B=[](int s,Id b){return cell(191,s,b);};
    auto M=[](int s,Id b){return cell(192,s,b);};
    auto col=[&](List U,int y){
        Row w;
        for(int x:U)if(h(x,y)){
            assert(h(x,y)==1);
            int d=P.degree(x,y);
            assert(0<=d&&d<=2);
            for(const auto& [a,r]:c.operation(x,y)){
                assert(a==alg.base[d]);
                plus_in(w,r);
            }
        }
        return c.equations.reduce(w);
    };
    List U{M(15,2),M(15,4),M(15,32)},O;
    append(O,191,16,18);append(O,192,16,18);
    direct(U,O);
    for(int y:O){
        if(P.cells[y].s<=17)assert(col(U,y).empty());
        if(y==B(18,1))for(int x:U)assert(!h(x,y));
    }
    const int q=M(18,1), l=M(15,2), b=B(15,2);
    List J{b,M(15,1),l,M(15,8),M(15,4),M(15,32)};
    for(int n:{191,192,193})append(J,n,16,17);
    direct(J,{q});
    for(int x:J)if(x!=b&&x!=l)assert(col({x},q).empty());
    assert(col({b},q)==one);
    const auto lambda=col({l},q);
    Row t=col({cell(185,14,1),cell(185,14,8),cell(185,14,16),cell(186,13,4)},
              cell(185,17,1));
    Row a=col({cell(201,14,4)},cell(200,18,8));
    plus_in(t,lambda);
    assert(t==a);
    cout<<"PASS two-cell cycle on 38, full smash test on 1, and t2 = lambda + A3"<<endl;
}
