#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    int a=cell(197,12,4);
    assert(P.group[197][12].size()==6 && P.group[196][16].size()==9);
    List out;
    append(out,196,13,16);
    direct({a},out);
    for(int y:out) {
        Id b=Id{1}<<P.cells[y].i;
        if(P.cells[y].s<16)assert(t.entry(a,y)==zero);
        else if(b>=8)assert(t.entry(a,y)==((b&144)?one:zero));
    }
    cout<<"PASS M(197,12)[4] lifts through 15 with upper part 144 of the obstruction at 16"<<endl;
}
