#include "sigma_common.hpp"
void check(const Computation &c){
    using namespace sigma;
    MatrixTest t{c};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto U=[](int s,Id b){return P.index(200,s+3,P.nn[200][s+3]+countr_zero(b));};
    List I{Z(19,8),Z(19,16)},O;
    for(int s=20;s<=23;++s)for(int x:P.group[201][s])
        if(!P.stable[x])I.push_back(x);
    for(int s=18;s<=19;++s)for(int y:P.group[200][s+3])if(P.stable[y]){
        O.push_back(y);
        for(int x:I){
            assert(h(x,y)<=1);
            bool a=y==U(19,16) && (x==Z(19,16)||x==Z(20,1)||x==Z(20,4)||x==Z(20,16));
            assert(t.entry(x,y)==(a?one:zero));
        }
    }
    for(int x:I){
        assert(!h(x,U(20,1)));
        assert(!h(x,U(20,8)));
        assert(!h(x,U(20,4)));
    }
    direct(I,O);
    cout<<"PASS initial F through 19 with bit 16 alone and absence of unit 1 at 20"<<endl;
}
