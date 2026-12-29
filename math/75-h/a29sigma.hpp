#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto x=[](int s,int b){return cell(186,s,b);};
    auto y=[](int s,int b){return cell(185,s,b);};
    List inputs{x(12,1),x(12,2),x(13,4)},out;
    for(int i:inputs)assert(!P.stable[i]);
    // In this fibre the ordinary outputs at 185 occur together with
    // M(182,s-3). Both are needed in the projection.
    append(out,185,13,15);
    direct(inputs,out);
    ac(inputs);
    int target=y(15,16);
    assert(!P.stable[target]);
    for(int i:inputs)for(int j:out){
        if(j!=target)assert(t.entry(i,j)==zero);
        else if(i==inputs.back())assert(t.entry(i,j)==one);
    }
    cout<<"PASS simultaneous lifts of both units of U(186,12) through 15 in the fibre"<<endl;
}
