#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto ordinary=[](int n,int s){
        List v;
        for(int x:P.group[n][s])if(!P.stable[x])v.push_back(x);
        return v;
    };
    auto stable=[](int n,int s){
        List v;
        for(int x:P.group[n+4][s+3])if(P.stable[x])v.push_back(x);
        return v;
    };
    auto y=ordinary(199,12),a=ordinary(199,13);
    auto b=stable(194,11),d=stable(194,12),j=stable(195,10);
    assert(y.size()==2 && a.size()==5 && b.size()==4 && d.size()==5 && j.size()==3);
    for(auto z:b)assert(h(y[1],z)<=1 && t.entry(y[1],z)==zero);
    for(auto x:a)for(auto z:d)assert(h(x,z)<=1 && t.entry(x,z)==zero);
    for(auto x:j)assert(h(x,d[1])<=1 && t.entry(x,d[1])==zero);
    assert(h(y[1],d[1])<=1 && t.entry(y[1],d[1])==zero);
    cout<<"PASS S194.12 bit 2 omitted by F(Y12[2]) and both ambiguities"<<endl;
}
