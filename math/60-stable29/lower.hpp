#include "ranks.hpp"

void check(const Computation& c){
    assert(rank3(c,38,4)==rank3(c,87,13));
    assert(rank3(c,93,8,2)==rank3(c,122,15));
    cout<<"PASS stable d3 ranks at (38,4) and (93,8) transfer to (87,13) and (122,15)"<<endl;
}
