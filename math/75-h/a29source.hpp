// The same sphere window as a29low, extended by the intersection at 15.
#define check check_previous_source_bound
#include "a29low.hpp"
#undef check

void check(const Computation& c) {
    check_previous_source_bound(c);
    using namespace sigma;
    MatrixTest t{c};
    assert(P.group[196][13].size()==4 && P.group[195][15].size()==9);
    for(auto [x,m]:{pair{1,467},pair{2,466},pair{4,0},pair{8,0}})
        t.column(cell(196,13,x),195,15,m);
    for(auto [x,m]:{pair{1,4},pair{2,64},pair{4,0},pair{8,0},pair{16,16},
                  pair{32,8},pair{64,32},pair{128,0},pair{256,128}})
        t.column(cell(195,15,x),195,16,m);
    cout<<"PASS h0 on the two incoming generators at 15 has independent columns 244 and 240"<<endl;
}
