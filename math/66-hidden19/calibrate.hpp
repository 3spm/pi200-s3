#include "sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    int x=cell(192,19,32);
    for(int n:{191,192})for(int s=20;s<=26;++s)
        for(int y:P.group[n][s])assert(!h(x,y));
    cout<<"PASS bottom U(192,19)[32] with zero top through 26"<<endl;
}
