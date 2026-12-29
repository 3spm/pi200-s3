#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    auto units=[](int n,int s, bool stable) {
        List v;
        for(int x:P.group[n+3*stable][s+3*stable])
            if(bool(P.stable[x])==stable)v.push_back(x);
        return v;
    };
    auto exclude=[](const List& x,const List& y) {
        for(int a:x)for(int b:y)assert(!h(a,b));
    };
    auto u=[&](int n,int s){return units(n,s,false);};
    auto m=[&](int n,int s){return units(n,s,true);};
    assert(u(185,13).size()==2 && u(186,13).size()==3);
    assert(m(181,12).size()==4 && m(181,13).size()==3 && m(181,14).size()==5);
    assert(m(182,12).size()==3);
    // The mixed second image on the Moore source, including the
    // possible Sq^1 contribution from the bottom to the top.
    exclude(u(185,13),m(181,12));
    exclude(u(185,13),m(182,12));
    exclude(u(186,13),m(182,12));
    cout<<"PASS zero mixed second column on the Moore source in grade 13"<<endl;
    // Project the bottom to grades 13 and 14. Include all corrections
    // on both blocks of the fibre tower up to the preceding layer.
    for(int j:{13,14}){
        List z=m(181,j);
        if(j==14)z={z[2],z[3]};
        for(int s=13;s<j+3;s++){
            exclude(u(185,s),z);
            if(s>13)exclude(m(182,s-3),z);
        }
    }
    cout<<"PASS zero bottom on M181.13, and M181.14 bits 4,8"<<endl;
}
