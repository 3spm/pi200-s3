#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    int u=cell(185,12,2);
    for(int n:{184,185})for(int s=13;s<=15;++s)
        for(int i:P.group[n][s])assert(!h(u,i));
    for(int s=16;s<=18;++s)for(int i:P.group[184][s])if(h(u,i)){
        // The symbol must lift as a connecting class. Bit 16 is
        // ruled out by the independent ordinary chart below.
        assert(s==18 && (i==cell(184,18,16)||i==cell(184,18,32)));
    }
    m.column(cell(185,16,1),184,18,32);
    cout<<"PASS Moore input through 15 and bottom through 18"<<endl;
}
