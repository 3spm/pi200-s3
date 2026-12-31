#include "sigma_common.hpp"
void check(const Computation &c) {
    using namespace sigma;
    MatrixTest t{c};
    auto Z=[](int s,int b){return cell(201,s,b);};
    auto st=[](int n,int s,int b){
        int x=P.index(n+2,s+2,P.nn[n+2][s+2]+countr_zero(unsigned(b)));
        assert(P.stable[x]);return x;
    };
    auto W=[&](int s,int b){return st(198,s,b);};
    auto A=[&](int s,int b){return st(199,s,b);};
    List I;
    for(int s=19;s<=20;s++)for(int x:P.group[201][s])if(!P.stable[x])I.push_back(x);
    for(int x:I)for(int b:{1,2})assert(t.entry(x,W(19,b))==zero);
    for(int x:I)for(int b:{1,2,4,8}){
        assert(h(x,W(20,b))<=1);
        assert(t.entry(x,W(20,b))==zero);
    }
    for(int b:{1,2})for(int j:{1,2,4,8})assert(!h(A(18,b),W(20,j)));
    for(int x:I)if(P.cells[x].s==19)
        for(int j:{1,2,4,8,16,32})assert(h(x,W(20,j))<=1);
    cout<<"PASS primary and next stabilization at Z19, Z20"<<endl;
}
