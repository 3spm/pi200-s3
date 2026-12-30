#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    List I{cell(198,14,4)},O;
    append(I,198,15,17);
    append(O,198,15,17);
    for(int y:P.group[198][18])if(y!=cell(198,18,4)&&y!=cell(198,18,8))O.push_back(y);
    direct(I,O);
    for(int x:I)for(int y:O)assert(!h(x,y));
    cout<<"PASS double of T14[4] through 18 supported on 4 and 8"<<endl;
    t.column(cell(199,16,8),198,18,4);
    t.column(cell(199,16,1),198,18,8);
    cout<<"PASS T18[4,8] both incoming from 16"<<endl;
}
