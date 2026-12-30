#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,Id mask){return cell(198,s,mask);};
    List D{T(21,4),T(23,4),T(23,8),T(25,8)};
    List S;append(S,199,18,24);
    ac(D);direct(S,D);
    for(int x:S){
        Row r;
        for(int y:D)plus_in(r,t.entry(x,y));
        assert(r==(x==cell(199,18,2)?one:zero));
    }
    cout<<"PASS raw Y18 test 2 through T25"<<endl;
}
