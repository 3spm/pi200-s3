#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,Id mask){return cell(198,s,mask);};
    List D{T(21,2),T(21,4),T(22,4),T(23,4)};
    List S;
    append(S,199,18,22);
    ac(D);direct(S,D);
    for(int x:S){
        int m=P.cells[x].s==18?1<<P.cells[x].i:0;
        Row a=t.entry(x,D[0]),b;
        for(int i:{1,2,3})plus_in(b,t.entry(x,D[i]));
        assert(a==((m&12)?one:zero));
        assert(b==((m&56)?one:zero));
    }
    cout<<"T23 tests"<<endl;
}
